# Kuthibitisha kozi ya Kiingereza

Kozi ina mifano rejea inayoweza kuendeshwa, mazoezi ya wanafunzi yaliyoachwa bila kukamilishwa kwa makusudi
na shughuli zinazohitaji kivinjari, lahajedwali, R au akaunti ya Azure.
Hizi zinahitaji ukaguzi tofauti. Kuingiza Python kwa mafanikio au kujenga JavaScript
hakuthibitishi kwamba kila somo linafanya kazi.

Fuata [INSTALLATION.md](INSTALLATION.md) kwanza. Tumia mazingira ya Python yaliyotengwa
na wasifu wa vitegemezi uliohifadhiwa kwenye hazina. Wasifu wa ndani ni tofauti na wasifu wa
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Mkondo wa wingu bado unahusu ujifunzaji wa mashine wa kitambo kwa data za jedwali katika Azure ML Studio
na SDK v2, si kuhamia kwenye jukwaa jingine la AI.

## Wigo wa Kiingereza pekee

`scripts/english-manifest.json` hutambua masomo ya Kiingereza na
vyanzo vya uwasilishaji. `scripts/python-assets.json` huainisha daftari kulingana na jukumu na mahitaji ya utekelezaji. Jumuisha katalogi ya maswali ya Kiingereza iliyoandikwa chini ya
; ondoa katalogi zote zisizo za Kiingereza,
`quiz-app/src/assets/translations/en`na
mzizi/mti wa tafsiri ulio ndani na `translated_images`.
zilizozalishwa `artifacts` Saraka
hazihesabiwi kama msimbo chanzo wa mtaala.

Usijaze TODO za wanafunzi ili tu kupata utekelezaji unaofaulu. Usirekebishe
fomu ya HTML yenye kasoro iliyowekwa kwa makusudi katika kazi ya maandalizi kana kwamba ndiyo
suluhisho rejea. Usibadilishe sehemu za tafsiri zilizozalishwa katika faili za mzizi.
Unapoongeza kipengee cha Kiingereza, sasisha orodha yake na ukaguzi wa kukikubali.

## Mifano ya Python ya ndani

Kutoka kwenye mzizi wa hazina:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Majaribio ya mifano huanzisha hati kutoka kwenye mzizi wa hazina, saraka yake yenyewe,
na saraka isiyohusiana; hukagua matokeo yenye maana na faili sita halisi za PNG.
Pia hukagua matokeo ya Windows yaliyoelekezwa upya na mtiririko wa kazi wa ndege
ulio na mwingiliano/na usio na mwingiliano. Faili zinazozalishwa hubaki kwenye saraka ya muda.

Wasifu uliowekwa matoleo mahususi ulitatuliwa kwenye Windows/Python 3.13; vitegemezi vya Windows pekee
vimewekewa alama ipasavyo. CI huisakinisha katika mazingira mapya ya Linux na Windows
kwa msingi halisi wa kufundishia wa CPython 3.13.5 na matoleo ya sasa ya matengenezo ya/3.13
3.12. Msingi wa zamani si pendekezo la masasisho ya usalama; tazama
[INSTALLATION.md](INSTALLATION.md). Rekodi toleo halisi la mkalimani na
matokeo ya kila kazi badala ya kukisia ulinganifu kutokana na utekelezaji tofauti wa ndani.
`requirements.in` hurekodi masafa ya vitegemezi vya moja kwa moja; wasimamizi wanapaswa kutatua
na kujaribu mabadiliko kwa makusudi badala ya kuondoa vizuizi vya matoleo vya mazingira yote ili kurekebisha
kifurushi kimoja. Wasifu huu wa kufundishia huweka pandas 2.3. Kazi tofauti ya Linux ya/CPython 3.13.5
uana-ulinganifu husasisha pandas pekee hadi toleo la sasa la 3.x na kuendesha ukaguzi huohuo
bila kubadilisha faili la kufunga vitegemezi la mafunzo. Ripoti toleo halisi la
pandas na matokeo ya kazi hiyo kando.

## Daftari zenye kernel mpya

Kwanza thibitisha muundo na uripoti jukumu la kila kipengee:

```console
python scripts/validate_notebooks.py
```

Tekeleza daftari rejea za Python za ndani zilizokaguliwa:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Tumia `--only <path-fragment>` kwa utekelezaji wa kurudia unaolenga sehemu fulani. Kitekelezaji hutumia
kernel ya mkalimani huyu, wala si kernel ya Jupyter iliyosakinishwa kiholela na mtumiaji. Hunakili
vipengee saidizi kwenye saraka ya muda, hutekeleza kutoka eneo lililotajwa na kila daftari,
huwekea muda wa juu wa seli, na huandika daftari zilizotekelezwa pamoja na `notebook-results.json`
nje ya nakala ya hazina. Hakiandiki kamwe matokeo ya utekelezaji kwenye vyanzo vya masomo.

Hitilafu zisizotarajiwa husababisha utekelezaji kushindwa. Isipokuwa ya makusudi ya kufundishia katika somo la maandalizi ya data
hutambuliwa kwa seli na aina ya hitilafu; si ruhusa
ya kuruhusu hitilafu zote. Usakinishaji wa/seli za shell umekatazwa katika njia ya utekelezaji wa ndani.
Sakinisha vitegemezi kabla ya kuendesha uchanganuzi.

Ripoti **zilizofaulu**, **zilizoshindwa**, **zilizozuiwa**, **zoezi la makusudi**, au
**limefaulu kimuundo** kwa usahihi. Kufanikiwa kimuundo si ushahidi wa utekelezaji.
Maingizo ya daftari za wingu na R hubaki yamezuiwa kwenye kitekelezaji cha Python hadi
ukaguzi wake tofauti ukamilishwe. `--require-all` hurejesha hali ya kutofaulu ikiwa ingizo la rejea
bado limezuiwa; amri ya kawaida ya ndani hukagua wigo wake wa ndani uliotangazwa pekee.
na kazi za nyumbani

## Chati, R, hifadhidata

Baada ya kuendesha daftari la michoro, kagua chati zake pamoja na hali yake ya kutoka:
vipimo, lebo, ujumlishaji, ufafanuzi wa alama, maonyo ya vikundi vyenye data chache na hitimisho lazima
vilingane na data. Picha isiyo tupu pekee haiwezi kuthibitisha usahihi wa chati.

Fuata [mwongozo wa R wa Kiingereza](3-Data-Visualization/R/README.md) katika mazingira halisi ya R
. Matokeo ya Python na picha za zamani hazithibitishi msimbo wa R. Tekeleza
mifano isiyohitaji usakinishaji kwa `Rscript --vanilla`, kisha kagua michoro iliyozalishwa.

Thibitisha mifano ya SQL kwa kutumia data za majaribio mpya za ndani na
hifadhidata ya viwanja vya ndege iliyotolewa, pamoja na idadi tarajiwa ya miunganisho. Mazoezi ya lahajedwali yanahitaji programu halisi ya lahajedwali
au injini ya hesabu inayooana; uadilifu wa ZIP
hauthibitishi usahihi wa fomula au chati. Usiruhusu makro za kitabu cha kazi ili
kukagua somo la fomula. Fuata rubriki ya kila kazi kwa uchanganuzi usio na jibu moja
badala ya kulazimisha hitimisho linalofanana kwa wanafunzi wote.

### Kuhesabu upya na kutoa lahajedwali

Ukaguzi wa lahajedwali unaoweza kurudiwa unahitaji LibreOffice Calc na zana za
Poppler (`pdftotext` zilizosakinishwa pamoja na `pdftoppm`). Hutumia nakala zinazoweza kutupwa za
kitabu cha kazi cha fedha cha somo la 6 na kitabu cha mawasiliano cha somo la 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Kitekelezaji huondoa majibu ya fomula yaliyohifadhiwa, huiomba Calc ihesabu upya, na hukagua
hesabu za faida ghafi na wastani. Hubadilisha thamani za ingizo katika nakala tofauti
ili kuthibitisha kwamba fomula na mfululizo wa chati husasishwa. Pia hutoa chati za
mawasiliano katika PDF na PNG na hukagua lebo za chati zinazotarajiwa.
Ripoti na vitabu vya kazi vinavyoweza kutupwa huwekwa chini ya
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; heshi za kitabu cha kazi chanzo
lazima zibaki bila kubadilika.

Injini ikikosekana, msimbo wa kutoka 2 hurejeshwa na hali huwekwa kuwa **imezuiwa**, badala ya kufaulu. Kufanikiwa kwa Calc isiyo na kiolesura
huthibitisha hesabu na utoaji unaooana, si tabia ya kiolesura cha Microsoft
Excel. Rekodi mwongozo tofauti wa Excel unaoonyesha kuingiza fomula,
kubadilisha data za chati na kuona thamani na lebo zinazotokana na mabadiliko hayo.

### Cosmos DB ya NoSQL

Wasifu wa hiari wa Cosmos ni tofauti na mazingira ya Python ya ndani:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Majaribio hayo ya kitengo hukagua data za majaribio, vizuizi vya anwani ya mwisho, umiliki wa usafishaji na
ushughulikiaji wa hitilafu bila kuunganisha kwenye huduma. Hayathibitishi kuwa
Emulator au akaunti ya Azure inafanya kazi.

Kwa Emulator ya ndani iliyopo, weka `COSMOS_KEY` kwa faragha na uamini
cheti chake kupitia `COSMOS_CA_BUNDLE` panapohitajika. Usizime uthibitishaji wa TLS
. Anwani chaguomsingi ya mwisho ni `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Majaribio ya Azure ya moja kwa moja pia yanahitaji akaunti maalumu iliyoidhinishwa waziwazi,
`dsbeg-validate-*` hifadhidata ya `dsbeg-validation-*` na `Persons` pamoja na
`Tweets` kontena zenye ufunguo wa kugawa `/id`. Tengeneza hivi kupitia API za usimamizi,
tumia ruhusa za kiwango cha chini zenye wigo finyu wa data, na uweke `COSMOS_ENDPOINT`
kwa faragha kuwa anwani ya HTTPS ya mwisho ya akaunti hiyo. Badilisha nafasi za kujaza zilizo hapa chini
kwa usajili na hifadhidata ya majaribio iliyothibitishwa:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Kitekelezaji hukagua watu sita, watu wanne walio chini ya miaka 40, twiti kumi na zinazolingana sita
na Microsoft kwa kuzingatia herufi kubwa na ndogo. Kinahitaji HTTP 409 kwa kipengee
rudufu na HTTP 400 kwa swali lisilo sahihi, na huthibitisha kwamba faili za data za majaribio
hazikubadilika. Ripoti hazijumuishi vitambulisho vya siri wala maandishi ghafi ya hitilafu ya mtoa huduma.

Kisaidizi cha wingu hakitengi wala kufuta akaunti iliyoandaliwa/na hifadhidata yake:
mmiliki aliyeidhinishwa wa kikundi cha rasilimali lazima aondoe rasilimali hizo za majaribio na athibitishe
usafishaji, hata baada ya hitilafu. Njia ya Emulator ya ndani huondoa hifadhidata yake ya muda pekee. Vitegemezi au alama za hiari zikikosekana, hali huwekwa kuwa
imezuiwa **badala ya**, kufaulu. Ushahidi wa SDK ya NoSQL ya moja kwa moja si ushahidi wa kiolesura cha Emulator.
na PDF

## Maswali ya Kiingereza, tovuti

Sakinisha vitegemezi vya mzizi na vya maswali kutoka kwenye faili zao tofauti za kufunga vitegemezi:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Tumia amri za uthibitishaji wa Kiingereza zilizoorodheshwa kwenye mzizi `package.json` kwa
katalogi, viungo vya ndani na ukaguzi wa kivinjari. Tekeleza ukaguzi wa lint wa somo la 13,/ujengaji na ukaguzi wa tabia ya grafu
katika saraka zake za mwanzo na/suluhisho. Ni jambo la makusudi kwamba mwanzo usiwe na kingo
kabla ya kukamilisha zoezi; lakini si jambo la makusudi kwa suluhisho rejea
kuweka ukingo kwa herufi isiyo sahihi.

Kwa mabadiliko ya Markdown, tekeleza:

```console
npm run test:markdown
npm run validate:markdown
```

Ukaguzi wa ubora hutumia orodha ya Kiingereza na pia hujumuisha mzizi
`AGENTS.md`. Hukagua muundo wa vichwa, uzio wa msimbo wenye lebo na uliofungwa,
safu za majedwali, nafasi zinazohitajika ili vizuizi visomeke, viungo vitupu na lengwa za
ndani/na nanga. Vizuizi vya tafsiri vilivyozalishwa huondolewa bila kubadilisha
nambari za mistari za chanzo zilizoripotiwa. Bado ukaguzi wa binadamu unahitajika ili kutathmini
maana ya maelezo, ufafanuzi wa chati unaofikika au dai la kisayansi; kichanganuzi cha makosa hakiwezi kuthibitisha
usahihi wa ukweli.

Seti ya majaribio ya utangulizi ya Python pia hutekeleza mifano mitatu iliyokaguliwa
katika `study_guide.md` kwa kujitegemea na hukagua hesabu zake pamoja na tabia ya ingizo tupu.
Haitatekeleza amri za shell kiholela zilizonakiliwa kutoka Markdown.

Ukubali wa kivinjari hujumuisha maswali ya kwanza na ya mwisho ya Kiingereza, vitambulisho batili,
upimaji wa alama/na ukamilishaji, upakiaji upya wa moja kwa moja, na msingi wa usambazaji ulioandikwa. Ukaguzi wa tovuti
hujumuisha urambazaji na picha za ndani zinazowakilisha. Hifadhi tabia isiyo ya Kiingereza
bila kuhariri maudhui yake yaliyotengenezwa.

Ukubali wa PDF lazima ukague seti kamili ya sura 20, maandishi na
picha zinazowakilisha, na mahali viungo vinaelekea, si `%PDF-` saini pekee. Viungo katika PDF inayosambazwa
havipaswi kufichua njia ya nakala ya hazina ya ndani ya msanidi. PDF zilizozalishwa na
miundo ya majaribio iliyotengwa si mabadiliko ya chanzo; usiziweke kwenye hazina. Faili iliyopo inayofuatiliwa
`quiz-app/dist` ni ubaguzi wa makusudi: izalishe upya kutoka chanzo cha mwisho
kwa `npm --prefix quiz-app run build`, usiwahi kunakili kifurushi kutoka tawi jingine.

## Ukaguzi wa moja kwa moja wa Azure Machine Learning

Tekeleza [majaribio ya nje ya mtandao ya somo la 19](5-Data-Science-In-Cloud/19-Azure/README.md)
kabla ya kuomba kazi ya wingu. Huunda huluki halisi za SDK bila ufikiaji wa mtandao
na kuthibitisha mpangilio wa schema ya chanzo, mgawanyo unaoamua matokeo na data ya alama.
Haya **hayathibitishi** ruhusa za Azure, mafunzo, usajili wa modeli au uhitimishaji.

Kwa ukubali wa moja kwa moja, chagua wazi usajili, nafasi ya kazi,/kikundi cha
rasilimali na eneo, kisha thibitisha ruhusa, mgao, upatikanaji wa SKU na bajeti.
Tumia utekelezaji wa majaribio wenye lebo ya kipekee; kiwango cha chini cha nodi za mafunzo kiwe sifuri, cha juu kiwe moja; punguza
majaribio na muda wa AutoML; na utumie hiari huduma ya uhitimishaji ya HTTPS yenye uthibitishaji na muda mfupi wa matumizi.
Usitumie tena sehemu ya mwisho ya mtu mwingine wala kulegeza sera za shirika ili kufanya
jaribio lifaulu.

Rekodi heshi za chanzo na zilizotokana, data za/modeli/na matoleo ya mazingira, vitambulisho vya kazi mama,/na kazi tegemezi,
vipimo vya tathmini vyenye mwisho, muundo wa jibu la upimaji wa alama na tabia inayotarajiwa ya ingizo lisilo sahihi.
Utabiri si lebo zilizohakikishwa wala ushauri wa kitabibu. Jaribu
mtiririko wa sasa wa Studio kando na uratibu wa SDK.

Adapta ya upimaji wa alama ya somo huendeshwa katika mazingira ya mbali yaliyokaguliwa na kuwekwa matoleo,
si katika mazingira ya SDK ya ndani. Thibitisha utabiri halali na ombi lisilo sahihi
dhidi ya adapta iliyosambazwa. Jibu linalotarajiwa la kukataa ni HTTP 400/422,
au HTTP 424 yenye kichwa cha hitilafu ya modeli kinachotambua 400/au 422. Hitilafu ya uthibitishaji
isipokuwa ya uchanganuzi wa SDK au HTTP 404 baada ya kuondoa rasilimali si ushahidi kwamba
mkataba wa ingizo unafanya kazi. Hifadhi jibu kabla ya usafishaji, na rekodi
heshi halisi ya chanzo cha upimaji wa alama ili marekebisho ya baadaye ya ndani yasichanganywe na jaribio la moja kwa moja lililofaulu.

Ghairi kazi ambazo hazijakamilika, ondoa rasilimali za majaribio zilizoidhinishwa pekee,
na uthibitishe usafishaji. Hifadhi, picha na kumbukumbu zinaweza kuendelea kutozwa baada ya kompyuta
kusimama. Futa kikundi kizima cha rasilimali ikiwa tu kilitengwa waziwazi kwa ajili ya
utekelezaji huu na kufutwa kwake kumeidhinishwa. Lengo la matumizi si kikomo cha bili cha Azure
kinachotekelezwa kiotomatiki.

## Uendeshaji wa maombi ya mabadiliko

Mtiririko wa kazi wa mtaala wa Kiingereza huendeshwa kwa mabadiliko ya masomo ya Kiingereza, data saidizi,
mifano, msimbo wa uwasilishaji na ukaguzi wake. Njia za tafsiri pekee
huondolewa, huku katalogi ya maswali ya Kiingereza iliyoandikwa ikijumuishwa waziwazi.

Mtiririko wa kazi hukagua Markdown na viungo vya ndani, maswali, tabia ya kivinjari, mwingiliano wa grafu,
uwasilishaji wa PDF, mifano ya Python na daftari zenye kernel mpya. Kazi tofauti
hujaribu mikataba ya R na SDK ya Azure ya nje ya mtandao. Kazi ya SDK husakinisha na
hukagua wasifu tofauti wa ML na Cosmos, na huendesha majaribio ya data za majaribio ya Cosmos na
utengaji bila uthibitishaji. Kazi moja ya Linux iliyofunga utegemezi/ya Python 3.13
husakinisha injini halisi ya lahajedwali na huhifadhi ushahidi wa kuhesabu upya na
utoaji, ikijumuisha ripoti za utekelezaji ulioshindwa.

Majaribio ya mikataba ya mtiririko wa kazi na actionlint iliyothibitishwa kwa heshi hukagua uendeshaji
wenyewe. Actions hutumia matoleo yasiyobadilika, checkout haihifadhi vitambulisho vya siri,
na ruhusa za PR ni za kusoma pekee. Utekelezaji wa kawaida wa PR haupati vitambulisho vya siri vya Azure
wala kuunda rasilimali za wingu zenye gharama. Azure ya moja kwa moja na mapitio
ya lango yaliyothibitishwa hubaki hatua tofauti za ukubali zilizoidhinishwa.

## Ushahidi wa kukamilika

Rekodi matoleo ya mkalimani/Node/R/kivinjari/na SDK, amri halisi, matokeo,
ukaguzi wenye maana na vizuizi vilivyosalia katika ombi la mabadiliko au ripoti ya uthibitishaji.
Usiweke kwenye hazina vitambulisho vya siri, URL za vifurushi vya faragha, usanidi unaohusu usajili maalumu,
kelele za daftari zilizotekelezwa au seti za data zilizozalishwa/na modeli.

Masomo yote 20 lazima yawe na matokeo ya mazoezi yaliyokaguliwa na hali ya uthibitishaji iliyoelezwa wazi.
Ukaguzi wa R, lahajedwali, Studio au wingu la moja kwa moja usipopatikana hubaki vizuizi vinavyoonekana
kwa dai la kozi nzima kwamba “inafanya kazi kikamilifu”, hata CI ya ndani ikifaulu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->