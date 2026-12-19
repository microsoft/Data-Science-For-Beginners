# بصری‌سازی‌ها

![زنبوری روی گل اسطوخودوس](../../../translated_images/fa/bee.0aa1d91132b12e3a.webp)
> عکس از <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> در <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


بصری‌سازی داده‌ها یکی از مهم‌ترین کارهای یک دانشمند داده است. تصاویر هزار کلمه ارزش دارند و یک بصری‌سازی می‌تواند به شما کمک کند انواع بخش‌های جالب داده‌هایتان، مانند جهش‌ها، داده‌های پرت، گروه‌بندی‌ها، روندها و موارد دیگر را شناسایی کنید؛ مواردی که می‌توانند به درک داستانی که داده‌هایتان می‌خواهند بیان کنند کمک کنند.

در این پنج درس، داده‌هایی برگرفته از طبیعت را بررسی می‌کنید و با استفاده از تکنیک‌های گوناگون، بصری‌سازی‌هایی جالب و زیبا می‌سازید.

پیش از باز کردن دفترچه‌ها، [محیط پایتون مشترک](../INSTALLATION.md) را آماده کنید (pandas، NumPy، Matplotlib، Seaborn و PyWaffle). هر دفترچه را با پوشهٔ خودش به‌عنوان پوشهٔ کاری اجرا کنید: نمونه‌های README درس از `../../data`استفاده می‌کنند، در حالی که دفترچه‌های مرجع در `solution` از `../../../data`استفاده می‌کنند. دفترچه‌های آغازین که فقط عنوان‌ها را دارند، عمداً تحلیل را به شما واگذار می‌کنند. برای بسته‌های R، پوشه‌های کاری و بررسی‌های اجرا، از [راهنمای راه‌اندازی R](R/README.md).

بررسی‌های متمرکز پایتون را از ریشهٔ مخزن با `python -m unittest discover -s 3-Data-Visualization/tests -v`اجرا کنید. این بررسی‌ها چهار دفترچهٔ مرجع، دفترچهٔ همبستگی و بلوک‌های کد پایتونِ انگلیسی درس‌ها را اجرا می‌کنند، نمودارهای رندرشده را در مسیر نادیده‌گرفته‌شدهٔ `artifacts`ذخیره می‌کنند و نتایج عددی را بررسی می‌کنند. برای تمرین بیشتر در زمینهٔ پیش‌بینی کلاسیک، [یادگیری ماشین برای مبتدیان](https://github.com/microsoft/ML-For-Beginners) مایکروسافت، مهارت‌های اکتشاف دادهٔ شما را گسترش می‌دهد.

| شمارهٔ موضوع | موضوع | درس پیوندشده | نویسنده |
| :-----------: | :--: | :-----------: | :----: |
| 1. | بصری‌سازی کمیت‌ها | <ul> <li> [پایتون](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | بصری‌سازی توزیع | <ul> <li> [پایتون](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | بصری‌سازی نسبت‌ها | <ul> <li> [پایتون](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | بصری‌سازی روابط | <ul> <li> [پایتون](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | ساخت بصری‌سازی‌های معنادار | <ul> <li> [پایتون](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## قدردانی

این درس‌های بصری‌سازی را با 🌸 نوشته‌اند: [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) و [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 داده‌های تولید عسل در ایالات متحده از پروژهٔ Jessica Li در [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). این [داده‌ها](https://usda.library.cornell.edu/concern/publications/rn301137d) از [وزارت کشاورزی ایالات متحده](https://www.nass.usda.gov/About_NASS/index.php).

🍄 داده‌های قارچ‌های Agaricus/Lepiota از [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)گرفته شده و Hatteras Dunton آن را بازبینی کرده است. این داده‌ها نمونه‌های فرضیِ متناظر با ۲۳ گونه قارچ آبششی را توصیف می‌کنند که بر اساس *راهنمای میدانی انجمن آدوبون برای قارچ‌های آمریکای شمالی* (1981)هستند. مجموعه‌دادهٔ اصلی در سال ۱۹۸۷ به مخزن یادگیری ماشین UCI اهدا شد. این یک تمرین تحلیلی است، نه راهنمای شناسایی قارچ‌های خوراکی.

🦆 داده‌های پرندگان مینه‌سوتا از [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) برداشت‌شده از [ویکی‌پدیا](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) به‌دست Hannah Collins.

مجوز همهٔ این مجموعه‌داده‌ها از نوع [CC0: کریتیو کامنز](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->