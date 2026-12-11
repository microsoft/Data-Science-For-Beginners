const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { randomUUID } = require('node:crypto');
const { test } = require('node:test');
const { manifest, isEnglishSource, englishFiles } = require('./english-curriculum');
const { validateNavigation } = require('./validate-english');
const { validateLinks } = require('./markdown-links');

test('English manifest covers all lessons, shared sources and the explicit English quiz exception', async () => {
	assert.equal(manifest.lessons.length, 20);
	assert.equal(new Set(manifest.lessons).size, 20);
	const files = await englishFiles();
	for (const lesson of manifest.lessons) assert.ok(files.includes(`${lesson}/README.md`), lesson);
	for (const file of ['index.js', ...Array.from({ length: 6 }, (_, index) => `group-${index + 1}.json`)]) {
		assert.ok(files.includes(`${manifest.englishQuizDirectory}/${file}`), file);
	}
	for (const file of ['README.md', 'examples/01_basics.py', 'docs/_sidebar.md',
		'3-Data-Visualization/R/11-visualization-proportions/README.md']) {
		assert.ok(isEnglishSource(file), file);
	}
});

test('English source exclusions do not admit translated or generated variants', () => {
	for (const file of [
		'translations/en/README.md', 'translations/fr/README.md', 'translated_images/test.png',
		'quiz-app/src/assets/translations/fr/index.js', 'quiz-app/src/assets/translations/es/group-1.json',
		'quiz-app/dist/assets/index.js', 'quiz-app/node_modules/package/index.js',
		'5-Data-Science-In-Cloud/19-Azure/artifacts/live_validate.py',
		'3-Data-Visualization/artifacts/solution-dist/index.html',
		'1-Introduction/01-defining-data-science/translations/README.fr.md',
		'1-Introduction/01-defining-data-science/README.es.md',
		'1-Introduction/01-defining-data-science/README_zh-CN.md',
		'1-Introduction/01-defining-data-science/assignment.pt-BR.ipynb',
		'docs/AGENTS.md',
	]) assert.equal(isEnglishSource(file), false, file);
	assert.ok(isEnglishSource('quiz-app\\src\\assets\\translations\\en\\index.js'));
});

test('the site and PDF use the same complete ordered English lesson navigation', async () => {
	await validateNavigation();
	const html = await fs.readFile('index.html', 'utf8');
	assert.match(html, /loadSidebar:\s*'docs\/_sidebar.md'/);
	assert.doesNotMatch(html, /user-scalable=no|maximum-scale=1/);
	assert.doesNotMatch(html, /npm\/docsify(?:\/|@4\/)|themeable@0\//);
});

test('link checks inspect rendered links, exact-case paths and fragments, not conceptual code or generated translation blocks', async (t) => {
	const root = path.join(process.cwd(), `.links-test-${randomUUID()}`);
	await fs.mkdir(root);
	t.after(() => fs.rm(root, { recursive: true, force: true }));
	await fs.writeFile(path.join(root, 'README.md'), [
		'# Start', '[Good](target.md#two-words)', '[Encoded](a%20b.svg)', '<img src="a%20b.svg">',
		'```md', '[Conceptual](missing.md)', '```',
		'<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->', '[Generated](translations/absent.md)',
		'<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->',
	].join('\n\n'));
	await fs.writeFile(path.join(root, 'target.md'), '# Two words');
	await fs.writeFile(path.join(root, 'a b.svg'), '<svg/>');
	assert.deepEqual(await validateLinks(['README.md'], root), []);
	await fs.appendFile(path.join(root, 'README.md'), '\n[Wrong case](Target.md)\n[Wrong fragment](target.md#absent)\n[Outside](../outside.md)');
	const failures = await validateLinks(['README.md'], root);
	assert.equal(failures.length, 3);
	assert.ok(failures.some((failure) => failure.includes('case-mismatched')));
	assert.ok(failures.some((failure) => failure.includes('Missing anchor')));
	assert.ok(failures.some((failure) => failure.includes('outside the repository')));
});
