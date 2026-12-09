const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL, fileURLToPath } = require('node:url');
const { load } = require('cheerio');

const isExternal = (href) => /^(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(href);

function localReference(href, source, root) {
	const url = href.startsWith('/')
		? new URL(`.${href}`, pathToFileURL(path.join(root, 'index.md')))
		: new URL(href, pathToFileURL(source));
	const file = fileURLToPath(url);
	const relative = path.relative(root, file);
	if (relative.startsWith(`..${path.sep}`) || relative === '..' || path.isAbsolute(relative)) {
		throw new Error(`Reference outside the repository: ${href} in ${source}`);
	}
	return { file, suffix: url.search + url.hash, hash: url.hash };
}

function validateConfig(config) {
	const supported = ['contents', 'pathToPublic', 'pdfOptions', 'removeTemp', 'emulateMedia'];
	for (const key of Object.keys(config)) {
		if (!supported.includes(key)) throw new Error(`Unsupported PDF configuration option: ${key}`);
	}
	if (!Array.isArray(config.contents) || !config.contents.length ||
		config.contents.some((entry) => typeof entry !== 'string' || !entry)) {
		throw new Error('contents must be a non-empty array of sidebar paths');
	}
	if (typeof config.pathToPublic !== 'string' || !config.pathToPublic.endsWith('.pdf')) {
		throw new Error('pathToPublic must be a PDF file path');
	}
	if (!config.pdfOptions || typeof config.pdfOptions !== 'object' || Array.isArray(config.pdfOptions)) {
		throw new Error('pdfOptions must be an object');
	}
	if (typeof config.removeTemp !== 'boolean') throw new Error('removeTemp must be a boolean');
	if (!['print', 'screen'].includes(config.emulateMedia)) {
		throw new Error('emulateMedia must be print or screen');
	}
}

async function buildHtml(config, root) {
	validateConfig(config);
	const { marked } = await import('marked');
	const chapters = new Map();
	for (const contents of config.contents) {
		const sidebar = path.resolve(root, contents);
		const $ = load(await marked.parse(await fs.readFile(sidebar, 'utf8')));
		for (const link of $('a[href]').toArray()) {
			const href = $(link).attr('href');
			if (isExternal(href) || href.startsWith('#')) continue;
			const { file } = localReference(href, sidebar, root);
			if (/\.md$/i.test(file) && !chapters.has(file)) {
				chapters.set(file, `chapter-${chapters.size + 1}`);
			}
		}
	}
	if (!chapters.size) throw new Error('No local Markdown chapters found in contents');

	const sections = [];
	for (const [file, chapterId] of chapters) {
		const $ = load(await marked.parse(await fs.readFile(file, 'utf8')), null, false);
		const slugs = new Map();
		$('h1, h2, h3, h4, h5, h6').each((_, heading) => {
			const element = $(heading);
			if (element.attr('id')) return;
			const slug = element.text().toLowerCase().replace(/[^\p{L}\p{N}_\s-]/gu, '').replace(/\s/g, '-');
			const count = slugs.get(slug) || 0;
			slugs.set(slug, count + 1);
			element.attr('id', `${slug}${count ? `-${count}` : ''}`);
		});
		$('[id]').each((_, element) => {
			$(element).attr('id', `${chapterId}-${$(element).attr('id')}`);
		});
		for (const element of $('[src], a[href]').toArray()) {
			const attribute = $(element).attr('src') !== undefined ? 'src' : 'href';
			const href = $(element).attr(attribute);
			if (!href || isExternal(href)) continue;
			if (attribute === 'href' && href.startsWith('#')) {
				$(element).attr(attribute, `#${chapterId}-${href.slice(1)}`);
				continue;
			}
			const target = localReference(href, file, root);
			if (attribute === 'src') {
				await fs.access(target.file).catch(() => {
					throw new Error(`Missing local asset "${href}" in ${path.relative(root, file)}`);
				});
			}
			const targetChapter = chapters.get(target.file);
			const rebased = targetChapter && attribute === 'href'
				? `#${targetChapter}${target.hash ? `-${target.hash.slice(1)}` : ''}`
				: attribute === 'src'
					? '/' + path.relative(root, target.file).split(path.sep).map(encodeURIComponent).join('/') + target.suffix
					: pathToFileURL(target.file).href + target.suffix;
			$(element).attr(attribute, rebased);
		}
		sections.push(`<section id="${chapterId}">${$.html()}</section>`);
	}
	return sections.join('\n\n');
}

async function convert(config, root = process.cwd(), renderer) {
	const html = await buildHtml(config, root);
	const destination = path.resolve(root, config.pathToPublic);
	await fs.mkdir(path.dirname(destination), { recursive: true });
	if (!config.removeTemp) await fs.writeFile(destination.replace(/\.pdf$/, '.html'), html);
	const mdToPdf = renderer || require('md-to-pdf').mdToPdf;
	const result = await mdToPdf({ content: html }, {
		basedir: root,
		dest: destination,
		pdf_options: config.pdfOptions,
		page_media_type: config.emulateMedia,
		launch_options: process.env.PUPPETEER_EXECUTABLE_PATH
			? { executablePath: process.env.PUPPETEER_EXECUTABLE_PATH }
			: {},
		css: 'img { max-width: 100%; } section + section { break-before: page; }',
	});
	if (!result?.content || Buffer.from(result.content).subarray(0, 5).toString() !== '%PDF-') {
		throw new Error('The PDF renderer did not return a valid PDF');
	}
	return destination;
}

if (require.main === module) {
	Promise.resolve().then(() => {
		if (process.argv.length > 3) throw new Error('Usage: npm run convert -- [config.js]');
		return convert(require(path.resolve(process.argv[2] || 'docsifytopdf.js')));
	}).then((destination) => console.log(`PDF written to ${destination}`)).catch((error) => {
		console.error(`PDF conversion failed: ${error.message}`);
		// md-to-pdf can leave its server open on failure; Puppeteer also cleans up on exit.
		process.exit(1);
	});
}

module.exports = { buildHtml, convert };
