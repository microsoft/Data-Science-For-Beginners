# クイズ

これらのクイズは、次のデータサイエンスカリキュラムの講義前後に使用するクイズです： https://aka.ms/datascience-beginners
## 翻訳済みクイズセットの追加

対応するクイズの構造を作成して、クイズの翻訳を追加します。作成先のフォルダー： `assets/translations` 。正規のクイズの保存先： `assets/translations/en`。クイズはいくつかのグループに分かれています。番号が適切なクイズセクションに対応するようにしてください。このカリキュラムには全部で40のクイズがあり、番号は0から始まります。

翻訳を編集したら、翻訳フォルダー内のindex.jsファイルを編集し、次の規則に従ってすべてのファイルをインポートします： `en`.

次のファイル： `index.js` 。その保存先： `assets/translations` 。このファイルを編集して、新しく翻訳したファイルをインポートします。

次に、このアプリのドロップダウンを編集して言語を追加します。対象： `App.vue` 。言語のローカライズされた略称を、その言語のフォルダー名と一致させてください。

最後に、翻訳済みのレッスンにクイズへのリンクがある場合は、すべて編集して、このローカライズをクエリパラメーターとして追加します。 `?loc=fr` などです。



## プロジェクトのセットアップ

Node.js 22.13.0以上 (22.x), 24+ (24.x)、または26以上とnpmを使用してください。
次の場所からこれらのコマンドを実行します： `quiz-app`:

```sh
npm ci
```

### 開発用にコンパイルし、ホットリロードする

```
npm run serve
```

### 本番用にコンパイルし、最小化する

```
npm run build
```

### ファイルをlintで検査する

```sh
npm run lint
```

自動修正するには、次を実行します： `npm run lint -- --fix`.

### リグレッションテストを実行する

```sh
npm test
npm audit
```

テストでは、クイズのルーティング、ロケール選択、回答のフィードバック、完了処理を検証します。

### 設定のカスタマイズ

このアプリはVue 3、Vue Router 4、vue-i18n 11、Viteを使用しています。次の資料を参照してください：
[Vite設定リファレンス](https://vite.dev/config/)。Vue CLIとBabelは
不要になりました。クイズデータは引き続き次の場所にあり `src/assets/translations`、vue-i18nのメッセージテンプレートとしてコンパイルされず、
プレーンテキストとして表示されます。

デフォルトの公開ベースパス： `/`。サブパスにデプロイする場合は、次を実行します：
`npm run build -- --base=/quizzes/` (または `npm run serve -- --base=/quizzes/`
をローカル開発用に使用します)。ルーターの履歴とアセットのURLには同じベースパスが使用されます。
次のような履歴ルート： `index.html` に対して次のファイルを返すよう、ホストを設定します： `/quiz/0`;
サブパスにデプロイする場合は、このフォールバックの範囲もサブパスに限定してください。
既存の `public/routes.json` とfaviconは、次の場所に `dist` 変更されずにコピーされます。
デプロイするのは次のディレクトリです： `dist`。ソースフォルダーではありません。追跡対象の `dist` ファイルは次のコマンドで再生成されます：
。 `npm run build`依存関係やソースを変更した後は再ビルドしてください。

`?loc=en`, `?loc=es`、および既存の部分的な `?loc=fr` 翻訳は引き続き
サポートされます。不明なロケールパラメーターや重複したロケールパラメーターが指定された場合は、英語にフォールバックします。
ホームとクイズのリンクでは、選択したロケールが維持されます。

謝辞：このクイズアプリのオリジナル版に感謝します： https://github.com/arpan45/simple-quiz-vue

## Azureへのデプロイ

以下は、作業を始めるための手順です。

1. GitHubリポジトリをフォークする
静的WebアプリのコードがGitHubリポジトリにあることを確認してください。このリポジトリをフォークします。

2. Azure Static Web Appを作成する
- 次のアカウントを作成します： [Azureアカウント](http://azure.microsoft.com)
- 次のポータルに移動します： [Azureポータル](https://portal.azure.com) 
- 「リソースの作成」をクリックし、「Static Web App」を検索します。
- 「作成」をクリックします。

3. Static Web Appを設定する
- 基本：サブスクリプション：Azureサブスクリプションを選択します。
- リソースグループ：新しいリソースグループを作成するか、既存のものを使用します。
- 名前：静的Webアプリの名前を入力します。
- リージョン：ユーザーに最も近いリージョンを選択します。

- #### デプロイの詳細：
- ソース：「GitHub」を選択します。
- GitHubアカウント：AzureによるGitHubアカウントへのアクセスを許可します。
- 組織：GitHubの組織を選択します。
- リポジトリ：静的Webアプリを含むリポジトリを選択します。
- ブランチ：デプロイ元のブランチを選択します。

- #### ビルドの詳細：
- ビルドプリセット：アプリの構築に使用したフレームワークを選択します (例：React、Angular、Vueなど).
- アプリの場所：アプリのコードを含むフォルダーを指定します (例： / ルートにある場合).
- APIの場所：APIがある場合は、その場所を指定します (任意).
- 出力場所：ビルド出力が生成されるフォルダーを指定します (例：buildまたはdist).

4. 確認して作成する
設定を確認し、「作成」をクリックします。Azureが必要なリソースをセットアップし、リポジトリにGitHub Actionsワークフローを作成します。

5. GitHub Actionsワークフロー
Azureは、リポジトリ内にGitHub Actionsワークフローファイルを自動的に作成します (.github/workflows/azure-static-web-apps-<name>.yml)。このワークフローがビルドとデプロイの処理を行います。

6. デプロイを監視する
GitHubリポジトリの「Actions」タブに移動します。
ワークフローが実行されていることを確認できます。このワークフローは静的Webアプリをビルドし、Azureにデプロイします。
ワークフローが完了すると、提供されたAzureのURLでアプリが公開されます。

### ワークフローファイルの例

GitHub Actionsワークフローファイルの例を以下に示します：
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### その他のリソース
- [Azure Static Web Appsドキュメント](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actionsドキュメント](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->