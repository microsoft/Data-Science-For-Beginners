# نمایش بصری توزیع‌ها

|![ یادداشت تصویری از [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fa/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| نمایش بصری توزیع‌ها - _یادداشت تصویری از [@nitya](https://twitter.com/nitya)_ |

در درس قبلی، مقادیر مشکوکِ فاصلهٔ بال‌ها را بررسی کردید و دسته‌های پرندگان را بر اساس طول مقایسه کردید. در اینجا توزیع اندازه‌گیری‌ها را در میان گونه‌های فهرست‌شده بررسی می‌کنید. یک مقدار مشکوک ارزش بررسی دارد؛ اما هر مقدار پرت لزوماً خطا نیست.

## [آزمون پیش از درس](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## بررسی مجموعه‌دادهٔ پرندگان

راه دیگری برای بررسی داده‌ها، نگاه‌کردن به توزیع آن‌هاست؛ یعنی اینکه داده‌ها در امتداد یک محور چگونه سازمان‌دهی شده‌اند. برای نمونه، شاید بخواهید از توزیع کلی بیشینهٔ فاصلهٔ بال‌ها یا بیشینهٔ جرم بدن پرندگان مینه‌سوتا در این مجموعه‌داده آگاه شوید. 

بیایید چند واقعیت دربارهٔ توزیع داده‌ها در این مجموعه‌داده کشف کنیم. در فایل _notebook.ipynb_ در ریشهٔ پوشهٔ این درس، Pandas و Matplotlib و داده‌هایتان را وارد کنید:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | اردک سوت‌زن شکم‌سیاه | Dendrocygna autumnalis | اردک‌ها/غازها/پرندگان آبزی | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | اردک سوت‌زن حنایی       | Dendrocygna bicolor    | اردک‌ها/غازها/پرندگان آبزی | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | غاز برفی                   | Anser caerulescens     | اردک‌ها/غازها/پرندگان آبزی | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | غاز راس                 | Anser rossii           | اردک‌ها/غازها/پرندگان آبزی | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | غاز پیشانی‌سفید بزرگ  | Anser albifrons        | اردک‌ها/غازها/پرندگان آبزی | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


به‌طور کلی، همان‌طور که در درس قبلی انجام دادیم، می‌توانید با استفاده از نمودار پراکندگی به‌سرعت نگاهی به نحوهٔ توزیع داده‌ها بیندازید:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![بیشینهٔ طول به تفکیک راسته](../../../../translated_images/fa/scatter-wb.9d98b0ed7f0388af.webp)

هر نقطه بیشینهٔ طول یک گونه را بر حسب سانتی‌متر نشان می‌دهد که بر اساس راستهٔ زیستی گروه‌بندی شده است. برای دیدن تعداد گونه‌هایی که در هر بازهٔ یک اندازه‌گیری قرار می‌گیرند، از نمودار هیستوگرام استفاده کنید.

## کار با هیستوگرام‌ها

یک **هیستوگرام** مقادیر عددی را به بازه‌هایی تقسیم می‌کند که **بازه‌ها**, نامیده می‌شوند، و سپس تعداد مشاهدات را در هر بازه می‌شمارد. برخلاف نمودار میله‌ایِ دسته‌های نام‌گذاری‌شده، محور افقی آن از مقیاس عددی پیروی می‌کند. در اینجا، `kind='hist'` هیستوگرامی از بیشینهٔ جرم بدن رسم می‌کند؛ هر ردیف تعداد یک گونه را می‌شمارد، نه یک پرندهٔ منفرد را.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![توزیع در کل مجموعه‌داده](../../../../translated_images/fa/dist1-wb.0d0cac82e2974fbb.webp)

بیشتر گونه‌های فهرست‌شده بیشینهٔ جرم بدنی کمتر از ۲٬۰۰۰ گرم دارند. برای دیدن جزئیات بیشتر، به‌جای ۱۰ بازه از ۳۰ بازه استفاده کنید. انتخاب بازه‌ها نمایش را تغییر می‌دهد، نه مشاهدات زیربنایی را:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![توزیع در کل مجموعه‌داده با پارامتر بازه‌های بزرگ‌تر](../../../../translated_images/fa/dist2-wb.2c0a7a3499b2fbf5.webp)

توزیع کلی **چوله به راست**: است؛ بیشتر مشاهدات نزدیک به انتهای پایین‌اند و دنباله‌ای بلند به سمت جرم‌های بیشتر دارد. برای بررسی گونه‌های کوچک‌تر، زیرمجموعه‌ای انتخاب کنید؛ اما فیلتر را روشن و دقیق شرح دهید، چون نمودار جدید دیگر نمایندهٔ همهٔ گونه‌ها نیست.

گونه‌هایی را انتخاب کنید که بیشینهٔ جرم بدنشان بیشتر از ۱ گرم و کمتر از ۶۰ گرم است و از ۴۰ بازه استفاده کنید:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![هیستوگرام فیلترشده](../../../../translated_images/fa/dist3-wb.64b88db7f9780200.webp)

✅ برای بازگشت به توزیع کامل، به‌جای `birds['MaxBodyMass']` رسم کنید `filteredBirds['MaxBodyMass']`. انتخاب یک ستون و فیلترکردن ردیف‌ها دو عملیات متفاوت‌اند.

هیستوگرام امکانات خوبی برای بهبود رنگ و برچسب‌گذاری هم دارد که می‌توانید امتحان کنید:

یک **هیستوگرام دوبعدی** دو محور عددی را به بازه‌های مستطیلی تقسیم می‌کند. رنگ هر مستطیل نشان می‌دهد چند مشاهده در آن جفت از بازه‌ها قرار گرفته‌اند. بیشینهٔ جرم بدن را بر حسب گرم با بیشینهٔ طول را بر حسب سانتی‌متر مقایسه کنید:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

نوار رنگی تعداد گونه‌ها را نشان می‌دهد، نه شدت همبستگی را. بررسی کنید مشاهدات در کجا خوشه می‌شوند، سپس بسنجید که آیا رابطهٔ ظاهری با انتخاب‌های متفاوت برای بازه‌ها هم پابرجا می‌ماند یا نه.

![نمودار دوبعدی](../../../../translated_images/fa/2D-wb.ae22fdd33936507a.webp)

هیستوگرام‌ها معمولاً برای داده‌های عددی مناسب‌اند. اگر بخواهید توزیع‌ها را بر اساس داده‌های متنی ببینید چه؟ 

## بررسی توزیع‌های مجموعه‌داده بر اساس داده‌های متنی 

این مجموعه‌داده اطلاعات خوبی دربارهٔ دستهٔ پرنده و سرده، گونه و خانوادهٔ آن و نیز وضعیت حفاظتی‌اش دارد. بیایید این اطلاعات حفاظتی را بررسی کنیم. توزیع پرندگان بر اساس وضعیت حفاظتی‌شان چگونه است؟

> ✅ در مجموعه‌داده، برای توصیف وضعیت حفاظتی از چند سرواژه استفاده شده است. این سرواژه‌ها از [رده‌بندی‌های فهرست سرخ IUCN](https://www.iucnredlist.org/)می‌آیند؛ سازمانی که وضعیت گونه‌ها را فهرست می‌کند.
> 
> - CR: در معرض خطر بحرانی
> - EN: در معرض خطر
> - EX: منقرض‌شده
> - LC: کمترین نگرانی
> - NT: نزدیک به تهدید
> - VU: آسیب‌پذیر

کمینهٔ عددیِ فاصلهٔ بال‌ها را بر اساس وضعیت حفاظتی گروه‌بندی کنید. برای همهٔ گروه‌ها از مرزهای یکسانی برای بازه‌ها استفاده کنید تا شمارش‌ها قابل مقایسه باشند. در اینجا، ما شمارش‌ها را **روی هم انباشته می‌کنیم** ؛ ارتفاع کل، تعداد همهٔ گونه‌ها را در آن بازه نشان می‌دهد. در مقابل، **هم‌پوشانی**, میله‌های شفاف را روی هم رسم می‌کند، بدون آنکه ارتفاع‌هایشان را با هم جمع کند. محور y تعداد را نشان می‌دهد، نه فاصلهٔ بال‌ها یا جرم را.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![ترکیب فاصلهٔ بال‌ها و وضعیت حفاظتی](../../../../translated_images/fa/histogram-conservation-wb.3c40450eb072c14d.webp)

نمونهٔ فیلترشده شامل ۱۷۹ گونهٔ LC، ده گونهٔ NT، سه گونهٔ VU و یک گونهٔ EN است؛ برای EX و CR هیچ مشاهده‌ای وجود ندارد. بنابراین شمارش خام عمدتاً بازتاب‌دهندهٔ گروه LC است، نه شاهدی بر اینکه فاصلهٔ بال‌ها وضعیت حفاظتی را پیش‌بینی می‌کند. پیش از نتیجه‌گیری، نسبت‌ها یا فیلترهای دیگری را مقایسه کنید. تصویر تاریخی بالا مربوط به زمانی پیش از نسخهٔ مبتنی بر بازه‌های مشترک و انباشته است؛ نمودار فعلی شما باید برچسب‌ها و شمارش‌های مشخص‌شده در کد را داشته باشد.

## نمودارهای چگالی

یک **برآورد چگالی هسته‌ای (KDE)** برآوردی هموار از یک توزیع عددی رسم می‌کند. محور عمودی آن چگالی احتمال است، نه شمارش: مساحت زیر یک منحنی نرمال‌شده برابر با ۱ است. این موضوع ارتباطی با تراکم جمعیت پرندگان ندارد؛ محاسبهٔ آن به شمارش پرندگان منفرد در واحد سطح نیاز دارد.

برای کار با نمودارهای چگالی، با یک کتابخانهٔ جدید رسم نمودار آشنا شوید، [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Seaborn را بارگیری کنید و یک نمودار چگالی ساده را امتحان کنید:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![نمودار چگالی](../../../../translated_images/fa/density1.8801043bd4af2567.webp)

این منحنی همان مقادیر کمینهٔ فاصلهٔ بال‌ها را که در هیستوگرام آمده خلاصه می‌کند، اما ارتفاع آن مستقیماً با میلهٔ شمارش قابل مقایسه نیست. همان‌طور که مستندات [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) توضیح می‌دهد، هموارسازی می‌تواند ساختار را پنهان کند یا از محدوده‌های معتبر فراتر برود. مشاهدات غیرعادی دلیلی برای بررسی داده‌ها هستند، نه لزوماً حذف آن‌ها.

حالا توزیع بیشینهٔ جرم بدن را برآورد کنید. این کار چگالی را از مشاهدات اصلی برآورد می‌کند؛ ارتفاع میله‌های یک هیستوگرام موجود را هموار نمی‌کند:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![خط هموار جرم بدن](../../../../translated_images/fa/density2.8e7647257060ff54.webp)

پارامتر **پهنای باند** میزان هموارسازی را کنترل می‌کند. مقدار کوچک‌تر `bw_adjust` تغییرات محلی بیشتری را آشکار می‌کند؛ مقدار بزرگ‌تر هموارسازی بیشتری انجام می‌دهد. هیچ‌یک از این تنظیمات به‌طور خودکار دقیق‌تر نیست:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![خط کمتر هموارِ جرم بدن](../../../../translated_images/fa/density3.84ae27da82f31e6b.webp)

✅ دربارهٔ پارامترهای در دسترس برای این نوع نمودار بخوانید و آزمایش کنید!

توزیع جرم بدن را بر اساس راستهٔ زیستی مقایسه کنید. با `common_norm=False`، مساحت زیر منحنی هر گروه برابر با ۱ است؛ بنابراین شکل‌ها را مقایسه می‌کنید، نه اندازهٔ گروه‌ها را. برای نشان‌دادن میزان دادهٔ پشتوانهٔ هر منحنی، جدول شمارش را کنار نمودار نگه دارید:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![جرم بدن به تفکیک راسته](../../../../translated_images/fa/density4.e9d6c033f15c500f.webp)

همچنین می‌توانید دو متغیر را با هم مقایسه کنید. برآورد چگالی هسته‌ای (KDE) به تعداد کافی مشاهدهٔ متغیر نیاز دارد. همهٔ گونه‌ها را به‌صورت نقطه نگه دارید، اما چگالی را فقط برای گروه‌هایی برآورد کنید که دست‌کم پنج مشاهده و کوواریانس غیرتکین دارند (تغییرات در هر دو جهت)؛ این شرط آموزشی تضمین‌کنندهٔ اعتبار آماری نیست.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![چندین چگالیِ روی‌هم‌افتاده](../../../../translated_images/fa/multi.56548caa9eae8d0f.webp)

سه مشاهدهٔ آسیب‌پذیر و یک مشاهدهٔ در معرض خطر همچنان به شکل نقطه دیده می‌شوند، نه خطوط تراز چگالیِ غیرقابل‌اعتماد. پیش از تفسیر گروه‌بندی ظاهری، بررسی کنید که آیا نمونهٔ بزرگ‌تری از آن پشتیبانی می‌کند یا نه.

## 🚀 چالش

نمونه‌هایی از کاربرد هیستوگرام‌ها در حوزه‌ای دیگر پیدا کنید. چه اندازه‌گیری‌ای رسم شده است، هر بازه چه چیزی را می‌شمارد و پهنای بازه چگونه بر برداشت اثر می‌گذارد؟ نمودار پیچیده‌تر لزوماً کاربردی‌تر نیست.

## [آزمون پس از درس](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## مرور و مطالعهٔ خودآموز

در این درس از Matplotlib استفاده کردید و کار با Seaborn را برای نمایش نمودارهای پیشرفته‌تر آغاز کردید. دربارهٔ `kdeplot` در Seaborn، یعنی «منحنی چگالی احتمال پیوسته در یک یا چند بُعد»، پژوهش کنید. برای فهمیدن نحوهٔ کار آن، [مستندات](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) را مطالعه کنید.

## تکلیف

[مهارت‌هایتان را به کار ببرید](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->