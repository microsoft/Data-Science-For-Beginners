# 現実世界のデータサイエンス

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               現実世界のデータサイエンス - _スケッチノート by [@nitya](https://twitter.com/nitya)_               |

学習の旅もいよいよ終盤です！

データサイエンスと倫理の定義から始まり、データ分析と可視化のためのさまざまなツールや技術を探り、データサイエンスのライフサイクルをレビューし、クラウドコンピューティングサービスを使ったデータサイエンスワークフローのスケーリングと自動化について学びました。そこで、次の疑問が湧くかもしれません: _「これらの学びを現実世界の文脈にどう結びつけるのか？」_

このレッスンでは、業界におけるデータサイエンスの現実世界での応用を探り、研究、デジタル人文学、持続可能性の具体的な例を掘り下げます。また、学生プロジェクトの機会を紹介し、学習の旅を続けるための役立つリソースで締めくくります。

## 講義前クイズ

## [講義前クイズ](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## データサイエンス + 業界

AIの民主化のおかげで、開発者はAI駆動の意思決定やデータ駆動の洞察をユーザー体験や開発ワークフローに設計・統合することが以前よりも容易になっています。以下は、業界全体でデータサイエンスが「応用」されているいくつかの例です:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) は検索語とインフルエンザの傾向を関連付けるためにデータサイエンスを使用しました。このアプローチには欠点がありましたが、データ駆動型の医療予測の可能性（および課題）についての認識を高めました。

 * [UPSのルート予測](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) - UPSがデータサイエンスと機械学習を使用して、天候条件、交通パターン、配達期限などを考慮した最適な配達ルートを予測する方法を説明しています。

 * [NYCタクシーのルート可視化](http://chriswhong.github.io/nyctaxi/) - [情報公開法](https://chriswhong.com/open-data/foil_nyc_taxi/)を使用して収集されたデータを使用して、NYCタクシーの日常を可視化し、忙しい都市をどのように移動するか、稼ぐ金額、各24時間の旅行時間を理解するのに役立ちました。

 * [Uber Data Science Workbench](https://eng.uber.com/dsw/) - 毎日数百万件のUberの乗車データ（ピックアップ＆ドロップオフの場所、旅行時間、好まれるルートなど）を使用して、価格設定、安全性、不正検出、ナビゲーションの意思決定を支援するデータ分析ツールを構築しています。

 * [スポーツ分析](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) - _予測分析_（チームや選手の分析 - [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) を想像してください - およびファン管理）と _データ可視化_（チーム＆ファンダッシュボード、ゲームなど）に焦点を当て、才能のスカウト、スポーツギャンブル、在庫/会場管理などの応用があります。

 * [銀行業界におけるデータサイエンス](https://data-flair.training/blogs/data-science-in-banking/) - リスクモデリングや不正検出から顧客セグメンテーション、リアルタイム予測、レコメンダーシステムまで、金融業界におけるデータサイエンスの価値を強調しています。予測分析は、[信用スコア](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit) のような重要な指標を推進します。

 * [医療におけるデータサイエンス](https://data-flair.training/blogs/data-science-in-healthcare/) - 医療画像（例: MRI、X線、CTスキャン）、ゲノミクス（DNAシーケンシング）、薬剤開発（リスク評価、成功予測）、予測分析（患者ケア＆供給物流）、疾病追跡＆予防などの応用を強調しています。

![現実世界におけるデータサイエンスの応用](../../../../translated_images/ja/data-science-applications.4e5019cd8790ebac.webp) 画像提供: [Data Flair: 6 Amazing Data Science Applications ](https://data-flair.training/blogs/data-science-applications/)

この図は、データサイエンス技術を応用する他の分野と例を示しています。他の応用を探りたいですか？以下の [レビュー＆自己学習](../../../../6-Data-Science-In-Wild/20-Real-World-Examples) セクションをチェックしてください。

## データサイエンス + 研究

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              データサイエンス＆研究 - _スケッチノート by [@nitya](https://twitter.com/nitya)_              |

現実世界の応用はしばしば業界の大規模なユースケースに焦点を当てますが、_研究_ の応用とプロジェクトは以下の2つの観点から有益です:

* _イノベーションの機会_ - 次世代アプリケーションのための高度な概念の迅速なプロトタイピングとユーザー体験のテストを探る。
* _展開の課題_ - 現実世界の文脈でデータサイエンス技術の潜在的な害や意図しない結果を調査する。

学生にとって、これらの研究プロジェクトは学習と協力の機会を提供し、トピックの理解を深め、関連する分野で活動する人々やチームとの認識と関与を広げることができます。では、研究プロジェクトはどのようなものか、そしてそれがどのように影響を与えることができるのかを見てみましょう。

一例として、Joy Buolamwini（MIT Media Labs）による [MIT Gender Shades Study](http://gendershades.org/overview.html) を見てみましょう。この研究は、Timnit Gebru（当時Microsoft Research所属）との共著による[代表的な研究論文](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf)を伴っています。この研究は以下に焦点を当てています:

 * **何を:** 研究プロジェクトの目的は、_性別や肌の色に基づく自動顔分析アルゴリズムとデータセットに存在するバイアスを評価する_ ことでした。
 * **なぜ:** 顔分析は、法執行機関、空港のセキュリティ、採用システムなどの分野で使用されており、不正確な分類（例: バイアスによる）が影響を受ける個人やグループに経済的および社会的な害を引き起こす可能性があります。バイアスを理解し、それを排除または軽減することは、公平な使用の鍵です。
 * **どのように:** 研究者は、既存のベンチマークが主に肌の色が明るい被験者を使用していることを認識し、性別と肌の色でよりバランスの取れた新しいデータセット（1000以上の画像）を作成しました。このデータセットを使用して、Microsoft、IBM、Face++の3つの性別分類製品の精度を評価しました。

結果は、全体的な分類精度は良好であるものの、さまざまなサブグループ間でエラー率に顕著な差があることを示しました。特に、**性別誤認**が女性や肌の色が濃い人々で高く、バイアスを示唆していました。

**主な成果:** データサイエンスには、より_代表的なデータセット_（バランスの取れたサブグループ）と、より_包括的なチーム_（多様な背景）が必要であり、AIソリューションでのバイアスを早期に認識し排除または軽減することが重要であるという認識を高めました。このような研究努力は、多くの組織がAI製品とプロセスの公平性を向上させるための_責任あるAI_ の原則と実践を定義する上で重要です。

**Microsoftの関連研究努力について学びたいですか？**

* [Microsoft Research Projects](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) の人工知能に関するプロジェクトをチェックしてください。
* [Microsoft Research Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/) の学生プロジェクトを探ってみてください。
* [Fairlearn](https://fairlearn.org/) プロジェクトと [Responsible AI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) イニシアチブをチェックしてください。

## データサイエンス + 人文学

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              データサイエンス＆デジタル人文学 - _スケッチノート by [@nitya](https://twitter.com/nitya)_              |

デジタル人文学は、「計算方法と人文学的探求を組み合わせた実践とアプローチの集合」として[定義されています](https://digitalhumanities.stanford.edu/about-dh-stanford)。[スタンフォードのプロジェクト](https://digitalhumanities.stanford.edu/projects) では、_「歴史の再起動」_ や _「詩的思考」_ などが、[デジタル人文学とデータサイエンス](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) の関連性を示しており、ネットワーク分析、情報可視化、空間およびテキスト分析などの技術が、歴史的および文学的データセットを再検討し、新たな洞察と視点を導き出すのに役立つことを強調しています。

*この分野でプロジェクトを探求し拡張したいですか？*

ぜひご覧ください： [「エミリー・ディキンソンと気分の韻律」](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671)の歴史をたどる解説を手がけた [Jen Looper](https://twitter.com/jenlooper)です。これは、テキスト分析が、季節の異なる詩に関連付けられた感情スコアに違いがあるかどうかなど、よく知られた詩について新たな問いを立てるのにどう役立つかを探ります。感情スコアは、モデルによるテキストの解釈を表すものであり、作者の精神状態を確定したり、季節が語調の変化を引き起こしたことを示したりするものではありません。

古いサービス設定を現在のデプロイ手順として扱うのではなく、このウォークスルーを使って、これらのライフサイクル段階について説明してください。

 * [`データ取得`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) - 分析のための関連データセットを収集します。API（例: [Poetry DB API](https://poetrydb.org/index.html)）を使用するか、ウェブページ（例: [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)）をスクレイピングするツール（例: [Scrapy](https://scrapy.org/)）を使用するオプションがあります。
 * [`データクリーニング`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) - テキストをフォーマット、整理、簡素化する方法を基本ツール（Visual Studio CodeやMicrosoft Excelなど）を使用して説明します。
 * [`データ分析`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) - データセットを「ノートブック」にインポートし、Pythonパッケージ（pandas、numpy、matplotlibなど）を使用してデータを整理し可視化する方法を説明します。
 * [`感情分析`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) - 歴史的なテキスト分析の統合を示しています。その出力を詩の人間による読み解きと比較し、比喩表現、歴史的背景、選択バイアスが解釈にどのような影響を与えるかを考察してください。

Azure Language の感情分析と意見マイニングは [2029 年 3 月 31 日に廃止予定です](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview)。サービスのガイダンスでは、新しいプロジェクトに Microsoft Foundry を使用するよう案内しています。別のトピックについて任意で学ぶには、次を参照してください [生成 AI 入門](https://github.com/microsoft/generative-ai-for-beginners)；このコースのクラウドに関するレッスンでは、引き続き従来型の Azure Machine Learning を使用します。

これまでのレッスンで学んだローカルでの分析・可視化手法を使って、テキストのパターンを比較し、不確実性を記録し、別の問いを提案してください。このディスカッションでは、クラウドへのデプロイは必要ありません。

> [デジタル人文学ツールキット](https://github.com/Digital-Humanities-Toolkit) のいくつかのツールを使用して、これらの探求の道を追求することができます。

## データサイエンス + 持続可能性

この課題では、ライフサイクルと可視化に関する学びを活用して評価するのは
公開地理空間の事例です。範囲を限定したクエリを記録し、可視化を
解釈してその限界を説明します。ブラウザーがあれば十分です。この課題では
公開サービスを利用できない場合に備えて、オフラインでの批評も用意されています。

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ja/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              データサイエンス＆持続可能性 - _スケッチノート by [@nitya](https://twitter.com/nitya)_              |

[2030年持続可能な開発のためのアジェンダ](https://sdgs.un.org/2030agenda) - 2015年にすべての国連加盟国によって採択されたこのアジェンダは、気候変動の影響から地球を保護することに焦点を当てた目標を含む17の目標を特定しています。[Microsoft Sustainability](https://www.microsoft.com/en-us/sustainability) イニシアチブは、2030年までに炭素負債、水のポジティブ化、廃棄物ゼロ、生物多様性の4つの目標に焦点を当て、技術ソリューションがより持続可能な未来を支援し構築する方法を探ることでこれらの目標をサポートしています。

これらの課題に取り組むには、規模とエビデンスについて慎重に選択する必要があります。
まずは公開されている [Planetary Computer Catalog](https://planetarycomputer.microsoft.com/catalog)
と [Explorer](https://planetarycomputer.microsoft.com/explore)ではなく、有料のコンピューティング
環境です。 [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
を使うと、場所と日付でメタデータを検索できます。STACはSpatioTemporal Asset
Catalogの略で、地理空間観測データがいつどこに存在するかを記述する標準的な方法です。

範囲を限定した例として、
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
シアトル周辺の小さな地域と2023年7月の日付範囲を選び、1つの
シーンをレンダリングします。コレクションを記録し/アイテム ID、地域、日付、バンド、レンダリング設定。
雲量、センサーの解像度、季節、選択した色スケールは、いずれも推測できる内容に影響する可能性があります。
1枚の画像だけでは、気候の傾向を立証することはできません。

この [課題](assignment.md) には、公開の1件のメタデータクエリと
ローカルのイラストによる代替手段が含まれています。いずれも Azure サブスクリプションや Hub
アカウントは必要ありません。各コレクションのライセンスと提供元のクレジット表記を確認してから
アセットをコピーしてください。公開アクセス可能だからといって、すべてのデータセットで再利用条件が同じとは限りません。
大容量のラスター画像のダウンロード、処理、データ転送には、引き続き費用がかかる場合があります。

2026年12月11日、公開カタログAPIは、範囲を限定した例の
メタデータを返し、その `rendered_preview` PNGが取得され、目視で確認された。
これは、1シーンの公開API/プレビュー経路を確認したものであり、すべてのコレクションや
対話型Explorer UIを確認したものではない。カタログ/ExplorerのページはJavaScriptアプリケーションのシェルを返した
だけであり、それだけでブラウザー操作を検証するわけでは <strong>ない</strong> 。なお、
[Planetary Computer Hubは2024年6月6日に終了しました](https://github.com/microsoft/PlanetaryComputer/discussions/347);
終了告知では、このホスト型コンピューティングサービスと公開
データおよびAPIを区別している。このレッスンを学ぶうえで、過去のHubの手順は前提条件ではない。

データ可視化を活用して、気候変動や森林破壊などの分野における関連する洞察を明らかにしたり、強調したりする方法を考えてみてください。また、洞察を活用して、より持続可能な生活を促す行動変化を動機付ける新しいユーザー体験を創造する方法についても考えてみましょう。

## データサイエンス + 学生

私たちは、業界や研究における実世界の応用について話し、デジタル人文学や持続可能性におけるデータサイエンスの応用例を探りました。それでは、データサイエンス初心者としてスキルを磨き、専門知識を共有するにはどうすればよいでしょうか？

以下は、学生向けデータサイエンスプロジェクトの例です。ぜひ参考にしてください。

 * [MSR Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects)では、GitHubの[プロジェクト](https://github.com/msr-ds3)を通じて以下のようなトピックを探求しています：
    - [警察の武力行使における人種的偏見](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [Github](https://github.com/msr-ds3/stop-question-frisk)
    - [NYC地下鉄システムの信頼性](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [Github](https://github.com/msr-ds3/nyctransit)
 * [物質文化のデジタル化：Sirkapにおける社会経済的分布の探求](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc) - [Ornella Altunyan](https://twitter.com/ornelladotcom)とClaremontのチームによるプロジェクトで、[ArcGIS StoryMaps](https://storymaps.arcgis.com/)を使用しています。

## 🚀 チャレンジ

初心者向けのデータサイエンスプロジェクトを推奨する記事を探してみましょう。例えば、[これらの50のトピック](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/)や[これらの21のプロジェクトアイデア](https://www.intellspot.com/data-science-project-ideas)、または[ソースコード付きの16のプロジェクト](https://data-flair.training/blogs/data-science-project-ideas/)などを分解してリミックスしてみてください。そして、学習の旅についてブログを書き、洞察を私たちと共有することを忘れないでください。

## 講義後のクイズ

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## レビューと自己学習

さらにユースケースを探求したいですか？以下の記事をご覧ください：
 * [17のデータサイエンスの応用例](https://builtin.com/data-science/data-science-applications-examples) - 2021年7月
 * [実世界における11の驚くべきデータサイエンスの応用例](https://myblindbird.com/data-science-applications-real-world/) - 2021年5月
 * [実世界におけるデータサイエンス](https://towardsdatascience.com/data-science-in-the-real-world/home) - 記事コレクション
 * [12の実世界のデータサイエンス応用例](https://www.scaler.com/blog/data-science-applications/) - 2024年5月
 * データサイエンスの応用例：[教育](https://data-flair.training/blogs/data-science-in-education/)、[農業](https://data-flair.training/blogs/data-science-in-agriculture/)、[金融](https://data-flair.training/blogs/data-science-in-finance/)、[映画](https://data-flair.training/blogs/data-science-at-movies/)、[医療](https://onlinedegrees.sandiego.edu/data-science-health-care/)など。

## 課題

[Planetary Computerデータセットを探索する](assignment.md)

---

**免責事項**:  
この文書はAI翻訳サービス[Co-op Translator](https://github.com/Azure/co-op-translator)を使用して翻訳されています。正確性を追求しておりますが、自動翻訳には誤りや不正確な部分が含まれる可能性があります。元の言語で記載された文書が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。この翻訳の使用に起因する誤解や誤解釈について、当社は責任を負いません。
