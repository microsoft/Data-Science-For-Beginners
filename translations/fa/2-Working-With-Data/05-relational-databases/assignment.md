# نمایش اطلاعات فرودگاه‌ها

یک [پایگاه داده](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) بر پایهٔ [SQLite](https://sqlite.org/index.html) در اختیارتان قرار گرفته که شامل اطلاعاتی دربارهٔ فرودگاه‌هاست. شِمای آن در ادامه نمایش داده شده است. برای نمایش اطلاعات فرودگاه‌های شهرهای مختلف، از [افزونهٔ SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) در [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) استفاده خواهید کرد.

## دستورالعمل‌ها

برای شروع این تکلیف، باید چند مرحله را انجام دهید. لازم است چند ابزار نصب کنید و پایگاه دادهٔ نمونه را دانلود کنید.

### راه‌اندازی سیستم

می‌توانید برای کار با پایگاه داده از Visual Studio Code و افزونهٔ SQLite استفاده کنید.

1. به [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) بروید و دستورالعمل‌های نصب Visual Studio Code را دنبال کنید
1. افزونهٔ [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) را طبق دستورالعمل‌های صفحهٔ Marketplace نصب کنید

### دانلود و باز کردن پایگاه داده

در مرحلهٔ بعد، پایگاه داده را دانلود و باز خواهید کرد.

1. فایل پایگاه داده را از [GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) دانلود کنید و آن را در یک پوشه ذخیره کنید
1. Visual Studio Code را باز کنید
1. پایگاه داده را در افزونهٔ SQLite باز کنید؛ برای این کار **Ctl-Shift-P** (یا **Cmd-Shift-P** را در مک) فشار دهید و تایپ کنید `SQLite: Open database`
1. گزینهٔ **Choose database from file** را انتخاب کنید و فایل **airports.db** را که پیش‌تر دانلود کردید باز کنید
1. پس از باز کردن پایگاه داده (تغییری روی صفحه نخواهید دید)؛ برای ایجاد یک پنجرهٔ پرس‌وجوی جدید، **Ctl-Shift-P** (یا **Cmd-Shift-P** را در مک) فشار دهید و تایپ کنید `SQLite: New query`

پس از باز شدن، می‌توانید از پنجرهٔ پرس‌وجوی جدید برای اجرای دستورهای SQL روی پایگاه داده استفاده کنید. برای اجرای پرس‌وجوها روی پایگاه داده می‌توانید از دستور **Ctl-Shift-Q** (یا **Cmd-Shift-Q** در مک) استفاده کنید.

> [!NOTE] 
> برای کسب اطلاعات بیشتر دربارهٔ افزونهٔ SQLite، می‌توانید به [مستندات](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## شِمای پایگاه داده

شِمای یک پایگاه داده، طراحی و ساختار جدول‌های آن است. پایگاه دادهٔ **airports** دارای دو جدول است: `cities`، که شامل فهرستی از شهرهای بریتانیا و ایرلند است، و `airports`، که فهرست همهٔ فرودگاه‌ها را در بر دارد. ازآنجاکه ممکن است هر شهر چند فرودگاه داشته باشد، اطلاعات در دو جدول ذخیره شده‌اند. در این تمرین از پیوندها برای نمایش اطلاعات شهرهای مختلف استفاده خواهید کرد.

| شهرها           |
| ---------------- |
| شناسه (کلید اصلی، عدد صحیح) |
| شهر (متن)      |
| کشور (متن)   |

| فرودگاه‌ها                         |
| -------------------------------- |
| شناسه (کلید اصلی، عدد صحیح)                 |
| نام (متن)                      |
| کد (متن)                      |
| city_id (کلید خارجی به شناسه در جدول **شهرها**) |

## تکلیف

پرس‌وجوهایی ایجاد کنید که اطلاعات زیر را برگردانند:

1. همهٔ نام شهرها در جدول `Cities` را
1. همهٔ شهرهای ایرلند در جدول `Cities` را
1. نام همهٔ فرودگاه‌ها به‌همراه شهر و کشورشان
1. همهٔ فرودگاه‌های لندن، بریتانیا

## معیار ارزیابی

| عالی | قابل قبول | نیازمند بهبود |
| --------- | -------- | ----------------- |
| چهار پرس‌وجوی فقط‌خواندنی و قابل اجرا، ستون‌های درخواستی و ردیف‌های درست را برمی‌گردانند؛ فرودگاه‌های بدون تطبیق را توضیح می‌دهد | دست‌کم سه پرس‌وجو کار می‌کنند، اما پیوندها یا تفسیر به توضیح بیشتری نیاز دارند | کمتر از سه پرس‌وجوی درست وجود دارد، یا پیوندی بدون کلید متناظر استفاده شده است |

## پرس‌وجوهای مرجع و بررسی‌ها

مخزن از پیش شامل `airports.db`است؛ پس از کلون‌کردن نیازی به دانلود نیست. یک ویرایشگر سازگار با SQLite یا کتابخانهٔ استاندارد Python می‌تواند آن را به‌صورت محلی پرس‌وجو کند. برای برابر کردن تعداد ردیف‌ها، پایگاه داده را ویرایش نکنید. `sqlite3` می‌تواند آن را به‌صورت محلی پرس‌وجو کند. برای برابر کردن تعداد ردیف‌ها، پایگاه داده را ویرایش نکنید.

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

برای نسخهٔ همراه مخزن، انتظار می‌رود **170**, **16**, **180** و **6** ردیف به‌ترتیب وجود داشته باشد. ۱۸۱ فرودگاه وجود دارد، اما یکی از آن‌ها شهر متناظری ندارد؛ پیوند درونی آن را حذف می‌کند. آن را با یک `LEFT JOIN` و `WHERE cities.id IS NULL`پیدا کنید. همچنین اگر کلیدها یکتا نباشند، پیوند می‌تواند تعداد ردیف‌ها را افزایش دهد؛ بنابراین همیشه کلیدها را بررسی کنید و فرض نکنید تعداد ردیف‌های جدول‌ها برابر است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->