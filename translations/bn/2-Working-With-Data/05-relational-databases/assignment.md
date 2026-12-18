# বিমানবন্দরের তথ্য প্রদর্শন

আপনাকে একটি [ডেটাবেস](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) নির্মিত [SQLite](https://sqlite.org/index.html) এর ওপর, যাতে বিমানবন্দর সম্পর্কে তথ্য রয়েছে। স্কিমাটি নিচে দেখানো হয়েছে। আপনি [SQLite এক্সটেনশনটি](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) তে [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ব্যবহার করে বিভিন্ন শহরের বিমানবন্দরের তথ্য প্রদর্শন করবেন।

## নির্দেশনা

অ্যাসাইনমেন্টটি শুরু করতে আপনাকে কয়েকটি ধাপ সম্পন্ন করতে হবে। কিছু টুল ইনস্টল করতে হবে এবং নমুনা ডেটাবেসটি ডাউনলোড করতে হবে।

### আপনার সিস্টেম সেটআপ করুন

ডেটাবেসটির সঙ্গে কাজ করতে আপনি Visual Studio Code এবং SQLite এক্সটেনশন ব্যবহার করতে পারেন।

1. এখানে যান [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) এবং Visual Studio Code ইনস্টল করার নির্দেশনা অনুসরণ করুন
1. ইনস্টল করুন [SQLite এক্সটেনশনটি](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace পৃষ্ঠায় দেওয়া নির্দেশনা অনুযায়ী

### ডেটাবেসটি ডাউনলোড করে খুলুন

এরপর আপনি ডেটাবেসটি ডাউনলোড করে খুলবেন।

1. ডাউনলোড করুন [GitHub থেকে ডেটাবেস ফাইলটি](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) এবং একটি ডিরেক্টরিতে সংরক্ষণ করুন
1. Visual Studio Code খুলুন
1. নির্বাচন করে SQLite এক্সটেনশনে ডেটাবেসটি খুলুন **Ctl-Shift-P** (অথবা **Cmd-Shift-P** Mac-এ) এবং টাইপ করুন `SQLite: Open database`
1. নির্বাচন করুন **ফাইল থেকে ডেটাবেস বেছে নিন** এবং খুলুন **airports.db** আপনি আগে ডাউনলোড করেছেন এমন ফাইলটি
1. ডেটাবেসটি খোলার পর (স্ক্রিনে কোনো পরিবর্তন দেখতে পাবেন না), নতুন কোয়েরি উইন্ডো তৈরি করতে নির্বাচন করুন **Ctl-Shift-P** (অথবা **Cmd-Shift-P** Mac-এ) এবং টাইপ করুন `SQLite: New query`

খোলার পর, নতুন কোয়েরি উইন্ডোটি ডেটাবেসে SQL স্টেটমেন্ট চালাতে ব্যবহার করা যাবে। আপনি কমান্ডটি ব্যবহার করতে পারেন **Ctl-Shift-Q** (অথবা **Cmd-Shift-Q** Mac-এ) ডেটাবেসে কোয়েরি চালানোর জন্য।

> [!NOTE] 
> SQLite এক্সটেনশন সম্পর্কে আরও তথ্যের জন্য, আপনি দেখতে পারেন [ডকুমেন্টেশন](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## ডেটাবেস স্কিমা

ডেটাবেসের স্কিমা হলো এর টেবিলের নকশা ও কাঠামো। **airports** ডেটাবেসে দুটি টেবিল রয়েছে, `cities`, যাতে যুক্তরাজ্য ও আয়ারল্যান্ডের শহরগুলোর তালিকা রয়েছে, এবং `airports`, যাতে সব বিমানবন্দরের তালিকা রয়েছে। কিছু শহরে একাধিক বিমানবন্দর থাকতে পারে বলে তথ্য সংরক্ষণের জন্য দুটি টেবিল তৈরি করা হয়েছে। এই অনুশীলনে আপনি বিভিন্ন শহরের তথ্য প্রদর্শন করতে join ব্যবহার করবেন।

| শহর           |
| ---------------- |
| id (প্রাথমিক কী, পূর্ণসংখ্যা) |
| শহর (টেক্সট)      |
| দেশ (টেক্সট)   |

| বিমানবন্দর                         |
| -------------------------------- |
| id (প্রাথমিক কী, পূর্ণসংখ্যা)                 |
| নাম (টেক্সট)                      |
| কোড (টেক্সট)                      |
| city_id (এর id-এর সঙ্গে ফরেন কী **শহর**) |

## অ্যাসাইনমেন্ট

নিচের তথ্য ফেরত দেওয়ার জন্য কোয়েরি তৈরি করুন:

1. সব শহরের নাম `Cities` টেবিলে
1. আয়ারল্যান্ডের সব শহর `Cities` টেবিলে
1. সব বিমানবন্দরের নাম, সেগুলোর শহর ও দেশসহ
1. যুক্তরাজ্যের লন্ডনের সব বিমানবন্দর

## মূল্যায়ন মানদণ্ড

| উৎকৃষ্ট | যথেষ্ট | উন্নতি প্রয়োজন |
| --------- | -------- | ----------------- |
| চারটি কার্যকর, শুধু-পঠনযোগ্য কোয়েরি চাওয়া কলাম ও সঠিক সারি ফেরত দেয়; মিলে না এমন বিমানবন্দরগুলোর ব্যাখ্যা দেয় | অন্তত তিনটি কোয়েরি কাজ করে, তবে join বা ব্যাখ্যা আরও স্পষ্ট করা দরকার | তিনটির কম কোয়েরি সঠিক, অথবা মিলের কী ছাড়া join করা হয়েছে |

## রেফারেন্স কোয়েরি ও যাচাই

রিপোজিটরিতে আগে থেকেই রয়েছে `airports.db`; ক্লোন করার পর ডাউনলোডের প্রয়োজন নেই। SQLite-সমর্থিত এডিটর অথবা Python-এর স্ট্যান্ডার্ড লাইব্রেরি `sqlite3` দিয়ে এটি স্থানীয়ভাবে কোয়েরি করা যায়। সারির সংখ্যা মেলানোর জন্য ডেটাবেস সম্পাদনা করবেন না।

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

বান্ডেল করা সংস্করণে প্রত্যাশিত সংখ্যা **170**, **16**, **180** এবং **6** সারি। মোট ১৮১টি বিমানবন্দর আছে, তবে একটির সঙ্গে কোনো শহর মেলে না; inner join সেটিকে বাদ দেয়। এটি খুঁজে বের করতে ব্যবহার করুন একটি `LEFT JOIN` এবং `WHERE cities.id IS NULL`। কী-গুলো অনন্য না হলে join-এর ফলে সারির সংখ্যাও বেড়ে যেতে পারে, তাই টেবিলের আকার সমান ধরে না নিয়ে সব সময় কী-গুলো পরীক্ষা করুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->