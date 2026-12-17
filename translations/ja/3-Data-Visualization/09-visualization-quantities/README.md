# 数量を可視化する

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 数量を可視化する - _スケッチノート： [@nitya](https://twitter.com/nitya)_ |

このレッスンでは、Pythonを使って測定値を比較し、ミネソタ州の鳥類種のデータセットに含まれるカテゴリーの数を数えます。443行の各行は、個体や個体数調査ではなく、1つの種を表しています。また、用意されたデータセットに誤りがないと思い込まず、疑わしい測定値についても調べます。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Matplotlibで翼開長を観察する

さまざまな種類の単純なものから高度なものまで、プロットやチャートを作成するのに優れたライブラリが [Matplotlib](https://matplotlib.org/stable/index.html)です。一般に、これらのライブラリでデータをプロットするには、データフレームのどの部分を対象にするかを特定し、必要に応じてデータを変換し、x軸とy軸の値を割り当て、表示するプロットの種類を決めてから、プロットを表示します。Matplotlibではさまざまな可視化ができますが、このレッスンでは数量の可視化に最適な折れ線グラフ、散布図、棒グラフに注目しましょう。

> ✅ データの構造と伝えたい内容に最適なグラフを選びましょう。 
>
> - 時間の経過に伴う傾向を分析する：折れ線グラフ
> - カテゴリーの値を比較する：棒グラフまたは縦棒グラフ
> - 全体に対する各部分の割合を示す：円グラフ
> - 数値の分布を示す：ヒストグラムまたは箱ひげ図
> - 2つの測定値の関係を示す：散布図

データセットがあり、ある項目がどれだけ含まれているかを調べたい場合、最初に行う作業の1つは、その値を確認することです。 

✅ Matplotlibのとても便利な「チートシート」が [こちら](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## 鳥の翼開長の値を折れ線グラフにする

このレッスンフォルダーのルートにある `notebook.ipynb` ファイルを開いて、セルを追加してください。

> 注：データは、このリポジトリのルートにある `/data` フォルダーに保存されています。

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

このデータはテキストと数値が混在しています：


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | カオジロガモ | Dendrocygna autumnalis | カモ類/ガン類/水鳥類 | カモ目 | カモ科 | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | アカハシリュウキュウガモ       | Dendrocygna bicolor    | カモ類/ガン類/水鳥類 | カモ目 | カモ科 | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | ハクガン                   | Anser caerulescens     | カモ類/ガン類/水鳥類 | カモ目 | カモ科 | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | ロスガン                 | Anser rossii           | カモ類/ガン類/水鳥類 | カモ目 | カモ科 | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | ハクガン  | Anser albifrons        | カモ類/ガン類/水鳥類 | カモ目 | カモ科 | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

最大翼開長の値をプロットしてみましょう。この最初の線は、データセット内の行の順序で点を結んでおり、時間順ではありません。線分はプロットの例示であり、傾向を示すものではありません。長さと翼開長はセンチメートル (cm)で、体重はグラム (g)として扱います。疑わしい値については、以下で調べます。

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![最大翼開長](../../../../translated_images/ja/max-wingspan-02.e79fd847b2640b89.webp)

すぐに気づくことは何でしょうか？少なくとも1つ外れ値があるようです。翼開長がかなり大きいですね。! 翼開長が2300センチメートルなら23メートルです。ミネソタ州をプテロダクティルスが歩き回っているのでしょうか？調べてみましょう。

Excelで測定値を並べ替えて、異常な値を見つけることもできます。ここではプロットを使ってさらに調べてみましょう。出典と単位を確認せずに値を修正しないでください。

x軸に鳥の種類を示すラベルを追加しましょう：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![ラベル付きの翼開長](../../../../translated_images/ja/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

ラベルを45度回転させても、数が多すぎて読み取れません。別の方法を試しましょう。外れ値だけにラベルを付け、グラフ内に表示します。散布図を使えば、ラベルを配置するスペースを確保できます：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

ここでは何が起きているでしょうか？ `tick_params` を使って下部のラベルを非表示にし、鳥のデータセットをループ処理しました。 `bo`を使って小さな青い丸でグラフを描き、最大翼開長が500を超える鳥がいるかを調べ、該当する場合は点の横にそのラベルを表示しました。ラベルはy軸方向に少しずらしてあります。 (`y * (1 - 0.05)`) また、鳥の名前をラベルとして使いました。

何がわかりましたか？

![外れ値](../../../../translated_images/ja/labeled-wingspan-02.6110e2d2401cd523.webp)

## データをフィルターする

ハクトウワシとソウゲンハヤブサの記録された翼開長は、異常に大きな値です。 <strong>外れ値</strong> とは、ほかの値の大部分から大きく離れた値のことです。単位の不一致、記録ミス、あるいは実際の観測を反映している可能性があります。グラフだけでは、どれに当たるか判断できません。比較のため、これら2種を一時的に除外したプロットを描いてみましょう：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

このプロットでは、疑わしい翼開長を2つ一時的に除外しています。 `birds`は変更していません。測定値を修正する前に、出典と照らし合わせて単位を確認してください。これらの翼開長とは関係のない個体数や体長の集計には、すべての鳥を含めてください。

![翼開長の散布図](../../../../translated_images/ja/scatterplot-wingspan-02.1c33790094ce36a7.webp)

残りの翼開長を比較しやすくなったので、ほかの疑問について調べるときは完全なデータセットに戻しましょう。

折れ線グラフや散布図ではデータ値やその分布を示せますが、このデータセットに含まれる値を使って考えてみましょう。数量に関する次のような疑問に答える可視化を作成できます：

> - 各鳥類カテゴリーには、掲載されている種がいくつありますか？
> - 記録された保全状況ごとに、掲載されている種はいくつありますか？
> - 各属または目に属する種は、掲載されているもののうちいくつありますか (生物分類のグループ)?

## 棒グラフを試す

データのグループを示すには、棒グラフが便利です。このデータセットに含まれる鳥のカテゴリーを調べて、種数が最も多いものを見つけましょう。

ノートブックファイルに、基本的な棒グラフを作成してください。

✅ カテゴリーごとの集計には、443種すべての記録を使ってください。翼開長に疑わしい値があっても、種のカテゴリーが無効になるわけではありません。

単位が明確で一貫した数量を選びましょう。意味のある合計にならない体長や体重を積み上げるのではなく、各カテゴリーの種数を数えます：

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

横軸にカテゴリー名がたくさん並んでいます。集計値は変えずに、棒を横向きにしてラベルを読みやすくしましょう。

✅ Pandasでデータを管理し、グラフの作成はMatplotlibに任せている点に注目してください。

カテゴリーが多いので、ラベルを縦軸に配置し、横棒グラフを使いましょう：

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![カテゴリーと体長](../../../../translated_images/ja/category-counts-02.0b9a0a4de42275ae.webp)

カモ類/ガン類/水鳥類のカテゴリーには、掲載されている種が最も多く、45種あります。これは、ミネソタ州に個体数が最も多いという意味ではありません。このデータセットは個体数を測定していません。画像だけに頼らず正確な値を確認できるよう、グラフとともにカテゴリー別の数を表でも示してください。

✅ このデータセットでほかの項目も数えてみましょう。意外なことはありますか？

## データを比較する

新しい座標軸を作成して、グループ化したデータをさまざまな方法で比較できます。鳥のカテゴリーごとにMaxLengthを比較してみましょう：

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![データの比較](../../../../translated_images/ja/category-length-02.7304bf519375c980.webp)

値がこれらの鳥についての予想と合っているか比較しつつ、結果を受け入れる前に表を確認してください。もっともらしいグラフでも、元の測定値が正しい証拠にはなりません。

データを重ね合わせると、棒グラフでより興味深い可視化を作成できます。鳥のカテゴリーごとに、最小体長と最大体長を重ねて表示してみましょう：

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

各カテゴリーには、最大体長の最長値を示す棒と、最小体長の最短値を示す棒があります。これらの極値は異なる種のものかもしれないため、その差は個々の鳥の成長範囲を示すものではありません。過去の画像には以前のバージョンが表示されています。現在のコードでは、明示的な集計方法と凡例を使ってください。

![重ね合わせた値](../../../../translated_images/ja/superimposed-02.f03058536baeb2ed.webp)

## 🚀 チャレンジ

この鳥のデータセットには、特定の生態系に生息するさまざまな種類の鳥について、豊富な情報が含まれています。インターネットでほかの鳥に関するデータセットを探してみましょう。鳥についてのチャートやグラフを作成し、知らなかった事実を見つける練習をしてください。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 復習と自主学習

この最初のレッスンでは、Matplotlibを使って数量を可視化する方法について学びました。データセットを可視化するための、ほかの活用方法も調べてみましょう。 [Plotly](https://github.com/plotly/plotly.py) もその1つですが、このレッスンでは扱いません。どのようなことができるのか調べてみましょう。

## 課題

[折れ線グラフ、散布図、棒グラフ](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->