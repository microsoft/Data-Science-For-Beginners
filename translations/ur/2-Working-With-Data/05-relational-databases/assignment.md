# ہوائی اڈوں کا ڈیٹا دکھانا

آپ کو ایک ایسا [ڈیٹابیس](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) فراہم کیا گیا ہے جو [SQLite پر](https://sqlite.org/index.html) بنا ہے، جس میں ہوائی اڈوں کے بارے میں معلومات ہیں۔ اس کا اسکیما نیچے دکھایا گیا ہے۔ آپ مختلف شہروں کے ہوائی اڈوں کی معلومات دکھانے کے لیے [SQLite ایکسٹینشن](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) کو [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) میں استعمال کریں گے۔

## ہدایات

اس اسائنمنٹ کو شروع کرنے کے لیے آپ کو چند اقدامات کرنے ہوں گے۔ آپ کو کچھ ٹولز انسٹال کرنے اور نمونے کا ڈیٹابیس ڈاؤن لوڈ کرنے کی ضرورت ہوگی۔

### اپنے سسٹم کی تیاری

آپ ڈیٹابیس کے ساتھ کام کرنے کے لیے Visual Studio Code اور SQLite ایکسٹینشن استعمال کر سکتے ہیں۔

1. یہاں جائیں [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) اور Visual Studio Code انسٹال کرنے کے لیے ہدایات پر عمل کریں
1. انسٹال کریں [SQLite ایکسٹینشن](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace صفحے پر دی گئی ہدایات کے مطابق

### ڈیٹابیس ڈاؤن لوڈ کریں اور کھولیں

اگلا مرحلہ ڈیٹابیس ڈاؤن لوڈ کرکے کھولنا ہے۔

1. ڈاؤن لوڈ کریں [GitHub سے ڈیٹابیس فائل](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) اور اسے کسی ڈائریکٹری میں محفوظ کریں
1. Visual Studio Code کھولیں
1. SQLite ایکسٹینشن میں ڈیٹابیس کھولنے کے لیے منتخب کریں **Ctl-Shift-P** (یا **Cmd-Shift-P** Mac پر) اور ٹائپ کریں `SQLite: Open database`
1. منتخب کریں **فائل سے ڈیٹابیس منتخب کریں** اور وہ **airports.db** فائل کھولیں جو آپ نے پہلے ڈاؤن لوڈ کی تھی
1. ڈیٹابیس کھولنے کے بعد (آپ کو اسکرین پر کوئی تبدیلی نظر نہیں آئے گی)، ایک نئی کوئری ونڈو بنانے کے لیے منتخب کریں **Ctl-Shift-P** (یا **Cmd-Shift-P** Mac پر) اور ٹائپ کریں `SQLite: New query`

کھلنے کے بعد، نئی کوئری ونڈو ڈیٹابیس پر SQL اسٹیٹمنٹس چلانے کے لیے استعمال کی جا سکتی ہے۔ آپ یہ کمانڈ استعمال کر سکتے ہیں **Ctl-Shift-Q** (یا **Cmd-Shift-Q** Mac پر) ڈیٹابیس پر کوئریز چلانے کے لیے۔

> [!NOTE] 
> SQLite ایکسٹینشن کے بارے میں مزید معلومات کے لیے آپ اس کی [دستاویزات](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## ڈیٹابیس اسکیما

ڈیٹابیس کا اسکیما اس کے ٹیبلز کے ڈیزائن اور ساخت کو کہتے ہیں۔ **airports** ڈیٹابیس میں دو ٹیبلز ہیں، `cities`، جس میں برطانیہ اور آئرلینڈ کے شہروں کی فہرست ہے، اور `airports`، جس میں تمام ہوائی اڈوں کی فہرست ہے۔ چونکہ کچھ شہروں میں ایک سے زیادہ ہوائی اڈے ہو سکتے ہیں، اس لیے معلومات محفوظ کرنے کے لیے دو ٹیبلز بنائے گئے۔ اس مشق میں آپ مختلف شہروں کی معلومات دکھانے کے لیے جوائنز استعمال کریں گے۔

| شہر           |
| ---------------- |
| شناخت (پرائمری کی، عدد صحیح) |
| شہر (متن)      |
| ملک (متن)   |

| ہوائی اڈے                         |
| -------------------------------- |
| شناخت (پرائمری کی، عدد صحیح)                 |
| نام (متن)                      |
| کوڈ (متن)                      |
| city_id (میں شناخت سے منسلک فارن کی **شہر**) |

## اسائنمنٹ

درج ذیل معلومات واپس کرنے کے لیے کوئریز بنائیں:

1. تمام شہروں کے نام `Cities` ٹیبل میں
1. آئرلینڈ کے تمام شہر `Cities` ٹیبل میں
1. تمام ہوائی اڈوں کے نام، ان کے شہر اور ملک کے ساتھ
1. برطانیہ کے شہر لندن کے تمام ہوائی اڈے

## جانچ کا معیار

| بہترین | مناسب | مزید بہتری درکار |
| --------- | -------- | ----------------- |
| چار قابلِ عمل، صرف پڑھنے والی کوئریز مطلوبہ کالم اور درست قطاریں واپس کرتی ہیں؛ غیر مماثل ہوائی اڈوں کی وضاحت کرتی ہیں | کم از کم تین کوئریز کام کرتی ہیں، لیکن جوائنز یا تشریح کے بارے میں وضاحت درکار ہے | تین سے کم کوئریز درست ہیں یا جوائن میں مماثل کلید موجود نہیں |

## حوالہ جاتی کوئریز اور جانچ

ریپوزٹری میں پہلے سے شامل ہے `airports.db`؛ کلون کرنے کے بعد اسے ڈاؤن لوڈ کرنے کی ضرورت نہیں۔ SQLite کے ساتھ کام کرنے والا ایڈیٹر یا Python کی معیاری لائبریری `sqlite3` اسے مقامی طور پر کوئری کر سکتی ہے۔ قطاروں کی تعداد کو برابر کرنے کے لیے ڈیٹابیس میں ترمیم نہ کریں۔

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

بنڈل میں شامل ورژن کے لیے، یہ تعداد متوقع ہے: **170**, **16**, **180** اور **6** قطاریں بالترتیب۔ یہاں 181 ہوائی اڈے ہیں، لیکن ایک کا کوئی مماثل شہر نہیں؛ اندرونی جوائن اسے خارج کر دیتا ہے۔ اسے تلاش کرنے کے لیے استعمال کریں `LEFT JOIN` اور `WHERE cities.id IS NULL`۔ جب کلیدیں منفرد نہ ہوں تو جوائن قطاروں کی تعداد بھی بڑھا سکتا ہے، اس لیے ٹیبلز کے سائز برابر فرض کرنے کے بجائے ہمیشہ کلیدوں کا جائزہ لیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->