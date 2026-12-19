# দৃশ্যায়ন

![ল্যাভেন্ডার ফুলের ওপর একটি মৌমাছি](../../../translated_images/bn/bee.0aa1d91132b12e3a.webp)
> ছবি তুলেছেন <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> এ <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


ডেটা দৃশ্যায়ন করা একজন ডেটা বিজ্ঞানীর সবচেয়ে গুরুত্বপূর্ণ কাজগুলোর একটি। একটি ছবি হাজার শব্দের সমান, আর দৃশ্যায়নের মাধ্যমে আপনি আপনার ডেটার নানা আকর্ষণীয় বৈশিষ্ট্য—যেমন হঠাৎ বৃদ্ধি, ব্যতিক্রমী মান, গুচ্ছ, প্রবণতা—চিহ্নিত করতে পারেন, যা আপনার ডেটা কী গল্প বলছে তা বুঝতে সাহায্য করে।

এই পাঁচটি পাঠে, আপনি প্রকৃতি থেকে সংগৃহীত ডেটা নিয়ে কাজ করবেন এবং বিভিন্ন কৌশল ব্যবহার করে আকর্ষণীয় ও সুন্দর দৃশ্যায়ন তৈরি করবেন।

খুলবার আগে [শেয়ার করা Python পরিবেশটি](../INSTALLATION.md) নোটবুকগুলো (pandas, NumPy, Matplotlib, Seaborn এবং PyWaffle)। `../../data`অন্যদিকে, `solution` ব্যবহার করে `../../../data`। শুধু শিরোনাম থাকা স্টার্টার নোটবুকগুলোতে বিশ্লেষণের কাজটি ইচ্ছাকৃতভাবেই আপনার জন্য রাখা হয়েছে। R প্যাকেজ, কার্যকরী ডিরেক্টরি এবং সম্পাদন পরীক্ষা সম্পর্কে জানতে, অনুসরণ করুন [R সেটআপ নির্দেশিকা](R/README.md).

রিপোজিটরির মূল ডিরেক্টরি থেকে নির্দিষ্ট Python যাচাইগুলো চালান `python -m unittest discover -s 3-Data-Visualization/tests -v`। এগুলো চারটি রেফারেন্স নোটবুক, correlation নোটবুক এবং ইংরেজি Python পাঠের কোড অংশগুলো চালায়, রেন্ডার করা প্লটগুলো উপেক্ষিত `artifacts`আরও অনুশীলনের জন্য ধ্রুপদি পূর্বাভাস নিয়ে কাজ করতে, Microsoft-এর [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) এই ডেটা অন্বেষণের দক্ষতাগুলোর ওপর ভিত্তি করে তৈরি।

| বিষয় নম্বর | বিষয় | সংযুক্ত পাঠ | লেখক |
| :-----------: | :--: | :-----------: | :----: |
| 1. | পরিমাণের দৃশ্যায়ন | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | বণ্টনের দৃশ্যায়ন | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | অনুপাতের দৃশ্যায়ন | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | সম্পর্কের দৃশ্যায়ন | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | অর্থবহ দৃশ্যায়ন তৈরি | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## কৃতজ্ঞতা

এই দৃশ্যায়ন পাঠগুলো 🌸 সহযোগিতায় লিখেছেন [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) এবং [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 মার্কিন মধু উৎপাদনের ডেটা Jessica Li-এর প্রকল্প থেকে নেওয়া হয়েছে [Kaggle](https://www.kaggle.com/jessicali9530/honey-production)। [ডেটাটি](https://usda.library.cornell.edu/concern/publications/rn301137d) থেকে নেওয়া হয়েছে [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus-/Lepiota মাশরুমের ডেটা সংগ্রহ করা হয়েছে [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)থেকে; Hatteras Dunton এটি সংশোধন করেছেন। এতে ফুলকা-যুক্ত মাশরুমের ২৩টি প্রজাতির সঙ্গে সম্পর্কিত কাল্পনিক নমুনার বিবরণ রয়েছে, যার ভিত্তি *The Audubon Society Field Guide to North American Mushrooms* (1981)। মূল ডেটাসেটটি ১৯৮৭ সালে UCI Machine Learning Repository-তে দান করা হয়েছিল। এটি বিশ্লেষণের অনুশীলন, ভক্ষণযোগ্য মাশরুম শনাক্ত করার নির্দেশিকা নয়।

🦆 মিনেসোটার পাখিদের ডেটা নেওয়া হয়েছে [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) থেকে; সংগ্রহ করা হয়েছে [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) থেকে Hannah Collins-এর দ্বারা।

এই সব ডেটাসেটের লাইসেন্স [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->