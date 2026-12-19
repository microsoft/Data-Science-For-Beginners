# データの操作：Python と Pandas ライブラリ

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Working With Python - _Sketchnote by [@nitya](https://twitter.com/nitya)_                 |

[![Intro Video](../../../../translated_images/ja/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

データベースはデータの格納とクエリ言語での問い合わせに非常に効率的な方法を提供しますが、最も柔軟なデータ処理方法は自分でプログラムを書いてデータを操作することです。多くの場合、データベースクエリを使う方が効果的ですが、より複雑なデータ処理が必要な場合は、SQLでは簡単にできないこともあります。
データ処理はどのプログラミング言語でも可能ですが、データ操作に関してより高レベルな言語があります。データサイエンティストは一般的に以下の言語のいずれかを好みます：

* **[Python](https://www.python.org/)**, 汎用プログラミング言語で、シンプルなため初心者に最適な選択肢の一つとよく考えられています。Pythonには、ZIPアーカイブからデータを抽出したり、画像をグレースケールに変換したりするなど、さまざまな実用的な問題の解決に役立つ追加ライブラリが数多くあります。データサイエンスに加え、Pythonはウェブ開発にもよく使われています。 
* **[R](https://www.r-project.org/)** は、統計計算とグラフィックス向けに設計されたプログラミング言語および環境です。CRANパッケージリポジトリには、分析用のツールが数多く用意されています。
* **[Julia](https://julialang.org/)** は、高性能な数値計算向けに設計された汎用言語です。パフォーマンスは言語だけでなく、実装とワークロードにも左右されます。

このレッスンでは、簡単なデータ処理のためにPythonを使うことに焦点を当てます。言語の基本的な知識があることを前提とします。Pythonのより深い学習を希望する場合は、以下のリソースを参照してください：

* [Learn Python in a Fun Way with Turtle Graphics and Fractals](https://github.com/shwars/pycourse) - GitHub上のPythonプログラミングのクイックイントロコース
* [Take your First Steps with Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) - [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum) の学習パス

データはさまざまな形態があります。このレッスンでは、<strong>表形式データ</strong>、<strong>テキスト</strong>、<strong>画像</strong>の三つのデータ形式について考えます。

関連するすべてのライブラリの完全な概要を提供する代わりに、いくつかのデータ処理の例に焦点を当てます。これにより、可能なことの全体像を掴み、問題解決のためのソリューションを見つける場所を理解しやすくします。

> <strong>最も有用なアドバイス</strong>：データに対してある操作を行いたいが方法がわからない場合は、インターネットで検索してみてください。[Stackoverflow](https://stackoverflow.com/) には多くの典型的なタスクに対するPythonの有用なコード例が掲載されています。



## [講義前クイズ](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## 学習目標と前提条件

Seriesをインデックスで整列し、DataFrameをフィルタリングおよびグループ化し、時系列インデックス付きのカウントを扱い、簡単な用語の共起を抽出します。基本的なPythonの知識とルートのrequirementsが前提条件です。このレッスンのディレクトリからノートブックを実行し、任意の外部データを試す前に、ローカルの過去の/合成入力データを使用してください。

## 表形式データとデータフレーム

関係データベースについて話したとき、すでに表形式データを扱いました。大量のデータがあり、複数の関連テーブルに分かれている場合は、SQLを使うのが賢明です。しかし、データの分布や値同士の相関関係など、そのデータについて何らかの<strong>理解</strong>や<strong>洞察</strong>を得たい場合が多々あります。データサイエンスでは、元のデータの変換を行い、その後に可視化するケースが多くありますが、この両方のステップはPythonで簡単にできます。

Pythonで表形式データを扱うのに役立つ最も有用なライブラリは以下の二つです：

* **[Pandas](https://pandas.pydata.org/)** は、いわゆる<strong>データフレーム</strong>を操作するためのライブラリです。データフレームは関係データベースのテーブルと類似しており、名前付きのカラムを持ち、行やカラム、データフレーム全体に対してさまざまな操作が行えます。
* **[Numpy](https://numpy.org/)** は<strong>テンソル</strong>、つまり多次元の<strong>配列</strong>を扱うライブラリです。配列は同じ基本型の値を持ち、データフレームより単純ですが、より多くの数学的演算を提供し、オーバーヘッドが少ないです。

他にも知っておくべきライブラリがいくつかあります：

* **[Matplotlib](https://matplotlib.org/)** はデータの可視化やグラフの描画に使われるライブラリです。
* **[SciPy](https://www.scipy.org/)** は追加の科学計算用関数を含むライブラリです。確率や統計の話で既に触れました。

これらのライブラリをPythonプログラムの冒頭でインポートする場合、通常は次のように書きます：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandasはいくつかの基本概念に基づいています。

### Series（シリーズ）

**Series** は、リストやnumpyの配列に似た値の列ですが、大きな違いは<strong>インデックス</strong>を持つことです。シリーズ同士の演算（例えば加算）では、このインデックスが考慮されます。インデックスは単純な整数の行番号（リストや配列からシリーズを作るときにデフォルトで使われます）であったり、日付の区間など複雑な構造を持つこともあります。

> <strong>注</strong>: 同梱のノートブック [`notebook.ipynb`](notebook.ipynb) に導入用のPandasコードがいくつかあります。ここでは一部の例だけを取り上げており、ぜひ完全なノートブックもご覧ください。

例を考えます。アイスクリーム店の売上分析を行いたいとします。ある期間の日ごとの販売数（販売アイテム数）のシリーズを作成します：

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Time Series Plot](../../../../translated_images/ja/timeseries-1.80de678ab1cf727e.webp)

次に、毎週友人たちとパーティを行い、パーティ用に追加で10パックのアイスクリームを持っていくことにしたとします。これを週単位のインデックスで別のシリーズとして作成します：

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

二つのシリーズを足し合わせると合計の売上数が得られます：

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Time Series Plot](../../../../translated_images/ja/timeseries-2.aae51d575c55181c.webp)

> <strong>注</strong> 記： `items_sold + additional_items` を実行すると `NaN` (<em>非数値</em>) から欠けている日付では `additional_items`。pandas は 2 つの Series を日付ラベルに基づいて揃えます。ここでは `fill_value=0` が適切です。週次のエントリーがない場合、売上数が不明なのではなく、追加パック数がゼロだからです。

時系列データでは、異なる時間間隔で<strong>リサンプリング</strong>することもできます。例えば、毎月の平均売上高を計算したい場合は、次のようにします：

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Monthly Time Series Averages](../../../../translated_images/ja/timeseries-3.f3147cbc8c624881.webp)

### DataFrame（データフレーム）

DataFrameは、共通のインデックスを持つ複数のシリーズの集合体と考えられます。複数のシリーズを組み合わせてデータフレームにできます：

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

これにより、次のような横方向の表が作成されます：

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

シリーズをカラムとして使い、辞書でカラム名を指定することもできます：

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

これにより、次のような表が得られます：

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

<strong>注</strong>：先の表を転置し（`.T`）、`rename` 操作でカラム名を変更することでも同じ配置が得られます。

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

`.T` はデータフレームの転置操作（行と列の入れ替え）を意味し、`rename` 操作で先ほどの例に合わせてカラム名を変更しています。

データフレームで行える最も重要な操作をいくつか紹介します：

<strong>カラム選択</strong>：`df['A']` と書くと、個別のカラムを選択できます。この操作はシリーズを返します。カラムのサブセットを選び別のデータフレームにするには、`df[['B','A']]` と書きます。これにより別のデータフレームが返されます。

<strong>フィルタリング</strong>：ある条件で行を絞り込みます。例えば、カラム `A` が5より大きい行だけ残すには、`df[df['A']>5]` と書きます。

> <strong>注</strong>：フィルタリングの仕組みはこうです。`df['A']<5` はブール値のシリーズを返し、元のシリーズ `df['A']` の各要素が条件を満たすかどうかを示します。このブールシリーズをインデックスとして使うと、条件に合う行のサブセットが返されます。したがって、`df[df['A']>5 and df['A']<7]` のような任意のPythonブール式は使えません。その代わりに、ブールシリーズ同士を `&` で結合し、`df[(df['A']>5) & (df['A']<7)]` とします（<em>括弧は重要です</em>）。

<strong>新しい計算カラムの作成</strong>：計算可能な新しいカラムは、次のような直感的な式で簡単に作成できます：

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

この例は、Aの各値が平均値からどれだけ離れているか（偏差）を計算しています。ここで実際に行われているのは、シリーズが計算され、そのシリーズを左辺に代入して新しいカラムを作成することです。したがって、シリーズに適さない操作は使えません。例えば、次のコードは誤りです：

```python
# 間違ったコード -> df['ADescr'] = "Low" if df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- 間違った結果
``` 

この例は文法的には正しいですが、誤った結果を返します。なぜなら、シリーズ `B` の長さをすべての値に割り当ててしまい、各要素の長さではないからです。

複雑な計算式が必要な場合は、`apply` 関数を使うことができます。上記の最後の例は次のように書けます：

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# または
df['LenB'] = df['B'].apply(len)
```

これらの操作の後、次のようなデータフレームが完成します：

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

<strong>数値ベースの行選択</strong> は `iloc` 構文を使って行えます。例えば、最初の5行を選択するには：

```python
df.iloc[:5]
```

<strong>グルーピング</strong> はExcelのピボットテーブルに似た結果を得るためによく使います。例えば、`LenB` ごとにカラム `A` の平均値を計算したい場合、`LenB` でグループ化し、`mean` を呼び出します：

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

平均値とグループ内の要素数の両方を計算したい場合は、より複雑な `aggregate` 関数を使えます：

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

これにより次の表が得られます：

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### データの取得

PythonオブジェクトからSeriesとDataFrameを作成する方法を見てきました。データはCSVファイルから読み込むこともできます。このレッスンのディレクトリから、次のコードを実行して同梱の蜂蜜データセットを読み込みます:

```python
df = pd.read_csv('../../data/honey.csv')
```

「Challenge」セクションでは、データを読み込む他の例や外部ウェブサイトからの取得方法についても見ていきます。


### 印刷とプロット

データサイエンティストはデータを探索することが多いため、その可視化が重要です。DataFrameが大きい場合、多くの場合は正しく処理できているかを確認するために最初の数行だけを表示したいことがあります。これは`df.head()`を呼び出すことで実現できます。Jupyter Notebook上で実行すると、DataFrameが見やすい表形式で表示されます。

また、特定の列を可視化するために`plot`関数の使用例も見てきました。`plot`は多くのタスクで非常に便利であり、`kind=`パラメーターを使って多様なグラフタイプをサポートしていますが、より複雑なプロットが必要な場合は生の`matplotlib`ライブラリを使うこともできます。データ可視化については別の講座で詳しく扱います。

この概要ではPandasの最も重要な概念をカバーしましたが、このライブラリは非常に豊富でできることに限界はありません！それでは、この知識を具体的な問題解決に適用してみましょう。

## 🚀 チャレンジ1：COVIDの拡散分析

まず、 **過去に報告されたCOVID-19症例**, を収録した同梱のJohns Hopkins CSSEスナップショットを使って **2020年1月22日～6月15日**. この [上流リポジトリ](https://github.com/CSSEGISandData/COVID-19) は2023年3月10日に日次更新を停止しました。これらは報告された件数であり、すべての感染や現在のサーベイランスを示すものではありません。ノートブックには日付範囲が表示され、ローカルの人口ルックアップが読み込まれるため、デフォルトの分析はオフラインで実行できます。

データの扱い方を学ぶために[`notebook-covidspread.ipynb`](notebook-covidspread.ipynb)を開き、最初から最後まで読んでみてください。セルを実行したり、最後に用意したチャレンジにも取り組めます。

![COVID拡散](../../../../translated_images/ja/covidspread.f3d131c4f1d260ab.webp)

> Jupyter Notebookでコードの実行方法がわからない場合は、[こちらの記事](https://soshnikov.com/education/how-to-execute-notebooks-from-github/)をご覧ください。

## 非構造化データの扱い

データは非常に多くの場合表形式ですが、テキストや画像など、より構造化されていないデータを扱う必要がある場合もあります。この場合、上で見てきたデータ処理技術を適用するには、何らかの方法で<strong>構造化されたデータを抽出する</strong>必要があります。以下はその例です：

* テキストからキーワードを抽出し、それらのキーワードの出現頻度を確認する
* ニューラルネットワークを使って画像内のオブジェクトに関する情報を抽出する
* 権限と不確実性を確認しながら、画像の寸法やオブジェクトのラベルを抽出する

## 🚀 チャレンジ2：COVID関連論文の分析

テキスト処理の練習に使う8件の <strong>架空の抄録</strong> がノートブックに埋め込まれています。この小規模な、リポジトリのライセンスが適用されたフィクスチャにより、大規模なダウンロードなしでデフォルトの演習を再現できます。これは実際の生物医学コーパスではなく、治療に関する推奨を行う根拠にはなりません。

任意の実データ経路では、過去の [CORD-19 データセット](https://github.com/allenai/cord19)。最終リリース日は **2022年6月2日**, で、管理者によると索引化された論文は100万件を超えています。入手先は `metadata.csv` 公式のリリース手順またはKaggleです (（登録が必要な場合があります）)。データセットと個々の論文のライセンスを確認し、さらに `CORD19_METADATA` をローカルCSVパスに設定します。ソースURL、リリース日、バイトサイズ、SHA-256ダイジェストを記録してください。最終の完全なアーカイブは **18.7 GB**; メタデータを取得するだけのために全文をダウンロードしないでください。外部ダウンロードは自動的に行われません。

どちらのパスにも必要なのは `abstract` および `publish_time` 列です。要旨が欠落している場合は空のテキストとして扱います。解析できない日付は報告され、日付別の分析からは除外されますが、すべての用語カウントから除外されるわけではありません。このノートブックは単語全体の出現を数え、 **11 × 7の非負の共起行列**. 共起は、その薬がその疾患を治療する証拠ではありません。否定表現、出版バイアス、出版量の変化が影響します。プロットを滑らかにするために、1月のカウントを消去することはありません。

[`notebook-papers.ipynb`](notebook-papers.ipynb)を開き、最初から最後まで読んでみてください。セルの実行や最後に用意したチャレンジにも挑戦できます。

![COVID医療処置](../../../../translated_images/ja/covidtreat.b2ba59f57ca45fbc.webp)

## 画像データの処理

近年、画像を理解できる非常に強力なAIモデルが開発されています。多くのタスクが事前学習済みのニューラルネットワークやクラウドサービスを使って解決できます。例は以下の通りです：

* <strong>画像分類</strong> 画像を事前に定義されたカテゴリに分類します。
* <strong>物体検出</strong> 物体の位置を特定し、そのカテゴリを予測します。
* <strong>顔検出</strong> 顔の位置を特定します。人物を識別するものとは異なり、感情、性自認、年齢を判定するものではありません。

これらはクラウドサービスのプロビジョニングを必須とするものではなく、任意の概念です。この [AI for Beginners のコンピュータービジョンのレッスン](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) は補足的な概念学習の道筋を提供します。このコースでは、後半のクラウド演習でも従来型のデータサイエンスと Azure Machine Learning を引き続き扱います。

**サービスに関する注意 (2026年12月に確認):** Face API の [属性に関するドキュメント](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) では、感情および性別の機能は廃止され、年齢に関する機能は制限されていると説明されています。制限のない推論を約束する古いワークショップには従わないでください。検討する前に、 [最新の概要](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) および [アクセス制限ポリシー](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) 生体認証サービスの利用を検討してください。認識機能には利用資格と承認の要件があります。適切な同意を得て、データの保持を最小限にし、外見から人の内面の状態を推測することは避けてください。

## 結論

構造化データであろうと非構造化データであろうと、Pythonを使えばデータ処理と理解に必要なすべてのステップを行うことができます。Pythonはおそらく最も柔軟なデータ処理手法であり、多くのデータサイエンティストが主要なツールとして用いる理由もそこにあります。データサイエンスの道を真剣に進みたいなら、Pythonを深く学ぶのは賢明な選択です！

## [講義後クイズ](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## 復習 & 自習

<strong>書籍</strong>

* [Wes McKinney著 『Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython』](https://www.amazon.com/gp/product/1491957662)

<strong>オンラインリソース</strong>

* 公式 [10分でわかるPandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) チュートリアル
* [Pandasの可視化に関するドキュメント](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [初心者向け機械学習：回帰分析用データの準備](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) これらの表やプロットを古典的な予測手法に結び付けます。これは補足資料であり、このレッスンに代わるものではありません。

### セットアップと参照結果

ルートの [インストールガイド](../../INSTALLATION.md) と要件を確認してから、このレッスンディレクトリでPythonノートブックを実行してください。ノートブックはパッケージをインストールしません。基本的なグループ化の例では、数値 `A` と `DivA` 列を明示的に選択します。グループ数の合計は9です。 `ME` は月末の再サンプリング頻度です。COVIDとsynthetic-papersのパスではネットワークは不要です。

オプションの [R ノートブック](R/notebook.ipynb) は R カーネルと `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`、および `repr` パッケージを使用します。次の場所から実行してください `R`。生成データを使用しており、Pythonで実行しても検証されません。R環境の手順に従って、ノートブックの外部でRの依存関係をインストールしてください。

〜を使い `Rscript` とその6つのパッケージがすでに利用可能な状態で、リポジトリのルートからインストール不要の検証ゲートを実行します:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

ランナーはPython標準ライブラリのみを使ってすべてのRコードセルを変更せずに抽出し、その後実行します `Rscript --vanilla` このノートブックの `R` ディレクトリを作業ディレクトリとして使用します。うるう年の日付、日曜日を52回加算する処理、欠損値の処理、月平均、グループ平均/件数、および1ページのPDFプロット5点を確認します。表示されるggplot式は明示的に出力され、ノートブックでの表示動作と一致します。演習を解いたり、パッケージをインストールしたり、ノートブックを編集したりすることはありません。

成果物は、次の下の一意のディレクトリに保存されます `2-Working-With-Data/tests/artifacts`。別の成果物ルートを選択するには `--output-dir <directory>` を指定します。R またはパッケージが不足している場合は **BLOCKED** とゼロ以外のステータスで報告され、合格とはなりません。実行のタイムアウトは180秒です。構造テストはRなしでも `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`を使って実行できますが、これらによってRの例が実行されることを <strong>確認</strong> できるわけではありません。

**Python学習**

* [Turtle Graphicsとフラクタルで楽しく学ぶPython](https://github.com/shwars/pycourse)
* [Microsoft LearnのPython入門学習パス](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum)

## 課題

[上記チャレンジに関するより詳細なデータ研究を行う](assignment.md)

## 謝辞

本レッスンは[Dmitry Soshnikov](http://soshnikov.com)による♥️のもとで作成されました

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->