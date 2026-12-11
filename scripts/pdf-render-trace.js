// Preloaded only by the isolated real-PDF test; these wrappers preserve renderer behavior.
function trace(target, name, label, after) {
	const original = target[name];
	target[name] = async function (...args) {
		console.error(`[pdf-test] ${label}: start`);
		try {
			const result = await original.apply(this, args);
			after?.(result);
			console.error(`[pdf-test] ${label}: done`);
			return result;
		} catch (error) {
			console.error(`[pdf-test] ${label}: failed: ${error.message}`);
			throw error;
		}
	};
}

const server = require('md-to-pdf/dist/lib/serve-dir');
trace(server, 'serveDirectory', 'HTTP server');
trace(server, 'closeServer', 'HTTP server close');
trace(require('md-to-pdf/dist/lib/generate-output'), 'generateOutput', 'page rendering');
trace(require('puppeteer').default, 'launch', 'Chromium launch', (browser) => {
	trace(browser, 'close', 'Chromium close');
	trace(browser, 'newPage', 'page creation', (page) => {
		for (const name of ['goto', 'setContent', 'addStyleTag', 'waitForNavigation', 'evaluate', 'emulateMediaType', 'pdf', 'close']) {
			trace(page, name, `page.${name}`);
		}
		page.on('requestfailed', (request) => console.error(`[pdf-test] request failed: ${request.url()}: ${request.failure()?.errorText}`));
		page.on('pageerror', (error) => console.error(`[pdf-test] page error: ${error.message}`));
	});
});
