# 空港データの表示

次の [データベース](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) SQLite上に構築された [SQLite](https://sqlite.org/index.html) が提供されています。空港に関する情報が含まれており、スキーマを以下に示します。 [SQLite拡張機能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) を [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) で使用して、さまざまな都市の空港情報を表示します。

## 手順

課題を始めるには、いくつかの準備が必要です。ツールをインストールし、サンプルデータベースをダウンロードします。

### システムのセットアップ

Visual Studio CodeとSQLite拡張機能を使って、データベースを操作できます。

1. にアクセスし、 [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) の手順に従ってVisual Studio Codeをインストールします
1. をインストールします。 [SQLite拡張機能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplaceページの指示に従って拡張機能を設定してください

### データベースをダウンロードして開く

次に、データベースをダウンロードして開きます。

1. をダウンロードし、 [GitHubからデータベースファイル](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ディレクトリに保存します
1. Visual Studio Codeを開きます
1. を選択して、SQLite拡張機能でデータベースを開きます **Ctl-Shift-P** (または **Cmd-Shift-P** （Macの場合）) と入力します `SQLite: Open database`
1. を選択します <strong>ファイルからデータベースを選択</strong> を選んで、以前ダウンロードした **airports.db** ファイルを開きます
1. データベースを開いても (画面には変化が表示されません)。クエリウィンドウを新しく作成するには、 **Ctl-Shift-P** (または **Cmd-Shift-P** （Macの場合）) と入力します `SQLite: New query`

開いたら、新しいクエリウィンドウでデータベースに対してSQL文を実行できます。コマンド **Ctl-Shift-Q** (または **Cmd-Shift-Q** （Macの場合）) を使って、データベースに対するクエリを実行できます。

> [!NOTE] 
> SQLite拡張機能の詳細については、 [ドキュメント](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## データベースのスキーマ

データベースのスキーマとは、テーブルの設計と構造のことです。 **airports** データベースには、次の2つのテーブルがあります。 `cities`には英国とアイルランドの都市一覧が格納されており、 `airports`にはすべての空港の一覧が格納されています。都市によっては複数の空港があるため、情報を保存するために2つのテーブルが作成されています。この演習では、結合を使ってさまざまな都市の情報を表示します。

| 都市           |
| ---------------- |
| id (PK、整数) |
| city (テキスト)      |
| country (テキスト)   |

| 空港                         |
| -------------------------------- |
| id (PK、整数)                 |
| name (テキスト)                      |
| code (テキスト)                      |
| city_id (のidを参照する外部キー **Cities**) |

## 課題

次の情報を返すクエリを作成してください。

1. すべての都市名を `Cities` テーブルから
1. アイルランドのすべての都市を `Cities` テーブルから
1. 空港名とその都市名および国名
1. 英国ロンドンにあるすべての空港

## 評価基準

| 優秀 | 十分 | 要改善 |
| --------- | -------- | ----------------- |
| 実行可能な読み取り専用クエリが4つあり、要求された列と正しい行を返し、一致しない空港について説明している | 少なくとも3つのクエリは動作するが、結合または解釈に明確化が必要 | 正しいクエリが3つ未満、または一致するキーを使わずに結合している |

## 参考クエリと確認事項

リポジトリにはすでに `airports.db`が含まれているため、clone後のダウンロードは不要です。SQLiteに対応したエディター、またはPython標準ライブラリの `sqlite3` を使ってローカルでクエリを実行できます。件数を合わせるためにデータベースを編集しないでください。

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

同梱版では、想定される件数は **170**, **16**, **180** および **6** 行です。合計はそれぞれこの値になります。空港は181件ありますが、そのうち1件は一致する都市がなく、内部結合では除外されます。 `LEFT JOIN` と `WHERE cities.id IS NULL`を使って該当する空港を見つけてください。キーが一意でない場合は結合によって行数が増えることもあるため、テーブルの件数が同じだと思い込まず、必ずキーを確認してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->