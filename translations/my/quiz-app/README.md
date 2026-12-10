# မေးခွန်းလွှာများ

ဤမေးခွန်းလွှာများသည် ဒေတာသိပ္ပံ သင်ရိုးညွှန်းတမ်းအတွက် ဟောပြောပို့ချမှုမတိုင်မီနှင့် ပြီးနောက် ဖြေဆိုရသော မေးခွန်းလွှာများဖြစ်ပြီး https://aka.ms/datascience-beginners
## ဘာသာပြန်ထားသော မေးခွန်းလွှာအစုကို ထည့်သွင်းခြင်း

မေးခွန်းလွှာဘာသာပြန်ကို ထည့်သွင်းရန်အတွက် တူညီသောပုံစံရှိသည့် မေးခွန်းလွှာဖွဲ့စည်းပုံများကို `assets/translations` ဖိုင်တွဲများအတွင်း ဖန်တီးပါ။ မူရင်းမေးခွန်းလွှာများကို `assets/translations/en`တွင် တွေ့နိုင်သည်။ မေးခွန်းလွှာများကို အုပ်စုအများအပြားအဖြစ် ခွဲထားသည်။ နံပါတ်စဉ်များကို သက်ဆိုင်ရာ မေးခွန်းလွှာအပိုင်းနှင့် ကိုက်ညီအောင် သေချာစစ်ဆေးပါ။ ဤသင်ရိုးညွှန်းတမ်းတွင် မေးခွန်းလွှာ စုစုပေါင်း ၄၀ ခုရှိပြီး နံပါတ်စဉ်ကို ၀ မှ စတင်ထားသည်။

ဘာသာပြန်များကို ပြင်ဆင်ပြီးနောက်၊ `en`.

ဘာသာပြန်ဖိုင်တွဲရှိ `index.js` ဖိုင်ကို `assets/translations` စည်းမျဉ်းများနှင့်အညီ ဖိုင်အားလုံးကို import လုပ်ရန် ပြင်ဆင်ပါ။

ထို့နောက် ဤအက်ပ်ရှိ `App.vue` dropdown menu ကို ပြင်ဆင်ပြီး သင့်ဘာသာစကားကို ထည့်ပါ။ သင့်ဘာသာစကားအတွက် ဒေသသတ်မှတ်အတိုကောက်ကို ဖိုင်တွဲအမည်နှင့် ကိုက်ညီအောင် သတ်မှတ်ပါ။

နောက်ဆုံးအနေဖြင့် ဘာသာပြန်ထားသော သင်ခန်းစာများတွင် ရှိပါက မေးခွန်းလွှာလင့်ခ်အားလုံးကို ပြင်ဆင်ပြီး ဤဒေသသတ်မှတ်ကုဒ်ကို query parameter အဖြစ် ထည့်သွင်းပါ- `?loc=fr` ဥပမာ။



## ပရောဂျက် စတင်ပြင်ဆင်ခြင်း

Node.js 22.13.0+ (22.x), 24+ (24.x)သို့မဟုတ် 26+ နှင့် npm ကို အသုံးပြုပါ။
ဤအမိန့်များကို အောက်ပါနေရာမှ လုပ်ဆောင်ပါ `quiz-app`:

```sh
npm ci
```

### ဖွံ့ဖြိုးရေးအတွက် compile လုပ်ပြီး အပြောင်းအလဲများကို ချက်ချင်းပြန်တင်ပေးသည်

```
npm run serve
```

### ထုတ်လုပ်ရေးအတွက် compile လုပ်ပြီး အရွယ်အစားလျှော့ချသည်

```
npm run build
```

### ဖိုင်များကို lint စစ်ဆေးသည်

```sh
npm run lint
```

အလိုအလျောက်ပြင်ဆင်ရန် `npm run lint -- --fix`.

### regression စမ်းသပ်မှုများကို လုပ်ဆောင်သည်

```sh
npm test
npm audit
```

စမ်းသပ်မှုများတွင် မေးခွန်းလွှာလမ်းကြောင်းသတ်မှတ်ခြင်း၊ ဒေသသတ်မှတ်ချက်ရွေးချယ်ခြင်း၊ အဖြေအပေါ် တုံ့ပြန်ချက်နှင့် ပြီးဆုံးမှုတို့ ပါဝင်သည်။

### ဖွဲ့စည်းပုံကို စိတ်ကြိုက်ပြင်ဆင်ခြင်း

ဤအက်ပ်တွင် Vue 3၊ Vue Router 4၊ vue-i18n 11 နှင့် Vite ကို အသုံးပြုထားသည်။ ကြည့်ရန်
[Vite ဖွဲ့စည်းပုံဆိုင်ရာ ကိုးကားချက်](https://vite.dev/config/)။ Vue CLI နှင့် Babel ကို
မလိုအပ်တော့ပါ။ မေးခွန်းလွှာဒေတာကို `src/assets/translations`တွင် ထားရှိပြီး
vue-i18n message template များအဖြစ် compile မလုပ်ဘဲ ရိုးရိုးစာသားအဖြစ် ပြသသည်။

ပုံမှန် public base သည် `/`ဖြစ်သည်။ subpath တစ်ခုတွင် deploy လုပ်ရန်
`npm run build -- --base=/quizzes/` (သို့မဟုတ် `npm run serve -- --base=/quizzes/`
ဒေသတွင်းဖွံ့ဖြိုးရေးအတွက်)ကို လုပ်ဆောင်ပါ။ Router history နှင့် asset URL များတွင်လည်း အဆိုပါ base ကိုပင် အသုံးပြုသည်။
host ကို အောက်ပါအရာကို ဝန်ဆောင်မှုပေးရန် ဖွဲ့စည်းပါ `index.html` ကဲ့သို့သော history route များအတွက် `/quiz/0`;
subpath တစ်ခုတွင် deploy လုပ်ပါက fallback ကိုလည်း ထို subpath အတွင်းသာ သတ်မှတ်ပါ။
ရှိပြီးသား `public/routes.json` နှင့် favicon ကို `dist` သို့ မပြောင်းလဲဘဲ ကူးယူထားသည်။
deploy လုပ်ရာတွင် `dist`ကို အသုံးပြုပါ၊ source folder ကို မသုံးပါနှင့်။ ခြေရာခံထားသော `dist` ဖိုင်များကို ပြန်လည်ထုတ်လုပ်သည်
ဖြင့် `npm run build`; dependency သို့မဟုတ် source ပြောင်းလဲမှုများရှိပါက ပြန်လည် build လုပ်ပါ။

`?loc=en`, `?loc=es`နှင့် ရှိပြီးသား တစ်စိတ်တစ်ပိုင်း `?loc=fr` ဘာသာပြန်မှုကို ဆက်လက်ပံ့ပိုးထားသည်။
မသိသော သို့မဟုတ် ထပ်နေသော locale parameter များရှိပါက English သို့ ပြန်ပြောင်းသည်။
ပင်မစာမျက်နှာနှင့် မေးခွန်းလွှာလင့်ခ်များတွင် ရွေးချယ်ထားသော locale ကို ဆက်လက်အသုံးပြုသည်။

အသိအမှတ်ပြုခြင်း။ ဤမေးခွန်းလွှာအက်ပ်၏ မူရင်းဗားရှင်းအတွက် ကျေးဇူးတင်ပါသည်- https://github.com/arpan45/simple-quiz-vue

## Azure သို့ Deploy လုပ်ခြင်း

စတင်လုပ်ဆောင်နိုင်ရန် အဆင့်ဆင့်လမ်းညွှန်ချက်မှာ အောက်ပါအတိုင်းဖြစ်သည်-

1. GitHub repository ကို fork လုပ်ပါ
သင်၏ static web app ကုဒ်ကို GitHub repository တွင် ထည့်ထားကြောင်း သေချာပါစေ။ ဤ repository ကို fork လုပ်ပါ။

2. Azure Static Web App တစ်ခု ဖန်တီးပါ
- အကောင့်ဖွင့်ပြီး [Azure အကောင့်](http://azure.microsoft.com)
- သို့ သွားပါ [Azure portal](https://portal.azure.com) 
- “Create a resource” ကိုနှိပ်ပြီး “Static Web App” ကို ရှာပါ။
- “Create” ကိုနှိပ်ပါ။

3. Static Web App ကို ဖွဲ့စည်းပါ
- အခြေခံအချက်များ- Subscription: သင်၏ Azure subscription ကို ရွေးချယ်ပါ။
- Resource Group: resource group အသစ်တစ်ခု ဖန်တီးပါ သို့မဟုတ် ရှိပြီးသားတစ်ခုကို အသုံးပြုပါ။
- Name: သင်၏ static web app အတွက် အမည်တစ်ခုပေးပါ။
- Region: သင့်အသုံးပြုသူများနှင့် အနီးဆုံး region ကို ရွေးချယ်ပါ။

- #### Deploy လုပ်ခြင်းဆိုင်ရာ အသေးစိတ်အချက်များ-
- Source: “GitHub” ကို ရွေးချယ်ပါ။
- GitHub Account: သင်၏ GitHub အကောင့်ကို ဝင်ရောက်အသုံးပြုရန် Azure ကို ခွင့်ပြုပါ။
- Organization: သင်၏ GitHub organization ကို ရွေးချယ်ပါ။
- Repository: သင်၏ static web app ပါဝင်သော repository ကို ရွေးချယ်ပါ။
- Branch: deploy လုပ်လိုသော branch ကို ရွေးချယ်ပါ။

- #### Build ဆိုင်ရာ အသေးစိတ်အချက်များ-
- Build Presets: သင့်အက်ပ်ကို တည်ဆောက်ထားသော framework ကို ရွေးချယ်ပါ (ဥပမာ React၊ Angular၊ Vue စသည်တို့။).
- App Location: သင့်အက်ပ်ကုဒ်ပါဝင်သော ဖိုင်တွဲကို သတ်မှတ်ပါ (ဥပမာ / ၎င်းသည် root ဖိုင်တွဲတွင် ရှိပါက).
- API Location: API ရှိပါက ၎င်း၏တည်နေရာကို သတ်မှတ်ပါ (မဖြစ်မနေမဟုတ်ပါ).
- Output Location: build output ကို ထုတ်ပေးသည့် ဖိုင်တွဲကို သတ်မှတ်ပါ (ဥပမာ build သို့မဟုတ် dist).

4. ပြန်လည်စစ်ဆေးပြီး ဖန်တီးပါ
သင်၏ ဆက်တင်များကို ပြန်လည်စစ်ဆေးပြီး “Create” ကိုနှိပ်ပါ။ Azure သည် လိုအပ်သော အရင်းအမြစ်များကို ပြင်ဆင်သတ်မှတ်ပြီး သင်၏ repository တွင် GitHub Actions workflow တစ်ခုကို ဖန်တီးပေးမည်ဖြစ်သည်။

5. GitHub Actions Workflow
Azure သည် သင်၏ repository တွင် GitHub Actions workflow ဖိုင်တစ်ခုကို အလိုအလျောက် ဖန်တီးပေးမည်ဖြစ်သည် (.github/workflows/azure-static-web-apps-<name>.yml)။ ဤ workflow သည် build နှင့် deploy လုပ်ငန်းစဉ်ကို ဆောင်ရွက်ပေးမည်ဖြစ်သည်။

6. Deploy လုပ်မှုကို စောင့်ကြည့်ပါ
သင်၏ GitHub repository ရှိ “Actions” tab သို့ သွားပါ။
လုပ်ဆောင်နေသော workflow တစ်ခုကို တွေ့ရမည်ဖြစ်သည်။ ဤ workflow သည် သင်၏ static web app ကို build လုပ်ပြီး Azure သို့ deploy လုပ်ပေးမည်ဖြစ်သည်။
workflow ပြီးဆုံးသွားသည်နှင့် သင့်အက်ပ်ကို ပေးထားသော Azure URL တွင် အသုံးပြုနိုင်မည်ဖြစ်သည်။

### Workflow ဖိုင် နမူနာ

GitHub Actions workflow ဖိုင်သည် အောက်ပါအတိုင်း ဖြစ်နိုင်သည်-
အမည်: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### နောက်ထပ် အရင်းအမြစ်များ
- [Azure Static Web Apps စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions စာရွက်စာတမ်းများ](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->