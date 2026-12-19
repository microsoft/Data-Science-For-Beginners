# 割合の可視化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ja/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|割合の可視化 - _スケッチノート： [@nitya](https://twitter.com/nitya)_ |

このレッスンでは、 <strong>割合</strong>: カテゴリごとの件数を観測数の合計で割った値を可視化します。Agaricus/Lepiotaキノコデータセットには、23列からなる仮想サンプルが8,124件含まれています。行数は、異なる種の数でも、自然界における生息数の推定値でもありません。

このサンプルはデータ分析を学ぶためのものであり、実際のキノコが安全に食べられるかを判断するためのものではありません。全体に占める割合を表示する3つの方法を比較します。

- 円グラフ 🥧
- ドーナツチャート 🍩
- ワッフルチャート 🧇

> 💡 このレッスンのggplot2の例を使って、キノコデータセットを調べてみましょう。Microsoftの [Charticulatorリポジトリ](https://github.com/microsoft/charticulator) はアーカイブされているため、過去のチュートリアルは必須でも、現在も維持されている学習手順でもありません。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## キノコについて知ろう 🍄

このレッスンのディレクトリでRを起動し、 `ggplot2` と `dplyr` をインストールしておきます。詳しくは [Rのセットアップと検証ガイド](../README.md)を参照してください。これらの仮想キノコサンプルは分析を学ぶためのもので、安全な識別方法や食用かどうかを判断するためのものではありません。データをインポートしましょう。

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

分析に役立つデータを含むテーブルが出力されます。


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
各列はカテゴリをテキストで表しています。割合をプロットするには、各カテゴリの行数を数えます。カテゴリ名に恣意的な数値を割り当てる必要はありません。 `names()` は列名の一覧を返すもので、データ型を示すものではありません。既定では、 `read.csv()` は列名のハイフンをピリオドに置き換えるため、コードでは `cap.color` ではなく `cap-color`:

```r
names(mushrooms)
```

出力は次のとおりです。

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

行を `class` 列でグループ化し、次に `n()` を使って各グループのサンプル数を数えます。

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


新しい集計結果を出力します `grouped`。元の行データは `mushrooms` に引き続き保持されています。

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



このテーブルに示された順序でクラスのカテゴリラベルを作成すれば、円グラフを作成できます。 

## 円グラフ!

円 <strong>円グラフ</strong> は、件数に比例した扇形に円を分割します。2つのクラスを合わせると、8,124サンプル全体になります。食用は51.8%、有毒は48.2%です。扇形の角度から値を推測しなくても済むよう、テーブルもグラフの横に置きましょう。

```r
pie(grouped$count,grouped$class, main="Edible?")
```

はい、この2つのキノコのクラスに基づいて、データの割合を示す円グラフができました。特にこの例では、ラベルの順序を正しく設定することが非常に重要です。ラベル配列がどの順序で作られているか、必ず確認してください。!

![円グラフ](../../../../../translated_images/ja/pie1-wb.685df063673751f4.webp)

## ドーナツチャート!

見た目が少し面白い円グラフとして、中央に穴の空いた円グラフであるドーナツチャートがあります。この方法でデータを見てみましょう。

キノコが生育するさまざまな生息地を見てみましょう。

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

出力は次のとおりです。

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


ここでは、生息地ごとにデータをグループ化しています。生息地は7種類あるので、ドーナツチャートのラベルに使います。

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![ドーナツチャート](../../../../../translated_images/ja/donut-wb.34e6fb275da9d834.webp)

このコードで使うのはggplot2だけです。積み上げ縦棒グラフを極座標にすると、リング状になります。ラベルと件数は、同じhabitat列から取得しています。

カテゴリが7つある場合、ラベル付きの横棒グラフのほうが、扇形よりも比較しやすいことがよくあります。どちらのグラフを使う場合も、生息地ごとの件数を示すテーブルを添えて、色に頼らなくても値を確認できるようにしましょう。

データをグループ化して円グラフやドーナツチャートで表示する方法がわかったので、ほかの種類のグラフも試してみましょう。数量を別の方法で表すワッフルチャートに挑戦してみてください。

## ワッフルチャート!

ワッフルチャートは、正方形を並べたグリッドで割合を示します。すでに読み込まれているggplot2を使って作成できるため、分析中に別のパッケージをインストールする必要はありません。

データの一部を選んでグループ化します。

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

ラベルを作成してデータをグループ化し、ワッフルチャートを作成します。

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

最大剰余法では、まず整数個のタイルを割り当て、余ったタイルを小数部分が大きいカテゴリに配分します。1,000個のタイルの合計は100%です。各カテゴリの値と正確な割合との差は、タイル1個分未満です。色名はカテゴリに対応付けられており、想定した並べ替え順には依存しません。

![ワッフルチャート](../../../../../translated_images/ja/waffle.aaa75c5337735a6e.webp)

全体に占める割合を示す3つの方法を練習しました。どれを選ぶ場合も、カテゴリが重複せず、件数の合計が明記された総数と一致することを確認してください。正確な件数を確認できるようにし、部分と全体の関係を示すことよりも厳密な比較が重要な場合は、棒グラフを使いましょう。

## 🚀 チャレンジ

ggplot2を使って、同じカテゴリごとの件数を円グラフと棒グラフで比較しましょう。カテゴリラベルと色を統一し、どちらのグラフのほうが小さな差を比較しやすいか説明してください。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 復習と自主学習

円グラフ、ドーナツチャート、ワッフルチャートのどれを使うべきか、判断しにくいことがあります。このテーマについて、次の記事を読んでみましょう。

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

この判断の難しさについて、さらに調べてみましょう。

## 課題

[Excelで試す](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->