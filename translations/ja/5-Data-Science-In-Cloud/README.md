# クラウドでのデータサイエンス

![クラウドの画像](../../../translated_images/ja/cloud-picture.f5526de3c6c6387b.webp)

> 写真提供： [Jelleke Vanooteghem](https://unsplash.com/@ilumire) （出典： [Unsplash）](https://unsplash.com/s/photos/cloud?orientation=landscape)

データやトレーニングのワークロードがノートパソコンの処理能力を超えたとき、クラウドリソースが役立ちます。
この3つのレッスンでは、まずクラウドを紹介し、その後、古典的な表形式データの
分類を Azure Machine Learning Studio と、サポートされている Python SDK
v2 (`azure-ai-ml`)を用いて学びます。歴史的な心不全データセットには、 **死亡を
心不全患者の追跡期間中に記録したものであり、**, 心臓発作や心不全の発症を
記録したものではありません。これは臨床意思決定ツールではなく、教育用の例です。

どちらの方法もデータ/スキーマの契約と、任意のマネージド HTTPS デプロイを共有します。
ローカルでの準備と SDK オブジェクトの確認には Azure アカウントは不要です。実際のトレーニング
とデプロイには、明示的なワークスペース、権限、クォータ、予算の
承認が必要ですが、これらは <strong>まだ</strong> オフラインチェックでは検証されていません。

![プロジェクトのスキーマ](../../../translated_images/ja/project-schema.420e56d495624541.webp)

## トピック

1. [データサイエンスにクラウドを使う理由](17-Introduction/README.md)
2. [クラウドでのデータサイエンス：「ローコード/／ノーコード」方式 ](18-Low-Code/README.md)
3. [クラウドでのデータサイエンス：「Azure ML SDK」方式 ](19-Azure/README.md)

## 任意の追加学習

Microsoft の [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
では、生成 AI アプリケーションの構築について学べます。これは独立した任意の学習
パスであり、このモジュールの古典的な表形式データの機械学習を学ぶための
Azure Machine Learning Studio および SDK v2 による学習の前提条件でも、代替でもありません。

## クレジット

これらのレッスンは ☁️ と 💕 を込めて、 [Maud Levy](https://twitter.com/maudstweets) と [Tiffany Souterre](https://twitter.com/TiffanySouterre)

クラウドの例では、 [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
（ライセンス： [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
レッスン19では、両方のクラウドレッスンで使用する正確なソースファイルとチェックサムを示します。データセットには、
次のものもあります： [Larxel が共有した Kaggle ミラー](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
ミラーのデータを、チェック済みのソースのデータの代わりに黙って使用しないでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->