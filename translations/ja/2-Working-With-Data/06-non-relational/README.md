# データを扱う：非リレーショナルl Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|NoSQL データの操作 - _スケッチノート： [@nitya](https://twitter.com/nitya)_ |

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/10)

データはリレーショナルデータベースだけに保存されるわけではありません。このレッスンでは非リレーショナルデータに焦点を当て、スプレッドシートと NoSQL の基本を学びます。

## 学習目標と前提条件

レッスン 05 の内容を発展させ、表形式のワークブックと JSON ドキュメントを比較し、セル参照を使って利益を計算し、ドキュメントのフィールドをフィルターします。スプレッドシートの演習には Excel または LibreOffice Calc が必要です。オプションのローカル Cosmos DB 演習には、以下に記載するプラットフォーム固有の要件があります。Azure サブスクリプションは不要です。

## スプレッドシート

スプレッドシートは、データベースを事前に設定せずにデータを保存して調べられる、なじみ深い方法です。このレッスンでは、基本的な構成要素、数式、関数について学びます。例では Microsoft Excel を使用します。他のスプレッドシートアプリケーションでも、名称は異なる場合がありますが、同様の機能が提供されていることがよくあります。

![2 つのワークシートがある空の Microsoft Excel ブック](../../../../translated_images/ja/parts-of-spreadsheet.120711c82aa18a45.webp)

スプレッドシートはファイルであり、コンピューターやデバイスのファイルシステム、またはクラウドベースのファイルシステムからアクセスできます。ソフトウェア自体はブラウザー上で動作する場合も、コンピューターにインストールするアプリケーションやアプリとしてダウンロードする場合もあります。Excel では、これらのファイルを <strong>ブック</strong> とも呼びます。このレッスンの残りの部分では、この用語を使用します。

ブックには 1 つ以上の <strong>ワークシート</strong>, が含まれ、それぞれタブで識別されます。ワークシートには <strong>セル</strong>, が含まれ、値や数式が格納されます。セルは行と列が交差する部分です。列にはアルファベット、行には数字のラベルが付いています。たとえば、 `B3` は列 B、行 3 のセルです。見出しセルは、行または列の値が何を意味するかを説明します。

これらの概念を練習するため、同梱されている在庫のサンプルを使用します。これはもともと [Microsoft テンプレート](https://templates.office.com/).

### 在庫を管理する 

「InventoryExample」という名前のスプレッドシートファイルは、在庫品目をまとめた書式設定済みのスプレッドシートです。「Inventory List」「Inventory Pick List」「Bin Lookup」というタブ名の 3 つのワークシートが含まれています。Inventory List ワークシートの 4 行目は見出しで、見出し列の各セルの値を説明しています。

コピーを開きます： `InventoryExample.xltm` Excel で <strong>マクロを無効にして</strong>. 数式を読む演習に VBA は必要ありません。LibreOffice Calc では数式を確認してください。ただし、書式には多少違いがある可能性があります。ファイルを読み込んだり、キャッシュされた値を見たりしても、再計算が行われたことの確認にはなりません。

![Microsoft Excel の在庫リストの例で強調表示された数式](../../../../translated_images/ja/formula-excel.ad1068c220892f5e.webp)

セルの値を生成するために、他のセルの値に依存する場合があります。Inventory List スプレッドシートでは、在庫内の各品目の原価を記録しています。では、在庫全体の価値を知る必要がある場合はどうでしょうか。 [<strong>数式</strong>](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) はセルのデータに対して処理を行います。この例では、在庫の価値を計算するために使用します。このスプレッドシートでは、Inventory Value 列の数式で、QTY 見出しの下にある数量と COST 見出しの下にある原価を乗算し、各品目の価値を計算しています。セルをダブルクリックするか選択すると、数式が表示されます。数式は等号で始まり、その後に計算や演算が続きます。 

![Microsoft Excel の在庫リストの例で強調表示された関数](../../../../translated_images/ja/function-excel.be2ae4feddc10ca0.webp)

Inventory Value 列の合計を求めるには、Excel の [**SUM 関数**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89)を使用します。関数とは名前の付いた計算のことで、 <strong>引数</strong> は関数が使用する値またはセル範囲です。たとえば、 `=SUM(D5:D10)` はセル D5 から D10 の値を合計します。在庫の例では、 `B3` の数式を確認して、合計に含まれる在庫価値のセルを調べてください。

## NoSQL

NoSQL は、非リレーショナルデータを保存するさまざまな方法を包括する用語で、「非 SQL」「非リレーショナル」または「SQL だけではない」と解釈できます。この種のデータベースシステムは 4 種類に分類できます。

![4 つの異なる数値キーがそれぞれ 4 つの値に関連付けられた、キーと値のデータストアの図](../../../../translated_images/ja/kv-db.e8f2b75686bbdfcb.webp)
> 出典： [Michał Białecki のブログ](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[キーと値の](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) データベースでは、一意の識別子である一意のキーと値を組み合わせます。これらの組み合わせは、適切なハッシュ関数を使った [ハッシュテーブル](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) に保存されます。


![人々とその興味、場所の関係を示すグラフデータストアの図](../../../../translated_images/ja/graph-db.d13629152f79a9da.webp)
> 出典： [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[グラフ](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) データベースはデータ内の関係を記述し、ノードとエッジの集合として表現されます。ノードは、学生や銀行取引明細書など、現実世界に存在するものを表します。エッジは 2 つのエンティティ間の関係を表します。各ノードとエッジには、ノードやエッジについての追加情報を示すプロパティがあります。

![Identity と Contact Info という 2 つの列ファミリーを持つ顧客データベースを示した、列指向データストアの図](../../../../translated_images/ja/columnar-db.ffcfe73c3e9063a8.webp)

[列指向](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) データストアでは、リレーショナルデータ構造と同様にデータを列と行に整理しますが、各列は列ファミリーと呼ばれるグループに分割されます。列ファミリー内のデータはすべて互いに関連しており、ひとまとまりとして取得および変更できます。 


### Azure Cosmos DB のドキュメントデータストア 

[ドキュメント](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) データストアはキーと値のデータストアの概念を基にしており、一連のフィールドとオブジェクトで構成されています。このセクションでは、Cosmos DB エミュレーターを使ってドキュメントデータベースを調べます。 

Azure Cosmos DB for NoSQL は JSON ドキュメントを保存し、SQL に似たクエリ言語をサポートします。 `SELECT` また、 `WHERE` も [前のレッスン](../05-relational-databases/README.md)で見たものと似ていますが、同じ SQL 方言やリレーショナルモデルではありません。たとえば、Cosmos DB の結合はアイテム内で動作し、リレーショナル結合のようにコンテナー間やテーブル間で行われるものではありません。ローカルの Cosmos DB Emulator を使って、ドキュメントのインポートとクエリを練習します。

ドキュメントはフィールドとオブジェクト値の集合であり、フィールドはオブジェクト値が何を表すかを説明します。以下はドキュメントの例です。

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

このドキュメントで注目するフィールドは次のとおりです。 `firstname`, `id`と `age`です。アンダースコアが付いた残りのフィールドは Cosmos DB によって生成されています。

#### Cosmos DB Emulator でデータを調べる

ローカルで **Azure Cosmos DB for NoSQL** エミュレーターを使用します。有料の Azure アカウントは不要です。 [公式セットアップガイド](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) には Windows インストーラーが用意されています (64 ビット版 Windows 10、/11 または Windows Server 2019、管理者権限でのインストール、2 GB 以上の RAM、10 GB のディスク容量)。このガイドに従ってエミュレーターを起動し、ローカルの Data Explorer を開いてください。証明書やファイアウォールのルールを変更する権限があるマシンにのみインストールしてください。

Linux または/macOS のユーザーは、 [エミュレーターの種類と制限](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) および [Linux エミュレーターのドキュメント](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)を確認してください。Windows の手順がそのまま使えるとは限りません。種類によってプラットフォームや機能のサポートが異なります。証明書のインポート方法に従い、TLS 検証を無効にしないでください。これらの情報源の説明は 2026 年 12 月に確認しました。この更新時にエミュレーターの UI は動作確認していません。

エミュレーターを起動するとブラウザーウィンドウが開き、Explorer ビューでドキュメントを確認できます。

![Cosmos DB Emulator の Explorer ビュー](../../../../translated_images/ja/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

という名前のローカルデータベースと、 `SampleDB` という名前のコンテナーを作成し、パーティションキーには `Persons` を指定します `/id`。コンテナーにはドキュメントが格納されます。結果を再現可能にするため、次の 6 件のレコードを使用してください： `PersonsData.json`, <strong>バージョンによって異なる</strong> 「Start with Sample」データセットではなく、 **New Item**, を使ってオブジェクトを 1 つずつ貼り付け、一意の文字列を追加します `id` (`"person-1"` から `"person-6"`)までを設定して保存します。外側の JSON 配列を 1 つのアイテムとしてコピーしないでください。一括アップロード UI を使用する場合は、6 つの個別ドキュメントとしてインポートされ、一意の文字列 ID が生成または保持されることを確認してください。

![Cosmos DB Emulator でサンプルデータを調べる](../../../../translated_images/ja/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Cosmos DB Emulator でドキュメントデータをクエリする

新しい SQL Query ボタンをクリックして、サンプルデータをクエリすることもできます (左から 2 番目のボタン).

`SELECT * FROM c` をクリックすると、コンテナー内のすべてのドキュメントが返されます。where 句を追加して、40 歳未満の人を検索してみましょう。

`SELECT * FROM c where c.age < 40`

 ![Cosmos DB Emulator でサンプルデータに SELECT クエリを実行し、age フィールドの値が 40 未満のドキュメントを検索](../../../../translated_images/ja/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

同梱されている 6 人のデータでは、クエリによって **4 件の** ドキュメント（Christophe、Prema、Arthur、Zoe）が返されます。古いスクリーンショットでは別のサンプルが使われています。結果は同梱のレコードに基づくものになります。

#### JSON とドキュメント

JSON はオブジェクト、配列、プリミティブ値を表します。 `PersonsData.json` ファイルには、上で使用した 6 つのオブジェクトが含まれています。インポート前に、一意の文字列 ID とパーティションキーを確認してください。JSON レスポンスが自動的に有効なデータベースアイテムになるわけではありません。

API の JSON レスポンスをデータベースアイテムにするには、事前の準備が必要な場合があります。形式、識別子、パーティションキー、予約フィールドを確認してください。以下の歴史的な例は、Microsoft の Twitter アカウントから取得し、ドキュメントとして保存した 1 件のツイートを表しています。

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

このドキュメントで注目するフィールドは次のとおりです。 `created_at`, `id`と `text`.

これは **2021 年の歴史的な Twitter スナップショット**, であり、現在の X/Twitter API を呼び出す手順ではありません。API アカウントは不要です。同梱のツイートオブジェクトをインポートするときは、文字列の `id`, `text` と `created_at`を保持し、Cosmos が生成する `_rid`, `_self`, `_etag`, `_attachments` と `_ts` のフィールドは省略します。エミュレーターが独自のメタデータを生成します。

## 🚀 チャレンジ


次のファイルにある過去の 10 件のレコードを `TwitterData.json` 別のコンテナーに使用します。

1. JSON ファイルの作業用コピーを別に作成します。各オブジェクトについて、 `id`, `text` と `created_at`を保持し、上記の Cosmos 生成フィールドを削除します。
1. 「 **New Container**, 」を選択し、既存の `SampleDB` データベースを選んで、コンテナーに名前を付けます `Tweets`.
1. パーティションキーを `/id`に設定します。使用しているのが <strong>ローカルエミュレーター</strong>, であり、課金対象の Azure アカウントではないことを確認してください。
1. を開き、 `Tweets` で **Upload Item** を使って、整理したコピーをインポートします。使用中のエミュレーターの種類で一括アップロードが使えない場合は、 **New Item** をオブジェクトごとに使用します。
1. を実行し、 `SELECT * FROM c` を確認して、 **10 個の個別アイテム**, それぞれに元の一意な文字列が含まれていることを確かめます `id`。外側の配列を 1 つのアイテムとして保存しないでください。

いくつかの select クエリを実行し、text フィールドに Microsoft を含むドキュメントを探してみましょう。ヒント： [LIKE キーワード](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

参照クエリ： `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`。ここに示した大文字小文字を区別して一致させてください。同梱のツイートオブジェクト 10 件のうち 6 件に `Microsoft`が含まれます。エミュレーターを利用できない場合も、JSON を確認して同等の Python フィルターを適用し、データを (`'Microsoft' in item['text']`) 理解することはできますが、これは **Cosmos クエリの実行を検証するものでは** ありません。

### オプションの実行時検証

メンテナー用ヘルパーは、すでに起動している [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) NoSQL **エンドポイントに対してインポートとクエリを実行します。エミュレーターモードでは、一意の名前を持つ検証用データベースを作成し、** パーティションキーとドキュメントの往復処理を確認した後、そのデータベースだけを削除します。また、重複アイテムが HTTP 409 で、不正なクエリが HTTP 400 で拒否されることを確認します。エミュレーターのインストール、Azure アカウントのプロビジョニング、Data Explorer UI の検証は行いません。 `/id` リポジトリのルートから、分離された環境にオプションの依存関係をインストールします。

実行する前に、

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

を環境経由で非公開に渡し、 `COSMOS_KEY` をエミュレーターの HTTPS エンドポイントに設定します `COSMOS_ENDPOINT` （既定値は (です `https://localhost:8081/`)）。公式の証明書インポート手順に従ってください。 `COSMOS_CA_BUNDLE` には信頼された PEM 証明書バンドルを指定できます。TLS 検証を無効にしたり、キーをコミットしたりしないでください。想定される件数は、 **人物 6 件、40 歳未満 4 件、ツイート 10 件、大文字小文字を区別した Microsoft の一致 6 件**. です。依存関係や設定が不足している場合、チェックは合格ではなくブロックとして報告されます。

クラウドテストは、明示的に許可されたメンテナー向けの別個の手順であり、 **キーを使用しない Microsoft Entra 認証**, ではなく `COSMOS_KEY`。認可されたメンテナーは、まず専用の `dsbeg-validate-*` NoSQL アカウント、 `dsbeg-validation-*` データベース、および空の `Persons`/`Tweets` パーティション キーを持つコンテナーを `/id` Azure の管理 API を通じて準備します。Entra のデータ プレーン権限は、データベースやコンテナーの作成に必要な管理権限の代わりにはなりません。組み込みの Data Contributor ロールを専用データベースに限定し、 [Cosmos DB ネイティブのデータ プレーン ロールに関するガイダンス](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)を使用してください。

サインインしている CLI の ID とサブスクリプションを確認した後、エンドポイントを非公開で指定して、次を実行します。

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

このモードでは、ヘルパーはデータのインポートとクエリのみを行い、準備済みのデータベースを作成も削除もしません。リソース所有者は専用アカウント/のリソース グループを `finally` クリーンアップ手順で削除し、検証が失敗した場合も含めて、リソースが存在しないことを個別に確認する必要があります。API の成功レポートは、クリーンアップが実行されたことを証明するものではありません。この確認のためにサブスクリプション全体にわたる権限を決して付与しないでください。

クラウドテストでは料金が発生する場合があり、その結果はローカル エミュレーターやその UI が動作する証明にはなりません。通常のプルリクエストでは、クラウドリソースをプロビジョニングしたり、Azure 資格情報を受け取ったりしてはなりません。標準ライブラリのフィクスチャと分離テストを `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## 復習と自主学習

- このスプレッドシートには、このレッスンでは扱わない追加の書式設定や機能がいくつかあります。Microsoft には、 [豊富なドキュメントと動画のライブラリ](https://support.microsoft.com/excel) があり、Excel についてさらに学びたい場合に役立ちます。

- このアーキテクチャに関するドキュメントでは、さまざまな種類の非リレーショナルデータの特性を詳しく説明しています。 [非リレーショナルデータと NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB はクラウドベースの非リレーショナルデータベースで、このレッスンで紹介したさまざまな種類の NoSQL データも格納できます。これらの種類については、次の [Cosmos DB Microsoft Learn モジュール](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## 課題

[ソーダの利益](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->