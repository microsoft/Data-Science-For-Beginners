const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const test = require('node:test');
const { load } = require('cheerio');

async function renderMath(source, options) {
	const { micromark } = await import('micromark');
	const { math, mathHtml } = await import('micromark-extension-math');
	return micromark(source, { extensions: [math()], htmlExtensions: [mathHtml(options)] });
}

test('markdownlint promise API still tokenizes inline, display and unknown TeX', async () => {
	const { lint } = await import('markdownlint/promise');
	const result = await lint({ strings: { example: [
		'# Math', '', 'Inline $x^2$ and $\\notARealCommand$.', '',
		'$$', '\\frac{a}{b}', '$$', '',
	].join('\n') } });
	assert.deepEqual(result.example, []);
});

test('the math extension renders inline/display math and macros with the patched KaTeX API', async () => {
	const $ = load(await renderMath('Inline $x^2$ and $\\RR$.\n\n$$\n\\frac{a}{b}\n$$\n',
		{ macros: { '\\RR': '\\mathbb{R}' } }));
	assert.deepEqual($('annotation[encoding="application/x-tex"]').map((_, node) => $(node).text()).get(),
		['x^2', '\\RR', '\\frac{a}{b}']);
	assert.equal($('mi[mathvariant="double-struck"]').text(), 'R');
	await assert.rejects(renderMath('$\\notARealCommand$'), /Undefined control sequence/);
	const errorMarkup = await renderMath('$\\notARealCommand$', { throwOnError: false });
	assert.ok(load(errorMarkup).text().includes('\\notARealCommand'));
});

test('inherited trust cannot enable links, including through the actual math extension', () => {
	// Isolate prototype mutation from the test runner and other parser tests.
	const result = spawnSync(process.execPath, ['--input-type=module', '-e', String.raw`
		import assert from 'node:assert/strict';
		import katex from 'katex';
		import { micromark } from 'micromark';
		import { math, mathHtml } from 'micromark-extension-math';
		const tex = '\\href{https://example.test/}{label}';
		assert.doesNotMatch(katex.renderToString(tex, Object.create({trust: true})), /<a href=/);
		assert.match(katex.renderToString(tex, {trust: true}), /<a href=/);
		for (const [property, value] of [['trust', true], ['default', true], ['processor', () => true]]) {
			try {
				Object.defineProperty(Object.prototype, property, {value, configurable: true, writable: true});
				const html = micromark('$' + tex + '$', {extensions: [math()], htmlExtensions: [mathHtml()]});
				assert.doesNotMatch(html, /<a href=/, 'inherited ' + property + ' must not bypass trust');
			} finally {
				delete Object.prototype[property];
			}
		}
	`], { encoding: 'utf8', timeout: 10000 });
	assert.ifError(result.error);
	assert.equal(result.status, 0, result.stdout + result.stderr);
});
