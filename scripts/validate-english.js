const fs = require('node:fs/promises');
const path = require('node:path');
const assert = require('node:assert/strict');
const { manifest, englishFiles } = require('./english-curriculum');
const { markdownDocument, localReference, validateLinks } = require('./markdown-links');

async function validateNavigation(root = process.cwd()) {
	assert.equal(manifest.lessons.length, 20, 'The English course must have 20 lessons');
	assert.equal(new Set(manifest.lessons).size, 20, 'Lesson paths must be unique');
	const sidebar = path.resolve(root, 'docs', '_sidebar.md');
	const $ = await markdownDocument(await fs.readFile(sidebar, 'utf8'));
	const actual = $('a[href]').toArray().map((link) =>
		path.relative(root, localReference($(link).attr('href'), sidebar, root).file).split(path.sep).join('/'));
	assert.deepEqual(actual, manifest.lessons.map((lesson) => `${lesson}/README.md`),
		'The shared site/PDF sidebar must contain each English lesson once, in curriculum order');
}

async function validateEnglish(root = process.cwd()) {
	await validateNavigation(root);
	const files = await englishFiles(root);
	const failures = await validateLinks(files, root);
	if (failures.length) throw new Error(failures.join('\n'));
	return files;
}

if (require.main === module) {
	validateEnglish().then((files) => console.log(`English navigation and local links passed (${files.length} source files, 20 lessons).`))
		.catch((error) => { console.error(error.message); process.exitCode = 1; });
}

module.exports = { validateNavigation, validateEnglish };
