const fs = require('node:fs/promises');
const path = require('node:path');
const { load } = require('cheerio');
const { isExternal, localReference, exactFile, markdownDocument, hasFragment } = require('./markdown-links');

function validateConfig(config) {
	const supported = ['contents', 'pathToPublic', 'pdfOptions', 'removeTemp', 'emulateMedia', 'publicBaseUrl'];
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
	if (config.publicBaseUrl && !/^https:\/\/[^/]+\/.*\/$/.test(config.publicBaseUrl)) {
		throw new Error('publicBaseUrl must be an HTTPS URL ending in /');
	}
}

async function buildHtml(config, root) {
	validateConfig(config);
	const chapters = new Map();
	for (const contents of config.contents) {
		const sidebar = path.resolve(root, contents);
		const $ = await markdownDocument(await fs.readFile(sidebar, 'utf8'));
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
		const $ = await markdownDocument(await fs.readFile(file, 'utf8'));
		$('[id], a[name]').each((_, element) => {
			for (const attribute of ['id', 'name']) {
				if ($(element).attr(attribute)) $(element).attr(attribute, `${chapterId}-${$(element).attr(attribute)}`);
			}
		});
		for (const element of $('[src], a[href]').toArray()) {
			const attribute = $(element).attr('src') !== undefined ? 'src' : 'href';
			const href = $(element).attr(attribute);
			if (!href || isExternal(href)) continue;
			if (attribute === 'href' && href.startsWith('#')) {
				$(element).attr(attribute, href === '#' ? `#${chapterId}` : `#${chapterId}-${href.slice(1)}`);
				continue;
			}
			const target = localReference(href, file, root);
			try {
				target.file = await exactFile(target.file, root);
			} catch (error) {
				throw new Error(`Missing local ${attribute === 'src' ? 'asset' : 'link'} "${href}" in ${path.relative(root, file)}: ${error.message}`);
			}
			if (target.hash && /\.md$/i.test(target.file)) {
				const document = await markdownDocument(await fs.readFile(target.file, 'utf8'));
				if (!hasFragment(document, target.hash)) throw new Error(`Missing anchor "${href}" in ${path.relative(root, file)}`);
			}
			const targetChapter = chapters.get(target.file);
			const rebased = targetChapter && attribute === 'href'
				? `#${targetChapter}${target.hash ? `-${target.hash.slice(1)}` : ''}`
				: attribute === 'src'
					? '/' + path.relative(root, target.file).split(path.sep).map(encodeURIComponent).join('/') + target.suffix
					: new URL(path.relative(root, target.file).split(path.sep).map(encodeURIComponent).join('/') + target.suffix,
						config.publicBaseUrl || 'https://github.com/microsoft/Data-Science-For-Beginners/blob/main/').href;
			$(element).attr(attribute, rebased);
		}
		sections.push(`<section id="${chapterId}">${$.html()}</section>`);
	}
	const html = sections.join('\n\n');
	const $ = load(html);
	for (const link of $('a[href^="#"]').toArray()) {
		const href = $(link).attr('href');
		if (!hasFragment($, href)) throw new Error(`Unresolved PDF fragment: ${href}`);
	}
	return html;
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
		css: 'img { max-width: 100%; } section + section { break-before: page; } h1, h2, h3, h4 { break-after: avoid; }',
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
