# التصورات المرئية

![نحلة على زهرة لافندر](../../../translated_images/ar/bee.0aa1d91132b12e3a.webp)
> الصورة من <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> على <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


يُعدّ تمثيل البيانات بصريًا إحدى أهم المهام التي يؤديها عالم البيانات. فالصورة تساوي ألف كلمة، ويمكن أن يساعدك التمثيل المرئي على اكتشاف أنواع شتى من الجوانب المثيرة للاهتمام في بياناتك، مثل الارتفاعات المفاجئة والقيم الشاذة والتجمعات والاتجاهات وغيرها، ما يساعدك على فهم القصة التي تحاول بياناتك سردها.

في هذه الدروس الخمسة، ستستكشف بيانات مستمدة من الطبيعة، وتنشئ تصورات مرئية شيقة وجميلة باستخدام تقنيات متنوعة.

جهّز [بيئة Python المشتركة](../INSTALLATION.md) قبل فتح دفاتر الملاحظات (pandas وNumPy وMatplotlib وSeaborn وPyWaffle). شغّل كل دفتر ملاحظات مع تعيين دليله الخاص دليلَ عمل: تستخدم أمثلة README الخاصة بالدروس `../../data`، بينما تستخدم دفاتر الملاحظات المرجعية في `solution` المسار `../../../data`. تترك دفاتر الملاحظات الأولية التي تحتوي على العناوين فقط التحليل لك عمدًا. وبالنسبة إلى حزم R وأدلة العمل وعمليات التحقق من التنفيذ، اتبع [دليل إعداد R](R/README.md).

شغّل اختبارات Python المركّزة من جذر المستودع باستخدام `python -m unittest discover -s 3-Data-Visualization/tests -v`. فهي تنفّذ دفاتر الملاحظات المرجعية الأربعة ودفتر الارتباط ومقاطع Python البرمجية الإنجليزية في الدروس، وتحفظ الرسوم المعروضة ضمن `artifacts`المجلدات المستثناة، وتتحقق من النتائج العددية. ولمزيد من التدريب على التنبؤ بالطرق التقليدية، يطوّر مشروع Microsoft [التعلّم الآلي للمبتدئين](https://github.com/microsoft/ML-For-Beginners) هذه المهارات في استكشاف البيانات.

| رقم الموضوع | الموضوع | الدرس المرتبط | المؤلف |
| :-----------: | :--: | :-----------: | :----: |
| 1. | تصوير الكميات بيانيًا | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | تصوير التوزيعات بيانيًا | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | تصوير النسب بيانيًا | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | تصوير العلاقات بيانيًا | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | إنشاء تصورات مرئية هادفة | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## شكر وتقدير

أُعدّت هذه الدروس حول التصورات المرئية بمحبّة 🌸 على يد [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) و [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 مصدر بيانات إنتاج العسل في الولايات المتحدة مشروع Jessica Li على [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). أما [البيانات](https://usda.library.cornell.edu/concern/publications/rn301137d) فمستمدة من [وزارة الزراعة الأمريكية](https://www.nass.usda.gov/About_NASS/index.php).

🍄 بيانات فطر Agaricus/وLepiota مصدرها [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)، ونقّحها Hatteras Dunton. وهي تصف عينات افتراضية تمثل 23 نوعًا من الفطر ذي الصفائح، استنادًا إلى كتاب *دليل جمعية أودوبون الميداني لفطر أمريكا الشمالية* (1981). أُهديت مجموعة البيانات الأصلية إلى مستودع UCI للتعلّم الآلي عام 1987. وهذا تمرين تحليلي، وليس دليلًا للتعرّف على الفطر الصالح للأكل.

🦆 بيانات طيور مينيسوتا من [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) وجُمعت آليًا من [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) على يد Hannah Collins.

جميع مجموعات البيانات هذه مرخّصة بموجب [CC0: المشاع الإبداعي](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->