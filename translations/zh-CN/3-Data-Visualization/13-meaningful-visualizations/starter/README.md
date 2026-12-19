# 《危险关系》数据可视化项目

使用仓库级配置文件中支持的 Node.js 版本，参见 [INSTALLATION.md](../../../INSTALLATION.md)，该版本也满足此应用的引擎要求。Node.js 自带 npm。请在此 `starter` 目录中。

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
开发服务器仅监听 localhost。生产文件会写入 `dist`。
Vue 的兼容构建使课程中的 `vue-d3-network` 组件能够正常工作
同时无需保留已过时的 Vue CLI 依赖链。

`createLinks()` in `src/components/Nodes.vue` 尚未完成：入门模板会显示 15 个彼此孤立的字符节点，直到你实现它。请遵循 [课程中确保身份安全的算法](../README.md)；参考解决方案包含 176 个链接。请参阅 [解决方案验证说明](../solution/README.md#validate-the-graph) 了解两个应用共用的数据集和浏览器检查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->