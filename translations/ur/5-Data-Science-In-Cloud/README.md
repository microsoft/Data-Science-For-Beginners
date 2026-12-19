# کلاؤڈ میں ڈیٹا سائنس

![کلاؤڈ کی تصویر](../../../translated_images/ur/cloud-picture.f5526de3c6c6387b.webp)

> تصویر: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) کی جانب سے [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

جب ڈیٹا یا تربیتی کام کا بوجھ لیپ ٹاپ کی گنجائش سے بڑھ جائے، تو کلاؤڈ وسائل مددگار ثابت ہو سکتے ہیں۔
یہ تین اسباق کلاؤڈ کا تعارف کراتے ہیں، پھر Azure Machine Learning Studio اور معاون Python SDK
کے ذریعے کلاسیکی ٹیبلر درجہ بندی کا جائزہ لیتے ہیں
v2 (`azure-ai-ml`). تاریخی heart-failure ڈیٹاسیٹ میں درج ہے کہ **موت
دل کی ناکامی کے مریضوں میں فالو اَپ کے دوران ہوئی**, نہ کہ دل کے دورے یا
دل کی ناکامی کے آغاز سے۔ یہ ایک تعلیمی مثال ہے، طبی فیصلہ سازی کا آلہ نہیں۔

دونوں طریقوں میں ڈیٹا/اسکیما کا معاہدہ اور اختیاری منظم HTTPS تعیناتی مشترک ہیں۔
مقامی تیاری اور SDK آبجیکٹس کی جانچ کے لیے Azure اکاؤنٹ درکار نہیں۔ براہِ راست تربیت
اور تعیناتی کے لیے واضح ورک اسپیس، اجازتوں، کوٹے اور بجٹ کی
منظوری درکار ہے؛ ان کی توثیق **نہیں** کی گئی ہے۔

![پروجیکٹ کا خاکہ](../../../translated_images/ur/project-schema.420e56d495624541.webp)

## موضوعات

1. [ڈیٹا سائنس کے لیے کلاؤڈ کیوں استعمال کریں؟](17-Introduction/README.md)
2. [کلاؤڈ میں ڈیٹا سائنس: "کم کوڈ/بغیر کوڈ" کا طریقہ ](18-Low-Code/README.md)
3. [کلاؤڈ میں ڈیٹا سائنس: "Azure ML SDK" کا طریقہ ](19-Azure/README.md)

## مزید اختیاری مطالعہ

مائیکروسافٹ کا [ابتدائی افراد کے لیے جنریٹو AI](https://github.com/microsoft/generative-ai-for-beginners)
جنریٹو AI ایپلی کیشنز بنانے کا جائزہ لیتا ہے۔ یہ سیکھنے کا ایک الگ اور اختیاری
راستہ ہے—اس ماڈیول کی کلاسیکی ٹیبلر مشین لرننگ کے لیے نہ تو لازمی شرط ہے اور نہ ہی اس کا متبادل
جس میں Azure Machine Learning Studio اور SDK v2 استعمال ہوتے ہیں۔

## تشکر

یہ اسباق ☁️ اور 💕 کے ساتھ تحریر کیے [Maud Levy](https://twitter.com/maudstweets) اور [Tiffany Souterre](https://twitter.com/TiffanySouterre)

کلاؤڈ کی مثالوں میں استعمال ہوتا ہے [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
جو اس لائسنس کے تحت ہے [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
سبق 19 میں دونوں کلاؤڈ اسباق کے لیے استعمال ہونے والی عین ماخذ فائل اور چیکسم کی نشاندہی کی گئی ہے۔
اس ڈیٹاسیٹ کا ایک [Kaggle عکس بھی ہے جسے Larxel نے شیئر کیا ہے؛](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
جانچ شدہ ماخذ کی جگہ خاموشی سے عکس کے بائٹس استعمال نہ کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->