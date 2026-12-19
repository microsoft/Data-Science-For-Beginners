# 分布の可視化

|![分布とヒストグラムをまとめたスケッチノート](../../../../../translated_images/ja/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 分布の可視化 - _スケッチノート作成： [@nitya](https://twitter.com/nitya)_ |

前のレッスンでは、翼開長の疑わしい値を調べ、鳥のカテゴリーを体長で比較しました。ここでは、一覧にある種の測定値がどのように分布しているかを見ていきます。疑わしい値は調査する価値がありますが、外れ値が必ずしも誤りとは限りません。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 鳥のデータセットを調べる

データを掘り下げるもう一つの方法は、分布、つまりデータが軸に沿ってどのように並んでいるかを見ることです。たとえば、ミネソタ州の鳥について、最大翼開長や最大体重が全体としてどのように分布しているかを知りたい場合があるでしょう。 

このレッスンのディレクトリで R を起動します。 `ggplot2` はすでにインストールされています (を参照してください： [R のセットアップと検証ガイド](../README.md))。体重のヒストグラムでは、すべての鳥を対象にします。レッスン 09 の翼開長だけを対象としたフィルターは、体重には適用されません。

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | クロハラツリスガモ | Dendrocygna autumnalis | カモ類/ガン類/水鳥 | カモ目 | カモ科 | ツリスガモ属 | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | アカハシリュウキュウガモ       | Dendrocygna bicolor    | カモ類/ガン類/水鳥 | カモ目 | カモ科 | ツリスガモ属 | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | ハクガン                   | Anser caerulescens     | カモ類/ガン類/水鳥 | カモ目 | カモ科 | マガン属       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | ロスガン                 | Anser rossii           | カモ類/ガン類/水鳥 | カモ目 | カモ科 | マガン属       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | カオジロガン  | Anser albifrons        | カモ類/ガン類/水鳥 | カモ目 | カモ科 | マガン属       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

前のレッスンで行ったように、散布図を使うと、データの分布を手早く確認できます。

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![目ごとの最大体長](../../../../../translated_images/ja/max-length-per-order.e5b283d952c78c12.webp)

各点は、目ごとに分類した1種の最大体長（センチメートル）を表します。測定値の各範囲に何種が含まれるかを見るには、ヒストグラムを使います。

## ヒストグラムを扱う

「 <strong>ヒストグラム</strong> は数値を、 <strong>ビン</strong>, と呼ばれる区間に分け、各区間の観測数を数えます。名称の付いたカテゴリーを示す棒グラフとは異なり、横軸は数値尺度に従います。ggplot2 では、 `geom_histogram()` がこれらの棒を描画します。ここでは各行が1羽の鳥ではなく、1種を数えています。

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![データセット全体の分布](../../../../../translated_images/ja/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

一覧にあるほとんどの種は、最大体重が2,000 g未満です。より細かく見るには、ビンを10個ではなく30個にしてみましょう。ビンの選び方で表示は変わりますが、元の観測値は変わりません：

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![30ビンの分布](../../../../../translated_images/ja/distribution-30bins.6a3921ea7a421bf7.webp)

分布全体は <strong>右に歪んでおり</strong>: 観測値の大半が低い値の付近に集まり、大きな体重の方向に長い裾が伸びています。小型種を調べるには、対象を絞り込みます。ただし、新しいグラフは全種を表すものではなくなるため、フィルターの内容を明確に説明してください。

最大体重が1グラムより大きく60グラム未満の鳥だけにデータを絞り込み、40個の `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![フィルター後のヒストグラム](../../../../../translated_images/ja/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 443種すべてに戻すには、 `data=birds` の代わりに `data=birds_filtered_1`を使います。 `aes(x=MaxBodyMass)` 同じ測定値を選択するには

を使います。ヒストグラムでは、色やラベルを工夫することもできます：

「 **2次元ヒストグラム** は2つの数値軸を長方形のビンに分けます。各長方形の色は、その範囲の組み合わせに含まれる観測数を示します。最大体重（グラム）と最大体長（センチメートル）を比較してみましょう：

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

色の尺度が示すのは種の数であり、相関の強さではありません。観測値がどこに集中しているかを調べ、ビンの選び方を変えても見かけ上の関係が続くかを確認しましょう。

![2次元プロット](../../../../../translated_images/ja/2d-plot.c504786f439bd7eb.webp)

ヒストグラムは、数値データを扱う場合、そのままでもうまく機能します。テキストデータに基づく分布を見たい場合はどうすればよいでしょうか？ 

## テキストデータを使ってデータセットの分布を調べる 

このデータセットには、鳥のカテゴリーや属、種、科に加えて、保全状況に関する有用な情報も含まれています。この保全情報を詳しく見ていきましょう。保全状況ごとに見ると、鳥の分布はどのようになっているでしょうか？

> ✅ データセットでは、保全状況を表す略号がいくつか使われています。これらの略号は、種の状況を記録している組織である [IUCNレッドリストカテゴリー](https://www.iucnredlist.org/)に由来します。
> 
> - CR：深刻な危機
> - EN：危機
> - EX：絶滅
> - LC：低懸念
> - NT：準絶滅危惧
> - VU：危急

共通のビン境界を使い、保全状況ごとに最小翼開長をグループ化しましょう。積み上げヒストグラムは度数を縦に加算し、重ね合わせ表示では透明な棒を重ねるものの高さは加算しません。元の状況コードはそのままにし、ラベルは偶然の並び順ではなく名前で対応付けてください。

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![翼開長と保全状況の集計](../../../../../translated_images/ja/wingspan-conservation-collation.4024e9aa6910866a.webp)

193種のサブセットには、LC=179、NT=10、VU=3、EN=1が含まれます。生の度数は主にLCグループを反映しており、翼開長が保全状況を予測する証拠にはなりません。過去の画像には以前のバージョンが示されています。現在のコードで共通ビンのラベルと合計を使ってください。

## 密度プロット

「 **カーネル密度推定 (（KDE）)** は、数値分布を滑らかな曲線で推定します。縦軸は度数ではなく確率密度で、正規化された曲線の下の面積は1です。これは鳥の個体群密度とは無関係です。個体群密度を求めるには、単位面積あたりの鳥の個体数が必要です。

を使って `geom_density()` 最小翼開長の分布を推定します：

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![密度プロット](../../../../../translated_images/ja/density-plot.675ccf865b76c690.webp)

この曲線は、ヒストグラムと同じ最小翼開長の観測値を要約しますが、その高さは度数を示す棒と直接比較できません。平滑化によって構造が隠れたり、有効な測定範囲を超えて曲線が伸びたりすることがあります。次に、観測値から最大体重の分布を推定しましょう：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![体重の密度](../../../../../translated_images/ja/bodymass-smooth.d31ce526d82b0a1f.webp)

「 <strong>帯域幅</strong> は平滑化の程度を調整します。小さくすると `adjust` 局所的な変動がより明確に現れ、大きくするとより強く平滑化されます。どちらの設定も自動的に正確さが増すわけではありません：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![平滑化を弱めた体重分布](../../../../../translated_images/ja/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ この種類のプロットで利用できるパラメーターについて読み、試してみましょう!

生物学上の目ごとに体重分布を比較します。各グループの曲線の面積は1なので、グループの大きさではなく形状を比較できます。各曲線を裏付けるデータ量が分かるよう、プロットの横に度数表も置きましょう：

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

変動のある観測値が5つ以上あるグループだけに密度曲線を表示しています。この教材でのガードは、1つの観測値に滑らかな曲線を当てはめないためのものであり、統計的な保証ではありません。小さなグループは点を使って調べてください。
![目ごとの体重](../../../../../translated_images/ja/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 課題

別の分野で使われているヒストグラムの例を探しましょう。どの測定値がプロットされ、各ビンは何を数えていますか？ビン幅によって、伝わる内容はどのように変わりますか？複雑なグラフが必ずしも役立つとは限りません。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 復習と自主学習

数値分布を比較するために `ggplot2` を使いました。さらに練習するには、2つの数値変数について推定密度の等高線を描く `geom_density_2d()`を調べてみましょう。 [ドキュメント](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) を読み、同じ観測値の散布図と等高線を比較してください。

## 課題

[スキルを活用する](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->