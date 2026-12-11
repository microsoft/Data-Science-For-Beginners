const { spawn } = require('node:child_process');

async function terminateTree(child) {
	if (process.platform !== 'win32') {
		try { process.kill(-child.pid, 'SIGKILL'); } catch (error) {
			if (error.code !== 'ESRCH') throw error;
		}
		return;
	}
	// Enumerate only this child's descendants and stop exact PIDs, never process names.
	const command = `
		function Stop-Tree([int]$processId) {
			Get-CimInstance Win32_Process -Filter "ParentProcessId = $processId" |
				ForEach-Object { Stop-Tree $_.ProcessId }
			Stop-Process -Id $processId -Force -ErrorAction SilentlyContinue
		}
		Stop-Tree ${child.pid}
	`;
	await new Promise((resolve, reject) => {
		const killer = spawn('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', command],
			{ stdio: 'ignore', windowsHide: true });
		const timer = setTimeout(() => {
			killer.kill('SIGKILL');
			child.kill('SIGKILL');
			reject(new Error(`Timed out terminating PDF test process tree ${child.pid}`));
		}, 10000);
		killer.once('error', (error) => { clearTimeout(timer); reject(error); });
		killer.once('exit', (code) => {
			clearTimeout(timer);
			if (code === 0) resolve();
			else reject(new Error(`Could not terminate PDF test process tree ${child.pid}: exit ${code}`));
		});
	});
}

function runIsolated(args, { cwd, timeout = 45000, env = process.env } = {}) {
	return new Promise((resolve, reject) => {
		const child = spawn(process.execPath, args, {
			cwd, env, detached: process.platform !== 'win32', windowsHide: true,
			stdio: ['ignore', 'pipe', 'pipe'],
		});
		let stdout = '';
		let stderr = '';
		let expired = false;
		let cleanup;
		const failure = (reason) => Object.assign(new Error(`PDF test child ${reason}\n${stdout}${stderr}`),
			{ stdout, stderr, timedOut: expired });
		child.stdout.on('data', (data) => { stdout = (stdout + data).slice(-65536); });
		child.stderr.on('data', (data) => { stderr = (stderr + data).slice(-65536); });
		const timer = setTimeout(() => {
			expired = true;
			cleanup = terminateTree(child);
			const finishTimeout = (error) => {
				child.kill('SIGKILL');
				child.stdout.destroy();
				child.stderr.destroy();
				child.unref();
				reject(failure(`timed out after ${timeout} ms${error ? `; cleanup failed: ${error.message}` : ''}`));
			};
			cleanup.then(() => finishTimeout(), finishTimeout);
		}, timeout);
		child.once('error', (error) => { clearTimeout(timer); reject(error); });
		child.once('close', async (code, signal) => {
			clearTimeout(timer);
			try {
				await cleanup;
				if (expired || code !== 0) {
					reject(failure(expired ? `timed out after ${timeout} ms` : `exited ${code} (${signal || 'no signal'})`));
				} else resolve({ stdout, stderr });
			} catch (error) {
				reject(error);
			}
		});
	});
}

module.exports = { runIsolated };
