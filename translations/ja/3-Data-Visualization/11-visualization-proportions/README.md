# 割合を可視化する

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|割合を可視化する - _スケッチノート作成: [@nitya](https://twitter.com/nitya)_ |

このレッスンでは、 <strong>割合</strong>: カテゴリごとの件数を観測数の合計で割った値を可視化します。Agaricus/Lepiota キノコデータセットには、23列からなる仮想サンプルが8,124件含まれています。行数は、異なる種の数や自然界における個体数の推定値を示すものではありません。

これらのサンプルはデータ分析の学習用であり、実際のキノコが食べられるかどうかを判断するためのものではありません。全体に占める割合を表示する3つの方法を比較します。

- 円グラフ 🥧
- ドーナツグラフ 🍩
- ワッフルチャート 🧇

> 💡 このレッスンの Matplotlib と PyWaffle の例を使って、キノコデータセットを調べてみましょう。Microsoft の [Charticulator リポジトリ](https://github.com/microsoft/charticulator) はアーカイブされています。過去のチュートリアルは、必須でも、現在保守されている学習パスでもありません。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## キノコについて知ろう 🍄

キノコはとても興味深いものです。調べるためにデータセットをインポートしましょう。

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

分析に役立つデータがいくつか表示されます。


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

列にはカテゴリがテキストで記述されています。割合をプロットするには、各カテゴリの行数を数えます。カテゴリ名に任意の数値を割り当てる必要はありません。このコースの pandas 2.3 学習環境では、これらのテキスト列に `object` dtype (データ型):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

出力は次のとおりです。

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

新しいバージョンの pandas では、専用の string dtype として推論される場合があり、そのため上記のリストと異なることがあります。次の任意の変換では、検出されたテキスト列を pandas の `category` dtype に変更します。カウント処理はテキスト列でもカテゴリ列でも同じように動作します。

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` 食用か/毒性ありかのクラス別にグループ化した新しい集計です。元の行は `mushrooms` 引き続き利用できます。 `count()` は各列の欠損していない項目数を数えます。ここでは、グラフに使用する列に欠損値がないため、これらの件数は一致します。


| クラス | サンプル数 | 8,124件のサンプルに占める割合 |
| --- | ---: | ---: |
| 食用 | 4,208 | 51.8% |
| 毒性あり | 3,916 | 48.2% |

この簡潔な表は、以下で使用する件数をまとめたものです。元データの `population` 列には「Scattered」などのカテゴリラベルが含まれます。 `edibleclass['population']` には、 <strong>欠損していない項目数</strong>, が含まれます。これは実際に計測されたキノコの個体数ではありません。

この表に示された順序でクラスのカテゴリラベルを作成すると、円グラフを作成できます。

## 円グラフ!

円 <strong>グラフ</strong> は、件数に比例した扇形に円を分割します。互いに重複せず、合計で明示された全体を構成するカテゴリを使いましょう。扇形の角度から値を推定しなくて済むよう、グラフのそばに件数表を置いてください。

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

できました。このデータの割合を、キノコの2つのクラス別に示す円グラフです。特にここではラベルの順序が非常に重要なので、ラベル配列の作成時に使われた順序を必ず確認してください。!

![円グラフ](../../../../translated_images/ja/pie1-wb.e201f2fcc3354131.webp)

## ドーナツグラフ!

見た目が少し面白い円グラフとして、中央に穴のあるドーナツグラフがあります。この方法でデータを見てみましょう。

キノコが生育するさまざまな生息地を見てみましょう。

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

ここでは、生息地ごとにデータをグループ化しています。生息地は7つあるので、それらをドーナツグラフのラベルとして使います。

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![ドーナツグラフ](../../../../translated_images/ja/donut-wb.be3c12a22712302b.webp)

このコードは、円グラフの中央に白い円を重ねます。 `0.40` を変更すると、割合そのものではなく、穴の半径を調整できます。カテゴリが7つある場合は、スライスよりもラベル付きの横棒グラフのほうが比較しやすいことがよくあります。

ドーナツグラフは、ラベルを変える方法がいくつかあります。特に、読みやすくするためにラベルを強調表示できます。詳しくは [ドキュメント](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

データをグループ化して円グラフやドーナツグラフで表示する方法がわかったところで、ほかの種類のグラフも試してみましょう。数量を別の方法で調べるワッフルチャートに挑戦してみてください。

## ワッフルチャート!

「ワッフル」チャートは、正方形のグリッドで割合を表示します。 [PyWaffle](https://pywaffle.readthedocs.io/) を [コース共通の環境](../../INSTALLATION.md)から利用します。ノートブックを開く前に準備し、分析セル内でパッケージをインストールしないでください。

グループ化するデータの一部を選びます。

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

ラベルを作成してからデータをグループ化し、ワッフルチャートを作成します。

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

1,000個のタイルは、それぞれ観測値の約0.1%を表します。正確な割り当て数を切り捨て、残りのタイルを小数部分が大きい順に割り当てることで、合計を正確に1,000個にできます。各カテゴリと正確な割合との差は、1タイル未満です。ラベルと色は同じカテゴリインデックスに従うため、意図せずずれることはありません。これらの仮想サンプルは分析用であり、キノコが食べられるかどうかを判断するためのものではありません。

![ワッフルチャート](../../../../translated_images/ja/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle は、同梱の Font Awesome リソースのアイコンにも対応しています。利用できるアイコンはインストール済みのバージョンによって異なります。アイコンを使う場合はサイズを統一し、色だけに頼らず、件数や割合をテキストでも示してください。

全体に占める割合を表示する3つの方法を学びました。どれかを選ぶ前に、カテゴリが重複せず、件数の合計が明示された総数と一致することを確認してください。正確な件数を確認できるようにし、全体に占める割合を示すことよりも正確な比較が重要な場合は、棒グラフを使いましょう。

## 🚀 課題

Matplotlib を使って、同じカテゴリ別件数を円グラフと棒グラフで比較してください。カテゴリラベルと色を統一し、どちらのグラフが小さな差を比較しやすいか説明してください。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 復習と自主学習

円グラフ、ドーナツグラフ、ワッフルチャートのどれを使うべきか、判断しにくいことがあります。このテーマについて、次の記事を読んでみましょう。

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

この判断の難しさについて、さらに情報を調べてみましょう。

## 課題

[Excel で試してみる](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->