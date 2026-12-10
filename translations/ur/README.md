# ابتدائی افراد کے لیے ڈیٹا سائنس — نصاب

[![GitHub Codespaces میں کھولیں](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=344191198)

[![GitHub لائسنس](https://img.shields.io/github/license/microsoft/Data-Science-For-Beginners.svg)](https://github.com/microsoft/Data-Science-For-Beginners/blob/master/LICENSE)
[![GitHub کے معاونین](https://img.shields.io/github/contributors/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/graphs/contributors/)
[![GitHub کے مسائل](https://img.shields.io/github/issues/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/issues/)
[![GitHub پل ریکویسٹس](https://img.shields.io/github/issues-pr/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/pulls/)
[![پل ریکویسٹس کا خیرمقدم ہے](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub کے ناظرین](https://img.shields.io/github/watchers/microsoft/Data-Science-For-Beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/Data-Science-For-Beginners/watchers/)
[![GitHub کے فورکس](https://img.shields.io/github/forks/microsoft/Data-Science-For-Beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/Data-Science-For-Beginners/network/)
[![GitHub کے ستارے](https://img.shields.io/github/stars/microsoft/Data-Science-For-Beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/Data-Science-For-Beginners/stargazers/)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry ڈویلپر فورم](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

Microsoft میں Azure Cloud Advocates کو ڈیٹا سائنس کے بارے میں 10 ہفتوں پر مشتمل، 20 اسباق کا نصاب پیش کرتے ہوئے خوشی ہو رہی ہے۔ ہر سبق میں سبق سے پہلے اور بعد کے کوئز، سبق مکمل کرنے کی تحریری ہدایات، ایک حل اور ایک اسائنمنٹ شامل ہیں۔ منصوبوں پر مبنی ہمارا تدریسی طریقۂ کار آپ کو کام بناتے ہوئے سیکھنے کا موقع دیتا ہے؛ یہ ایک ثابت شدہ طریقہ ہے جس سے نئی مہارتیں ذہن نشین ہو جاتی ہیں۔

**ہم اپنے مصنفین کے تہہ دل سے شکر گزار ہیں:** [Jasmine Greenaway](https://www.twitter.com/paladique), [Dmitry Soshnikov](http://soshnikov.com), [Nitya Narasimhan](https://twitter.com/nitya), [Jalen McGee](https://twitter.com/JalenMcG), [Jen Looper](https://twitter.com/jenlooper), [Maud Levy](https://twitter.com/maudstweets), [Tiffany Souterre](https://twitter.com/TiffanySouterre), [Christopher Harrison](https://www.twitter.com/geektrainer).

**🙏 خصوصی شکریہ 🙏 ہمارے [Microsoft Student Ambassador](https://studentambassadors.microsoft.com/) مصنفین، جائزہ کاروں اور مواد کے معاونین کا,** خصوصاً Aaryan Arora، [Aditya Garg](https://github.com/AdityaGarg00), [Alondra Sanchez](https://www.linkedin.com/in/alondra-sanchez-molina/), [Ankita Singh](https://www.linkedin.com/in/ankitasingh007), [Anupam Mishra](https://www.linkedin.com/in/anupam--mishra/), [Arpita Das](https://www.linkedin.com/in/arpitadas01/), ChhailBihari Dubey، [Dibri Nsofor](https://www.linkedin.com/in/dibrinsofor), [Dishita Bhasin](https://www.linkedin.com/in/dishita-bhasin-7065281bb), [Majd Safi](https://www.linkedin.com/in/majd-s/), [Max Blum](https://www.linkedin.com/in/max-blum-6036a1186/), [Miguel Correa](https://www.linkedin.com/in/miguelmque/), [Mohamma Iftekher (Iftu) Ebne Jalal](https://twitter.com/iftu119), [Nawrin Tabassum](https://www.linkedin.com/in/nawrin-tabassum), [Raymond Wangsa Putra](https://www.linkedin.com/in/raymond-wp/), [Rohit Yadav](https://www.linkedin.com/in/rty2423), Samridhi Sharma، [Sanya Sinha](https://www.linkedin.com/mwlite/in/sanya-sinha-13aab1200),
[Sheena Narula](https://www.linkedin.com/in/sheena-narua-n/), [Tauqeer Ahmad](https://www.linkedin.com/in/tauqeerahmad5201/), Yogendrasingh Pawar ، [Vidushi Gupta](https://www.linkedin.com/in/vidushi-gupta07/), [Jasleen Sondhi](https://www.linkedin.com/in/jasleen-sondhi/)

|![@sketchthedocs کا بنایا ہوا اسکیچ نوٹ https://sketchthedocs.dev](./sketchnotes/00-Title.png)|
|:---:|
| ابتدائی افراد کے لیے ڈیٹا سائنس — _اسکیچ نوٹ بنایا [@nitya](https://twitter.com/nitya)_ |

### 🌐 متعدد زبانوں کی معاونت

#### ترجمے ان کے زیرِ انتظام ہیں [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمی (میانمار)](../my/README.md) | [چینی (آسان کردہ)](../zh-CN/README.md) | [چینی (روایتی، ہانگ کانگ)](../zh-HK/README.md) | [چینی (روایتی، مکاؤ)](../zh-MO/README.md) | [چینی (روایتی، تائیوان)](../zh-TW/README.md) | [کروشیائی](../hr/README.md) | [چیک](../cs/README.md) | [ڈینش](../da/README.md) | [ڈچ](../nl/README.md) | [ایسٹونیائی](../et/README.md) | [فِنّش](../fi/README.md) | [فرانسیسی](../fr/README.md) | [جرمن](../de/README.md) | [یونانی](../el/README.md) | [عبرانی](../he/README.md) | [ہندی](../hi/README.md) | [ہنگیرین](../hu/README.md) | [انڈونیشیائی](../id/README.md) | [اطالوی](../it/README.md) | [جاپانی](../ja/README.md) | [کنڑ](../kn/README.md) | [خمیر](../km/README.md) | [کوریائی](../ko/README.md) | [لتھوانیائی](../lt/README.md) | [مالے](../ms/README.md) | [ملیالم](../ml/README.md) | [مراٹھی](../mr/README.md) | [نیپالی](../ne/README.md) | [نائجیرین پِجن](../pcm/README.md) | [نارویجین](../no/README.md) | [فارسی (فارسی)](../fa/README.md) | [پولش](../pl/README.md) | [پرتگالی (برازیل)](../pt-BR/README.md) | [پرتگالی (پرتگال)](../pt-PT/README.md) | [پنجابی (گورمکھی)](../pa/README.md) | [رومانیائی](../ro/README.md) | [روسی](../ru/README.md) | [سربیائی (سیرلک)](../sr/README.md) | [سلوواک](../sk/README.md) | [سلووینیائی](../sl/README.md) | [ہسپانوی](../es/README.md) | [سواحلی](../sw/README.md) | [سویڈش](../sv/README.md) | [ٹیگالوگ (فلپائنی)](../tl/README.md) | [تمل](../ta/README.md) | [تیلگو](../te/README.md) | [تھائی](../th/README.md) | [ترکی](../tr/README.md) | [یوکرینی](../uk/README.md) | [اردو](./README.md) | [ویتنامی](../vi/README.md)

> **مقامی طور پر کلون کرنے کو ترجیح دیں?**
>
> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے ترجمے شامل ہیں، جس سے ڈاؤن لوڈ کا حجم خاصا بڑھ جاتا ہے۔ ترجموں کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/Data-Science-For-Beginners.git
> cd Data-Science-For-Beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/Data-Science-For-Beginners.git
> cd Data-Science-For-Beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار تمام چیزیں مل جائیں گی اور ڈاؤن لوڈ بھی بہت تیز ہوگا۔
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**اگر آپ مزید ترجمے شامل کرنا چاہتے ہیں تو معاون زبانیں یہاں درج ہیں [یہاں](https://github.com/Azure/co-op-translator/blob/main/getting_started/supported-languages.md)**

#### ہماری کمیونٹی میں شامل ہوں 
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ہمارا Discord پر AI کے ساتھ سیکھنے کا سلسلہ جاری ہے؛ مزید جانیں اور ہمارے ساتھ یہاں شامل ہوں [AI کے ساتھ سیکھنے کا سلسلہ](https://aka.ms/learnwithai/discord) 18 سے 30 ستمبر 2025 تک۔ آپ ڈیٹا سائنس کے لیے GitHub Copilot استعمال کرنے کے مفید مشورے اور ترکیبیں سیکھیں گے۔

![AI کے ساتھ سیکھنے کا سلسلہ](../../translated_images/ur/1.2b28cdc6205e26fe.webp)

# کیا آپ طالب علم ہیں؟

درج ذیل وسائل سے آغاز کریں:

- [طلبہ کا مرکز صفحہ](https://docs.microsoft.com/en-gb/learn/student-hub?WT.mc_id=academic-77958-bethanycheum) اس صفحے پر آپ کو ابتدائی افراد کے لیے وسائل، طلبہ کے پیکس اور مفت سرٹیفکیٹ واؤچر حاصل کرنے کے طریقے بھی ملیں گے۔ اس صفحے کو بک مارک کر لیں اور وقتاً فوقتاً دیکھتے رہیں، کیونکہ ہم کم از کم ہر ماہ مواد تبدیل کرتے ہیں۔
- [Microsoft Learn کے طلبہ سفیر](https://studentambassadors.microsoft.com?WT.mc_id=academic-77958-bethanycheum) طلبہ سفیروں کی عالمی برادری میں شامل ہوں؛ یہ Microsoft تک آپ کی رسائی کا ذریعہ بن سکتی ہے۔

# آغاز کریں

## 📚 دستاویزات

- **[تنصیب کی رہنمائی](INSTALLATION.md)** - ابتدائی افراد کے لیے مرحلہ وار سیٹ اپ کی ہدایات
- **[استعمال کی رہنمائی](USAGE.md)** - مثالیں اور عام طریقۂ کار
- **[مسائل کا حل](TROUBLESHOOTING.md)** - عام مسائل کے حل
- **[تعاون کرنے کی رہنمائی](CONTRIBUTING.md)** - اس منصوبے میں تعاون کرنے کا طریقہ
- **[اساتذہ کے لیے](for-teachers.md)** - تدریسی رہنمائی اور کلاس روم کے وسائل

## 👨‍🎓 طلبہ کے لیے
> **بالکل نئے سیکھنے والے**: کیا آپ ڈیٹا سائنس میں نئے ہیں؟ ہماری [ابتدائی افراد کے لیے موزوں مثالوں](examples/README.md)! سے آغاز کریں۔ یہ سادہ اور وضاحتی تبصروں والی مثالیں مکمل نصاب میں آگے بڑھنے سے پہلے بنیادی باتیں سمجھنے میں آپ کی مدد کریں گی۔
> **[طلبہ](https://aka.ms/student-page)**: اس نصاب کو خود استعمال کرنے کے لیے پوری ریپو فورک کریں اور مشقیں اپنے طور پر مکمل کریں، آغاز لیکچر سے پہلے کے کوئز سے کریں۔ پھر لیکچر پڑھیں اور باقی سرگرمیاں مکمل کریں۔ حل کا کوڈ نقل کرنے کے بجائے اسباق کو سمجھ کر منصوبے بنانے کی کوشش کریں؛ تاہم، یہ کوڈ ہر منصوبہ جاتی سبق کے /حل والے فولڈرز میں دستیاب ہے۔ ایک اور خیال یہ ہے کہ دوستوں کے ساتھ مطالعاتی گروپ بنائیں اور مواد مل کر پڑھیں۔ مزید مطالعے کے لیے ہم [Microsoft Learn](https://docs.microsoft.com/en-us/users/jenlooper-2911/collections/qprpajyoy3x0g7?WT.mc_id=academic-77958-bethanycheum).

**فوری آغاز:**
1. اپنا ماحول سیٹ اپ کرنے کے لیے [تنصیب کی رہنمائی](INSTALLATION.md) دیکھیں
2. نصاب کے ساتھ کام کرنے کا طریقہ سیکھنے کے لیے [استعمال کی رہنمائی](USAGE.md) دیکھیں
3. سبق 1 سے آغاز کریں اور ترتیب وار آگے بڑھیں
4. معاونت کے لیے ہماری [Discord کمیونٹی](https://aka.ms/ds4beginners/discord) میں شامل ہوں

## 👩‍🏫 اساتذہ کے لیے

> **اساتذہ**: ہم نے [کچھ تجاویز شامل کی ہیں](for-teachers.md) کہ اس نصاب کو کیسے استعمال کیا جائے۔ ہمیں آپ کی رائے جان کر خوشی ہوگی [ہمارے مباحثے کے فورم](https://github.com/microsoft/Data-Science-For-Beginners/discussions)!

## ٹیم سے ملیں

[![تشہیری ویڈیو](../../ds-for-beginners.gif)](https://youtu.be/8mzavjQSMM4 "Promo video")

**GIF بنایا** [Mohit Jaisal](https://www.linkedin.com/in/mohitjaisal)

> 🎥 منصوبے اور اسے بنانے والے لوگوں کے بارے میں ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں!

## تدریسی طریقۂ کار

یہ نصاب بناتے وقت ہم نے تدریس کے دو اصول اپنائے ہیں: اسے منصوبوں پر مبنی بنانا اور اس میں باقاعدگی سے کوئز شامل کرنا۔ اس سلسلے کے اختتام تک طلبہ ڈیٹا سائنس کے بنیادی اصول سیکھ چکے ہوں گے، جن میں اخلاقی تصورات، ڈیٹا کی تیاری، ڈیٹا کے ساتھ کام کرنے کے مختلف طریقے، ڈیٹا کی بصری عکاسی، ڈیٹا کا تجزیہ، ڈیٹا سائنس کے حقیقی دنیا میں استعمال کی مثالیں اور بہت کچھ شامل ہے۔

اس کے علاوہ، کلاس سے پہلے لیا جانے والا کم دباؤ والا کوئز طالب علم کو موضوع سیکھنے کے لیے تیار کرتا ہے، جبکہ کلاس کے بعد دوسرا کوئز سیکھی ہوئی باتیں مزید یاد رکھنے میں مدد دیتا ہے۔ یہ نصاب لچک دار اور دلچسپ بنایا گیا ہے اور اسے مکمل یا جزوی طور پر پڑھا جا سکتا ہے۔ منصوبے چھوٹے سے شروع ہوتے ہیں اور 10 ہفتوں کے دورانیے کے اختتام تک بتدریج زیادہ پیچیدہ ہو جاتے ہیں۔

> ہماری [ضابطۂ اخلاق](CODE_OF_CONDUCT.md), [تعاون](CONTRIBUTING.md), [ترجمے کی](CONTRIBUTING.md#for-translations) رہنما ہدایات دیکھیں۔ ہم آپ کی تعمیری رائے کا خیرمقدم کرتے ہیں!

## ہر سبق میں شامل ہیں:

- اختیاری اسکیچ نوٹ
- اختیاری اضافی ویڈیو
- سبق سے پہلے تیاری کا کوئز
- تحریری سبق
- منصوبوں پر مبنی اسباق کے لیے، منصوبہ بنانے کی مرحلہ وار رہنمائیاں
- علم کی جانچ
- ایک چیلنج
- اضافی مطالعہ
- اسائنمنٹ
- [سبق کے بعد کا کوئز](https://ff-quizzes.netlify.app/en/)

> **کوئزز کے بارے میں ایک نوٹ**: تمام کوئزز Quiz-App فولڈر میں موجود ہیں؛ کل 40 کوئزز ہیں، ہر ایک میں تین سوالات ہیں۔ ان کے لنکس اسباق میں دیے گئے ہیں، لیکن کوئز ایپ مقامی طور پر چلائی یا Azure پر تعینات کی جا سکتی ہے؛ ہدایات کے لیے `quiz-app` فولڈر دیکھیں۔ انہیں بتدریج مقامی زبانوں میں منتقل کیا جا رہا ہے۔

## 🎓 مبتدیوں کے لیے دوستانہ مثالیں

**کیا آپ ڈیٹا سائنس میں نئے ہیں?** ہم نے ایک خاص [مثالوں کی ڈائریکٹری](examples/README.md) بنائی ہے جس میں آپ کی شروعات میں مدد کے لیے سادہ اور اچھی طرح تبصرہ شدہ کوڈ موجود ہے:

- 🌟 **ہیلو ورلڈ** - آپ کا پہلا ڈیٹا سائنس پروگرام
- 📂 **ڈیٹا لوڈ کرنا** - ڈیٹا سیٹس پڑھنا اور دریافت کرنا سیکھیں
- 📊 **سادہ تجزیہ** - اعدادوشمار کا حساب لگائیں اور پیٹرن تلاش کریں
- 📈 **بنیادی تصور سازی** - چارٹس اور گراف بنائیں
- 🔬 **حقیقی دنیا کا منصوبہ** - آغاز سے اختتام تک مکمل ورک فلو

ہر مثال میں ہر مرحلے کی وضاحت کرنے والے تفصیلی تبصرے شامل ہیں، جو بالکل نئے سیکھنے والوں کے لیے بہترین ہیں!

👉 **[مثالوں سے آغاز کریں](examples/README.md)** 👈

## اسباق


|![ @sketchthedocs کا اسکیچ نوٹ https://sketchthedocs.dev](./sketchnotes/00-Roadmap.png)|
|:---:|
| مبتدیوں کے لیے ڈیٹا سائنس: روڈ میپ - _اسکیچ نوٹ از [@nitya](https://twitter.com/nitya)_ |


| سبق نمبر | موضوع | سبق کا گروپ | سیکھنے کے مقاصد | منسلک سبق | مصنف |
| :-----------: | :----------------------------------------: | :--------------------------------------------------: | :-----------------------------------------------------------------------------------------------------------------------------------------------------------------------: | :---------------------------------------------------------------------: | :----: |
| 01 | ڈیٹا سائنس کی تعریف | [تعارف](1-Introduction/README.md) | ڈیٹا سائنس کے بنیادی تصورات اور مصنوعی ذہانت، مشین لرننگ اور بڑے ڈیٹا سے اس کے تعلق کے بارے میں جانیں۔ | [سبق](1-Introduction/01-defining-data-science/README.md) [ویڈیو](https://youtu.be/beZ7Mb_oz9I) | [Dmitry](http://soshnikov.com) |
| 02 | ڈیٹا سائنس کی اخلاقیات | [تعارف](1-Introduction/README.md) | ڈیٹا اخلاقیات کے تصورات، چیلنجز اور فریم ورک۔ | [سبق](1-Introduction/02-ethics/README.md) | [Nitya](https://twitter.com/nitya) |
| 03 | ڈیٹا کی تعریف | [تعارف](1-Introduction/README.md) | ڈیٹا کی درجہ بندی اور اس کے عام ذرائع۔ | [سبق](1-Introduction/03-defining-data/README.md) | [Jasmine](https://www.twitter.com/paladique) |
| 04 | شماریات اور احتمال کا تعارف | [تعارف](1-Introduction/README.md) | ڈیٹا کو سمجھنے کے لیے احتمال اور شماریات کی ریاضیاتی تکنیکیں۔ | [سبق](1-Introduction/04-stats-and-probability/README.md) [ویڈیو](https://youtu.be/Z5Zy85g4Yjw) | [Dmitry](http://soshnikov.com) |
| 05 | علائقائی ڈیٹا کے ساتھ کام کرنا | [ڈیٹا کے ساتھ کام کرنا](2-Working-With-Data/README.md) | علائقائی ڈیٹا کا تعارف اور Structured Query Language، جسے SQL بھی کہتے ہیں، کے ذریعے علائقائی ڈیٹا کو دریافت اور تجزیہ کرنے کی بنیادی باتیں (جس کا تلفظ “سی کوئل” ہے). | [سبق](2-Working-With-Data/05-relational-databases/README.md) | [Christopher](https://www.twitter.com/geektrainer) | | |
| 06 | NoSQL ڈیٹا کے ساتھ کام کرنا | [ڈیٹا کے ساتھ کام کرنا](2-Working-With-Data/README.md) | غیر علائقائی ڈیٹا، اس کی مختلف اقسام، اور دستاویزاتی ڈیٹابیس دریافت اور تجزیہ کرنے کی بنیادی باتوں کا تعارف۔ | [سبق](2-Working-With-Data/06-non-relational/README.md) | [Jasmine](https://twitter.com/paladique)|
| 07 | Python کے ساتھ کام کرنا | [ڈیٹا کے ساتھ کام کرنا](2-Working-With-Data/README.md) | Pandas جیسی لائبریریوں کے ذریعے ڈیٹا دریافت کرنے کے لیے Python استعمال کرنے کی بنیادی باتیں۔ Python پروگرامنگ کی بنیادی سمجھ تجویز کی جاتی ہے۔ | [سبق](2-Working-With-Data/07-python/README.md) [ویڈیو](https://youtu.be/dZjWOGbsN4Y) | [Dmitry](http://soshnikov.com) |
| 08 | ڈیٹا کی تیاری | [ڈیٹا کے ساتھ کام کرنا](2-Working-With-Data/README.md) | غائب، غلط یا نامکمل ڈیٹا جیسے چیلنجز سے نمٹنے کے لیے ڈیٹا صاف کرنے اور تبدیل کرنے کی تکنیکیں۔ | [سبق](2-Working-With-Data/08-data-preparation/README.md) | [Jasmine](https://www.twitter.com/paladique) |
| 09 | مقداروں کو تصور کی صورت میں دکھانا | [ڈیٹا کی تصور سازی](3-Data-Visualization/README.md) | پرندوں کے ڈیٹا کو تصور کی صورت میں دکھانے کے لیے Matplotlib استعمال کرنا سیکھیں 🦆 | [سبق](3-Data-Visualization/09-visualization-quantities/README.md) | [Jen](https://twitter.com/jenlooper) |
| 10 | ڈیٹا کی تقسیم کو تصور کی صورت میں دکھانا | [ڈیٹا کی تصور سازی](3-Data-Visualization/README.md) | ایک وقفے کے اندر مشاہدات اور رجحانات کو تصور کی صورت میں دکھانا۔ | [سبق](3-Data-Visualization/10-visualization-distributions/README.md) | [Jen](https://twitter.com/jenlooper) |
| 11 | تناسب کو تصور کی صورت میں دکھانا | [ڈیٹا کی تصور سازی](3-Data-Visualization/README.md) | منفرد اور گروپ شدہ فیصد کو تصور کی صورت میں دکھانا۔ | [سبق](3-Data-Visualization/11-visualization-proportions/README.md) | [Jen](https://twitter.com/jenlooper) |
| 12 | تعلقات کو تصور کی صورت میں دکھانا | [ڈیٹا کی تصور سازی](3-Data-Visualization/README.md) | ڈیٹا کے مجموعوں اور ان کے متغیّرات کے درمیان روابط اور باہمی تعلقات کو تصور کی صورت میں دکھانا۔ | [سبق](3-Data-Visualization/12-visualization-relationships/README.md) | [Jen](https://twitter.com/jenlooper) |
| 13 | بامعنی تصور سازی | [ڈیٹا کی تصور سازی](3-Data-Visualization/README.md) | موثر مسئلہ حل کرنے اور بصیرت حاصل کرنے کے لیے اپنی تصور سازی کو کارآمد بنانے کی تکنیکیں اور رہنمائی۔ | [سبق](3-Data-Visualization/13-meaningful-visualizations/README.md) | [Jen](https://twitter.com/jenlooper) |
| 14 | ڈیٹا سائنس کے لائف سائیکل کا تعارف | [لائف سائیکل](4-Data-Science-Lifecycle/README.md) | ڈیٹا سائنس کے لائف سائیکل اور اس کے پہلے مرحلے، یعنی ڈیٹا حاصل کرنے اور نکالنے، کا تعارف۔ | [سبق](4-Data-Science-Lifecycle/14-Introduction/README.md) | [Jasmine](https://twitter.com/paladique) |
| 15 | تجزیہ | [لائف سائیکل](4-Data-Science-Lifecycle/README.md) | ڈیٹا سائنس کے لائف سائیکل کا یہ مرحلہ ڈیٹا کے تجزیے کی تکنیکوں پر مرکوز ہے۔ | [سبق](4-Data-Science-Lifecycle/15-analyzing/README.md) | [Jasmine](https://twitter.com/paladique) | | |
| 16 | ابلاغ | [لائف سائیکل](4-Data-Science-Lifecycle/README.md) | ڈیٹا سائنس کے لائف سائیکل کا یہ مرحلہ ڈیٹا سے حاصل ہونے والی بصیرت کو اس انداز میں پیش کرنے پر مرکوز ہے کہ فیصلہ ساز اسے آسانی سے سمجھ سکیں۔ | [سبق](4-Data-Science-Lifecycle/16-communication/README.md) | [Jalen](https://twitter.com/JalenMcG) | | |
| 17 | کلاؤڈ میں ڈیٹا سائنس | [کلاؤڈ ڈیٹا](5-Data-Science-In-Cloud/README.md) | اسباق کا یہ سلسلہ کلاؤڈ میں ڈیٹا سائنس اور اس کے فوائد کا تعارف پیش کرتا ہے۔ | [سبق](5-Data-Science-In-Cloud/17-Introduction/README.md) | [Tiffany](https://twitter.com/TiffanySouterre) اور [Maud](https://twitter.com/maudstweets) |
| 18 | کلاؤڈ میں ڈیٹا سائنس | [کلاؤڈ ڈیٹا](5-Data-Science-In-Cloud/README.md) | Low Code ٹولز کے ذریعے ماڈلز کی تربیت۔ |[سبق](5-Data-Science-In-Cloud/18-Low-Code/README.md) | [Tiffany](https://twitter.com/TiffanySouterre) اور [Maud](https://twitter.com/maudstweets) |
| 19 | کلاؤڈ میں ڈیٹا سائنس | [کلاؤڈ ڈیٹا](5-Data-Science-In-Cloud/README.md) | Azure Machine Learning Studio کے ذریعے ماڈلز کی تعیناتی۔ | [سبق](5-Data-Science-In-Cloud/19-Azure/README.md)| [Tiffany](https://twitter.com/TiffanySouterre) اور [Maud](https://twitter.com/maudstweets) |
| 20 | حقیقی دنیا میں ڈیٹا سائنس | [حقیقی دنیا میں](6-Data-Science-In-Wild/README.md) | حقیقی دنیا میں ڈیٹا سائنس سے چلنے والے منصوبے۔ | [سبق](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | [Nitya](https://twitter.com/nitya) |

## GitHub Codespaces

اس نمونے کو Codespace میں کھولنے کے لیے ان مراحل پر عمل کریں:
1. Code ڈراپ ڈاؤن مینو پر کلک کریں اور Open with Codespaces کا اختیار منتخب کریں۔
2. پین کے نچلے حصے میں + New codespace منتخب کریں۔
مزید معلومات کے لیے [GitHub کی دستاویزات](https://docs.github.com/en/codespaces/developing-in-codespaces/creating-a-codespace-for-a-repository#creating-a-codespace).

## VSCode Remote - Containers
اپنی مقامی مشین اور VSCode پر VS Code Remote - Containers ایکسٹینشن استعمال کرتے ہوئے اس ریپو کو کنٹینر میں کھولنے کے لیے ان مراحل پر عمل کریں:

1. اگر آپ پہلی بار ڈیولپمنٹ کنٹینر استعمال کر رہے ہیں، تو یقینی بنائیں کہ آپ کا سسٹم ضروری شرائط پر پورا اترتا ہے (یعنی Docker انسٹال ہے) میں [شروع کرنے کی دستاویزات](https://code.visualstudio.com/docs/devcontainers/containers#_getting-started).

اس ریپوزٹری کو استعمال کرنے کے لیے، آپ ریپوزٹری کو علیحدہ Docker والیوم میں کھول سکتے ہیں:

**نوٹ**: اندرونی طور پر، یہ Remote-Containers: **Clone Repository in Container Volume...** کمانڈ استعمال کرے گا تاکہ سورس کوڈ کو مقامی فائل سسٹم کے بجائے Docker والیوم میں کلون کیا جا سکے۔ [والیومز](https://docs.docker.com/storage/volumes/) کنٹینر کا ڈیٹا محفوظ رکھنے کا ترجیحی طریقہ ہیں۔

یا ریپوزٹری کی مقامی طور پر کلون یا ڈاؤن لوڈ کی گئی نقل کھولیں:

- اس ریپوزٹری کو اپنے مقامی فائل سسٹم میں کلون کریں۔
- F1 دبائیں اور منتخب کریں **Remote-Containers: Open Folder in Container...** کمانڈ۔
- اس فولڈر کی کلون شدہ نقل منتخب کریں، کنٹینر کے شروع ہونے کا انتظار کریں، اور اسے آزما کر دیکھیں۔

## آف لائن رسائی

آپ اس دستاویز کو آف لائن چلانے کے لیے [Docsify](https://docsify.js.org/#/)استعمال کر سکتے ہیں۔ اس ریپو کا فورک بنائیں، [Docsify انسٹال کریں](https://docsify.js.org/#/quickstart) اپنی مقامی مشین پر، پھر اس ریپو کے روٹ فولڈر میں یہ کمانڈ ٹائپ کریں `docsify serve`docsify serve . `localhost:3000`.

> نوٹ: نوٹ بکس Docsify کے ذریعے رینڈر نہیں ہوں گی، اس لیے نوٹ بک چلانے کے لیے VS Code میں Python کرنل کے ساتھ الگ سے چلائیں۔

### نصاب کو PDF میں ایکسپورٹ کریں

Node.js 22.12 یا اس کے بعد کے ورژن کے ساتھ، ریپوزٹری کے روٹ سے یہ کمانڈز چلائیں:

```sh
npm ci
npm run convert
```

برقرار رکھا جانے والا [`md-to-pdf`](https://github.com/simonhaenisch/md-to-pdf) رینڈرر
Puppeteer استعمال کرکے `pdf/readme.pdf`PDF فائلیں بناتا ہے۔ انسٹالیشن میں Chrome for
Testing ڈاؤن لوڈ ہوتا ہے، اس لیے انٹرنیٹ تک رسائی اور [Chrome کے سسٹم انحصارات](https://pptr.dev/guides/system-requirements)
درکار ہیں۔ پہلے سے انسٹال شدہ مطابقت رکھنے والا Chrome استعمال کرنے کے لیے، انسٹالیشن سے پہلے یہ سیٹ کریں
`PUPPETEER_SKIP_DOWNLOAD=true` اور کنورژن سے پہلے اسے ایگزیکیوٹیبل فائل کے راستے پر سیٹ کریں۔
`PUPPETEER_EXECUTABLE_PATH` یہ

`docsifytopdf.js` ترتیبات کی فائل برقرار رہتی ہے: `contents` سائیڈبار کی فائلوں کی فہرست دیتا ہے
جن کے مقامی Markdown لنکس کو ترتیب سے کھولا جاتا ہے؛ `pathToPublic` PDF کی منزل منتخب کرتا ہے؛
Puppeteer کے PDF اختیارات پاس کرتا ہے `pdfOptions` جن میں مارجنز بھی شامل ہیں (؛);
`emulateMedia` منتخب کرتا ہے `print` یا `screen`۔ سبق کے لحاظ سے Markdown اور HTML
تصاویر ہر سبق کے مقام سے تلاش کی جاتی ہیں، اور ایکسپورٹ شدہ ابواب کے درمیان لنکس
PDF کے اندرونی لنکس بن جاتے ہیں۔ دیگر مقامی فائلوں کے لنکس چیک آؤٹ کی طرف اشارہ کرتے ہیں۔ دور دراز
تصاویر کے لیے انٹرنیٹ تک رسائی درکار ہے۔ یہ سبق کی Markdown فائلیں ایکسپورٹ کرتا ہے، نوٹ بکس یا
Docsify پلگ اِنز نہیں۔

کے ساتھ `removeTemp: true`کوئی درمیانی فائل نہیں لکھی جاتی؛ اسے سیٹ کریں `false` پر تاکہ
معائنہ کرنے کے لیے PDF کے ساتھ تیار کردہ HTML بھی محفوظ رہے۔ مقامی ابواب یا تصاویر غائب ہوں، کنفیگریشن کے اختیارات غیر معاون ہوں، یا رینڈرنگ میں خرابی آئے، تو
کمانڈ غیر صفر ایگزٹ کوڈ کے ساتھ ناکام ہوتی ہے۔ صرف قابلِ اعتماد ریپوزٹری مواد کو کنورٹ کریں:
Markdown میں HTML شامل ہو سکتا ہے، اور رینڈرر مختصر وقت کے لیے چیک آؤٹ کو مقامی طور پر پیش کرتا ہے۔
مختلف کنفیگریشن استعمال کرنے کے لیے چلائیں
تمام کنفیگر کردہ راستے ریپوزٹری کے روٹ کے لحاظ سے ہی رہتے ہیں `npm run convert -- path/to/config.js`
(چلائیں).

مرکوز اڈاپٹر ٹیسٹ اور مقامی تصاویر والی حقیقی PDF `npm run test:pdf` کنورژن ٹیسٹ کے لیے۔ تیار کردہ PDFs اور محفوظ شدہ HTML مقامی فائلیں ہیں؛ انہیں
کمیٹ نہ کریں۔
Generative AI کے لیے

## دیگر نصاب

ہماری ٹیم دیگر نصاب بھی تیار کرتی ہے! یہ دیکھیں:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![مبتدیوں کے لیے LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![مبتدیوں کے لیے LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![مبتدیوں کے لیے LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ایجنٹس
[![مبتدیوں کے لیے AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے AI ایجنٹس](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI سیریز
[![مبتدیوں کے لیے Generative AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![تخلیقی مصنوعی ذہانت (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![تخلیقی مصنوعی ذہانت (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![تخلیقی مصنوعی ذہانت (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### بنیادی تعلیم
[![ابتدائی افراد کے لیے مشین لرننگ](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے ڈیٹا سائنس](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے مصنوعی ذہانت](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے سائبر سیکیورٹی](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ابتدائی افراد کے لیے ویب ڈیولپمنٹ](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے انٹرنیٹ آف تھنگز](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ابتدائی افراد کے لیے XR ڈیولپمنٹ](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### کوپائلٹ سیریز
[![AI کے ساتھ جوڑی میں پروگرامنگ کے لیے کوپائلٹ](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C#/.NET کے لیے کوپائلٹ](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![کوپائلٹ ایڈونچر](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## مدد حاصل کرنا

**مسائل کا سامنا ہے؟** عام مسائل کے حل کے لیے ہماری [مسائل حل کرنے کی رہنما](TROUBLESHOOTING.md) دیکھیں۔

اگر آپ کو کام میں دشواری ہو یا AI ایپس بنانے کے بارے میں کوئی سوال ہو، تو MCP کے بارے میں گفتگو میں دوسرے سیکھنے والوں اور تجربہ کار ڈیولپرز کے ساتھ شامل ہوں۔ یہ ایک معاون کمیونٹی ہے جہاں سوالات کا خیرمقدم کیا جاتا ہے اور علم آزادانہ طور پر بانٹا جاتا ہے۔

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

اگر آپ کو پروڈکٹ کے بارے میں رائے دینی ہو یا اسے بناتے وقت کوئی خرابی پیش آئے، تو یہاں جائیں:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->