import assert from "node:assert/strict";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { resolve, extname, sep } from "node:path";
import test from "node:test";
import { chromium } from "playwright";

const artifacts = resolve(fileURLToPath(new URL("../../../artifacts/", import.meta.url)));

test("both built graphs render, resize and release their simulation on unmount", async (t) => {
  const server = createServer(async (request, response) => {
    const relative = decodeURIComponent(new URL(request.url, "http://localhost").pathname).replace(/^\/+/, "");
    const path = resolve(artifacts, relative.endsWith("/") ? `${relative}index.html` : relative);
    if (!path.startsWith(artifacts + sep)) {
      response.writeHead(403).end();
      return;
    }
    try {
      const body = await readFile(path);
      response.setHeader("Content-Type", { ".html": "text/html", ".js": "text/javascript", ".css": "text/css" }[extname(path)] || "application/octet-stream");
      response.end(body);
    } catch {
      response.writeHead(404).end();
    }
  });
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  let browser;
  try {
    browser = await chromium.launch({
      headless: true,
      ...(process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH
        ? { executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH } : {}),
    });
    for (const project of ["starter", "solution"]) {
      const page = await browser.newPage({ viewport: { width: 1000, height: 800 } });
      const errors = [];
      page.on("pageerror", (error) => errors.push(error.message));
      await page.route("**/*", (route) =>
        new URL(route.request().url()).hostname === "127.0.0.1" ? route.continue() : route.abort());
      try {
        await page.goto(`http://127.0.0.1:${server.address().port}/${project}-dist/`);
      } catch (error) {
        t.diagnostic(`${project} browser errors: ${errors.join("; ")}`);
        throw error;
      }
      await page.waitForFunction(() => document.querySelectorAll("circle.node").length === 15);
      assert.equal(await page.locator("path.link").count(), project === "solution" ? 176 : 0);
      assert.equal(await page.locator("text.node-label").count(), 15);
      await page.waitForFunction(() => [...document.querySelectorAll("circle.node")].every((node) =>
        Number.isFinite(Number(node.getAttribute("cx"))) && Number.isFinite(Number(node.getAttribute("cy")))));
      const before = await page.locator("circle.node").first().getAttribute("cx");
      await page.waitForTimeout(100);
      assert.notEqual(await page.locator("circle.node").first().getAttribute("cx"), before);
      await page.setViewportSize({ width: 720, height: 640 });
      await page.screenshot({ path: resolve(artifacts, `${project}-graph.png`) });
      assert.equal(await page.locator("circle.node").count(), 15);
      const teardown = await page.evaluate(() => {
        const element = document.querySelector("#app");
        const app = element.__vue_app__;
        function findNetwork(vnode) {
          if (vnode?.component?.proxy?.simulation) return vnode.component.proxy;
          if (vnode?.component) return findNetwork(vnode.component.subTree);
          if (Array.isArray(vnode?.children)) {
            for (const child of vnode.children) {
              const found = findNetwork(child);
              if (found) return found;
            }
          }
        }
        const network = findNetwork(element._vnode);
        const inputsUnchanged = network.netLinks.every((link) => !("source" in link) && !("target" in link))
          && network.netNodes.every((node) => !("x" in node) && !("y" in node));
        let stopped = false;
        const original = network.simulation.stop;
        network.simulation.stop = function () {
          stopped = true;
          return original.call(this);
        };
        app.unmount();
        let resizedAfterUnmount = false;
        network.animate = () => { resizedAfterUnmount = true; };
        window.dispatchEvent(new Event("resize"));
        return { stopped, inputsUnchanged, resizedAfterUnmount, circles: element.querySelectorAll("circle").length };
      });
      assert.deepEqual(teardown, { stopped: true, inputsUnchanged: true, resizedAfterUnmount: false, circles: 0 });
      assert.deepEqual(errors, []);
      await page.close();
    }
  } finally {
    await browser?.close();
    await new Promise((resolve) => server.close(resolve));
  }
});
