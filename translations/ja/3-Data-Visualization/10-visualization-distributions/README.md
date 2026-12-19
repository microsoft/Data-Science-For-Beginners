# 分布の可視化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 分布の可視化 - _スケッチノート： [@nitya](https://twitter.com/nitya)_ |

前のレッスンでは、翼開長の疑わしい値を調べ、鳥の分類群を体長で比較しました。ここでは、掲載されている種の測定値がどのように分布しているかを調べます。疑わしい値は調査に値しますが、外れ値が必ずしも誤りとは限りません。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 鳥のデータセットを調べる

データを詳しく調べるもう1つの方法は、その分布、つまりデータが軸に沿ってどのように並んでいるかを見ることです。たとえば、このデータセットにおけるミネソタ州の鳥の最大翼開長や最大体重の全体的な分布を知りたい場合があるでしょう。 

このデータセットのデータ分布について、いくつかの事実を見てみましょう。レッスンフォルダーのルートにある _notebook.ipynb_ ファイルで、Pandas、Matplotlib、およびデータをインポートします。

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | クロハラツリスガモ | Dendrocygna autumnalis | カモ類/ガン類/水鳥 | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | アカハシリュウキュウガモ       | Dendrocygna bicolor    | カモ類/ガン類/水鳥 | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | ハクガン                   | Anser caerulescens     | カモ類/ガン類/水鳥 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | ロスガン                 | Anser rossii           | カモ類/ガン類/水鳥 | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | オオカナダガン  | Anser albifrons        | カモ類/ガン類/水鳥 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


一般に、前のレッスンで行ったように散布図を使うと、データの分布をすばやく確認できます。

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![目ごとの最大体長](../../../../translated_images/ja/scatter-wb.9d98b0ed7f0388af.webp)

各点は、生物学上の目ごとに分類された、1種の最大体長（センチメートル）を表します。測定値の各範囲に何種が含まれるかを見るには、ヒストグラムを使います。

## ヒストグラムを使う

A <strong>ヒストグラム</strong> 数値を区間に分けます。この区間は <strong>ビン</strong>, と呼ばれ、各区間の観測値を数えます。名前付きのカテゴリを示す棒グラフとは異なり、横軸は数値目盛りに従います。ここでは、 `kind='hist'` 最大体重のヒストグラムを描画します。各行は個々の鳥ではなく、1種を数えます。

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![データセット全体の分布](../../../../translated_images/ja/dist1-wb.0d0cac82e2974fbb.webp)

掲載されているほとんどの種は、最大体重が2,000 g未満です。より細かな傾向を見るには、ビンの数を10から30にしてみましょう。ビンの選択によって表示は変わりますが、基になる観測値は変わりません。

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![より大きなビンパラメーターを使ったデータセット全体の分布](../../../../translated_images/ja/dist2-wb.2c0a7a3499b2fbf5.webp)

分布全体は <strong>右に歪んでおり</strong>: ほとんどの観測値は低い側にあり、大きな体重の方向に長い裾を引いています。小型種を調べるには、サブセットを選択します。ただし、新しいグラフはすべての種を表すわけではなくなるため、フィルターを明確に説明してください。

最大体重が1 gを超え、60 g未満の種を選択し、ビンを40個にします。

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![フィルター後のヒストグラム](../../../../translated_images/ja/dist3-wb.64b88db7f9780200.webp)

✅ 分布全体に戻すには、 `birds['MaxBodyMass']` の代わりに `filteredBirds['MaxBodyMass']`をプロットします。列の選択と行のフィルタリングは異なる操作です。

ヒストグラムでは、色やラベルを工夫することもできます。

2D <strong>ヒストグラム</strong> 2つの数値軸を長方形のビンに分割します。各長方形の色は、その範囲の組み合わせに含まれる観測値の数を示します。最大体重（グラム）と最大体長（センチメートル）を比較します。

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

カラーバーが示すのは種の数であり、相関の強さではありません。観測値がどこに集まっているかを確認し、ビンの選択を変えても見かけ上の関係が続くかどうかを調べましょう。

![2Dプロット](../../../../translated_images/ja/2D-wb.ae22fdd33936507a.webp)

ヒストグラムは、数値データならデフォルト設定でうまく機能します。テキストデータに基づく分布を見たい場合はどうすればよいでしょうか？ 

## テキストデータを使ってデータセットの分布を調べる 

このデータセットには、鳥のカテゴリや属、種、科に加えて、保全状況に関する情報も含まれています。この保全情報を詳しく見てみましょう。保全状況ごとに鳥はどのように分布しているでしょうか？

> ✅ データセットでは、保全状況を表すためにいくつかの略語が使われています。これらの略語は、種の状況を記録している組織、 [IUCNレッドリストカテゴリー](https://www.iucnredlist.org/)に由来します。
> 
> - CR：深刻な危機
> - EN：危機
> - EX：絶滅
> - LC：低懸念
> - NT：準絶滅危惧
> - VU：危急

保全状況ごとに、最小翼開長の数値をグループ化します。カウントを比較できるよう、すべてのグループで同じビン境界を使います。ここではカウントを <strong>積み上げ</strong> ています。つまり、合計の高さはそのビンに含まれるすべての種を数えます。一方、 <strong>重ね合わせ</strong>, では、透明な棒を互いに重ねて描画しますが、高さは合算されません。y軸が示すのはカウントであり、翼開長や体重ではありません。

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![翼開長と保全状況の集計](../../../../translated_images/ja/histogram-conservation-wb.3c40450eb072c14d.webp)

フィルター後のサンプルにはLCが179種、NTが10種、VUが3種、ENが1種含まれます。EXとCRの観測値はありません。そのため、単純なカウントは主にLCグループを反映しており、翼開長が保全状況を予測する証拠にはなりません。結論を出す前に、割合や別のフィルターを比較してください。上の歴史的な図は、共通のビンを使った積み上げ表示が導入される前のものです。現在のグラフには、コードで指定したラベルとカウントが表示されるはずです。

## 密度プロット

A **カーネル密度推定 (KDE)** は、数値分布の滑らかな推定を描画します。縦軸はカウントではなく確率密度です。正規化された曲線の下の面積は1になります。これは鳥の個体群密度とは別のもので、個体群密度を求めるには単位面積あたりの個体数が必要です。

密度プロットを使うには、新しいプロットライブラリである [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

を使ってみましょう。Seabornを読み込んだら、基本的な密度プロットを試します。

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![密度プロット](../../../../translated_images/ja/density1.8801043bd4af2567.webp)

この曲線はヒストグラムと同じ最小翼開長の値を要約していますが、その高さはカウントを示す棒と直接比較できません。 [Seabornのドキュメント](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) で説明されているように、平滑化によって構造が隠れたり、有効な範囲を超えて曲線が伸びたりすることがあります。珍しい観測値はデータを調べるきっかけであり、自動的に削除すべきものではありません。

次に、最大体重の分布を推定します。これは元の観測値から密度を推定するもので、既存のヒストグラムの高さを平滑化するものではありません。

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![滑らかな体重の曲線](../../../../translated_images/ja/density2.8e7647257060ff54.webp)

この <strong>バンド幅</strong> が平滑化の度合いを制御します。小さい `bw_adjust` 値では局所的な変動がより多く現れ、大きい値ではより滑らかになります。どちらの設定が常に正確というわけではありません。

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![平滑度の低い体重の曲線](../../../../translated_images/ja/density3.84ae27da82f31e6b.webp)

✅ この種類のプロットで使用できるパラメーターについて読み、試してみましょう!

生物学上の目ごとに体重の分布を比較します。 `common_norm=False`を使うと、各グループの曲線の面積は1になり、グループの大きさではなく形状を比較できます。各曲線を裏付けるデータ量を示すため、プロットの横にカウント表を置きましょう。

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![目ごとの体重](../../../../translated_images/ja/density4.e9d6c033f15c500f.webp)

2つの変数を比較することもできます。カーネル密度推定（ (KDE) ）には、十分な数のばらつきのある観測値が必要です。すべての種を点として表示しつつ、観測値が5つ以上あり、共分散行列が特異でないグループだけで密度を推定します (両方向のばらつき)。この教材上の条件は、統計的な信頼性を保証するものではありません。

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![複数の密度を重ね合わせたもの](../../../../translated_images/ja/multi.56548caa9eae8d0f.webp)

VUの3つの観測値とENの1つの観測値は、信頼性の低い密度の等高線ではなく、点として表示されます。見かけ上のグループ分けを解釈する前に、より大きなサンプルで裏付けられるか調べましょう。

## 🚀 課題

別の分野で使われているヒストグラムの例を探しましょう。どの測定値がプロットされ、各ビンは何を数え、ビン幅は読み取れる内容にどのような影響を与えますか？複雑なグラフが必ずしも有用とは限りません。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 復習と自主学習

このレッスンでは、Matplotlibを使い、より高度なグラフを表示するためにSeabornも使い始めました。 `kdeplot` Seabornの「1つ以上の次元における連続確率密度曲線」について調べましょう。仕組みを理解するため、 [ドキュメント](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) を読んでください。

## 課題

[学んだスキルを活用する](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->