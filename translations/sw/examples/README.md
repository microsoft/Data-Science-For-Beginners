# Mifano ya Sayansi ya Data Inayofaa kwa Wanaoanza

Karibu kwenye saraka ya mifano! Mkusanyiko huu wa mifano rahisi yenye maelezo wazi umeundwa kukusaidia kuanza kutumia sayansi ya data, hata kama wewe ni mwanzilishi kabisa.

## 📚 Utakachokipata Hapa

Kila mfano unaweza kutumika kivyake na una:

- **Maelezo yaliyo wazi** yanayoeleza kila hatua
- **Msimbo rahisi na unaosomeka** unaowasilisha dhana moja kwa wakati
- **Muktadha wa matumizi halisi** unaokusaidia kuelewa wakati na sababu za kutumia mbinu hizi
- **Matokeo yanayotarajiwa** ili ujue cha kutarajia

## 🚀 Kuanza

### Mahitaji ya awali

Kabla ya kuendesha mifano hii, hakikisha una:

- Mazingira kutoka kwenye [Mwongozo wa Usakinishaji](../INSTALLATION.md): CPython 3.13.5 ndiyo toleo msingi la kufundishia linalohakikisha matokeo yanayorudiwa, huku Python 3.12 na masasisho ya 3.13 yanayodumishwa pia yakiungwa mkono. Soma tahadhari ya usalama ya mwongozo kabla ya kuchagua toleo la zamani lenye nambari maalum ya masasisho.
- Uelewa wa msingi wa jinsi ya kuendesha hati za Python

### Kusakinisha Maktaba Zinazohitajika

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Endesha mifano

Hati hutafuta seti za data zilizounganishwa kulingana na mahali zilipo faili zake, kwa hiyo hufanya kazi kutoka kwenye mzizi wa hazina na pia kutoka `examples`. Kwa mfano:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Mfano wa 05 husitisha baada ya kutanguliza maswali yake. Tumia `--no-pause` kwa uendeshaji usiohitaji mtu kufuatilia. Mifano ya 04 na 05 huandika chati nne za asali na chati mbili za ndege, mtawalia; bila `--output-dir`, picha huhifadhiwa kwenye saraka ya sasa. Usikabidhi chati zilizozalishwa. Kwenye mashine isiyo na kiolesura cha picha, weka `MPLBACKEND=Agg` kwenye ganda lako kabla ya kuendesha.

Matokeo yanayotarajiwa: mfano wa 01 huripoti wastani wa **87.60** na alama ya juu ya Diana ya **95**; mfano wa 02 hupakia **safu mlalo na safu wima 13**; mfano wa 03 hutambua **ND** ikiwa na **pauni 33,120,000** mwaka 2012. Mfano wa 05 hutambua swan bubu kuwa ndege mzito zaidi na tai mwenye kipara kuwa na upana mkubwa zaidi wa mabawa katika data iliyojumuishwa. Haya ni matokeo ya kihistoria ya seti ya data, si makadirio ya sasa ya idadi ya viumbe au uzalishaji.

Endesha `python -m unittest discover -s scripts -p "test_examples.py"` kutoka kwenye mzizi wa hazina ili kukagua hati, saraka za kufanya kazi, matokeo yaliyoelekezwa upya na faili za PNG zilizozalishwa.

## 📖 Muhtasari wa Mifano

### 1. Salamu, Dunia - kwa Mtindo wa Sayansi ya Data

**Faili:** `01_hello_world_data_science.py`

Programu yako ya kwanza ya sayansi ya data! Jifunze jinsi ya:

- Kupakia seti rahisi ya data
- Kuonyesha taarifa za msingi kuhusu data yako
- Kuchapisha matokeo yako ya kwanza ya sayansi ya data

Inafaa kabisa kwa wanaoanza kabisa ambao wanataka kuona programu yao ya kwanza ya sayansi ya data ikifanya kazi.

---

### 2. Kupakia na Kuchunguza Data

**Faili:** `02_loading_data.py`

Jifunze misingi ya kufanya kazi na data:

- Kusoma data kutoka kwenye faili za CSV
- Kuona safu mlalo chache za kwanza za seti yako ya data
- Kupata takwimu za msingi kuhusu data yako
- Kuelewa aina za data

Hii mara nyingi ndiyo hatua ya kwanza katika mradi wowote wa sayansi ya data!

---

### 3. Uchambuzi Rahisi wa Data

**Faili:** `03_simple_analysis.py`

Fanya uchambuzi wako wa kwanza wa data:

- Kukokotoa takwimu za msingi (wastani, wastani wa kati, modi)
- Kupata thamani za juu na za chini
- Kuhesabu idadi ya kutokea kwa thamani
- Kuchuja data kulingana na masharti

Ona jinsi ya kujibu maswali rahisi kuhusu data yako.

---

### 4. Misingi ya Uoneshaji wa Data

**Faili:** `04_basic_visualization.py`

Unda uoneshaji wako wa kwanza:

- Kutengeneza chati rahisi ya pau
- Kutengeneza grafu ya mstari
- Kutengeneza chati ya duara
- Kuhifadhi uoneshaji wako kama picha

Jifunze kuwasilisha matokeo yako kwa njia ya picha!

---

### 5. Kufanya Kazi na Data Halisi

**Faili:** `05_real_world_example.py`

Unganisha yote kwa mfano kamili:

- Kupakia data halisi kutoka kwenye hazina
- Kukagua data inayokosekana na kueleza chaguo zinazofaa za usafishaji
- Kufanya uchambuzi
- Kuunda uoneshaji wenye maana
- Kutoa hitimisho

Mfano huu unakuonyesha mtiririko kamili wa kazi kuanzia mwanzo hadi mwisho.

---

## 🎯 Jinsi ya Kutumia Mifano Hii

1. **Anza mwanzo kabisa**: Mifano imepangwa kwa nambari kulingana na kiwango cha ugumu. Anza na `01_hello_world_data_science.py` kisha endelea hatua kwa hatua.

2. **Soma maelezo**: Kila faili ina maelezo ya kina yanayofafanua msimbo hufanya nini na kwa nini. Yasome kwa makini!

3. **Fanya majaribio**: Jaribu kurekebisha msimbo. Nini hutokea ukibadilisha thamani? Vunja vitu kisha urekebishe - hivyo ndivyo unavyojifunza!

4. **Endesha msimbo**: Tekeleza kila mfano na uangalie matokeo. Yalinganishe na ulichotarajia.

5. **Panua ulichofanya**: Ukishaelewa mfano, jaribu kuupanua kwa mawazo yako mwenyewe.

## 💡 Vidokezo kwa Wanaoanza

- **Usiharakishe**: Tumia muda kuelewa kila mfano kabla ya kuendelea na unaofuata
- **Andika msimbo mwenyewe**: Usiunakili na kuubandika tu. Kuandika kunakusaidia kujifunza na kukumbuka
- **Tafuta maana ya dhana usizozifahamu**: Ukiona jambo usilolielewa, litafute mtandaoni au katika masomo makuu
- **Uliza maswali**: Jiunge na [chaneli maalum ya Discord](https://aka.ms/foundry/discord) ikiwa unahitaji msaada
- **Fanya mazoezi mara kwa mara**: Jaribu kuandika msimbo kidogo kila siku badala ya kufanya vipindi virefu mara moja kwa wiki

## 🔗 Hatua Zinazofuata

Baada ya kukamilisha mifano hii, uko tayari:

- Kujifunza masomo ya mtaala mkuu
- Kujaribu kazi za mazoezi katika folda ya kila somo
- Kuchunguza daftari za Jupyter kwa mafunzo ya kina zaidi
- Kuunda miradi yako mwenyewe ya sayansi ya data

## 📚 Nyenzo za Ziada

- [Mtaala Mkuu](../README.md) - Kozi kamili yenye masomo 20
- [Kwa Walimu](../for-teachers.md) - Kutumia mtaala huu darasani kwako
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Nyenzo za kujifunza mtandaoni bila malipo
- [Nyaraka za Python](https://docs.python.org/3/) - Marejeleo rasmi ya Python

## 🤝 Kuchangia

Umepata hitilafu au una wazo la mfano mpya? Tunakaribisha michango! Tafadhali angalia [Mwongozo wa Kuchangia](../CONTRIBUTING.md).

---

**Furaha ya Kujifunza! 🎉**

Kumbuka: Kila mtaalamu aliwahi kuwa mwanzilishi. Chukua hatua moja baada ya nyingine, na usiogope kufanya makosa - ni sehemu ya mchakato wa kujifunza!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->