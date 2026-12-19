# نمایش بصری نسبت‌ها

|![ طرح‌واره از [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fa/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|نمایش بصری نسبت‌ها - _طرح‌واره از [@nitya](https://twitter.com/nitya)_ |

در این درس، نسبت‌های **را به‌صورت بصری نمایش می‌دهید**: ؛ یعنی تعداد دسته‌ها تقسیم بر تعداد کل مشاهدات. مجموعه‌دادهٔ قارچ Agaricus/Lepiota شامل ۸٬۱۲۴ نمونهٔ فرضی با ۲۳ ستون است. تعداد ردیف‌ها شمار گونه‌های متمایز یا برآوردی از فراوانی آن‌ها در طبیعت نیست.

این نمونه‌ها برای یادگیری تحلیل داده هستند، نه برای تصمیم‌گیری دربارهٔ بی‌خطر بودن یک قارچ واقعی برای خوردن. سه روش نمایش بخش‌هایی از یک کل را مقایسه می‌کنید:

- نمودارهای دایره‌ای 🥧
- نمودارهای دوناتی 🍩
- نمودارهای وافلی 🧇

> 💡 با استفاده از مثال‌های ggplot2 در این درس، مجموعه‌دادهٔ قارچ را بررسی کنید. مخزن [Charticulator مایکروسافت](https://github.com/microsoft/charticulator) بایگانی شده است؛ آموزش‌های قدیمی آن مسیر یادگیری الزامی یا پشتیبانی‌شده‌ای نیستند.

## [آزمون پیش از درس](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## با قارچ‌ها آشنا شوید 🍄

R را در پوشهٔ این درس با `ggplot2` و `dplyr` که از قبل نصب شده‌اند، اجرا کنید؛ راهنمای [راه‌اندازی و اعتبارسنجی R](../README.md)را ببینید. این نمونه‌های فرضی قارچ برای آموزش تحلیل هستند، نه شناسایی ایمن یا تشخیص خوراکی بودن. بیایید آن‌ها را وارد کنیم:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

جدولی با چند دادهٔ عالی برای تحلیل چاپ می‌شود:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
ستون‌ها دسته‌ها را با متن توصیف می‌کنند. برای رسم نسبت‌ها، ردیف‌های هر دسته را بشمارید؛ نیازی نیست به نام دسته‌ها اعداد دلخواه نسبت دهید. `names()` نام ستون‌ها را فهرست می‌کند، نه نوع داده‌های آن‌ها. به‌طور پیش‌فرض، `read.csv()` خط‌تیره‌های نام ستون‌ها را به نقطه تبدیل می‌کند؛ به همین دلیل کد از `cap.color` به‌جای `cap-color`:

```r
names(mushrooms)
```

خروجی چنین است:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

ردیف‌ها را بر اساس ستون `class` گروه‌بندی کنید، سپس برای شمردن نمونه‌های هر گروه از `n()` استفاده کنید:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


خلاصهٔ جدید را چاپ کنید `grouped`؛ ردیف‌های اصلی در `mushrooms` همچنان در دسترس هستند:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



اگر برای ساخت برچسب‌های دستهٔ class، ترتیب ارائه‌شده در این جدول را دنبال کنید، می‌توانید نمودار دایره‌ای بسازید. 

## دایره‌ای!

یک **نمودار دایره‌ای** دایره را به برش‌هایی تقسیم می‌کند که اندازه‌شان متناسب با شمارهاست. دو دسته در مجموع ۸٬۱۲۴ نمونه را تشکیل می‌دهند: ۵۱٫۸٪ خوراکی و ۴۸٫۲٪ سمی. جدول را کنار نمودار نگه دارید تا خوانندگان مجبور نباشند مقدارها را از روی زاویهٔ برش‌ها تخمین بزنند.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà، نموداری دایره‌ای که نسبت‌های این داده‌ها را بر اساس این دو دستهٔ قارچ نشان می‌دهد. درست بودن ترتیب برچسب‌ها اهمیت زیادی دارد، به‌خصوص در اینجا؛ پس حتماً ترتیب ساخت آرایهٔ برچسب‌ها را بررسی کنید!

![نمودار دایره‌ای](../../../../../translated_images/fa/pie1-wb.685df063673751f4.webp)

## دونات‌ها!

نموداری دایره‌ای که کمی از نظر بصری جذاب‌تر است، نمودار دوناتی است؛ یعنی نموداری دایره‌ای با حفره‌ای در وسط. بیایید داده‌هایمان را با این روش بررسی کنیم.

به زیستگاه‌های گوناگونی که قارچ‌ها در آن‌ها می‌رویند نگاهی بیندازید:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

خروجی چنین است:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


در اینجا داده‌ها را بر اساس زیستگاه گروه‌بندی می‌کنید. ۷ زیستگاه فهرست شده‌اند؛ پس از آن‌ها به‌عنوان برچسب نمودار دوناتی استفاده کنید:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![نمودار دوناتی](../../../../../translated_images/fa/donut-wb.34e6fb275da9d834.webp)

این کد فقط از ggplot2 استفاده می‌کند: یک ستون انباشته در مختصات قطبی به حلقه تبدیل می‌شود. برچسب‌ها از همان ستون habitat می‌آیند که شمارها از آن گرفته شده‌اند.

برای هفت دسته، مقایسهٔ یک نمودار میله‌ای افقیِ برچسب‌دار اغلب از مقایسهٔ برش‌ها آسان‌تر است. جدول شمارهای زیستگاه را کنار هرکدام از نمودارها نگه دارید تا مقدارهای آن بدون اتکا به رنگ در دسترس باشند.

حالا که می‌دانید چگونه داده‌ها را گروه‌بندی و سپس به شکل نمودار دایره‌ای یا دوناتی نمایش دهید، می‌توانید انواع دیگری از نمودارها را بررسی کنید. نمودار وافلی را امتحان کنید؛ روشی متفاوت برای بررسی کمیت‌هاست.

## وافل‌ها!

نمودار وافلی نسبت‌ها را به شکل شبکه‌ای از مربع‌ها نشان می‌دهد. می‌توانیم آن را با ggplot2 که از قبل بارگذاری شده، بسازیم؛ بنابراین هنگام تحلیل نیازی به نصب بستهٔ دیگری نیست.

بخشی از داده‌ها را برای گروه‌بندی انتخاب کنید:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

با ساخت برچسب‌ها و سپس گروه‌بندی داده‌ها، نمودار وافلی بسازید:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

روش بزرگ‌ترین باقیمانده ابتدا تعداد صحیحی خانه را در نظر می‌گیرد، سپس خانه‌های باقی‌مانده را به بزرگ‌ترین کسرها اختصاص می‌دهد. مجموع ۱٬۰۰۰ خانه برابر با ۱۰۰٪ است؛ سهم هر دسته کمتر از یک خانه با سهم دقیق آن تفاوت دارد. نام رنگ‌ها به دسته‌ها مربوط است، نه به ترتیب مرتب‌سازی فرضی.

![نمودار وافلی](../../../../../translated_images/fa/waffle.aaa75c5337735a6e.webp)

سه روش نمایش بخش‌هایی از یک کل را تمرین کردید. پیش از انتخاب یکی، مطمئن شوید دسته‌ها با هم هم‌پوشانی ندارند و مجموع شمارهایشان با کل اعلام‌شده برابر است. شمارهای دقیق را در دسترس نگه دارید و وقتی مقایسهٔ دقیق مهم‌تر از نمایش سهم از کل است، از نمودار میله‌ای استفاده کنید.

## 🚀 چالش

با ggplot2 شمارهای یک دسته را در نمودار دایره‌ای و نمودار میله‌ای مقایسه کنید. برچسب‌ها و رنگ‌های دسته‌ها را یکسان نگه دارید و توضیح دهید کدام نمودار مقایسهٔ تفاوت‌های کوچک را آسان‌تر می‌کند.

## [آزمون پس از درس](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## مرور و مطالعهٔ تکمیلی

گاهی انتخاب نمودار دایره‌ای، دوناتی یا وافلی چندان روشن نیست. در این زمینه چند مقاله برای مطالعه آورده شده است:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

دربارهٔ این تصمیم دشوار کمی بیشتر پژوهش کنید.

## تکلیف

[در Excel امتحان کنید](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->