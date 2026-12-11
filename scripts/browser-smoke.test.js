const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { randomUUID } = require('node:crypto');
const http = require('node:http');
const test = require('node:test');
const { closeResources, smoke } = require('./browser-smoke');

test('browser close failure does not leak the HTTP server or isolated profile', async (t) => {
	const output = path.join(process.cwd(), `.smoke-cleanup-${randomUUID()}`);
	await fs.mkdir(output);
	t.after(() => fs.rm(output, { recursive: true, force: true }));
	const calls = [];
	const failure = new Error('Protocol connection closed');
	await assert.rejects(closeResources({
		output,
		browser: { close: async () => { calls.push('browser'); throw failure; } },
		server: {
			closeAllConnections: () => calls.push('connections'),
			close: (callback) => { calls.push('server'); callback(); },
		},
	}), (error) => error instanceof AggregateError && error.errors[0] === failure);
	assert.deepEqual(calls, ['browser', 'connections', 'server']);
	await assert.rejects(fs.access(output), { code: 'ENOENT' });
});

test('cleanup retains browser and server failures and still removes output', async (t) => {
	const output = path.join(process.cwd(), `.smoke-cleanup-${randomUUID()}`);
	await fs.mkdir(output);
	t.after(() => fs.rm(output, { recursive: true, force: true }));
	await assert.rejects(closeResources({
		output,
		browser: { close: async () => { throw new Error('browser failed'); } },
		server: {
			closeAllConnections: () => {},
			close: (callback) => callback(new Error('server failed')),
		},
	}), (error) => {
		assert.deepEqual(error.errors.map((failure) => failure.message), ['browser failed', 'server failed']);
		return true;
	});
	await assert.rejects(fs.access(output), { code: 'ENOENT' });
});

test('browser failure closes a real loopback server and its active connection', async (t) => {
	const output = path.join(process.cwd(), `.smoke-cleanup-${randomUUID()}`);
	await fs.mkdir(output);
	const server = http.createServer((request, response) => {
		response.writeHead(200);
		response.write('unfinished response');
	});
	await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
	t.after(async () => {
		server.closeAllConnections();
		server.close();
		await fs.rm(output, { recursive: true, force: true });
	});
	const response = await fetch(`http://127.0.0.1:${server.address().port}`);
	const body = response.text().catch((error) => error);
	await assert.rejects(closeResources({
		output, server, browser: { close: async () => { throw new Error('browser disconnected'); } },
	}), AggregateError);
	assert.equal(server.listening, false);
	assert.ok(await body instanceof Error);
	await assert.rejects(fs.access(output), { code: 'ENOENT' });
});

test('page initialization failure propagates and removes its isolated build/profile', { timeout: 30000 }, async () => {
	let output;
	let closed = false;
	let launches = 0;
	await assert.rejects(smoke({
		launch: async (options) => {
			launches++;
			assert.notEqual(options.networkEnabled, false);
			output = path.dirname(options.userDataDir);
			return {
				version: async () => 'Mock Chromium (initialization failure)',
				process: () => ({ pid: 'test-fixture', spawnargs: [] }),
				newPage: async () => { throw new Error('Network.enable timed out'); },
				close: async () => { closed = true; },
			};
		},
	}), /Network\.enable timed out/);
	assert.equal(launches, 1, 'Initialization failures must not be hidden by automatic retries');
	assert.equal(closed, true);
	await assert.rejects(fs.access(output), { code: 'ENOENT' });
});
