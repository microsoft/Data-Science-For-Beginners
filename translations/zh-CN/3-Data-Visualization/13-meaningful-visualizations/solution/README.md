# 危险关系数据可视化项目

请使用仓库级配置文件 [INSTALLATION.md](../../../INSTALLATION.md)，并使用其中列出的受支持 Node.js 版本；该版本也符合此应用的引擎要求。npm 随 Node.js 一起提供。请从此 `solution` 目录运行以下命令。

## 项目设置

```shell
npm ci
```

### 编译并热重载以进行开发

```shell
npm run serve
```

### 编译并压缩以用于生产环境

```shell
npm run build
```

### 使用 ESLint 检查代码

```shell
npm run lint
```

### 自定义配置

请参阅 [Vite 配置参考](https://vite.dev/config/)。
开发服务器仅侦听 localhost。生产文件会写入 `dist`。
Vue 的兼容构建可让课程中的 `vue-d3-network` 组件继续正常工作
而无需保留过时的 Vue CLI 依赖链。

### 验证图表

运行 `npm test` 在此对两个数据集进行身份检查 (176 个字母和 15 个字符，包括字母 1) 并拒绝未知名称。入门项目的 `createLinks()` 仍是一项练习。D3 适配器会将节点和链接复制到非响应式模拟状态中，因此 D3 的坐标更新不会反复触发 Vue 的输入侦听器；其 tick 回调会刷新渲染后的图形，卸载时则会停止模拟。

对于浏览器检查，请使用你批准的浏览器安装流程准备 Playwright Chromium。你可以将 `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 指向现有的 Chromium 可执行文件，而不是下载一个。从仓库根目录开始，在源输出目录之外构建两个应用，然后运行：

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

该测试会启动仅限环回地址访问的服务器，阻止浏览器发出外部请求，并检查节点/链接、动画、调整大小和拆除过程，将屏幕截图保存到 `3-Data-Visualization/artifacts`，然后关闭浏览器和服务器。构建前，请先在两个应用目录中安装依赖项；Playwright 仅是 solution 的开发依赖项。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->