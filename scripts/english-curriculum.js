const fs = require('node:fs/promises');
const path = require('node:path');
const manifest = require('./english-manifest.json');

const normalize = (file) => file.replace(/\\/g, '/').replace(/^\.\//, '');
const under = (file, directory) => file === directory || file.startsWith(`${directory}/`);

function isEnglishSource(file) {
	file = normalize(file);
	const parts = file.split('/');
	const name = parts.at(-1);
	if (manifest.excludedFiles.includes(name)) return false;
	// en is an explicit exception; translations/en elsewhere is still excluded.
	const englishQuiz = under(file, manifest.englishQuizDirectory);
	if (parts.some((part) => manifest.excludedDirectories.includes(part) &&
		!(part === 'translations' && englishQuiz))) return false;
	if (/\.(?:[a-z]{2}(?:-[a-z]{2})?|pcm)\.(?:md|ipynb)$/i.test(name) ||
		/^(?:README|assignment)[_-](?:[a-z]{2}(?:-[a-z]{2})?|pcm)\./i.test(name)) return false;
	if (!manifest.sourceExtensions.includes(path.extname(file).toLowerCase())) return false;
	return manifest.sharedFiles.includes(file) ||
		[...manifest.lessons, ...manifest.sharedDirectories].some((directory) => under(file, directory));
}

async function englishFiles(root = process.cwd()) {
	const files = new Set(manifest.sharedFiles);
	const directories = [...new Set([...manifest.lessons, ...manifest.sharedDirectories])];
	async function walk(directory) {
		for (const entry of await fs.readdir(path.join(root, directory), { withFileTypes: true })) {
			const file = `${directory}/${entry.name}`;
			if (entry.isDirectory()) {
				if (manifest.excludedDirectories.includes(entry.name) &&
					file !== 'quiz-app/src/assets/translations') continue;
				if (directory === 'quiz-app/src/assets/translations' && entry.name !== 'en') continue;
				await walk(file);
			} else if (entry.isFile() && isEnglishSource(file)) files.add(file);
		}
	}
	for (const directory of directories) await walk(directory);
	return [...files].filter(isEnglishSource).sort();
}

if (require.main === module) {
	englishFiles().then((files) => console.log(JSON.stringify(files, null, 2))).catch((error) => {
		console.error(error.message);
		process.exitCode = 1;
	});
}

module.exports = { manifest, isEnglishSource, englishFiles };
