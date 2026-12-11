const fs = require('node:fs/promises');
const path = require('node:path');
const { englishFiles } = require('./english-curriculum');
const { validateLinks, withoutGeneratedTranslations } = require('./markdown-links');

const config = {
	default: false,
	MD001: true,
	MD018: true,
	MD019: true,
	MD022: true,
	MD023: true,
	MD025: true,
	MD031: { list_items: false },
	MD032: true,
	MD040: true,
	MD042: true,
	MD056: true,
	MD058: true
};

async function lintDocuments(documents) {
	const { lint } = await import('markdownlint/promise');
	const { marked } = await import('marked');
	const strings = Object.fromEntries(Object.entries(documents).map(([file, text]) =>
		[file, withoutGeneratedTranslations(text)]));
	const results = await lint({ strings, config });
	const failures = [];
	for (const [file, errors] of Object.entries(results)) {
		for (const error of errors) {
			failures.push(`${file}:${error.lineNumber} ${error.ruleNames[0]} ${error.ruleDescription}` +
				(error.errorDetail ? ` (${error.errorDetail})` : ''));
		}
		marked.walkTokens(marked.lexer(strings[file]), (token) => {
			if (token.type !== 'code') return;
			const opening = token.raw.match(/^ {0,3}(`{3,}|~{3,})[^\r\n]*(?:\r?\n|$)/);
			if (!opening) return;
			const fence = opening[1];
			const closing = new RegExp(`(?:^|\\r?\\n) {0,3}${fence[0]}{${fence.length},}[ \\t]*$`);
			if (!closing.test(token.raw.slice(opening[0].length).trimEnd())) {
				failures.push(`${file}: DS001 Fenced code block is not closed`);
			}
		});
	}
	return failures;
}

async function validateMarkdown(root = process.cwd()) {
	const files = [...new Set([...(await englishFiles(root)).filter((file) => file.endsWith('.md')),
		'AGENTS.md'])].sort();
	const documents = Object.fromEntries(await Promise.all(files.map(async (file) =>
		[file, await fs.readFile(path.join(root, file), 'utf8')])));
	const failures = [...await lintDocuments(documents), ...await validateLinks(files, root)];
	return { files, failures };
}

if (require.main === module) {
	validateMarkdown().then(({ files, failures }) => {
		if (failures.length) {
			console.error(failures.join('\n'));
			process.exitCode = 1;
		} else {
			console.log(`English Markdown structure and local links passed (${files.length} files, including AGENTS.md).`);
		}
	}).catch((error) => { console.error(error.message); process.exitCode = 1; });
}

module.exports = { config, lintDocuments, validateMarkdown };
