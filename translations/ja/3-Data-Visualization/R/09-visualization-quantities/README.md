# 数量の可視化

|![数量を可視化する方法をまとめたスケッチノート](../../../../../translated_images/ja/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 数量の可視化 - _スケッチノート作成者： [@nitya](https://twitter.com/nitya)_ |

このレッスンでは、Rを使ってミネソタ州の鳥類データセットの測定値を比較し、カテゴリを数えます。443行のそれぞれが表すのは、個々の鳥や個体数調査ではなく、1種の鳥です。また、用意されたデータセットに誤りがないと決めつけず、疑わしい測定値についても調べます。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## ggplot2で翼開長を観察する

さまざまな種類のシンプルなグラフから高度なグラフまで作成できる優れたライブラリは、 [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)です。一般に、これらのライブラリを使ってデータをプロットするには、データフレームのどの部分を対象にするかを決め、必要な変換を行い、x軸とy軸の値を割り当て、表示するプロットの種類を決めてから、プロットを表示します。

`ggplot2` に従います。 [グラフィックスの文法](https://en.wikipedia.org/wiki/Ggplot2)これは、チャートをデータ、視覚的マッピング、レイヤーとして記述する方法です。 <strong>美的マッピング</strong> は、列を水平位置や色などの視覚的特性に対応付けます。 <strong>ジオメトリ</strong> は、点、線、棒など、描画するマークを指定します。

> ✅ プロット = データ + 美的属性 + ジオメトリ
>
> - データはデータセットを指します
> - 美的属性は調べる変数を示します (x変数とy変数)
> - ジオメトリはプロットの種類を指します (折れ線グラフ、棒グラフなど)

データと伝えたいストーリーに応じて、最適な (プロットの種類を) 選びましょう。 

> - 時系列の傾向を分析する：折れ線グラフ
> - カテゴリの値を比較する：棒グラフまたは縦棒グラフ
> - 全体に対する各部分の割合を示す：円グラフ
> - 数値の分布を示す：ヒストグラムまたは箱ひげ図
> - 2つの測定値の関係を示す：散布図

✅ ggplot2の説明用 [チートシート](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) もぜひご覧ください。

## 鳥の翼開長の折れ線グラフを作成する

このレッスンのディレクトリを作業ディレクトリとしてRコンソールを開き、データセットをインポートします。始める前に、Rを次のように準備してください。 `ggplot2` と `dplyr` を、所属機関で承認されているパッケージソースから使用します。例ではパッケージをインストールしません。詳しくは、 [Rの検証手順](../README.md).
> 注：データセットは、このリポジトリのルートにある `/data` フォルダーに保存されています。

データセットをインポートして、最初の数行を確認しましょう。Rの `head()` は既定で6行を表示します。以下の表は、そのうちの5行を抜粋したものです。

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

データの先頭には、テキストと数値が混在しています。

|      | 名称                         | 学名         | カテゴリ              | 目        | 科   | 属       | 保全状況 | 最小体長 | 最大体長 | 最小体重 | 最大体重 | 最小翼開長 | 最大翼開長 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | クロハラオナガガモ | Dendrocygna autumnalis | カモ類/ガン類/水鳥 | カモ目 | カモ科 | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | アカハラオナガガモ       | Dendrocygna bicolor    | カモ類/ガン類/水鳥 | カモ目 | カモ科 | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | ハクガン                   | Anser caerulescens     | カモ類/ガン類/水鳥 | カモ目 | カモ科 | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | ロスガン                 | Anser rossii           | カモ類/ガン類/水鳥 | カモ目 | カモ科 | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | カリガネ  | Anser albifrons        | カモ類/ガン類/水鳥 | カモ目 | カモ科 | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

最大翼開長の値をプロットしましょう。体長と翼開長はセンチメートル (cm)、体重はグラム (g)として扱います。疑わしい値については、以下で調べます。

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

ここでは、すでにインストールされている `ggplot2` パッケージを読み込み、 `library("ggplot2")`. `ggplot()` でデータセットと軸の変数を指定し、 `geom_line()` で折れ線を追加します。鳥の名前は時系列データではないため、この最初の折れ線は値を調べるためのものであり、傾向を示すものではありません。

![最大翼開長の折れ線グラフ](../../../../../translated_images/ja/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

すぐに何に気づきましたか？少なくとも1つ外れ値があるようです。かなり大きな翼開長ですね。! 2000センチメートルを超える翼開長は20メートル以上です。ミネソタ州をプテロダクティルスが歩き回っているのでしょうか？調べてみましょう。

Excelで測定値を並べ替えて、こうした異常値を見つけることもできます。ここではプロットを使って調査を続けましょう。出典と単位を確認するまでは、値を修正しないでください。

どの種類の鳥か分かるように、x軸にラベルを追加しましょう。

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

角度は `theme` で指定し、x軸とy軸のラベルはそれぞれ `xlab()` と `ylab()` で指定します。 `ggtitle()` はグラフに名前を付けます。/プロット。

![改善した最大翼開長の折れ線グラフ](../../../../../translated_images/ja/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

ラベルを45度回転させても、多すぎて読み取れません。別の方法を試しましょう。外れ値だけにラベルを付け、チャート内に配置します。ラベル用のスペースを確保するには、散布図を使えます。

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

ここでは何が起きているのでしょうか？散布点のプロットに `geom_point()` 関数を使いました。これにより、 `MaxWingspan > 500` がある鳥にラベルを追加し、プロットが混み合わないようにx軸のラベルも非表示にしました。 

何が分かりましたか？

![最大翼開長の散布図](../../../../../translated_images/ja/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## データをフィルターする

ハクトウワシとハヤブサは、記録されている翼開長が異常に大きいです。 <strong>外れ値</strong> とは、ほかの値の大部分から大きく離れた値です。単位の不一致、記録ミス、あるいは実際に観察された値の可能性があります。チャートだけではどれか判断できません。翼開長が500 cm未満の値を含む別のデータフレームを作成し、残りの値を比較しましょう。

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

翼開長の説明用に、別のデータフレーム `birds_filtered` を作成しました。元の `birds` データは、個体数やほかの測定値のためにそのまま保持してください。疑わしい翼開長があっても、その鳥のカテゴリや体重が無効になるわけではありません。観測値を修正または削除する前に、出典を確認して単位を調べましょう。

![改善した最大翼開長の散布図](../../../../../translated_images/ja/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

残りの翼開長を比較しやすくなったので、ほかの疑問を調べるときは完全なデータセットに戻りましょう。

折れ線グラフや散布図はデータ値やその分布を表示できますが、このデータセットに含まれる値についても考えてみましょう。数量に関する次の問いに答える可視化を作成できます。

> - 各鳥類カテゴリには、記載されている種がいくつ含まれていますか？
> - 記録された保全状況ごとに、記載されている種はいくつありますか？
> - 各属または目には、記載されている種がいくつ含まれていますか？ (生物分類のグループ)?

## 棒グラフを調べる

データのグループを示す必要があるとき、棒グラフは実用的です。このデータセットに含まれる鳥類のカテゴリを調べ、種数が最も多いものを見てみましょう。
元のデータセットに含まれる種を数えましょう。体長、体重、翼開長をまとめて積み上げないでください。単位が異なるため、意味のある合計にはなりません。

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

は [dplyr `count()` 関数を使って](https://dplyr.tidyverse.org/reference/count.html) カテゴリごとに1行を返します。 `geom_col()` は、これらの数を棒の高さとして使います。合計は443種です。

カテゴリ名が横軸に詰め込まれています。数を変えずに、読みやすくできます。

カテゴリが多いため、ラベルを縦軸に置いて横棒グラフにしましょう。

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` はカテゴリごとの行数を数え、 `sort = TRUE` は数の大きい順に並べ替えます。因子の水準を設定することで、チャートでもこのカテゴリ順が維持されます。 `coord_flip()` は軸を入れ替え、横棒グラフを作成します。

![カテゴリ別の体長](../../../../../translated_images/ja/category-length.7e34c296690e85d6.webp)

カモ類、/ガン類、/水鳥カテゴリには、記載されている種が最も多く、45種あります。これはミネソタ州に生息する個体数が最も多いという意味ではありません。このデータセットは個体数を測定していません。画像だけに頼らず正確な値を確認できるよう、チャートと一緒に `birds_count` を表として掲載しましょう。

✅ このデータセットでほかの項目も数えてみましょう。意外な結果はありますか？

## データを比較する

新しい軸を作成して、グループ化されたデータをさまざまな方法で比較できます。鳥のカテゴリごとに最大体長を比較してみましょう。

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

元の `birds` データを次のように要約します。 `Category`各カテゴリで最も大きい最大体長と最も小さい最小体長を、センチメートル単位で求めます。この2つの極値は別々の種の値である可能性があり、1羽の鳥の範囲を表すものではありません。

![データを比較する](../../../../../translated_images/ja/comparingdata.f486a450d61c7ca5.webp)

鳥について予想する値と比較してみましょう。ただし、結果を受け入れる前に表を確認してください。もっともらしいチャートでも、元の測定値が正しい証拠にはなりません。

データを重ねると、棒グラフを使ってさらに興味深い可視化を作成できます。鳥のカテゴリごとに最小体長と最大体長を重ねてみましょう。

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![重ね合わせた値](../../../../../translated_images/ja/superimposed-values.5363f0705a1da416.webp)

青い棒はカテゴリ内で記録された最大体長の最長値、オレンジ色の棒は最小体長の最短値を示します。これらは重ねて表示されており、足し合わせたものではありません。2本の棒の意味を読者が推測しなくても済むよう、値を表に示し、色の意味を説明しましょう。

## 🚀 課題

この鳥類データセットには、特定の生態系に生息するさまざまな種類の鳥について、豊富な情報が含まれています。インターネットでほかの鳥類データセットを探してみましょう。鳥に関するチャートやグラフを作成し、知らなかった事実を見つけてください。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 復習と自主学習

これまでに `ggplot2` を使って数量を可視化しました。任意の練習として、 [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) や [Plotly](https://github.com/plotly/plotly.R#readme)など、別の可視化ライブラリも試し、同じデータがどのように表示されるか比較してみましょう。

## 課題

[折れ線グラフ、散布図、棒グラフ](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->