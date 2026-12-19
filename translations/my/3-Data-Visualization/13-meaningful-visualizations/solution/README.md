# Dangerous Liaisons ဒေတာမြင်သာအောင်ပြသမှု ပရောဂျက်

repository တစ်ခုလုံးအတွက် သတ်မှတ်ထားသော ပရိုဖိုင်ကို ဖော်ပြထားသည့် [INSTALLATION.md](../../../INSTALLATION.md)၊ ဤအက်ပ်၏ engine လိုအပ်ချက်နှင့်လည်း ကိုက်ညီသည်။ npm ကို Node.js နှင့်အတူ ထည့်သွင်းထားသည်။ အောက်ပါ command များကို ဤ `solution` လမ်းညွှန်မှ လုပ်ဆောင်ပါ။

## ပရောဂျက် စနစ်ထည့်သွင်းခြင်း

```shell
npm ci
```

### ဖွံ့ဖြိုးရေးအတွက် စုစည်းပြီး အလိုအလျောက် ပြန်လည်စတင်ခြင်း

```shell
npm run serve
```

### ထုတ်လုပ်ရေးအတွက် စုစည်းပြီး အရွယ်အစားလျှော့ချခြင်း

```shell
npm run build
```

### ESLint ဖြင့် ကုဒ်ကို စစ်ဆေးခြင်း

```shell
npm run lint
```

### စိတ်ကြိုက်ပြင်ဆင်မှု

[Vite စနစ်ဖွဲ့စည်းမှု ရည်ညွှန်းချက်](https://vite.dev/config/) ကို ကြည့်ပါ။
ဖွံ့ဖြိုးရေးဆာဗာသည် localhost တွင်သာ နားထောင်သည်။ ထုတ်လုပ်ရေးဖိုင်များကို `dist` တွင် ရေးသားထားသည်။
Vue ၏ လိုက်ဖက်ညီမှုတည်ဆောက်မှုသည် သင်ခန်းစာ၏ `vue-d3-network` အစိတ်အပိုင်းကို ဆက်လက်အလုပ်လုပ်စေပြီး
ခေတ်မမီတော့သော Vue CLI မှီခိုမှုကွင်းဆက်ကို ထည့်သွင်းထားခြင်းမရှိပါ။

### ဂရပ်ကို စစ်ဆေးအတည်ပြုပါ

လုပ်ဆောင်ပါ `npm test` ဒေတာစုနှစ်ခုစလုံးအတွက် identity စစ်ဆေးမှုများကို ဤနေရာတွင် (အက္ခရာ ၁ ပါဝင်ပြီး အက္ခရာ ၁၇၆ လုံးနှင့် စာလုံး ၁၅ လုံး) နှင့် မသိသောအမည်များကို ပယ်ချခြင်းအတွက် ဖြစ်သည်။ starter ၏ `createLinks()` သည် လေ့ကျင့်ခန်းတစ်ခုအဖြစ်သာ ကျန်ရှိသည်။ D3 adapter သည် node များနှင့် link များကို reactive မဟုတ်သော simulation state ထဲသို့ ကူးယူထားသဖြင့် D3 ၏ coordinate အပ်ဒိတ်များကြောင့် Vue ၏ input watcher များကို ထပ်ခါတလဲလဲ အစပျိုးစေခြင်း မရှိပါ။ ၎င်း၏ tick callback သည် render လုပ်ထားသော graph ကို ပြန်လည်အပ်ဒိတ်လုပ်ပြီး unmount လုပ်သည့်အခါ simulation ကို ရပ်တန့်စေသည်။

ဘရောက်ဇာစစ်ဆေးမှုများအတွက်၊ အတည်ပြုထားသော ဘရောက်ဇာတပ်ဆင်မှုလုပ်ငန်းစဉ်ကို အသုံးပြုပြီး Playwright Chromium ကို ပြင်ဆင်ပါ။ သင်သည် `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` ကို ရှိပြီးသား Chromium executable တစ်ခုဆီ ညွှန်ပြနိုင်ပြီး၊ ၎င်းကို ဒေါင်းလုဒ်ဆွဲစရာမလိုပါ။ repository root မှ app နှစ်ခုလုံးကို source output directory များအပြင်ဘက်တွင် build လုပ်ပြီးနောက် အောက်ပါတို့ကို run ပါ:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

စမ်းသပ်မှုသည် loopback-only server တစ်ခုကို စတင်ပြီး၊ ပြင်ပ browser request များကို ပိတ်ဆို့ကာ node များ၊/link များ၊ animation၊ အရွယ်အစားပြောင်းလဲခြင်းနှင့် teardown ကို စစ်ဆေးပြီး၊ screenshot များကို အောက်တွင် သိမ်းဆည်းကာ `3-Data-Visualization/artifacts`၊ ထို့နောက် browser နှင့် server ကို ပိတ်သည်။ build မလုပ်မီ app directory နှစ်ခုစလုံးတွင် dependency များကို install လုပ်ပါ။ Playwright သည် solution အတွက်သာ development dependency ဖြစ်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->