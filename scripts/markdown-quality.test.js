const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { lintDocuments } = require('./markdown-quality');

test('Markdown accepts nested fences, quoted examples and labelled pseudocode', async () => {
	const text = [
		'# Examples', '', 'A short introduction.', '',
		'````markdown', '```python', 'print(1)', '```', '````', '',
		'> ```text', '> Pseudocode, not a command.', '> ```', '',
		'- A list item with an example:', '', '  ```text', '  A nested example.', '  ```', ''
	].join('\n');
	assert.deepEqual(await lintDocuments({ 'example.md': text }), []);
});

test('Markdown rejects broken structure, empty links and unclosed code', async () => {
	const cases = [
		['# Example\n\n### Skipped level\n', 'MD001'],
		['# Example\n\n# Another title\n', 'MD025'],
		['# Example\n\n| A | B |\n| --- | --- |\n| 1 | 2 | 3 |\n', 'MD056'],
		['# Example\n\n[Missing target]()\n', 'MD042'],
		['# Example\n\n```\nUnlabelled example.\n```\n', 'MD040'],
		['# Example\n\n```python\nprint(1)\n', 'DS001'],
		['# Example\n\n````markdown\n```python\nprint(1)\n```\n', 'DS001']
	];
	for (const [text, rule] of cases) {
		const failures = await lintDocuments({ 'example.md': text });
		assert.ok(failures.some((failure) => failure.includes(rule)), `${rule}: ${failures.join('\n')}`);
	}
});

test('Generated translation blocks are excluded without shifting authored diagnostics', async () => {
	const text = [
		'# Example', '',
		'<!-- CO-OP TRANSLATOR LANGUAGES START -->',
		'# Generated heading', '[Generated placeholder]()',
		'<!-- CO-OP TRANSLATOR LANGUAGES END -->', '',
		'### Authored heading'
	].join('\n');
	const failures = await lintDocuments({ 'example.md': text });
	assert.equal(failures.length, 1, failures.join('\n'));
	assert.match(failures[0], /^example\.md:8 MD001 /);
});

test('The study guide introduces sections and grows its Python examples gradually', async () => {
	const { marked } = await import('marked');
	const text = await fs.readFile(path.join(__dirname, '..', 'study_guide.md'), 'utf8');
	assert.deepEqual(await lintDocuments({ 'study_guide.md': text }), []);
	const tokens = marked.lexer(text).filter((token) => token.type !== 'space');
	for (const [index, token] of tokens.entries()) {
		if (token.type === 'heading' && token.depth <= 2) {
			assert.equal(tokens[index + 1]?.type, 'paragraph', `${token.text}: introduce the section`);
			assert.equal(tokens[index + 2]?.type, 'paragraph', `${token.text}: connect the learning`);
		}
	}
	const snippets = tokens.filter((token) => token.type === 'code' && token.lang === 'python');
	assert.equal(snippets.length, 3);
	for (const [index, [minimum, maximum]] of [[2, 3], [4, 6], [8, 10]].entries()) {
		const lines = snippets[index].text.split('\n').length;
		assert.ok(lines >= minimum && lines <= maximum, `Example ${index + 1}: ${lines} lines`);
	}
});
