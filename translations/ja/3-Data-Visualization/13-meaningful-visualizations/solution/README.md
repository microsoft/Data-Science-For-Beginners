# 危険な関係のデータ可視化プロジェクト

リポジトリ全体のプロファイルでサポートされている Node.js リリースを使用してください。 [INSTALLATION.md](../../../INSTALLATION.md)。このリリースは、このアプリのエンジン要件も満たしています。npm は Node.js に含まれています。以下のコマンドをこの `solution` ディレクトリで実行してください。

## プロジェクトのセットアップ

```shell
npm ci
```

### 開発用のコンパイルとホットリロード

```shell
npm run serve
```

### 本番用のコンパイルと最小化

```shell
npm run build
```

### ESLint によるコードチェック

```shell
npm run lint
```

### 設定のカスタマイズ

[Vite の設定リファレンス](https://vite.dev/config/)を参照してください。
開発サーバーは localhost のみでリッスンします。本番用ファイルは `dist` に書き込まれます。
Vue の互換ビルドにより、レッスンの `vue-d3-network` コンポーネントが引き続き動作します。
旧式の Vue CLI 依存関係チェーンを保持する必要はありません。

### グラフを検証

実行 `npm test` すると、ここで両方のデータセットの同一性を確認でき (176文字と15文字（1文字目を含む）) および未知の名前の拒否。スターターの `createLinks()` は引き続き演習として残されています。D3アダプターはノードとリンクを非リアクティブなシミュレーション状態にコピーするため、D3による座標の更新でVueの入力ウォッチャーが繰り返し実行されることはありません。tickコールバックは描画されたグラフを更新し、アンマウント時にはシミュレーションを停止します。

ブラウザーの確認には、承認済みのブラウザーインストール手順で Playwright Chromium を準備してください。指定先として `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 既存の Chromium 実行ファイルを使えば、ダウンロードする必要はありません。リポジトリのルートから、両方のアプリをソース出力ディレクトリの外にビルドしてから、次を実行します:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

このテストでは、ループバック専用サーバーを起動し、外部へのブラウザーリクエストをブロックして、ノード/リンク、アニメーション、サイズ変更、終了処理を確認し、スクリーンショットを `3-Data-Visualization/artifacts`に保存し、ブラウザーとサーバーを閉じます。ビルド前に両方のアプリディレクトリに依存関係をインストールしてください。Playwright はソリューションのみの開発依存関係です。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->