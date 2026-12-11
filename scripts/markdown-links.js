const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL, fileURLToPath } = require('node:url');
const { load } = require('cheerio');

const isExternal = (href) => /^(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(href);

function withoutGeneratedTranslations(content) {
	return content.replace(
		/<!-- CO-OP TRANSLATOR (.+?) START -->[\s\S]*?<!-- CO-OP TRANSLATOR \1 END -->/g,
		(block) => block.replace(/[^\r\n]/g, ''));
}

function localReference(href, source, root) {
	const url = href.startsWith('/')
		? new URL(`.${href}`, pathToFileURL(path.join(root, 'index.md')))
		: new URL(href, pathToFileURL(source));
	const file = fileURLToPath(url);
	const relative = path.relative(root, file);
	if (relative.startsWith(`..${path.sep}`) || relative === '..' || path.isAbsolute(relative)) {
		throw new Error(`Reference outside the repository: ${href}`);
	}
	return { file, suffix: url.search + url.hash, hash: url.hash };
}

async function exactFile(file, root) {
	const relative = path.relative(root, file);
	if (relative === '..' || relative.startsWith(`..${path.sep}`) || path.isAbsolute(relative)) {
		throw new Error(`Path outside the repository: ${file}`);
	}
	let current = root;
	for (const segment of relative.split(path.sep).filter(Boolean)) {
		if (!(await fs.readdir(current)).includes(segment)) {
			throw new Error(`Missing or case-mismatched target: ${relative}`);
		}
		current = path.join(current, segment);
	}
	if ((await fs.stat(current)).isDirectory()) {
		for (const entry of ['README.md', 'index.html']) {
			if ((await fs.readdir(current)).includes(entry)) return path.join(current, entry);
		}
	}
	return current;
}

async function markdownDocument(content, { generated = true } = {}) {
	const { marked } = await import('marked');
	if (!generated) {
		content = withoutGeneratedTranslations(content);
	}
	const $ = load(await marked.parse(content), null, false);
	const slugs = new Map();
	$('h1, h2, h3, h4, h5, h6').each((_, heading) => {
		const element = $(heading);
		if (element.attr('id')) return;
		const slug = element.text().toLowerCase().replace(/[^\p{L}\p{N}_\s-]/gu, '').replace(/\s/g, '-');
		const count = slugs.get(slug) || 0;
		slugs.set(slug, count + 1);
		element.attr('id', `${slug}${count ? `-${count}` : ''}`);
	});
	return $;
}

function hasFragment($, hash) {
	const id = decodeURIComponent(hash.replace(/^#/, ''));
	return !id || $('[id], a[name]').toArray().some((element) =>
		$(element).attr('id') === id || $(element).attr('name') === id);
}

async function validateLinks(files, root = process.cwd()) {
	const failures = [];
	const cache = new Map();
	async function document(file) {
		if (!cache.has(file)) {
			const text = await fs.readFile(file, 'utf8');
			const markdown = /\.ipynb$/i.test(file)
				? JSON.parse(text).cells.filter((cell) => cell.cell_type === 'markdown')
					.map((cell) => Array.isArray(cell.source) ? cell.source.join('') : cell.source).join('\n\n')
				: text;
			cache.set(file, /\.(?:md|ipynb)$/i.test(file)
				? await markdownDocument(markdown, { generated: false }) : load(text));
		}
		return cache.get(file);
	}
	for (const relative of files.filter((file) => /\.(?:md|html|ipynb)$/i.test(file))) {
		const source = path.resolve(root, relative);
		let $;
		try {
			$ = await document(source);
		} catch (error) {
			failures.push(`${relative}: ${error.message}`);
			continue;
		}
		for (const element of $('a[href], [src]').toArray()) {
			const attribute = $(element).attr('src') !== undefined ? 'src' : 'href';
			const href = $(element).attr(attribute);
			if (!href || isExternal(href)) continue;
			// Bundler entry points are source-root relative, not repository-root relative.
			if (attribute === 'src' && href.startsWith('/src/') && /(?:quiz-app|starter|solution)\/index\.html$/.test(relative)) {
				const entry = path.resolve(path.dirname(source), `.${href}`);
				try { await exactFile(entry, root); } catch (error) { failures.push(`${relative}: ${href}: ${error.message}`); }
				continue;
			}
			try {
				const target = localReference(href, source, root);
				const file = await exactFile(target.file, root);
				if (target.hash && /\.(?:md|html|ipynb)$/i.test(file) && !hasFragment(await document(file), target.hash)) {
					throw new Error(`Missing anchor ${target.hash}`);
				}
			} catch (error) {
				failures.push(`${relative}: ${href}: ${error.message}`);
			}
		}
	}
	return failures;
}

module.exports = {
	isExternal, localReference, exactFile, markdownDocument, hasFragment,
	validateLinks, withoutGeneratedTranslations
};
