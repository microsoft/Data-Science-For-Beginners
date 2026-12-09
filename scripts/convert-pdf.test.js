const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { randomUUID } = require('node:crypto');
const { spawnSync } = require('node:child_process');
const { test } = require('node:test');
const { load } = require('cheerio');
const { buildHtml, convert } = require('./convert-pdf');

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

test('CLI reports configuration failure with a nonzero exit code', () => {
	const result = spawnSync(process.execPath, [path.join(__dirname, 'convert-pdf.js'), 'missing-pdf-config.cjs'],
		{ encoding: 'utf8', timeout: 10000 });
	assert.equal(result.status, 1);
	assert.match(result.stderr, /PDF conversion failed:/);
});

test('renders linked chapters and local images into a real PDF', { timeout: 60000 }, async (t) => {
	const { root, config } = await fixture(t);
	const destination = await convert(config, root);
	const pdf = await fs.readFile(destination);
	assert.equal(pdf.subarray(0, 5).toString(), '%PDF-');
	assert.ok(pdf.length > 1000);
	await assert.rejects(fs.access(destination.replace(/\.pdf$/, '.html')), /ENOENT/);
});
