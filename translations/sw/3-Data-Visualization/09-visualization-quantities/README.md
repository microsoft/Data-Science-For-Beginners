# Kuwasilisha Kiasi kwa Taswira

|![ Mchoro wa sketchnote umetengenezwa na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Kuwasilisha Kiasi kwa Taswira - _Mchoro wa sketchnote umetengenezwa na [@nitya](https://twitter.com/nitya)_ |

Katika somo hili, utatumia Python kulinganisha vipimo na kuhesabu kategoria katika seti ya data ya spishi za ndege wa Minnesota. Kila moja ya safu mlalo 443 inaeleza spishi, si ndege mmoja mmoja au utafiti wa idadi ya ndege. Pia utachunguza vipimo vinavyotia shaka badala ya kudhani kuwa seti ya data iliyoandaliwa haina makosa.

## [Jaribio kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Chunguza upana wa mabawa kwa kutumia Matplotlib

Maktaba bora kabisa ya kuunda michoro na chati rahisi na za kina za aina mbalimbali ni [Matplotlib](https://matplotlib.org/stable/index.html). Kwa ujumla, mchakato wa kuchora data kwa kutumia maktaba hizi unahusisha kutambua sehemu za dataframe unazotaka kulenga, kufanya mabadiliko yoyote yanayohitajika kwenye data hiyo, kubainisha thamani za mhimili wa x na y, kuamua aina ya chati ya kuonyesha, kisha kuionyesha. Matplotlib hutoa taswira nyingi za aina mbalimbali, lakini kwa somo hili, tuzingatie zile zinazofaa zaidi kuwasilisha kiasi kwa taswira: chati za mstari, chati za mtawanyiko na chati za pau.

> ✅ Chagua chati inayofaa muundo wa data yako na hadithi unayotaka kusimulia. 
>
> - Kuchanganua mienendo ya muda: mstari
> - Kulinganisha thamani za kategoria: pau au safu wima
> - Kuonyesha jinsi sehemu zinavyohusiana na jumla: pai
> - Kuonyesha usambazaji wa nambari: histogramu au chati ya visanduku
> - Kuonyesha uhusiano kati ya vipimo viwili: chati ya mtawanyiko

Ukiwa na seti ya data na unahitaji kujua kiasi cha kipengee fulani kilichomo, mojawapo ya kazi za kwanza utakazopaswa kufanya ni kukagua thamani zake. 

✅ Kuna “karatasi za muhtasari” nzuri sana zinazopatikana za Matplotlib [hapa](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Unda chati ya mstari kuhusu thamani za upana wa mabawa ya ndege

Fungua `notebook.ipynb` faili iliyo kwenye saraka kuu ya folda hii ya somo na uongeze kisanduku.

> Kumbuka: data imehifadhiwa kwenye saraka kuu ya repo hii ndani ya `/data` folda.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Data hii ni mchanganyiko wa maandishi na nambari:


|      | Jina                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Tuchore thamani za upana wa juu wa mabawa. Mstari huu wa kwanza unaunganisha safu mlalo kulingana na mpangilio wake katika seti ya data, si mpangilio wa muda: sehemu zinazounganisha ni onyesho la jinsi ya kuchora, si ushahidi wa mwelekeo. Urefu na upana wa mabawa hupimwa kwa sentimita (cm), na uzito wa mwili kwa gramu (g), huku thamani zinazotia shaka zikichunguzwa hapa chini.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Upana wa Juu wa Mabawa](../../../../translated_images/sw/max-wingspan-02.e79fd847b2640b89.webp)

Unaona nini mara moja? Inaonekana kuna angalau thamani moja iliyotoka nje ya kawaida - huo ni upana mkubwa sana wa mabawa! Upana wa mabawa wa sentimita 2300 ni sawa na mita 23 - je, kuna Pterodactyl wanaozurura Minnesota? Hebu tuchunguze.

Unaweza kupanga vipimo katika Excel ili kupata thamani hizi zisizo za kawaida. Hapa, endelea kuzichunguza moja kwa moja kwenye chati; usizisahihishe bila kukagua chanzo na vipimo.

Ongeza lebo kwenye mhimili wa x ili kuonyesha aina ya ndege husika:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![upana wa mabawa wenye lebo](../../../../translated_images/sw/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Hata lebo zikizungushwa kwa nyuzi 45, zipo nyingi mno kusomeka. Hebu tujaribu mkakati tofauti: weka lebo kwenye thamani zilizo nje ya kawaida pekee na uziweke ndani ya chati. Unaweza kutumia chati ya mtawanyiko ili kupata nafasi zaidi ya kuweka lebo:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Nini kinaendelea hapa? Ulitumia `tick_params` kuficha lebo za chini kisha ukaunda mzunguko kupitia seti ya data ya ndege. Kwa kuchora chati yenye nukta ndogo za duara za bluu kwa kutumia `bo`, ulikagua kama kuna ndege yeyote mwenye upana wa juu wa mabawa unaozidi 500 na, ikiwa ndivyo, ukaonyesha lebo yake kando ya nukta. Ulisogeza lebo kidogo kwenye mhimili wa y (`y * (1 - 0.05)`) na ukatumia jina la ndege kama lebo.

Umegundua nini?

![thamani zilizo nje ya kawaida](../../../../translated_images/sw/labeled-wingspan-02.6110e2d2401cd523.webp)

## Chuja data yako

Tai mwenye upara na falcon wa prairie wana upana wa mabawa uliorekodiwa ambao ni mkubwa isivyo kawaida. Thamani **iliyo nje ya kawaida** ni thamani iliyo mbali na thamani nyingine nyingi; huenda ikasababishwa na kutolingana kwa vipimo, kosa la kurekodi, au uchunguzi halisi. Chati pekee haiwezi kutuambia ni ipi. Kwa kulinganisha, chora chati ambayo kwa muda inaacha nje spishi hizi mbili:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Chati hii inaacha nje kwa muda vipimo viwili vya upana wa mabawa vinavyotia shaka; haibadilishi `birds`. Hakiki vipimo dhidi ya chanzo kabla ya kusahihisha vipimo. Jumuisha ndege wote unapohesabu idadi na urefu, ambao hautegemei upana huu wa mabawa.

![chati ya mtawanyiko ya upana wa mabawa](../../../../translated_images/sw/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Sasa kwa kuwa upana wa mabawa uliosalia ni rahisi kulinganisha, rudi kwenye seti kamili ya data kwa maswali mengine.

Ingawa chati za mstari na za mtawanyiko zinaweza kuonyesha taarifa kuhusu thamani za data na usambazaji wake, tunataka kufikiria kuhusu thamani zilizopo katika seti hii ya data. Unaweza kuunda taswira ili kujibu maswali yafuatayo kuhusu kiasi:

> - Ni spishi ngapi zilizoorodheshwa zimo katika kila kategoria ya ndege?
> - Ni spishi ngapi zilizoorodheshwa zina kila hali ya uhifadhi iliyorekodiwa?
> - Ni spishi ngapi zilizoorodheshwa zimo katika kila jenasi au oda (makundi ya uainishaji wa kibayolojia)?

## Chunguza chati za pau

Chati za pau zinafaa unapohitaji kuonyesha makundi ya data. Hebu tuchunguze kategoria za ndege zilizopo katika seti hii ya data ili kuona ni ipi inayopatikana kwa wingi zaidi kulingana na idadi.

Katika faili la notebook, unda chati ya msingi ya pau.

✅ Tumia rekodi zote 443 za spishi kuhesabu kategoria. Upana wa mabawa unaotia shaka hauondoi uhalali wa kategoria ya spishi.

Chagua kiasi chenye kipimo kimoja kilicho wazi. Hesabu spishi katika kila kategoria badala ya kuweka urefu na uzito juu ya kila mmoja, kwa kuwa haviwezi kujumlishwa kwa maana:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Majina mengi ya kategoria yanasongamana kwenye mhimili mlalo. Geuza pau ziwe mlalo ili lebo zisomeke kwa urahisi bila kubadilisha hesabu.

✅ Tambua kuwa unatumia Pandas kusimamia data, kisha unaiacha Matplotlib ichore chati.

Kwa kuwa kuna kategoria nyingi, weka lebo zake kwenye mhimili wima na utumie pau mlalo:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategoria na urefu](../../../../translated_images/sw/category-counts-02.0b9a0a4de42275ae.webp)

Ducks/Geese/Kategoria ya Waterfowl ina spishi nyingi zaidi zilizoorodheshwa: 45. Hii haimaanishi kuwa ina ndege wengi zaidi mmoja mmoja huko Minnesota; seti ya data haipimi wingi wa ndege. Jumuisha hesabu za kategoria kama jedwali kando ya chati ili wasomaji waweze kupata thamani kamili bila kutegemea picha.

✅ Jaribu kuhesabu vitu vingine kwenye seti hii ya data. Kuna jambo linalokushangaza?

## Kulinganisha data

Unaweza kujaribu kulinganisha data iliyowekwa katika makundi kwa njia mbalimbali kwa kuunda axes mpya. Jaribu kulinganisha MaxLength ya ndege kulingana na kategoria yake:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![kulinganisha data](../../../../translated_images/sw/category-length-02.7304bf519375c980.webp)

Linganisha thamani na matarajio yako kuhusu ndege hawa, lakini angalia jedwali kabla ya kukubali matokeo. Chati inayoonekana kuwa na mantiki si uthibitisho kwamba vipimo vya msingi ni sahihi.

Unaweza kuunda taswira za kuvutia zaidi za chati za pau kwa kuweka data juu ya data nyingine. Tuweke pamoja Urefu wa Chini na Urefu wa Juu katika kategoria fulani ya ndege:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Kila kategoria ina pau moja ya urefu wa juu zaidi na nyingine ya urefu wa chini zaidi. Thamani hizi za ukomo zinaweza kutoka kwa spishi tofauti, kwa hiyo pengo hilo si kiwango cha ukuaji wa ndege mmoja mmoja. Picha za kihistoria zinaonyesha matoleo ya awali; tumia ujumlishaji na ufafanuzi ulio wazi katika msimbo wa sasa.

![thamani zilizowekwa pamoja](../../../../translated_images/sw/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Changamoto

Seti hii ya data ya ndege ina taarifa nyingi kuhusu aina tofauti za ndege ndani ya mfumo fulani wa ikolojia. Tafuta mtandaoni uone kama unaweza kupata seti nyingine za data zinazohusu ndege. Jizoeze kuunda chati na grafu kuhusu ndege hawa ili kugundua mambo ambayo hukuyajua.

## [Jaribio baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Mapitio na Kujisomea

Somo hili la kwanza limekupa taarifa kuhusu jinsi ya kutumia Matplotlib kuwasilisha kiasi kwa taswira. Fanya utafiti kuhusu njia nyingine za kutumia seti za data katika taswira. [Plotly](https://github.com/plotly/plotly.py) ni mojawapo ambayo hatutajifunza katika masomo haya, kwa hiyo ichunguze uone inachoweza kutoa.

## Kazi

[Mistari, Chati za Mtawanyiko na Pau](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->