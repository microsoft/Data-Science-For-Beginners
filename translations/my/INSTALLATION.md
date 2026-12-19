# တပ်ဆင်ခြင်းလမ်းညွှန်

ဤလမ်းညွှန်သည် Data Science for Beginners သင်ရိုးညွှန်းတမ်းကို အသုံးပြုနိုင်ရန် သင့်ပတ်ဝန်းကျင်ကို စီစဉ်ပြင်ဆင်ရာတွင် ကူညီပေးပါမည်။

## မာတိကာ

- [ကြိုတင်လိုအပ်ချက်များ](#prerequisites)
- [အမြန်စတင်ရန် ရွေးချယ်စရာများ](#quick-start-options)
- [စက်တွင်းတပ်ဆင်ခြင်း](#local-installation)
- [တပ်ဆင်မှုကို အတည်ပြုခြင်း](#verify-your-installation)

## ကြိုတင်လိုအပ်ချက်များ

မစတင်မီ အောက်ပါတို့ ရှိထားသင့်သည်-

- command line နှင့် အခြေခံရင်းနှီးကျွမ်းဝင်မှု/terminal
- GitHub အကောင့်တစ်ခု (အခမဲ့)
- ကနဦးစနစ်တပ်ဆင်ရန် တည်ငြိမ်သော အင်တာနက်ချိတ်ဆက်မှု

## အမြန်စတင်ရန် ရွေးချယ်စရာများ

### ရွေးချယ်စရာ ၁- GitHub Codespaces

GitHub Codespaces သည် သင့်ဘရောက်ဇာအတွင်းရှိ ဖွံ့ဖြိုးရေးစက်တစ်ခုကို ပံ့ပိုးပေးသည်။ ဤ repository တွင် စိတ်ကြိုက် Dev Container configuration မပါဝင်သောကြောင့် Codespace ကိုဖွင့်ရုံဖြင့် **မ** သင်တန်း၏ dependencies များကို ထည့်သွင်းပေးပါ။

1. သို့ သွားပါ [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. ကိုနှိပ်ပါ **Code** dropdown menu
3. ကိုရွေးပါ **Codespaces** တက်ဘ်
4. ကိုနှိပ်ပါ **main တွင် codespace ဖန်တီးရန်**
5. ပတ်ဝန်းကျင် စတင်ပြင်ဆင်ပြီးသည်အထိ စောင့်ပါ၊ ထို့နောက် ၎င်း၏ terminal တွင် အောက်ပါ အဆင့် ၃-၅ ကို လိုက်နာပါ။

သင့်အကောင့်၏ Codespaces အသုံးပြုခွင့်ပမာဏကို စစ်ဆေးပြီး ပြီးဆုံးသည့်အခါ Codespace ကို ရပ်ပါ။ ဘရောက်ဇာအခြေပြု ဖွံ့ဖြိုးရေးသည် အဆင်ပြေသော်လည်း ခွင့်ပြုထားသည့်ပမာဏထက် ကျော်လွန်အသုံးပြုသော ကွန်ပျူတာအရင်းအမြစ်များအတွက် အခကြေးငွေ ကောက်ခံနိုင်သည်။

### ရွေးချယ်စရာ ၂- စက်တွင်းဖွံ့ဖြိုးရေး

သင့်ကိုယ်ပိုင်ကွန်ပျူတာတွင် အလုပ်လုပ်ရန် အောက်ပါ အသေးစိတ်ညွှန်ကြားချက်များကို လိုက်နာပါ။

## စက်တွင်းတပ်ဆင်ခြင်း

### အဆင့် ၁- Git တပ်ဆင်ခြင်း

repository ကို clone လုပ်ရန်နှင့် သင့်ပြောင်းလဲမှုများကို ခြေရာခံရန် Git လိုအပ်သည်။

**Windows:**

- ဤနေရာမှ ဒေါင်းလုဒ်လုပ်ပါ [git-scm.com](https://git-scm.com/download/win)
- မူလသတ်မှတ်ချက်များအတိုင်း installer ကို လုပ်ဆောင်ပါ

**macOS:**

- Homebrew မှတစ်ဆင့် တပ်ဆင်ပါ- `brew install git`
- သို့မဟုတ် ဤနေရာမှ ဒေါင်းလုဒ်လုပ်ပါ [git-scm.com](https://git-scm.com/download/mac)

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

### အဆင့် ၂- Repository ကို Clone လုပ်ခြင်း

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### အဆင့် ၃- Python နှင့် Jupyter တပ်ဆင်ခြင်း

ထပ်တလဲလဲ ပြန်လည်ပြုလုပ်နိုင်သော သင်ကြားရေးအတွက် အခြေခံဗားရှင်းမှာ **CPython 3.13.5**. သင်တန်း၏ dependency
profile သည် Python 3.12 နှင့် လက်ရှိထွက်ရှိထားသော Python 3.13 ပြုပြင်မွမ်းမံမှုဗားရှင်းများကိုလည်း ပံ့ပိုးပေးသည်။
CI သည် Linux နှင့် Windows တွင် ၎င်းတို့ကို အတိအကျသတ်မှတ်ထားသော အခြေခံဗားရှင်းနှင့်အတူ စစ်ဆေးသည်။

**လုံခြုံရေးဆိုင်ရာ မှတ်ချက်:** 3.13.5 သည် လုံခြုံရေးအတွက် နောက်ဆုံးထွက်ဗားရှင်း မဟုတ်ဘဲ၊ ပိုဟောင်းသော patch ဗားရှင်းဖြစ်သည်။
သင်ခန်းစာများကို လိုက်နာရန်အတွက်သာ ရှိပြီးသား ထိန်းသိမ်းမွမ်းမံနေသော ပတ်ဝန်းကျင်ကို ဗားရှင်းနိမ့်သို့ မပြောင်းပါနှင့်။
နေ့စဉ်အသုံးပြုမှုအသစ်များအတွက် လက်ရှိပံ့ပိုးပေးနေသော 3.13 patch ဗားရှင်းကို ဦးစားပေးအသုံးပြုပါ။
သင်ကြားရေးအတွက် သတ်မှတ်ထားသော အခြေခံဗားရှင်းကို အတိအကျ ပြန်လည်ဖန်တီးလိုသည့်အခါ သီးခြားခွဲထားသော 3.13.5 ပတ်ဝန်းကျင်ကို အသုံးပြုပါ။
ဤ [3.13.5 ထုတ်ဝေမှုစာမျက်နှာ](https://www.python.org/downloads/release/python-3135/)
တွင် တရားဝင် installer များကို ပေးထားသည်။

သင်တန်း၏ dependencies များကို ဟောင်းနွမ်းနေသော ကမ္ဘာလုံးဆိုင်ရာ Python ပတ်ဝန်းကျင်နှင့် မပေါင်းစပ်ပါနှင့်။
Azure Machine Learning သင်ခန်းစာများတွင် သီးခြားပတ်ဝန်းကျင်နှင့် ခွင့်ပြုချက်ဆိုင်ရာ
စစ်ဆေးရန်စာရင်းကို [သင်ခန်းစာ ၁၉](5-Data-Science-In-Cloud/19-Azure/README.md).

**တွင် ဖော်ပြထားသည်။:**

1. ပံ့ပိုးပေးထားသော Python 3.13 installer ကို ဤနေရာမှ ဒေါင်းလုဒ်လုပ်ပါ [python.org](https://www.python.org/downloads/)သို့မဟုတ် အထက်တွင် လင့်ခ်ပေးထားသော အခြေခံဗားရှင်းအတိအကျကို အသုံးပြုပါ။
2. တပ်ဆင်စဉ် "Add Python to PATH" ကို အမှန်ခြစ်ပါ
3. တပ်ဆင်မှုကို အတည်ပြုပါ-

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

၎င်းသည် ပံ့ပိုးပေးသော 3.12/3.13 အပိုင်းအခြားအတွင်း မရှိပါက သင့်
ဖြန့်ချိမှု၏ ညွှန်ကြားချက်များ သို့မဟုတ် အတည်ပြုထားသော ဗားရှင်းစီမံခန့်ခွဲကိရိယာကို အသုံးပြုပြီး ပံ့ပိုးထားသော interpreter ကို တပ်ဆင်ပါ။
လည်ပတ်မှုစနစ်၏ ကိုယ်ပိုင် Python ကို အစားမထိုးပါနှင့်။ macOS/Linux တွင် အောက်ပါ virtual environment ကို ဖန်တီးရန်
အတည်ပြုထားသော interpreter ၏ command ကို (ဥပမာ `python3.13`) အစား အသုံးပြုပါ `python`
။

### အဆင့် ၄- Python ပတ်ဝန်းကျင်ကို စီစဉ်သတ်မှတ်ခြင်း

dependencies များကို သီးခြားထားနိုင်ရန် virtual environment ကို အသုံးပြုရန် အကြံပြုသည်။

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

သင့်အဖွဲ့အစည်းက PowerShell အသက်သွင်းမှုကို ကန့်သတ်ထားပါက ၎င်း၏မူဝါဒကို မပြောင်းပါနှင့်။ နောက်ဆက်တွဲ command များတွင် `.\venv\Scripts\python.exe` အစား `python` ကို အသုံးပြုပါ။

### အဆင့် ၅- Python ပက်ကေ့ဂျ်များ တပ်ဆင်ခြင်း

စစ်ဆေးထားသော dependency profile ကို သင့် virtual environment ထဲသို့ တပ်ဆင်ပါ-

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` တွင် တိုက်ရိုက်အသုံးပြုသော dependencies များကို စာရင်းပြုစုထားသည်။ `requirements.txt` တွင် ဖြေရှင်းပြီးသော ဗားရှင်းများကို မှတ်တမ်းတင်ထားသည်။ သင့်အဖွဲ့အစည်း၏ ပက်ကေ့ဂျ်ဖွဲ့စည်းပုံကို ဤ repository အပြင်ဘက်တွင် ထားပါ။ token များ သို့မဟုတ် သီးသန့် registry လိပ်စာများကို ပရောဂျက်ဖိုင်များထဲသို့ မကူးပါနှင့်။ R သင်ခန်းစာများအတွက် သီးခြား R တပ်ဆင်မှုနှင့် ၎င်းတို့၏ [တပ်ဆင်မှုလမ်းညွှန်](3-Data-Visualization/R/README.md)တွင် ဖော်ပြထားသော ပက်ကေ့ဂျ်များ လိုအပ်သည်။ Python ပက်ကေ့ဂျ်များ တပ်ဆင်ခြင်းဖြင့် R ကို တပ်ဆင်ပေးမည် မဟုတ်ပါ။

### အဆင့် ၆- Node.js နှင့် npm တပ်ဆင်ခြင်း (Quiz App အတွက်)

အသုံးပြုပါ **Node.js 22.24 သို့မဟုတ် app တစ်ခုစီ၏ သတ်မှတ်ချက်ကို ပြည့်မီသော ပံ့ပိုးပေးထားသည့် ပိုသစ်သော LTS ဗားရှင်း `engines` ကို ပြည့်မီစေရန်**, npm နှင့်အတူ အသုံးပြုပါ။ Node ကို quiz၊ visualization web project နှင့် PDF export အတွက် လိုအပ်ပြီး မိတ်ဆက် Python script များအတွက် မလိုအပ်ပါ။

**Windows/macOS:**

- ဤနေရာမှ ဒေါင်းလုဒ်လုပ်ပါ [nodejs.org](https://nodejs.org/) (LTS ဗားရှင်းကို အကြံပြုသည်)
- installer ကို လုပ်ဆောင်ပါ

**Linux:**
အောက်ပါတို့ကို လိုက်နာပါ [တရားဝင် Node.js တပ်ဆင်မှုညွှန်ကြားချက်များ](https://nodejs.org/en/download)
သင့်ဖြန့်ချိမှုအတွက် သို့မဟုတ် အတည်ပြုထားသော ဗားရှင်းစီမံခန့်ခွဲကိရိယာကို အသုံးပြုပါ။ ရွေးချယ်ထားသော
ဗားရှင်းသည် ပရောဂျက်၏ `engines` သတ်မှတ်ချက်ကို ပြည့်မီကြောင်း စစ်ဆေးပါ။ ဖြန့်ချိမှု၏ မူလသတ်မှတ်ထားသော
ပက်ကေ့ဂျ်သည် ပိုဟောင်းနေနိုင်သည်။ မစစ်ဆေးရသေးသော ဒေါင်းလုဒ်ကို ခွင့်ထူးမြင့် shell ထဲသို့ တိုက်ရိုက်မပို့ပါနှင့်။

```bash
# Verify installation
node --version
npm --version
```

### အဆင့် ၇- Quiz App Dependencies များ တပ်ဆင်ခြင်း

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### အဆင့် ၈- Docsify တပ်ဆင်ခြင်း (ရွေးချယ်နိုင်သည်)

စာရွက်စာတမ်းများကို စက်တွင်းတွင် ဝန်ဆောင်မှုပေးရန်-

```bash
npm install -g docsify-cli
```

စက်တွင်း hosting သည် အင်တာနက်မရှိဘဲ အသုံးပြုခြင်းနှင့် မတူပါ။ Docsify ၏ CDN ပိုင်ဆိုင်မှုများ၊ ဗီဒီယိုများ၊ ပြင်ပလင့်ခ်များနှင့် cloud ဝန်ဆောင်မှုများအတွက် အင်တာနက်ချိတ်ဆက်မှု လိုအပ်နေဆဲဖြစ်သည်။

## တပ်ဆင်မှုကို အတည်ပြုခြင်း

### Python နှင့် Jupyter ကို စမ်းသပ်ခြင်း

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

သင့်ဘရောက်ဇာတွင် Jupyter interface ပွင့်လာသင့်သည်။ သင်ခန်းစာတစ်ခု၏ `.ipynb` ဖိုင်ကိုဖွင့်ပြီး virtual environment ၏ Python kernel ကို ရွေးပါ။ မလုပ်ဆောင်မီ kernel ကို ပြန်လည်စတင်ပါ **အားလုံးကို လုပ်ဆောင်ပါ**. သင်ခန်းစာ၏ အလုပ်လုပ်မည့်လမ်းညွှန်ဆိုင်ရာ ညွှန်ကြားချက်များကို လိုက်နာပါ။ notebook အများအပြားသည် ၎င်းတို့၏ကိုယ်ပိုင်လမ်းညွှန်နှင့် ဆက်စပ်၍ data များကို ဖွင့်ကြသည်။

repository ၏ root မှ မိတ်ဆက်ဥပမာများကို အတည်ပြုပါ-

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

ကြည့်ပါ [VALIDATION.md](VALIDATION.md) တွင် အင်္ဂလိပ် notebook၊ R၊ web နှင့် cloud တို့၏ အတည်ပြုမှုဆိုင်ရာ ကန့်သတ်ချက်များကို ဖော်ပြထားသည်။ စက်တွင်းစစ်ဆေးမှု အောင်မြင်ခြင်းက အခကြေးငွေပေးရသော Azure လုပ်ဆောင်မှုများကို အတည်ပြုခြင်း မဟုတ်ပါ။

### Quiz Application ကို စမ်းသပ်ခြင်း

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite က ဖော်ပြသော လိပ်စာကို ဖွင့်ပါ။ ပုံမှန်အားဖြင့် `http://localhost:5173`ဖြစ်သည်။ ထို port ကို အသုံးပြုနေပါက Vite သည် အခြား port တစ်ခုကို ရွေးချယ်နိုင်သည်။

### စာရွက်စာတမ်းဆာဗာကို စမ်းသပ်ခြင်း

```bash
# From the root directory of the repository
docsify serve
```

စာရွက်စာတမ်းများကို အောက်ပါလိပ်စာတွင် ရနိုင်သင့်သည် `http://localhost:3000`.

## VS Code ကို အသုံးပြုခြင်း

VS Code ၏ Python နှင့် Jupyter extension များကို တပ်ဆင်ပြီး repository ကိုဖွင့်ကာ `venv`အတွင်းရှိ interpreter ကို ရွေးပါ။ အထက်ပါ စက်တွင်းတပ်ဆင်မှုအတွက် အသုံးပြုခဲ့သည့် command များကိုပင် အသုံးပြုနိုင်သည်။

ထည့်သွင်းထားသော `.devcontainer` configuration မရှိပါ။ ကိုယ်တိုင်ဖန်တီးရန် ရွေးချယ်ပါက အတူတူသော dependency profile ကို တပ်ဆင်ပြီး အတန်းနှင့် မျှဝေမီ အတည်ပြုပါ။ “Reopen in Container” တစ်ခုတည်းဖြင့် သင်တန်းတစ်ခုလုံးကို စနစ်တကျပြင်ဆင်ပြီး ဖြစ်မည်မဟုတ်ပါ။

## နောက်တစ်ဆင့်များ

- ခြုံငုံသုံးသပ်ချက်အတွက် [README.md](README.md) ကို လေ့လာပါ
- ပုံမှန်လုပ်ငန်းစဉ်များနှင့် ဥပမာများအတွက် [USAGE.md](USAGE.md) ကို ဖတ်ပါ
- ပြဿနာများကြုံတွေ့ပါက [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ကို ကြည့်ပါ
- ပါဝင်ကူညီလိုပါက [CONTRIBUTING.md](CONTRIBUTING.md) ကို ဖတ်ရှုပါ

## အကူအညီရယူခြင်း

ပြဿနာများကြုံတွေ့ပါက-

1. အောက်ပါ [TROUBLESHOOTING.md](TROUBLESHOOTING.md) လမ်းညွှန်ကို ကြည့်ပါ
2. ရှိပြီးသား [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ကျွန်ုပ်တို့၏ [Discord အသိုင်းအဝိုင်း](https://aka.ms/ds4beginners/discord)
4. တွင် ပါဝင်ပါ သို့မဟုတ် သင့်ပြဿနာအကြောင်း အသေးစိတ်အချက်အလက်များဖြင့် issue အသစ်တစ်ခု ဖန်တီးပါ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->