# ইনস্টলেশন নির্দেশিকা

এই নির্দেশিকা আপনাকে Data Science for Beginners পাঠ্যক্রম নিয়ে কাজ করার জন্য আপনার পরিবেশ সেটআপ করতে সাহায্য করবে।

## সূচিপত্র

- [পূর্বশর্ত](#prerequisites)
- [দ্রুত শুরু করার বিকল্প](#quick-start-options)
- [স্থানীয় ইনস্টলেশন](#local-installation)
- [ইনস্টলেশন যাচাই](#verify-your-installation)

## পূর্বশর্ত

শুরু করার আগে আপনার থাকতে হবে:

- কমান্ড লাইনের প্রাথমিক ধারণা/টার্মিনাল
- একটি GitHub অ্যাকাউন্ট (বিনামূল্যে)
- প্রাথমিক সেটআপের জন্য স্থিতিশীল ইন্টারনেট সংযোগ

## দ্রুত শুরু করার বিকল্প

### বিকল্প ১: GitHub Codespaces

GitHub Codespaces আপনার ব্রাউজারে একটি ডেভেলপমেন্ট মেশিন দেয়। এই রিপোজিটরিতে কোনো কাস্টম Dev Container কনফিগারেশন নেই, তাই Codespace খুললে কোর্সের নির্ভরতাগুলো **ইনস্টল** হয় না।

1. এখানে যান: [রিপোজিটরি](https://github.com/microsoft/Data-Science-For-Beginners)
2. ক্লিক করুন **Code** ড্রপডাউন মেনুতে
3. নির্বাচন করুন **Codespaces** ট্যাব
4. ক্লিক করুন **Create codespace on main**
5. পরিবেশটি প্রস্তুত হওয়া পর্যন্ত অপেক্ষা করুন, তারপর এর টার্মিনালে নিচের ৩–৫ নম্বর ধাপ অনুসরণ করুন।

আপনার অ্যাকাউন্টের Codespaces ব্যবহারের সীমা যাচাই করুন এবং কাজ শেষ হলে Codespace বন্ধ করুন। ব্রাউজার-ভিত্তিক ডেভেলপমেন্ট সুবিধাজনক, তবে ব্যবহারের সীমার অতিরিক্ত কম্পিউটিং খরচ হতে পারে।

### বিকল্প ২: স্থানীয়ভাবে ডেভেলপমেন্ট

নিজের কম্পিউটারে কাজ করতে, নিচের বিস্তারিত নির্দেশাবলি অনুসরণ করুন।

## স্থানীয় ইনস্টলেশন

### ধাপ ১: Git ইনস্টল করুন

রিপোজিটরি ক্লোন করতে এবং আপনার পরিবর্তনগুলো ট্র্যাক করতে Git প্রয়োজন।

**Windows:**

- ডাউনলোড করুন [git-scm.com থেকে](https://git-scm.com/download/win)
- ডিফল্ট সেটিংস ব্যবহার করে ইনস্টলারটি চালান

**macOS:**

- Homebrew দিয়ে ইনস্টল করুন: `brew install git`
- অথবা ডাউনলোড করুন [git-scm.com থেকে](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### ধাপ ২: রিপোজিটরি ক্লোন করুন

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### ধাপ ৩: Python এবং Jupyter ইনস্টল করুন

পুনরুৎপাদনযোগ্য শিক্ষণ-ভিত্তি হলো **CPython 3.13.5**. কোর্সের নির্ভরতা
প্রোফাইলে Python 3.12 এবং Python 3.13-এর বর্তমান রক্ষণাবেক্ষণ সংস্করণও সমর্থিত;
CI Linux ও Windows-এ এগুলোর পাশাপাশি নির্দিষ্ট ভিত্তি সংস্করণটিও পরীক্ষা করে।

**নিরাপত্তা-সংক্রান্ত নোট:** 3.13.5 একটি পুরোনো প্যাচ সংস্করণ, সর্বশেষ নিরাপত্তা
সংস্করণ নয়। শুধু
পাঠ অনুসরণ করার জন্য বিদ্যমান রক্ষণাবেক্ষণাধীন পরিবেশকে পুরোনো সংস্করণে নামিয়ে আনবেন না। নতুন দৈনন্দিন কাজের জন্য সমর্থিত 3.13-এর বর্তমান প্যাচ সংস্করণ ব্যবহার করুন; এই নির্দিষ্ট শিক্ষণ-ভিত্তি পুনরুৎপাদনের জন্য আলাদা 3.13.5 পরিবেশ ব্যবহার করুন।
এই নির্দিষ্ট শিক্ষণ-ভিত্তি পুনরুৎপাদনের জন্য আলাদা 3.13.5 পরিবেশ ব্যবহার করুন।
এখানে [3.13.5 সংস্করণের পৃষ্ঠা](https://www.python.org/downloads/release/python-3135/)
এর আনুষ্ঠানিক ইনস্টলারগুলো পাওয়া যাবে।

কোর্সের নির্ভরতাগুলো পুরোনো গ্লোবাল Python পরিবেশের সঙ্গে একত্র করবেন না।
Azure Machine Learning পাঠগুলোর জন্য আলাদা পরিবেশ এবং অনুমতি
চেকলিস্ট রয়েছে [পাঠ ১৯-এ](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. সমর্থিত Python 3.13 ইনস্টলার ডাউনলোড করুন [python.org থেকে](https://www.python.org/downloads/)অথবা উপরে লিংক করা নির্দিষ্ট ভিত্তি সংস্করণটি ব্যবহার করুন।
2. ইনস্টলেশনের সময়, “Add Python to PATH” নির্বাচন করুন
3. ইনস্টলেশন যাচাই করুন:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

যদি এটি সমর্থিত 3.12–/3.13 সীমার বাইরে হয়, তাহলে সমর্থিত ইন্টারপ্রেটার ইনস্টল করুন
আপনার ডিস্ট্রিবিউশনের নির্দেশনা বা অনুমোদিত সংস্করণ ব্যবস্থাপক ব্যবহার করে।
অপারেটিং সিস্টেমের নিজস্ব Python প্রতিস্থাপন করবেন না। macOS বা/Linux-এ, ব্যবহার করুন
যাচাইকৃত ইন্টারপ্রেটারের কমান্ডটি (যেমন `python3.13`) এর পরিবর্তে `python`
নিচে ভার্চুয়াল পরিবেশ তৈরি করতে।

### ধাপ ৪: Python পরিবেশ সেটআপ করুন

নির্ভরতাগুলো আলাদা রাখতে ভার্চুয়াল পরিবেশ ব্যবহার করার পরামর্শ দেওয়া হয়।

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**কমান্ড প্রম্পট:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

আপনার প্রতিষ্ঠান PowerShell অ্যাক্টিভেশন সীমাবদ্ধ করলে, এর নীতি পরিবর্তন করবেন না: ব্যবহার করুন `.\venv\Scripts\python.exe` এর পরিবর্তে `python` পরবর্তী কমান্ডগুলোতে।

### ধাপ ৫: Python প্যাকেজ ইনস্টল করুন

ভার্চুয়াল পরিবেশে রিপোজিটরিতে অন্তর্ভুক্ত নির্ভরতা-প্রোফাইলটি ইনস্টল করুন:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` সরাসরি নির্ভরতাগুলোর তালিকা দেয়; `requirements.txt` নির্ধারিত সংস্করণগুলো নথিভুক্ত করে। আপনার প্রতিষ্ঠানের প্যাকেজ কনফিগারেশন এই রিপোজিটরির বাইরে রাখুন। প্রকল্পের ফাইলে টোকেন বা ব্যক্তিগত রেজিস্ট্রি ঠিকানা কপি করবেন না। R পাঠগুলোর জন্য আলাদা R ইনস্টলেশন এবং সেগুলোর [সেটআপ নির্দেশিকায়](3-Data-Visualization/R/README.md)তালিকাভুক্ত প্যাকেজ প্রয়োজন; Python প্যাকেজ ইনস্টল করলে R ইনস্টল হয় না।

### ধাপ ৬: Node.js এবং npm ইনস্টল করুন (Quiz App-এর জন্য)

ব্যবহার করুন **Node.js 22.24 অথবা সমর্থিত নতুন LTS সংস্করণ, যা প্রতিটি অ্যাপের `engines` প্রয়োজনীয়তা**, পূরণ করে, সঙ্গে npm। কুইজ, ভিজ্যুয়ালাইজেশন ওয়েব প্রকল্প এবং PDF রপ্তানির জন্য Node দরকার, প্রাথমিক Python স্ক্রিপ্টগুলোর জন্য নয়।

**Windows/macOS:**

- ডাউনলোড করুন [nodejs.org থেকে](https://nodejs.org/) (LTS সংস্করণ ব্যবহারের পরামর্শ দেওয়া হয়)
- ইনস্টলারটি চালান

**Linux:**
অনুসরণ করুন [Node.js-এর আনুষ্ঠানিক ইনস্টলেশন নির্দেশাবলি](https://nodejs.org/en/download)
আপনার ডিস্ট্রিবিউশনের জন্য অথবা অনুমোদিত সংস্করণ ব্যবস্থাপক ব্যবহার করুন। নির্বাচিত
সংস্করণটি প্রকল্পের `engines` প্রয়োজনীয়তা পূরণ করে কি না যাচাই করুন; ডিস্ট্রিবিউশনের ডিফল্ট
প্যাকেজটি পুরোনো হতে পারে। পর্যালোচনা না করা ডাউনলোড প্রিভিলেজপ্রাপ্ত শেলে পাইপ করবেন না।

```bash
# Verify installation
node --version
npm --version
```

### ধাপ ৭: Quiz App-এর নির্ভরতা ইনস্টল করুন

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### ধাপ ৮: Docsify ইনস্টল করুন (ঐচ্ছিক)

ডকুমেন্টেশন স্থানীয়ভাবে পরিবেশন করতে:

```bash
npm install -g docsify-cli
```

স্থানীয় হোস্টিং অফলাইনে চালানোর সমান নয়: Docsify-এর CDN অ্যাসেট, ভিডিও, বাহ্যিক লিংক এবং ক্লাউড পরিষেবা ব্যবহার করতে এখনও নেটওয়ার্ক সংযোগ দরকার।

## ইনস্টলেশন যাচাই

### Python এবং Jupyter পরীক্ষা করুন

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

আপনার ব্রাউজারে Jupyter ইন্টারফেস খুলবে। কোনো পাঠের `.ipynb` ফাইল খুলে ভার্চুয়াল পরিবেশের Python কার্নেল নির্বাচন করুন। চালানোর আগে কার্নেল পুনরায় চালু করুন **সবগুলো চালান**. পাঠের কার্যকরী-ডিরেক্টরি সংক্রান্ত নির্দেশনা অনুসরণ করুন: অনেক নোটবুক তাদের নিজস্ব ডিরেক্টরির সাপেক্ষে ডেটা লোড করে।

রিপোজিটরির মূল ডিরেক্টরি থেকে প্রাথমিক উদাহরণগুলো যাচাই করুন:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

দেখুন [VALIDATION.md](VALIDATION.md) ইংরেজি নোটবুক, R, ওয়েব এবং ক্লাউড যাচাইয়ের সীমাবদ্ধতাগুলো জানতে। স্থানীয় পরীক্ষায় সফল ফল দেখালেই অর্থপ্রদত্ত Azure কার্যক্রম যাচাই হয়ে যায় না।

### কুইজ অ্যাপ্লিকেশন পরীক্ষা করুন

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite যে ঠিকানাটি দেখায় সেটি খুলুন, সাধারণত `http://localhost:5173`। ওই পোর্টটি ব্যস্ত থাকলে Vite অন্য পোর্ট বেছে নিতে পারে।

### ডকুমেন্টেশন সার্ভার পরীক্ষা করুন

```bash
# From the root directory of the repository
docsify serve
```

ডকুমেন্টেশনটি এখানে পাওয়া যাবে `http://localhost:3000`.

## VS Code ব্যবহার

VS Code-এর Python এবং Jupyter এক্সটেনশন ইনস্টল করুন, রিপোজিটরি খুলুন এবং এর ভেতরের ইন্টারপ্রেটার নির্বাচন করুন `venv`। উপরের স্থানীয় ইনস্টলেশনের মতো একই কমান্ড ব্যবহার করতে পারেন।

রিপোজিটরিতে অন্তর্ভুক্ত কোনো `.devcontainer` কনফিগারেশন নেই। আপনি নিজে তৈরি করতে চাইলে একই নির্ভরতা-প্রোফাইল ইনস্টল করে অন্যদের সঙ্গে শেয়ার করার আগে সেটি যাচাই করুন; শুধু “Reopen in Container” নির্বাচন করলেই কোর্সের সম্পূর্ণ সেটআপ হয় না।

## পরবর্তী পদক্ষেপ

- দেখুন [README.md](README.md) পাঠ্যক্রমের সারসংক্ষেপের জন্য
- পড়ুন [USAGE.md](USAGE.md) সাধারণ কর্মপ্রবাহ ও উদাহরণের জন্য
- দেখুন [TROUBLESHOOTING.md](TROUBLESHOOTING.md) সমস্যায় পড়লে
- দেখুন [CONTRIBUTING.md](CONTRIBUTING.md) অবদান রাখতে চাইলে

## সহায়তা নিন

সমস্যায় পড়লে:

1. দেখুন [TROUBLESHOOTING.md](TROUBLESHOOTING.md) নির্দেশিকাটি
2. খুঁজুন [GitHub Issues-এ আগে থেকে থাকা বিষয়গুলো](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. যোগ দিন [আমাদের Discord কমিউনিটিতে](https://aka.ms/ds4beginners/discord)
4. আপনার সমস্যার বিস্তারিত তথ্য দিয়ে একটি নতুন ইস্যু তৈরি করুন

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->