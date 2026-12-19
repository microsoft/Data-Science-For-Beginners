# 可視化

![ラベンダーの花にとまるミツバチ](../../../translated_images/ja/bee.0aa1d91132b12e3a.webp)
> 写真提供： <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> （掲載先： <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


データの可視化は、データサイエンティストにとって最も重要な作業の一つです。画像は千の言葉に値すると言われるように、可視化によって、急増や外れ値、グループ、傾向など、データに含まれるさまざまな興味深い特徴を見つけられます。こうした特徴から、データが伝えようとしているストーリーを理解できるようになります。

この5つのレッスンでは、自然から得られたデータを調べ、さまざまな手法を使って、興味深く美しい可視化を作成します。

ノートブックを開く前に [共有Python環境](../INSTALLATION.md) を準備してください (pandas、NumPy、Matplotlib、Seaborn、PyWaffle)。各ノートブックは、それぞれのディレクトリを作業ディレクトリとして実行してください。レッスンのREADMEの例では `../../data`を使用し、 `solution` 内のリファレンスノートブックでは `../../../data`を使用します。見出しだけがあるスターターノートブックでは、意図的に分析を行わず、皆さんに取り組んでもらいます。Rのパッケージ、作業ディレクトリ、実行確認については、 [Rのセットアップガイド](R/README.md).

リポジトリのルートディレクトリから、次のコマンドで対象を絞ったPythonチェックを実行してください `python -m unittest discover -s 3-Data-Visualization/tests -v`。これにより、4つのリファレンスノートブック、相関ノートブック、英語版Pythonレッスンのコードフェンスを実行し、描画結果を無視対象の `artifacts`に保存するとともに、数値の結果を確認します。古典的な予測手法をさらに練習したい場合は、Microsoftの [初心者向け機械学習](https://github.com/microsoft/ML-For-Beginners) で、ここで学ぶデータ探索スキルをさらに発展させることができます。

| トピック番号 | トピック | レッスンへのリンク | 著者 |
| :-----------: | :--: | :-----------: | :----: |
| 1. | 数量の可視化 | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | 分布の可視化 | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | 割合の可視化 | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | 関係性の可視化 | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | 意味のある可視化を作る | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## クレジット

この可視化レッスンは、🌸を添えて執筆されました。執筆者： [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) および [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 米国の蜂蜜生産に関するデータの出典は、Jessica Liの次のプロジェクトです： [Kaggle](https://www.kaggle.com/jessicali9530/honey-production)。この [データ](https://usda.library.cornell.edu/concern/publications/rn301137d) は、次の機関に由来します： [米国農務省](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus属および/Lepiota属のキノコデータの出典は [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)で、Hatteras Duntonが改訂しました。このデータは、 <em>北米のキノコに関するオーデュボン協会フィールドガイド</em> (1981)に基づく、23種のひだのあるキノコに対応した仮想サンプルを記述しています。元のデータセットは1987年にUCI Machine Learning Repositoryに寄贈されました。これは分析演習用であり、食用キノコを見分けるためのガイドではありません。

🦆 ミネソタ州の鳥に関するデータの出典： [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) より取得した [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) （Hannah Collinsによるスクレイピング）。

これらのデータセットはすべて、次のライセンスで公開されています： [CC0：クリエイティブ・コモンズ](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->