const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { randomUUID } = require('node:crypto');
const { test } = require('node:test');
const { load } = require('cheerio');
const { buildHtml, convert } = require('./convert-pdf');
const { runIsolated } = require('./pdf-test-process');

async function fixture(t) {
	const root = path.join(process.cwd(), `.pdf-test-${randomUUID()}`);
	await fs.mkdir(path.join(root, 'lessons', 'images'), { recursive: true });
	await fs.mkdir(path.join(root, 'docs'));
	t.after(() => fs.rm(root, { recursive: true, force: true }));
	await fs.writeFile(path.join(root, 'docs', '_sidebar.md'),
		'- [First](../lessons/one.md)\n- [Second](../lessons/two.md)\n- [Duplicate](../lessons/one.md)');
	await fs.writeFile(path.join(root, 'lessons', 'one.md'),
		'# First lesson\n\nFirst chapter body.\n\n![Markdown image][picture]\n\n' +
		'[picture]: images/red%20square.svg\n\n<img src="images/red%20square.svg" alt="HTML image">\n\n' +
		'[Next](two.md#second-lesson)\n\n[Here](#first-lesson)\n\n[Web](https://example.com)\n\n' +
		'```md\n![Not an image](missing.png)\n```\n');
	await fs.writeFile(path.join(root, 'lessons', 'two.md'), '# Second lesson\n\nSecond chapter body.\n');
	await fs.writeFile(path.join(root, 'lessons', 'images', 'red square.svg'),
		'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"><rect width="32" height="32" fill="red"/></svg>');
	return {
		root,
		config: {
			contents: ['docs/_sidebar.md'],
			pathToPublic: 'pdf/readme.pdf',
			pdfOptions: { margin: { top: '100px', bottom: '100px' } },
			removeTemp: true,
			emulateMedia: 'print',
		},
	};
}

test('expands sidebar chapters in order and rebases Markdown and HTML images and links', async (t) => {
	const { root, config } = await fixture(t);
	const $ = load(await buildHtml(config, root));
	assert.equal($('section').length, 2);
	assert.deepEqual($('h1').map((_, h) => $(h).text()).get(), ['First lesson', 'Second lesson']);
	assert.ok($('section').first().text().includes('First chapter body.'));
	assert.deepEqual($('img').map((_, img) => $(img).attr('src')).get(),
		['/lessons/images/red%20square.svg', '/lessons/images/red%20square.svg']);
	assert.equal($('a:contains("Next")').attr('href'), '#chapter-2-second-lesson');
	assert.equal($('a:contains("Here")').attr('href'), '#chapter-1-first-lesson');
	assert.equal($('a:contains("Web")').attr('href'), 'https://example.com');
	assert.equal($('code').text().trim(), '![Not an image](missing.png)');
});

test('uses public URLs for nonincluded files and rejects broken fragments and case mismatches', async (t) => {
	const { root, config } = await fixture(t);
	await fs.writeFile(path.join(root, 'lessons', 'exercise.ipynb'), '{}');
	await fs.appendFile(path.join(root, 'lessons', 'one.md'), '\n[Exercise](exercise.ipynb)\n<a name="legacy"></a>\n[Named](#legacy)\n');
	const $ = load(await buildHtml(config, root));
	assert.equal($('a:contains("Exercise")').attr('href'),
		'https://github.com/microsoft/Data-Science-For-Beginners/blob/main/lessons/exercise.ipynb');
	assert.equal($('a[href^="file:"]').length, 0);
	assert.equal($('a:contains("Named")').attr('href'), '#chapter-1-legacy');
	assert.equal($('a[name]').attr('name'), 'chapter-1-legacy');
	await fs.appendFile(path.join(root, 'lessons', 'one.md'), '\n[Broken](#missing)\n');
	await assert.rejects(buildHtml(config, root), /Unresolved PDF fragment/);
	await fs.writeFile(path.join(root, 'lessons', 'one.md'), '# First\n\n[Wrong case](Two.md)');
	await assert.rejects(buildHtml(config, root), /case-mismatched/);
});

test('full English course HTML includes all 20 actual lessons, images, content and valid internal links', async () => {
	const config = require('../docsifytopdf');
	const { manifest } = require('./english-curriculum');
	const { markdownDocument, hasFragment } = require('./markdown-links');
	const $ = load(await buildHtml(config, process.cwd()));
	assert.equal($('section').length, 20);
	for (const [index, lesson] of manifest.lessons.entries()) {
		const source = await markdownDocument(await fs.readFile(path.join(lesson, 'README.md'), 'utf8'));
		const section = $(`#chapter-${index + 1}`);
		assert.equal(section.find('h1').first().text(), source('h1').first().text(), lesson);
		assert.ok(section.text().length > 100, `${lesson} is not heading-only`);
		assert.equal(section.find('img').length, source('img').length, `${lesson} lost images`);
	}
	assert.ok($('img').length > 50);
	assert.equal($('a[href^="file:"]').length, 0);
	for (const link of $('a[href^="#"]').toArray()) assert.ok(hasFragment($, $(link).attr('href')));
});

test('passes existing configuration to md-to-pdf and retains HTML only on request', async (t) => {
	const { root, config } = await fixture(t);
	config.removeTemp = false;
	config.emulateMedia = 'screen';
	const destination = await convert(config, root, async (input, options) => {
		assert.ok(input.content.includes('Second chapter body.'));
		assert.equal(options.dest, path.join(root, 'pdf', 'readme.pdf'));
		assert.equal(options.basedir, root);
		assert.deepEqual(options.pdf_options, config.pdfOptions);
		assert.equal(options.page_media_type, 'screen');
		return { content: Buffer.from('%PDF-1.7\n') };
	});
	assert.ok((await fs.readFile(destination.replace(/\.pdf$/, '.html'), 'utf8')).includes('First chapter body.'));
});

test('fails explicitly for missing chapters, images, empty sidebars and unsupported settings', async (t) => {
	const { root, config } = await fixture(t);
	await assert.rejects(buildHtml({ ...config, unknown: true }, root), /Unsupported PDF configuration/);
	await assert.rejects(buildHtml({ ...config, contents: [] }, root), /non-empty array/);
	await assert.rejects(buildHtml({ ...config, emulateMedia: 'invalid' }, root), /emulateMedia/);
	await fs.unlink(path.join(root, 'lessons', 'images', 'red square.svg'));
	await assert.rejects(buildHtml(config, root), /Missing local asset/);
	await fs.unlink(path.join(root, 'lessons', 'one.md'));
	await assert.rejects(buildHtml(config, root), /ENOENT/);
	await fs.writeFile(path.join(root, 'docs', '_sidebar.md'), '- No chapters');
	await assert.rejects(buildHtml(config, root), /No local Markdown chapters/);
});

test('propagates renderer failures and rejects invalid output', async (t) => {
	const { root, config } = await fixture(t);
	await assert.rejects(convert(config, root, async () => { throw new Error('Browser unavailable'); }),
		/Browser unavailable/);
	await assert.rejects(convert(config, root, async () => ({ content: Buffer.from('not a PDF') })),
		/valid PDF/);
	await assert.rejects(fs.access(path.join(root, 'pdf', 'readme.html')), /ENOENT/);
});

test('CLI reports configuration failure with a nonzero exit code', async () => {
	await assert.rejects(runIsolated([path.join(__dirname, 'convert-pdf.js'), 'missing-pdf-config.cjs'],
		{ timeout: 10000 }), (error) => {
		assert.equal(error.timedOut, false);
		assert.match(error.message, /exited 1/);
		assert.match(error.stderr, /PDF conversion failed:/);
		return true;
	});
});

test('isolated rendering deadline terminates a stuck server and its child process', { timeout: 20000 }, async () => {
	const started = Date.now();
	let failure;
	await runIsolated(['-e', `
		const { spawn } = require('node:child_process');
		const child = spawn(process.execPath, ['-e', 'setInterval(() => {}, 1000)'], { stdio: 'ignore' });
		require('node:http').createServer().listen(0, '127.0.0.1', () => {
			console.log(JSON.stringify({ parent: process.pid, child: child.pid }));
		});
	`], { timeout: 1500 }).catch((error) => { failure = error; });
	assert.equal(failure?.timedOut, true);
	assert.match(failure.message, /timed out after 1500 ms/);
	const processes = JSON.parse(failure.stdout.trim());
	for (const pid of Object.values(processes)) {
		let running = true;
		for (let attempt = 0; attempt < 20 && running; attempt++) {
			try {
				process.kill(pid, 0);
				if (process.platform === 'linux') {
					// An orphan may briefly await init's reap after the process group was killed.
					const stat = await fs.readFile(`/proc/${pid}/stat`, 'utf8').catch(() => '');
					running = stat !== '' && !/\)\s+Z\s/.test(stat);
				}
			} catch (error) {
				assert.equal(error.code, 'ESRCH');
				running = false;
			}
			if (running) await new Promise((resolve) => setTimeout(resolve, 50));
		}
		assert.equal(running, false, `Process ${pid} survived timeout cleanup`);
	}
	assert.ok(Date.now() - started < 15000, 'Timed-out render cleanup must be bounded');
});

test('renders linked chapters and local images into a real PDF', { timeout: 60000 }, async (t) => {
	const { root, config } = await fixture(t);
	const configFile = path.join(root, 'pdf-config.json');
	await fs.writeFile(configFile, JSON.stringify(config));
	const result = await runIsolated([
		'--require', path.join(__dirname, 'pdf-render-trace.js'),
		path.join(__dirname, 'convert-pdf.js'), configFile,
	], { cwd: root });
	assert.match(result.stderr, /Chromium close: done/);
	assert.match(result.stderr, /HTTP server close: done/);
	t.diagnostic('Real Chromium render completed; browser and HTTP server closed.');
	assert.match(result.stdout, /PDF written to/);
	const destination = path.join(root, config.pathToPublic);
	const pdf = await fs.readFile(destination);
	assert.equal(pdf.subarray(0, 5).toString(), '%PDF-');
	assert.ok(pdf.length > 1000);
	await assert.rejects(fs.access(destination.replace(/\.pdf$/, '.html')), /ENOENT/);
});
