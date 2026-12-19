# تصورات کو بصری شکل دینا

![لیونڈر کے پھول پر بیٹھی ایک شہد کی مکھی](../../../translated_images/ur/bee.0aa1d91132b12e3a.webp)
> تصویر از <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> پر <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


ڈیٹا کو بصری شکل دینا ڈیٹا سائنس دان کے اہم ترین کاموں میں سے ایک ہے۔ تصاویر ہزار الفاظ کے برابر ہوتی ہیں، اور ڈیٹا کی بصری نمائندگی آپ کو اپنے ڈیٹا میں کئی طرح کی دلچسپ چیزوں کی شناخت میں مدد دے سکتی ہے، مثلاً اچانک اضافے، غیر معمولی اقدار، گروہ بندی، رجحانات اور بہت کچھ۔ یہ چیزیں آپ کو اس کہانی کو سمجھنے میں مدد دے سکتی ہیں جو آپ کا ڈیٹا بیان کرنے کی کوشش کر رہا ہے۔

ان پانچ اسباق میں، آپ فطرت سے حاصل کردہ ڈیٹا کا جائزہ لیں گے اور مختلف تکنیکوں کے ذریعے دلچسپ اور خوب صورت بصری نمائندگیاں بنائیں گے۔

نوٹ بکس کھولنے سے پہلے [مشترکہ Python ماحول](../INSTALLATION.md) نوٹ بکس کھولنے سے پہلے (pandas، NumPy، Matplotlib، Seaborn اور PyWaffle)۔ ہر نوٹ بک کو اس کی اپنی ڈائریکٹری کو ورکنگ ڈائریکٹری بنا کر چلائیں: سبق کی README مثالوں میں `../../data`استعمال ہوتا ہے، جبکہ `solution` میں موجود حوالہ جاتی نوٹ بکس `../../../data`استعمال کرتے ہیں۔ صرف عنوانات والی ابتدائی نوٹ بکس جان بوجھ کر تجزیہ آپ کے لیے چھوڑتی ہیں۔ R پیکیجز، ورکنگ ڈائریکٹریز اور عمل درآمد کی جانچ کے لیے [R سیٹ اپ گائیڈ](R/README.md).

ریپوزٹری کی جڑ سے توجہ مرکوز Python جانچیں `python -m unittest discover -s 3-Data-Visualization/tests -v`کے ساتھ چلائیں۔ یہ چار حوالہ جاتی نوٹ بکس، correlation نوٹ بک اور انگریزی Python اسباق میں موجود کوڈ بلاکس چلاتی ہیں، رینڈر کیے گئے پلاٹس کو نظرانداز کی گئی `artifacts`ڈائریکٹری میں محفوظ کرتی ہیں اور عددی نتائج کی جانچ کرتی ہیں۔ کلاسیکی پیش گوئی کی مزید مشق کے لیے، Microsoft کا [ابتدائی افراد کے لیے مشین لرننگ](https://github.com/microsoft/ML-For-Beginners) ڈیٹا کی کھوج کی ان مہارتوں کو آگے بڑھاتا ہے۔

| موضوع نمبر | موضوع | منسلک سبق | مصنف |
| :-----------: | :--: | :-----------: | :----: |
| 1. | مقداروں کو بصری شکل دینا | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | تقسیم کو بصری شکل دینا | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | تناسب کو بصری شکل دینا | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | تعلقات کو بصری شکل دینا | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | بامعنی بصری نمائندگیاں بنانا | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## اعترافات

بصری نمائندگی کے یہ اسباق 🌸 کے ساتھ تحریر کیے گئے [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) اور [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 امریکی شہد کی پیداوار کا ڈیٹا Jessica Li کے منصوبے سے لیا گیا ہے، جو [Kaggle](https://www.kaggle.com/jessicali9530/honey-production)پر موجود ہے۔ یہ [ڈیٹا](https://usda.library.cornell.edu/concern/publications/rn301137d) سے اخذ کیا گیا ہے [ریاستہائے متحدہ کا محکمۂ زراعت](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus/اور Lepiota مشروم کا ڈیٹا لیا گیا ہے [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)سے، جس پر Hatteras Dunton نے نظرِ ثانی کی۔ یہ گل دار کھمبیوں کی 23 انواع سے مطابقت رکھنے والے فرضی نمونوں کی وضاحت کرتا ہے، جس کی بنیاد *آڈوبون سوسائٹی کی شمالی امریکہ کے مشروم سے متعلق فیلڈ گائیڈ* (1981)پر ہے۔ اصل ڈیٹاسیٹ 1987 میں UCI Machine Learning Repository کو عطیہ کیا گیا تھا۔ یہ تجزیے کی مشق ہے، کھانے کے قابل مشروم کی شناخت کرنے کی رہنمائی نہیں۔

🦆 Minnesota کے پرندوں کا ڈیٹا لیا گیا ہے [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) سے، جہاں اسے حاصل کیا گیا [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) سے Hannah Collins نے۔

یہ تمام ڈیٹاسیٹس اس لائسنس کے تحت ہیں [CC0: کریئیٹو کامنز](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->