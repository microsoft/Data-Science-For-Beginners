# Rによる可視化

英語版のR教材では、Pythonコースと同じバンドル済みデータセットを使って、第09～12課を学びます。第13課では [共通のJavaScriptネットワークプロジェクト](../13-meaningful-visualizations/README.md)を使い、R専用のアプリケーションは使いません。

現在サポートされているRをインストールし、開始前に **ggplot2 4.0以降** と **dplyr 1.1以降** を準備してください。組織で承認されたCRANミラーの/パッケージ導入手順を利用してください。分析例では、パッケージのインストールやデータのダウンロードは行いません。これらの例にtidyverse、lubridate、colorspace、webr、waffleは必要ありません。

## 課題を実行する

Rの作業ディレクトリを、その課題のREADMEがあるディレクトリに設定してください (たとえば `3-Data-Visualization/R/09-visualization-quantities`)を実行します。 `r` コードブロックを順番に、新しいRセッションで実行してください。 `../../../data/birds.csv` などのデータパスは、そのディレクトリからの相対パスです。既存の図版は過去のものです。コードでは、現在のラベル、集計方法、グラフの意味を定義しています。

必要なパッケージは、何もインストールせずに確認できます。

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## 英語版の例を検証する

Pythonと `Rscript` がPATHにある状態で、リポジトリのルートから実行してください。

```shell
python 3-Data-Visualization/tests/validate_r.py
```

このランナーは、英語版の4つの課題READMEからRコードフェンスだけを抽出し、それぞれのコード列を <strong>新しい</strong> `Rscript --vanilla` プロセスで実行して、ggplotオブジェクトをPDFに出力し、データセットの合計値と集計を確認します。シェルの/インストール用フェンスやローカライズされたコンテンツは実行しません。スクリプト、PDF、ログは無視対象の `3-Data-Visualization/artifacts/r`の下に書き込まれます。ソースのノートブックや図版が上書きされることはありません。

Rランタイムまたはパッケージが不足している場合は、 <strong>検証ゲート失敗</strong>, となり、合格にはなりません。変更を確認するには、Rを使えるマシンでこのコマンドを実行してください。PythonノートブックやJavaScriptのテストではRを検証できません。リポジトリの [検証記録](../../VALIDATION.md) で、ローカルでのランタイムの利用可否と、完了したRのCI実行の違いを確認してください。

## 演習と期待される結果

- [09：数量](09-visualization-quantities/README.md)：鳥類の種の記録443件。カテゴリ別の件数の合計は443です。疑わしい翼開長の観測値も元データのまま保持します。
- [10：分布](10-visualization-distributions/README.md)：1～60 gの範囲に含まれる種の記録193件。共通のビンと、誤解を招かない件数ラベルを使用します。
- [11：割合](11-visualization-proportions/README.md)：キノコの観測値8,124件。食用4,208件、有毒3,916件です。1,000タイルのワッフルチャートでは、明示的な丸めを使用します。
- [12：関係性](12-visualization-relationships/README.md)：州別の/年次蜂蜜生産の観測値626件。総生産量とコロニー数で加重した収量は、州ごとの価格の単純平均とは異なります。
- [13：意味のある可視化](13-meaningful-vizualizations/README.md)：共通のグラフ演習と課題です。

課題は引き続き学習者自身が取り組むものです。Excelの活動は手作業でグラフをレビューする演習です。これらのチェックを実行しても、課題を完了したことにはなりません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->