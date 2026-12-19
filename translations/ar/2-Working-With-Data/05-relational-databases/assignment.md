# عرض بيانات المطارات

تم تزويدك بـ [قاعدة بيانات](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) مبنية على [SQLite](https://sqlite.org/index.html) تحتوي على معلومات عن المطارات. يظهر المخطط أدناه. ستستخدم إضافة [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) في [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) لعرض معلومات عن مطارات مدن مختلفة.

## التعليمات

لبدء المهمة، عليك تنفيذ بضع خطوات. ستحتاج إلى تثبيت بعض الأدوات وتنزيل قاعدة البيانات النموذجية.

### إعداد نظامك

يمكنك استخدام Visual Studio Code وإضافة SQLite للتفاعل مع قاعدة البيانات.

1. انتقل إلى [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) واتبع التعليمات لتثبيت Visual Studio Code
1. ثبّت إضافة [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) وفقًا للتعليمات الواردة في صفحة Marketplace

### تنزيل قاعدة البيانات وفتحها

بعد ذلك، ستنزّل قاعدة البيانات وتفتحها.

1. نزّل [ملف قاعدة البيانات من GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) واحفظه في مجلد
1. افتح Visual Studio Code
1. افتح قاعدة البيانات في إضافة SQLite باختيار **Ctl-Shift-P** (أو **Cmd-Shift-P** على جهاز Mac) واكتب `SQLite: Open database`
1. اختر **اختيار قاعدة بيانات من ملف** وافتح ملف **airports.db** الذي نزّلته سابقًا
1. بعد فتح قاعدة البيانات (لن ترى أي تحديث على الشاشة)، أنشئ نافذة استعلام جديدة باختيار **Ctl-Shift-P** (أو **Cmd-Shift-P** على جهاز Mac) واكتب `SQLite: New query`

بعد فتح النافذة، يمكنك استخدامها لتشغيل عبارات SQL على قاعدة البيانات. يمكنك استخدام الأمر **Ctl-Shift-Q** (أو **Cmd-Shift-Q** على جهاز Mac) لتشغيل الاستعلامات على قاعدة البيانات.

> [!NOTE] 
> لمزيد من المعلومات عن إضافة SQLite، يمكنك الرجوع إلى [الوثائق](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## مخطط قاعدة البيانات

مخطط قاعدة البيانات هو تصميم جداولها وبنيتها. وتتضمن قاعدة بيانات **airports** جدولين، `cities`يحتوي أحدهما على قائمة بالمدن في المملكة المتحدة وأيرلندا، `airports`والآخر على قائمة بجميع المطارات. ولأن بعض المدن قد تضم عدة مطارات، أُنشئ جدولان لتخزين المعلومات. في هذا التمرين، ستستخدم عمليات الربط لعرض معلومات عن مدن مختلفة.

| المدن           |
| ---------------- |
| id (مفتاح أساسي، عدد صحيح) |
| city (نص)      |
| country (نص)   |

| المطارات                         |
| -------------------------------- |
| id (مفتاح أساسي، عدد صحيح)                 |
| name (نص)                      |
| code (نص)                      |
| city_id (مفتاح خارجي يشير إلى id في جدول **Cities**) |

## المهمة

أنشئ استعلامات لعرض المعلومات التالية:

1. جميع أسماء المدن في جدول `Cities` المدن
1. جميع المدن في أيرلندا في جدول `Cities` المدن
1. جميع أسماء المطارات مع مدنها وبلدانها
1. جميع المطارات في لندن، المملكة المتحدة

## معايير التقييم

| متميز | مقبول | بحاجة إلى تحسين |
| --------- | -------- | ----------------- |
| أربعة استعلامات قابلة للتنفيذ للقراءة فقط تعرض الأعمدة المطلوبة والصفوف الصحيحة؛ مع توضيح المطارات غير المطابقة | تعمل ثلاثة استعلامات على الأقل، لكن عمليات الربط أو التفسير تحتاج إلى توضيح | أقل من ثلاثة استعلامات صحيحة، أو عملية ربط من دون مفتاح مطابق |

## استعلامات مرجعية وفحوصات

يتضمن المستودع مسبقًا `airports.db`؛ لذلك لا حاجة إلى تنزيله بعد الاستنساخ. يمكن لمحرر يدعم SQLite أو مكتبة Python القياسية `sqlite3` الاستعلام عنه محليًا. لا تعدّل قاعدة البيانات لجعل الأعداد متطابقة.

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

توقّع في الإصدار المضمّن **170**, **16**, **180** و **6** صفوفًا على التوالي. يوجد 181 مطارًا، لكن أحدها لا يطابق أي مدينة؛ لذا تستبعده عملية الربط الداخلية. اعثر عليه باستخدام `LEFT JOIN` و `WHERE cities.id IS NULL`. قد تؤدي عملية الربط أيضًا إلى زيادة عدد الصفوف عندما لا تكون المفاتيح فريدة، لذا افحص المفاتيح دائمًا بدلًا من افتراض تساوي أحجام الجداول.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->