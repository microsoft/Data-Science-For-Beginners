# নবীনদের জন্য ডেটা সায়েন্স — একটি পাঠ্যক্রম

[![GitHub Codespaces-এ খুলুন](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=344191198)

[![GitHub লাইসেন্স](https://img.shields.io/github/license/microsoft/Data-Science-For-Beginners.svg)](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/LICENSE)
[![GitHub অবদানকারীরা](https://img.shields.io/github/contributors/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/graphs/contributors/)
[![GitHub সমস্যা](https://img.shields.io/github/issues/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/issues/)
[![GitHub পুল রিকোয়েস্ট](https://img.shields.io/github/issues-pr/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/pulls/)
[![পুল রিকোয়েস্ট স্বাগত](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub পর্যবেক্ষক](https://img.shields.io/github/watchers/microsoft/Data-Science-For-Beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/Data-Science-For-Beginners/watchers/)
[![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/Data-Science-For-Beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/Data-Science-For-Beginners/network/)
[![GitHub স্টার](https://img.shields.io/github/stars/microsoft/Data-Science-For-Beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/Data-Science-For-Beginners/stargazers/)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

Microsoft-এর Azure Cloud Advocates আনন্দের সঙ্গে ডেটা সায়েন্স নিয়ে ১০ সপ্তাহের, ২০টি পাঠের একটি পাঠ্যক্রম উপস্থাপন করছে। প্রতিটি পাঠে রয়েছে পাঠের আগে ও পরে কুইজ, পাঠটি সম্পন্ন করার লিখিত নির্দেশনা, একটি সমাধান এবং একটি অ্যাসাইনমেন্ট। আমাদের প্রকল্পভিত্তিক শিক্ষণপদ্ধতিতে কাজ করতে করতেই শেখা যায়—নতুন দক্ষতা মনে গেঁথে নেওয়ার এটি একটি পরীক্ষিত উপায়।

**আমাদের লেখকদের আন্তরিক ধন্যবাদ:** [Jasmine Greenaway](https://www.twitter.com/paladique), [Dmitry Soshnikov](http://soshnikov.com), [Nitya Narasimhan](https://twitter.com/nitya), [Jalen McGee](https://twitter.com/JalenMcG), [Jen Looper](https://twitter.com/jenlooper), [Maud Levy](https://twitter.com/maudstweets), [Tiffany Souterre](https://twitter.com/TiffanySouterre), [Christopher Harrison](https://www.twitter.com/geektrainer).

**🙏 বিশেষ ধন্যবাদ 🙏 [Microsoft Student Ambassador](https://studentambassadors.microsoft.com/) লেখক, পর্যালোচক এবং বিষয়বস্তুতে অবদানকারীদের,** বিশেষত Aaryan Arora, [Aditya Garg](https://github.com/AdityaGarg00), [Alondra Sanchez](https://www.linkedin.com/in/alondra-sanchez-molina/), [Ankita Singh](https://www.linkedin.com/in/ankitasingh007), [Anupam Mishra](https://www.linkedin.com/in/anupam--mishra/), [Arpita Das](https://www.linkedin.com/in/arpitadas01/), ChhailBihari Dubey, [Dibri Nsofor](https://www.linkedin.com/in/dibrinsofor), [Dishita Bhasin](https://www.linkedin.com/in/dishita-bhasin-7065281bb), [Majd Safi](https://www.linkedin.com/in/majd-s/), [Max Blum](https://www.linkedin.com/in/max-blum-6036a1186/), [Miguel Correa](https://www.linkedin.com/in/miguelmque/), [Mohamma Iftekher (Iftu) Ebne Jalal](https://twitter.com/iftu119), [Nawrin Tabassum](https://www.linkedin.com/in/nawrin-tabassum), [Raymond Wangsa Putra](https://www.linkedin.com/in/raymond-wp/), [Rohit Yadav](https://www.linkedin.com/in/rty2423), Samridhi Sharma, [Sanya Sinha](https://www.linkedin.com/mwlite/in/sanya-sinha-13aab1200),
[Sheena Narula](https://www.linkedin.com/in/sheena-narua-n/), [Tauqeer Ahmad](https://www.linkedin.com/in/tauqeerahmad5201/), Yogendrasingh Pawar, [Vidushi Gupta](https://www.linkedin.com/in/vidushi-gupta07/), [Jasleen Sondhi](https://www.linkedin.com/in/jasleen-sondhi/)

|![@sketchthedocs-এর স্কেচনোট https://sketchthedocs.dev](./sketchnotes/00-Title.png)|
|:---:|
| নবীনদের জন্য ডেটা সায়েন্স — _স্কেচনোট তৈরি করেছেন [@nitya](https://twitter.com/nitya)_ |

## 🌐 বহু ভাষায় সহায়তা

### অনুবাদ রক্ষণাবেক্ষণ করেন [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (ঐতিহ্যবাহী, হংকং)](../zh-HK/README.md) | [চীনা (ঐতিহ্যবাহী, ম্যাকাও)](../zh-MO/README.md) | [চীনা (ঐতিহ্যবাহী, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরীয় পিজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [ফারসি (ফারসি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে চান??**
>
> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যার ফলে ডাউনলোডের আকার উল্লেখযোগ্যভাবে বেড়ে যায়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/Data-Science-For-Beginners.git
> cd Data-Science-For-Beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/Data-Science-For-Beginners.git
> cd Data-Science-For-Beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু পাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**আপনি যদি আরও অনুবাদ চান, সমর্থিত ভাষাগুলোর তালিকা [এখানে](https://github.com/Azure/co-op-translator/blob/main/getting_started/supported-languages.md)**

#### আমাদের কমিউনিটিতে যোগ দিন 

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

কমিউনিটির আসন্ন সেশন এবং শেখার আলোচনা খুঁজুন [AI দিয়ে শিখুন](https://aka.ms/learnwithai/discord)। যোগ দেওয়ার আগে প্রতিটি ইভেন্টের তারিখ ও পূর্বশর্ত দেখে নিন।

## আপনি কি শিক্ষার্থী?

নিচের রিসোর্সগুলো দিয়ে শুরু করুন:

- [Microsoft Learn Student Hub](https://learn.microsoft.com/training/student-hub/) এখানে নতুনদের জন্য শেখার পথ এবং শিক্ষার্থীদের রিসোর্স রয়েছে। শিক্ষার্থীদের জন্য কোনো অফারের বর্তমান যোগ্যতা ও প্রাপ্যতা যাচাই করুন।
- [Microsoft Learn Student Ambassadors](https://studentambassadors.microsoft.com/) শিক্ষার্থীদের কারিগরি ও নেতৃত্বের দক্ষতা বিকাশের একটি কমিউনিটি। আবেদন করার আগে বর্তমান প্রোগ্রামের শর্তাবলি যাচাই করুন।

## শুরু করা

### 📚 ডকুমেন্টেশন

- **[অধ্যয়ন নির্দেশিকা](study_guide.md)** - দশ সপ্তাহের শেখার পথ, অগ্রগতি যাচাইয়ের ধাপ এবং নির্দেশিত অনুশীলন
- **[ইনস্টলেশন নির্দেশিকা](INSTALLATION.md)** - নতুনদের জন্য ধাপে ধাপে সেটআপ নির্দেশনা
- **[ব্যবহার নির্দেশিকা](USAGE.md)** - উদাহরণ এবং সাধারণ কর্মপ্রবাহ
- **[সমস্যা সমাধান](TROUBLESHOOTING.md)** - সাধারণ সমস্যার সমাধান
- **[অবদান রাখার নির্দেশিকা](CONTRIBUTING.md)** - এই প্রকল্পে কীভাবে অবদান রাখবেন
- **[শিক্ষকদের জন্য](for-teachers.md)** - পাঠদানের নির্দেশনা এবং শ্রেণিকক্ষের রিসোর্স
- **[যাচাইকরণ নির্দেশিকা](VALIDATION.md)** - ইংরেজি নমুনা যাচাই পুনরায় চালানো এবং ম্যানুয়াল/ক্লাউড যাচাইকরণের সীমা বোঝা
- **[পরিবর্তন তালিকা](CHANGELOG.md)** - ইংরেজি পাঠ্যক্রম এবং এর যাচাইকরণে কী পরিবর্তন হয়েছে

### 👨‍🎓 শিক্ষার্থীদের জন্য
>
> **সম্পূর্ণ নতুনদের জন্য**: ডেটা সায়েন্সে নতুন? শুরু করুন আমাদের [নতুনদের উপযোগী উদাহরণগুলো দিয়ে](examples/README.md)! এই সহজ, ভালোভাবে মন্তব্যযুক্ত উদাহরণগুলো পুরো পাঠ্যক্রমে যাওয়ার আগে প্রাথমিক বিষয়গুলো বুঝতে সাহায্য করবে।
> **[শিক্ষার্থীরা](https://aka.ms/student-page)**: নিজে এই পাঠ্যক্রমটি ব্যবহার করতে, পুরো রিপোটি ফর্ক করে অনুশীলনগুলো নিজে সম্পন্ন করুন—শুরু করুন বক্তৃতার আগের কুইজ দিয়ে। এরপর বক্তৃতাটি পড়ুন এবং বাকি কার্যক্রমগুলো সম্পন্ন করুন। সমাধানের কোড কপি না করে পাঠগুলো বুঝে প্রকল্পগুলো তৈরি করার চেষ্টা করুন; তবে সেই কোড পাওয়া যাবে /প্রকল্পভিত্তিক প্রতিটি পাঠের সমাধান ফোল্ডারে। আরেকটি উপায় হলো বন্ধুদের সঙ্গে একটি অধ্যয়ন দল গঠন করে একসঙ্গে বিষয়বস্তু শেষ করা। আরও পড়াশোনার জন্য আমরা সুপারিশ করি [Microsoft Learn](https://docs.microsoft.com/en-us/users/jenlooper-2911/collections/qprpajyoy3x0g7?WT.mc_id=academic-77958-bethanycheum).

**দ্রুত শুরু:**

1. দেখুন [ইনস্টলেশন নির্দেশিকা](INSTALLATION.md) আপনার পরিবেশ সেট আপ করতে
2. ব্যবহার করুন [অধ্যয়ন নির্দেশিকা](study_guide.md) আপনার শেখার পথ পরিকল্পনা করতে এবং [ব্যবহার নির্দেশিকা](USAGE.md) ব্যবহারিক কর্মপ্রবাহের জন্য
3. পাঠ ১ দিয়ে শুরু করে ধারাবাহিকভাবে এগিয়ে যান
4. কোর্স বা সেটআপ নিয়ে প্রশ্ন করুন [নির্দিষ্ট Discord চ্যানেলে](https://aka.ms/foundry/discord)

### 👩‍🏫 শিক্ষকদের জন্য

> **শিক্ষকরা**: আমরা [কিছু পরামর্শ অন্তর্ভুক্ত করেছি](for-teachers.md) এই পাঠ্যক্রম কীভাবে ব্যবহার করবেন সে বিষয়ে। আপনাদের মতামত পেলে আমরা আনন্দিত হব [নির্দিষ্ট Discord চ্যানেলে](https://aka.ms/foundry/discord)!

## দলের সঙ্গে পরিচিত হোন

[![প্রচারমূলক ভিডিও](../../ds-for-beginners.gif)](https://youtu.be/8mzavjQSMM4 "Promo video")

**GIF তৈরি করেছেন** [Mohit Jaisal](https://www.linkedin.com/in/mohitjaisal)

> 🎥 প্রকল্পটি এবং এটি তৈরি করা ব্যক্তিদের সম্পর্কে ভিডিও দেখতে ওপরের ছবিতে ক্লিক করুন!

## শিক্ষণপদ্ধতি

এই পাঠ্যক্রম তৈরির সময় আমরা দুটি শিক্ষণনীতিকে বেছে নিয়েছি: এটি প্রকল্পভিত্তিক করা এবং ঘন ঘন কুইজ অন্তর্ভুক্ত করা। এই ধারার শেষে শিক্ষার্থীরা ডেটা সায়েন্সের মৌলিক নীতিগুলো শিখবে, যার মধ্যে রয়েছে নৈতিক ধারণা, ডেটা প্রস্তুতি, ডেটা নিয়ে কাজ করার বিভিন্ন পদ্ধতি, ডেটা ভিজ্যুয়ালাইজেশন, ডেটা বিশ্লেষণ, বাস্তব জগতের ডেটা সায়েন্সের ব্যবহার এবং আরও অনেক কিছু।

এ ছাড়া, ক্লাসের আগে কম ঝুঁকির একটি কুইজ শিক্ষার্থীকে বিষয়টি শেখার লক্ষ্য নির্ধারণে সাহায্য করে, আর ক্লাসের পরের দ্বিতীয় কুইজটি শেখা বিষয় আরও ভালোভাবে মনে রাখতে সহায়তা করে। এই পাঠ্যক্রমটি নমনীয় ও আনন্দদায়কভাবে তৈরি করা হয়েছে; এটি সম্পূর্ণভাবে বা আংশিকভাবে অনুসরণ করা যায়। প্রকল্পগুলো ছোট পরিসরে শুরু হয় এবং ১০ সপ্তাহের চক্রের শেষে ক্রমশ জটিল হয়ে ওঠে।

> আমাদের [আচরণবিধি](CODE_OF_CONDUCT.md), [অবদান রাখার](CONTRIBUTING.md), [অনুবাদের](CONTRIBUTING.md#for-translations) নির্দেশিকা দেখুন। গঠনমূলক মতামত সাদরে স্বাগত!

## প্রতিটি পাঠে রয়েছে:

- ঐচ্ছিক স্কেচনোট
- ঐচ্ছিক সহায়ক ভিডিও
- পাঠের আগের প্রস্তুতিমূলক কুইজ
- লিখিত পাঠ
- প্রকল্পভিত্তিক পাঠের জন্য, প্রকল্পটি তৈরির ধাপে ধাপে নির্দেশিকা
- জ্ঞান যাচাই
- একটি চ্যালেঞ্জ
- সহায়ক পাঠ
- অ্যাসাইনমেন্ট
- [পাঠ-পরবর্তী কুইজ](https://ff-quizzes.netlify.app/en/)

> **কুইজ সম্পর্কে একটি নোট**: সব কুইজ Quiz-App ফোল্ডারে রয়েছে—মোট ৪০টি কুইজ, প্রতিটিতে তিনটি করে প্রশ্ন। পাঠের ভেতর থেকে এগুলোর লিংক দেওয়া হয়েছে, তবে কুইজ অ্যাপটি স্থানীয়ভাবে চালানো বা Azure-এ স্থাপন করা যায়; নির্দেশনা অনুসরণ করুন `quiz-app` ফোল্ডারে। এগুলো ধীরে ধীরে স্থানীয় ভাষায় অনূদিত হচ্ছে।

## 🎓 নবীনদের জন্য সহজবোধ্য উদাহরণ

**ডেটা সায়েন্সে নতুন??** আমরা একটি বিশেষ [উদাহরণ ডিরেক্টরি](examples/README.md) তৈরি করেছি, যেখানে শুরু করতে সাহায্য করার জন্য সহজ ও ভালোভাবে মন্তব্যযুক্ত কোড রয়েছে:

- 🌟 **হ্যালো ওয়ার্ল্ড** - আপনার প্রথম ডেটা সায়েন্স প্রোগ্রাম
- 📂 **ডেটা লোড করা** - ডেটাসেট পড়তে ও অন্বেষণ করতে শিখুন
- 📊 **সহজ বিশ্লেষণ** - পরিসংখ্যান গণনা করুন এবং ধরন খুঁজে বের করুন
- 📈 **মৌলিক ভিজ্যুয়ালাইজেশন** - চার্ট ও গ্রাফ তৈরি করুন
- 🔬 **বাস্তব প্রকল্প** - শুরু থেকে শেষ পর্যন্ত সম্পূর্ণ কর্মপ্রবাহ

প্রতিটি উদাহরণে প্রতিটি ধাপ ব্যাখ্যা করে বিস্তারিত মন্তব্য রয়েছে, যা একেবারে নতুনদের জন্য আদর্শ!

👉 **[উদাহরণগুলো দিয়ে শুরু করুন](examples/README.md)** 👈

## পাঠসমূহ


|![ @sketchthedocs-এর স্কেচনোট https://sketchthedocs.dev](./sketchnotes/00-Roadmap.png)|
|:---:|
| নবীনদের জন্য ডেটা সায়েন্স: রোডম্যাপ - _স্কেচনোট: [@nitya](https://twitter.com/nitya)_ |


| পাঠ নম্বর | বিষয় | পাঠের বিভাগ | শিক্ষণ-উদ্দেশ্য | লিংক করা পাঠ | লেখক |
| :-----------: | :----------------------------------------: | :--------------------------------------------------: | :-----------------------------------------------------------------------------------------------------------------------------------------------------------------------: | :---------------------------------------------------------------------: | :----: |
| 01 | ডেটা সায়েন্সের সংজ্ঞা | [ভূমিকা](1-Introduction/README.md) | ডেটা সায়েন্সের মৌলিক ধারণা এবং কৃত্রিম বুদ্ধিমত্তা, মেশিন লার্নিং ও বিগ ডেটার সঙ্গে এর সম্পর্ক সম্পর্কে জানুন। | [পাঠ](1-Introduction/01-defining-data-science/README.md) [ভিডিও](https://youtu.be/beZ7Mb_oz9I) | [দিমিত্রি](http://soshnikov.com) |
| 02 | ডেটা সায়েন্সের নীতিশাস্ত্র | [ভূমিকা](1-Introduction/README.md) | ডেটা নীতিশাস্ত্রের ধারণা, চ্যালেঞ্জ ও কাঠামো। | [পাঠ](1-Introduction/02-ethics/README.md) | [নিত্যা](https://twitter.com/nitya) |
| 03 | ডেটার সংজ্ঞা | [ভূমিকা](1-Introduction/README.md) | ডেটাকে কীভাবে শ্রেণিবদ্ধ করা হয় এবং এর সাধারণ উৎসগুলো কী। | [পাঠ](1-Introduction/03-defining-data/README.md) | [জেসমিন](https://www.twitter.com/paladique) |
| 04 | পরিসংখ্যান ও সম্ভাব্যতার পরিচিতি | [ভূমিকা](1-Introduction/README.md) | ডেটা বোঝার জন্য সম্ভাব্যতা ও পরিসংখ্যানের গাণিতিক কৌশল। | [পাঠ](1-Introduction/04-stats-and-probability/README.md) [ভিডিও](https://youtu.be/Z5Zy85g4Yjw) | [দিমিত্রি](http://soshnikov.com) |
| 05 | রিলেশনাল ডেটা নিয়ে কাজ | [ডেটা নিয়ে কাজ](2-Working-With-Data/README.md) | রিলেশনাল ডেটার পরিচিতি এবং Structured Query Language, যা SQL নামেও পরিচিত, ব্যবহার করে রিলেশনাল ডেটা অন্বেষণ ও বিশ্লেষণের প্রাথমিক ধারণা (উচ্চারণ “সি-কুয়েল”). | [পাঠ](2-Working-With-Data/05-relational-databases/README.md) | [ক্রিস্টোফার](https://www.twitter.com/geektrainer) |
| 06 | NoSQL ডেটা নিয়ে কাজ | [ডেটা নিয়ে কাজ](2-Working-With-Data/README.md) | নন-রিলেশনাল ডেটার পরিচিতি, এর বিভিন্ন ধরন এবং ডকুমেন্ট ডেটাবেস অন্বেষণ ও বিশ্লেষণের প্রাথমিক ধারণা। | [পাঠ](2-Working-With-Data/06-non-relational/README.md) | [জেসমিন](https://twitter.com/paladique)|
| 07 | Python নিয়ে কাজ | [ডেটা নিয়ে কাজ](2-Working-With-Data/README.md) | Pandas-এর মতো লাইব্রেরি ব্যবহার করে ডেটা অন্বেষণের জন্য Python ব্যবহারের প্রাথমিক বিষয়। Python প্রোগ্রামিং সম্পর্কে ভিত্তিগত ধারণা থাকা বাঞ্ছনীয়। | [পাঠ](2-Working-With-Data/07-python/README.md) [ভিডিও](https://youtu.be/dZjWOGbsN4Y) | [দিমিত্রি](http://soshnikov.com) |
| 08 | ডেটা প্রস্তুতি | [ডেটা নিয়ে কাজ](2-Working-With-Data/README.md) | অনুপস্থিত, ভুল বা অসম্পূর্ণ ডেটার সমস্যা সামলাতে ডেটা পরিষ্কার ও রূপান্তরের কৌশলসংক্রান্ত বিষয়সমূহ। | [পাঠ](2-Working-With-Data/08-data-preparation/README.md) | [জেসমিন](https://www.twitter.com/paladique) |
| 09 | পরিমাণের ভিজ্যুয়ালাইজেশন | [ডেটা ভিজ্যুয়ালাইজেশন](3-Data-Visualization/README.md) | পাখির ডেটা ভিজ্যুয়ালাইজ করতে Matplotlib কীভাবে ব্যবহার করতে হয় তা শিখুন 🦆 | [পাঠ](3-Data-Visualization/09-visualization-quantities/README.md) | [জেন](https://twitter.com/jenlooper) |
| 10 | ডেটার বণ্টনের ভিজ্যুয়ালাইজেশন | [ডেটা ভিজ্যুয়ালাইজেশন](3-Data-Visualization/README.md) | একটি ব্যবধানের মধ্যে পর্যবেক্ষণ ও প্রবণতা ভিজ্যুয়ালাইজ করা। | [পাঠ](3-Data-Visualization/10-visualization-distributions/README.md) | [জেন](https://twitter.com/jenlooper) |
| 11 | অনুপাতের ভিজ্যুয়ালাইজেশন | [ডেটা ভিজ্যুয়ালাইজেশন](3-Data-Visualization/README.md) | বিচ্ছিন্ন ও গুচ্ছবদ্ধ শতাংশ ভিজ্যুয়ালাইজ করা। | [পাঠ](3-Data-Visualization/11-visualization-proportions/README.md) | [জেন](https://twitter.com/jenlooper) |
| 12 | সম্পর্কের ভিজ্যুয়ালাইজেশন | [ডেটা ভিজ্যুয়ালাইজেশন](3-Data-Visualization/README.md) | ডেটার বিভিন্ন সেট ও তাদের চলকের মধ্যে সংযোগ এবং পারস্পরিক সম্পর্ক ভিজ্যুয়ালাইজ করা। | [পাঠ](3-Data-Visualization/12-visualization-relationships/README.md) | [জেন](https://twitter.com/jenlooper) |
| 13 | অর্থবহ ভিজ্যুয়ালাইজেশন | [ডেটা ভিজ্যুয়ালাইজেশন](3-Data-Visualization/README.md) | কার্যকর সমস্যা সমাধান ও অন্তর্দৃষ্টির জন্য আপনার ভিজ্যুয়ালাইজেশনকে মূল্যবান করে তোলার কৌশল ও নির্দেশনা। | [পাঠ](3-Data-Visualization/13-meaningful-visualizations/README.md) | [জেন](https://twitter.com/jenlooper) |
| 14 | ডেটা সায়েন্স জীবনচক্রের পরিচিতি | [জীবনচক্র](4-Data-Science-Lifecycle/README.md) | ডেটা সায়েন্স জীবনচক্র এবং এর প্রথম ধাপ—ডেটা সংগ্রহ ও আহরণ—এর পরিচিতি। | [পাঠ](4-Data-Science-Lifecycle/14-Introduction/README.md) | [জেসমিন](https://twitter.com/paladique) |
| 15 | বিশ্লেষণ | [জীবনচক্র](4-Data-Science-Lifecycle/README.md) | ডেটা সায়েন্স জীবনচক্রের এই পর্যায়ে ডেটা বিশ্লেষণের কৌশলগুলোর ওপর জোর দেওয়া হয়েছে। | [পাঠ](4-Data-Science-Lifecycle/15-analyzing/README.md) | [জেসমিন](https://twitter.com/paladique) |
| 16 | যোগাযোগ | [জীবনচক্র](4-Data-Science-Lifecycle/README.md) | ডেটা সায়েন্স জীবনচক্রের এই পর্যায়ে ডেটা থেকে পাওয়া অন্তর্দৃষ্টি এমনভাবে উপস্থাপনের ওপর জোর দেওয়া হয়েছে, যাতে সিদ্ধান্তগ্রহণকারীদের তা বুঝতে সুবিধা হয়। | [পাঠ](4-Data-Science-Lifecycle/16-communication/README.md) | [জেলেন](https://twitter.com/JalenMcG) |
| 17 | ক্লাউডে ডেটা সায়েন্স | [ক্লাউড ডেটা](5-Data-Science-In-Cloud/README.md) | এই পাঠমালায় ক্লাউডে ডেটা সায়েন্স এবং এর সুবিধাগুলোর পরিচয় দেওয়া হয়েছে। | [পাঠ](5-Data-Science-In-Cloud/17-Introduction/README.md) | [টিফানি](https://twitter.com/TiffanySouterre) এবং [মড](https://twitter.com/maudstweets) |
| 18 | ক্লাউডে ডেটা সায়েন্স | [ক্লাউড ডেটা](5-Data-Science-In-Cloud/README.md) | লো-কোড টুল ব্যবহার করে মডেল প্রশিক্ষণ। |[পাঠ](5-Data-Science-In-Cloud/18-Low-Code/README.md) | [টিফানি](https://twitter.com/TiffanySouterre) এবং [মড](https://twitter.com/maudstweets) |
| 19 | ক্লাউডে ডেটা সায়েন্স | [ক্লাউড ডেটা](5-Data-Science-In-Cloud/README.md) | Azure Machine Learning Studio দিয়ে মডেল স্থাপন। | [পাঠ](5-Data-Science-In-Cloud/19-Azure/README.md)| [টিফানি](https://twitter.com/TiffanySouterre) এবং [মড](https://twitter.com/maudstweets) |
| 20 | বাস্তব জগতে ডেটা সায়েন্স | [বাস্তব জগতে](6-Data-Science-In-Wild/README.md) | বাস্তব জগতে ডেটা সায়েন্সনির্ভর প্রকল্প। | [পাঠ](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | [নিত্যা](https://twitter.com/nitya) |

## GitHub Codespaces

এই নমুনাটি Codespace-এ খুলতে নিচের ধাপগুলো অনুসরণ করুন:

1. Code ড্রপ-ডাউন মেনুতে ক্লিক করে Open with Codespaces বিকল্পটি নির্বাচন করুন।
2. প্যানের নিচে + New codespace নির্বাচন করুন।
আরও তথ্যের জন্য দেখুন [GitHub ডকুমেন্টেশন](https://docs.github.com/en/codespaces/developing-in-codespaces/creating-a-codespace-for-a-repository#creating-a-codespace).

## VSCode Remote - Containers

আপনার স্থানীয় কম্পিউটার ও VSCode ব্যবহার করে VS Code Remote - Containers এক্সটেনশনের মাধ্যমে এই রিপোজিটরিটি একটি কনটেইনারে খুলতে নিচের ধাপগুলো অনুসরণ করুন:

পরিবেশটির সঙ্গে VS Code-এর Python ও Jupyter এক্সটেনশন ব্যবহার করুন [ইনস্টলেশন নির্দেশিকা](INSTALLATION.md)। এই রিপোজিটরিতে কোনো `.devcontainer` কনফিগারেশন অন্তর্ভুক্ত নেই। কাস্টম কনটেইনার তৈরি করলে একই কোর্স-নির্ভরতা প্রোফাইল ইনস্টল করুন এবং শিক্ষার্থীদের সঙ্গে ব্যবহারের আগে তা যাচাই করুন; রিপোজিটরিটি কনটেইনারে খুললেই কোর্সটি স্বয়ংক্রিয়ভাবে ইনস্টল হয় না।

## অফলাইনে ব্যবহার

আপনি এই ডকুমেন্টেশন স্থানীয়ভাবে পরিবেশন করতে পারেন [Docsify](https://docsify.js.org/#/)। রিপোজিটরিটি ক্লোন করুন, [Docsify ইনস্টল করুন](https://docsify.js.org/#/quickstart), তারপর চালান `docsify serve` এর রুট থেকে এবং খুলুন `http://localhost:3000`। CDN সম্পদ, ভিডিও, বাহ্যিক ডেটাসেট এবং ক্লাউড অনুশীলনের জন্য এখনও ইন্টারনেট সংযোগ প্রয়োজন। ইনস্টল করা Python লাইব্রেরি ও অন্তর্ভুক্ত ডেটাসেট অফলাইনে ব্যবহার করা যায়; অফলাইন ক্লাসের আগে আপনার বেছে নেওয়া কার্যক্রমগুলো পরীক্ষা করে নিন।

> মনে রাখবেন, Docsify-তে নোটবুক রেন্ডার হবে না। তাই নোটবুক চালানোর প্রয়োজন হলে VS Code-এ Python kernel চালু করে আলাদাভাবে তা করুন।

### পাঠ্যক্রম PDF-এ রপ্তানি করুন

Node.js 22.12 বা তার পরের সংস্করণ ব্যবহার করে রিপোজিটরির রুট থেকে এই কমান্ডগুলো চালান:

```sh
npm ci
npm run convert
```

রক্ষণাবেক্ষণাধীন [`md-to-pdf`](https://github.com/simonhaenisch/md-to-pdf) রেন্ডারারটি
তৈরি করতে Puppeteer ব্যবহার করে `pdf/readme.pdf`। ইনস্টলেশনের সময় Chrome ডাউনলোড করা হয়
পরীক্ষার জন্য, তাই ইন্টারনেট সংযোগ ও [Chrome-এর সিস্টেম নির্ভরতা](https://pptr.dev/guides/system-requirements)
প্রয়োজন। এর বদলে আগে থেকে ইনস্টল করা সামঞ্জস্যপূর্ণ Chrome ব্যবহার করতে সেট করুন
`PUPPETEER_SKIP_DOWNLOAD=true` ইনস্টল করার আগে এবং
`PUPPETEER_EXECUTABLE_PATH` রূপান্তরের আগে সেটিকে এক্সিকিউটেবল ফাইলের পাথে নির্দেশ করুন।

`docsifytopdf.js` কনফিগারেশন ফাইল হিসেবে থেকে যায়: `contents` সাইডবারের ফাইলগুলোর তালিকা দেয়
যেগুলোর স্থানীয় Markdown লিংক ক্রমানুসারে প্রসারিত করা হয়; `pathToPublic` PDF-এর
গন্তব্য নির্ধারণ করে; `pdfOptions` Puppeteer-এর PDF বিকল্পগুলো পাঠায় (যার মধ্যে মার্জিনও রয়েছে);
`emulateMedia` নির্ধারণ করে `print` অথবা `screen`। পাঠ-সাপেক্ষ Markdown ও HTML
ছবিগুলো প্রতিটি পাঠের অবস্থান থেকে খুঁজে নেওয়া হয়, আর রপ্তানি করা অধ্যায়গুলোর মধ্যকার লিংক হয়ে যায়
PDF-এর অভ্যন্তরীণ লিংক। অন্যান্য স্থানীয় ফাইলের লিংকগুলো checkout-কে নির্দেশ করে। দূরবর্তী
ছবির জন্য ইন্টারনেট সংযোগ প্রয়োজন। এতে পাঠের Markdown রপ্তানি হয়, নোটবুক বা
Docsify প্লাগইন নয়।

ব্যবহার করলে `removeTemp: true`, কোনো মধ্যবর্তী ফাইল লেখা হয় না; সেটিকে `false` করলে
পরীক্ষার জন্য PDF-এর পাশে একত্রিত HTML রাখা হয়। স্থানীয় অধ্যায়
বা ছবি অনুপস্থিত থাকলে, অসমর্থিত কনফিগারেশন বিকল্প থাকলে, অথবা রেন্ডারিংয়ে ত্রুটি হলে কমান্ডটি
শূন্য নয় এমন এক্সিট কোড দিয়ে ব্যর্থ হয়। কেবল বিশ্বস্ত রিপোজিটরির বিষয়বস্তু রূপান্তর করুন:
Markdown-এ HTML থাকতে পারে, আর রেন্ডারারটি অল্প সময়ের জন্য checkout-কে স্থানীয়ভাবে পরিবেশন করে।
অন্য কনফিগারেশন ব্যবহার করতে চালান `npm run convert -- path/to/config.js`
(কনফিগার করা সব পাথ রিপোজিটরির রুটের সাপেক্ষে থাকে).

চালান `npm run test:pdf` নির্দিষ্ট অ্যাডাপ্টার পরীক্ষা এবং স্থানীয় ছবি-সহ বাস্তব PDF
রূপান্তর পরীক্ষা করতে। তৈরি করা PDF এবং রেখে দেওয়া HTML স্থানীয় আর্টিফ্যাক্ট; এগুলো
কমিট করবেন না।

## অন্যান্য পাঠ্যক্রম

আমাদের দল অন্যান্য পাঠ্যক্রমও তৈরি করে! দেখে নিন:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![নবীনদের জন্য LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![নবীনদের জন্য LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![নবীনদের জন্য LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / এজেন্ট
[![নবীনদের জন্য AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নবীনদের জন্য Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নবীনদের জন্য MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নবীনদের জন্য AI এজেন্ট](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### জেনারেটিভ AI সিরিজ
[![নবীনদের জন্য জেনারেটিভ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ এআই (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### মূল শিক্ষা
[![শিক্ষানবিশদের জন্য মেশিন লার্নিং](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![শিক্ষানবিশদের জন্য ডেটা সায়েন্স](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![শিক্ষানবিশদের জন্য এআই](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![শিক্ষানবিশদের জন্য সাইবার নিরাপত্তা](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![শিক্ষানবিশদের জন্য ওয়েব ডেভেলপমেন্ট](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![শিক্ষানবিশদের জন্য IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![শিক্ষানবিশদের জন্য XR ডেভেলপমেন্ট](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot সিরিজ
[![এআই-সহযুগল প্রোগ্রামিংয়ের জন্য Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C-এর জন্য Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot অ্যাডভেঞ্চার](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## সহায়তা পান

**সমস্যার সম্মুখীন হচ্ছেন?** আমাদের দেখুন [সমস্যা সমাধানের নির্দেশিকা](TROUBLESHOOTING.md) সাধারণ সমস্যার সমাধানের জন্য।

কোর্স বা সেটআপ-সংক্রান্ত প্রশ্ন থাকলে জিজ্ঞাসা করুন [নির্দিষ্ট Discord চ্যানেলে](https://aka.ms/foundry/discord).
পুনরুৎপাদনযোগ্য কোনো পাঠ বা নমুনার ত্রুটি জানাতে, [একটি ইস্যু খুলুন](https://github.com/microsoft/Data-Science-For-Beginners/issues)
পাঠ, ধাপ এবং পরিবেশের সংস্করণ উল্লেখ করুন; পরিচয়পত্র বা ব্যক্তিগত তথ্য দেবেন না।

এই পাঠ্যক্রমে ডেটা সায়েন্স এবং ধ্রুপদি মেশিন লার্নিংয়ের ওপর গুরুত্ব দেওয়া হয়েছে। আপনি যদি
জেনারেটিভ এআই এবং Microsoft Foundry সম্পর্কে আলাদা একটি পরিচিতি চান, তাহলে এগিয়ে যান
[শিক্ষানবিশদের জন্য জেনারেটিভ এআই](https://github.com/microsoft/generative-ai-for-beginners).
এই সম্প্রসারণের জন্য নিম্নলিখিত কমিউনিটি লিংকগুলো ঐচ্ছিক সহায়ক সংস্থান:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Microsoft Foundry পণ্য সম্পর্কে মতামত জানাতে, এখানে যান:

[![Microsoft Foundry ডেভেলপার ফোরাম](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->