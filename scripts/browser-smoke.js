const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const http = require('node:http');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { randomUUID } = require('node:crypto');
const { spawnSync } = require('node:child_process');
const puppeteer = require('puppeteer');
const { manifest } = require('./english-curriculum');
const { markdownDocument } = require('./markdown-links');

async function closeResources({ browser, server, output }) {
	const failures = [];
	try { await browser?.close(); } catch (error) { failures.push(error); }
	try {
		if (server) {
			server.closeAllConnections();
			await new Promise((resolve, reject) => server.close((error) => error ? reject(error) : resolve()));
		}
	} catch (error) { failures.push(error); }
	try { await fs.rm(output, { recursive: true, force: true }); } catch (error) { failures.push(error); }
	if (failures.length) throw new AggregateError(failures, 'Browser smoke cleanup failed');
}

async function answerQuiz(page, quiz) {
	for (const [index, question] of quiz.quiz.entries()) {
		await page.waitForFunction((text) => document.querySelector('h2')?.textContent.trim() === text, {}, question.questionText);
		const buttons = await page.$$('button.ans-btn');
		await buttons[question.answerOptions.findIndex((option) => option.isCorrect === 'false')].click();
		await page.waitForSelector('.error');
		assert.equal(await page.$eval('h2', (heading) => heading.textContent.trim()), question.questionText);
		assert.equal(await page.$('.complete'), null);
		await buttons[question.answerOptions.findIndex((option) => option.isCorrect === 'true')].click();
		if (index + 1 === quiz.quiz.length) await page.waitForSelector('.complete');
	}
	assert.equal(await page.$('button.ans-btn'), null);
	assert.equal(await page.$('.error'), null);
}

async function smoke({ launch = puppeteer.launch.bind(puppeteer) } = {}) {
	const root = process.cwd();
	const output = path.join(root, `.delivery-smoke-${randomUUID()}`);
	let server;
	let browser;
	let phase = 'isolated production builds';
	let failed = false;
	const contentTypes = { '.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html', '.json': 'application/json',
		'.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.md': 'text/plain' };
	try {
		const { build } = await import(pathToFileURL(path.join(root, 'quiz-app/node_modules/vite/dist/node/index.js')));
		for (const [name, base] of [['root', '/'], ['nested', '/quizzes/']]) {
			await build({ root: path.join(root, 'quiz-app'), base, logLevel: 'warn',
				build: { outDir: path.join(output, name, 'dist'), emptyOutDir: true } });
			const validation = spawnSync(process.execPath, ['--test', path.join(root, '.github/tests/build-output.test.mjs')], {
				cwd: path.join(output, name), encoding: 'utf8',
				env: { ...process.env, BUILD_KIND: 'html', BUILD_ENTRY: 'dist/index.html', BUILD_BASE: base },
				timeout: 30000,
			});
			assert.ifError(validation.error);
			assert.equal(validation.status, 0, validation.stdout + validation.stderr);
			console.log(`Built isolated quiz deployment at ${base}`);
		}
		server = http.createServer(async (request, response) => {
			try {
				const url = new URL(request.url, 'http://localhost');
				const pathname = decodeURIComponent(url.pathname);
				const site = pathname.startsWith('/course/');
				const nested = pathname.startsWith('/quizzes/');
				const directory = site ? root : path.join(output, nested ? 'nested' : 'root', 'dist');
				const relative = pathname.slice(site ? '/course/'.length : nested ? '/quizzes/'.length : 1);
				let file = path.resolve(directory, relative || 'index.html');
				assert.ok(!path.relative(directory, file).startsWith('..'));
				try {
					if ((await fs.stat(file)).isDirectory()) file = path.join(file, 'index.html');
					await fs.access(file);
				} catch {
					if (site || path.extname(relative)) throw new Error('Not found');
					file = path.join(directory, 'index.html');
				}
				response.setHeader('Content-Type', contentTypes[path.extname(file)] || 'application/octet-stream');
				response.end(await fs.readFile(file));
			} catch {
				response.writeHead(404);
				response.end('Not found');
			}
		});
		await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
		const origin = `http://127.0.0.1:${server.address().port}`;
		console.log(`Smoke server ready at ${origin}`);
		phase = 'browser launch';
		browser = await launch({ headless: true, userDataDir: path.join(output, 'browser-profile'), ...(process.env.PUPPETEER_EXECUTABLE_PATH
			? { executablePath: process.env.PUPPETEER_EXECUTABLE_PATH } : {}) });
		console.log(`Browser profile: ${process.env.PUPPETEER_EXECUTABLE_PATH ? 'explicit executable' : 'bundled'}; ${await browser.version()}`);
		assert.ok(!browser.process().spawnargs.some((argument) => /^--(?:no-sandbox|disable-setuid-sandbox)(?:=|$)/.test(argument)),
			'Browser smoke must preserve Chromium sandboxing');
		console.log(`Task-owned browser PID: ${browser.process().pid}`);
		phase = 'page initialization (before any course navigation)';
		const page = await browser.newPage();
		console.log('Chromium ready');
		const errors = [];
		page.on('pageerror', (error) => errors.push(error.message));
		for (const base of ['/', '/quizzes/']) {
			phase = `quiz behavior at ${base}`;
			for (const [group, id] of [[1, 0], [6, 39]]) {
				const catalog = JSON.parse(await fs.readFile(path.join(root, manifest.englishQuizDirectory, `group-${group}.json`), 'utf8'));
				const quiz = catalog[0].quizzes.find((entry) => entry.id === id);
				await page.goto(`${origin}${base}quiz/${id}?loc=en`, { waitUntil: 'networkidle0' });
				await page.waitForSelector('h2');
				assert.equal(await page.$eval('h1', (element) => element.textContent), quiz.title);
				await page.reload({ waitUntil: 'networkidle0' });
				await answerQuiz(page, quiz);
			}
			await page.click('.navlink');
			await page.waitForSelector('.link');
			assert.equal(await page.$$eval('.link', (links) => links.length), 40);
			assert.equal(await page.$eval('.link', (link) => link.getAttribute('href')), `${base}quiz/0?loc=en`);
			await page.goto(`${origin}${base}quiz/invalid?loc=en`, { waitUntil: 'networkidle0' });
			await page.waitForFunction(() => document.body.textContent.includes('Choose a quiz'));
			assert.equal(await page.$('.card'), null);
		}
		console.log('Quiz browser smoke passed: root + /quizzes/ builds, first/final quiz retries and completion, direct reloads, all 40 links and invalid-ID recovery.');
		phase = 'Docsify course navigation';
		await page.goto(`${origin}/course/`, { waitUntil: 'networkidle2', timeout: 60000 });
		await page.waitForSelector('.sidebar-nav a', { timeout: 30000 });
		const links = await page.$$eval('.sidebar-nav a', (anchors) => anchors.map((anchor) => anchor.getAttribute('href')));
		for (const lesson of manifest.lessons) assert.ok(links.some((href) => href.includes(lesson)), `Missing sidebar lesson ${lesson}`);
		for (const lesson of [manifest.lessons[0], manifest.lessons[19]]) {
			const source = await markdownDocument(await fs.readFile(path.join(root, lesson, 'README.md'), 'utf8'));
			const heading = source('h1').first().text().trim();
			const link = await page.$(`.sidebar-nav a[href*="${lesson}"]`);
			await link.click();
			await page.waitForFunction((lessonPath) => location.hash.includes(lessonPath), {}, lesson);
			await page.waitForFunction((expected) => document.querySelector('.markdown-section h1')?.textContent.trim() === expected, {}, heading);
			await page.waitForFunction(() => [...document.querySelectorAll('.markdown-section img')]
				.some((image) => image.src.startsWith(location.origin) && image.complete && image.naturalWidth > 0))
				.catch(async (error) => {
					console.error('Docsify diagnostic', await page.evaluate(() => ({
						url: location.href,
						text: document.querySelector('.markdown-section')?.textContent.slice(0, 300),
						images: [...document.images].map((image) => ({ src: image.src, width: image.naturalWidth })),
					})));
					throw error;
				});
			assert.ok((await page.$eval('.markdown-section', (element) => element.textContent)).length > 100);
			await page.reload({ waitUntil: 'networkidle2' });
			await page.waitForSelector('.sidebar-nav a');
			await page.waitForFunction((expected) => document.querySelector('.markdown-section h1')?.textContent.trim() === expected, {}, heading);
		}
		assert.deepEqual(errors, [], 'Browser runtime errors');
		console.log('Docsify browser smoke passed: shared 20-lesson sidebar, first/final lessons, local images and deep reloads.');
	} catch (error) {
		failed = true;
		console.error(`Browser smoke failed during ${phase}: ${error.message}`);
		throw error;
	} finally {
		try {
			await closeResources({ browser, server, output });
			console.log('Cleanup complete: task-owned browser/server closed; isolated build/profile removed.');
		} catch (error) {
			if (!failed) throw error;
			console.error(error);
		}
	}
}

if (require.main === module) smoke().catch((error) => { console.error(error); process.exitCode = 1; });

module.exports = { smoke, closeResources };
