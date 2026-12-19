# 危険な関係のデータ可視化プロジェクト

リポジトリ全体のプロファイルでサポートされている Node.js リリースを使用してください（詳細は [INSTALLATION.md](../../../INSTALLATION.md)を参照してください。このリリースはこのアプリの engine 要件も満たしています。npm は Node.js に含まれています。以下のコマンドをこの `starter` ディレクトリで実行してください。

## プロジェクトのセットアップ

```shell
npm ci
```

### 開発用にコンパイルしてホットリロード

```shell
npm run serve
```

### 本番用にコンパイルして圧縮

```shell
npm run build
```

### ESLint でコードをチェック

```shell
npm run lint
```

### 設定のカスタマイズ

[Vite の設定リファレンス](https://vite.dev/config/)を参照してください。
開発サーバーは localhost のみでリッスンします。本番用ファイルは `dist` に書き込まれます。
Vue の互換ビルドにより、このレッスンの `vue-d3-network` コンポーネントは引き続き動作します
古い Vue CLI の依存関係チェーンを残すことなく。

`createLinks()` 内の `src/components/Nodes.vue` は意図的に未完成です。スターターでは、実装するまで15個の独立した文字ノードが表示されます。次の [レッスンのIDを安全に扱うアルゴリズム](../README.md)に従ってください。参考解答には176個のリンクがあります。次の [ソリューションの検証手順](../solution/README.md#validate-the-graph) で、両方のアプリに共通するデータセットとブラウザーのチェックを確認してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->