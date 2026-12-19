# Rekodi ya mabadiliko

Rekodi hii ya mabadiliko inaandika mabadiliko yanayowahusu wanafunzi katika mtaala wa Kiingereza na
ukaguzi unaotumika kuudumisha. Ikiwa unarejea kwenye kozi, anza na ingizo jipya zaidi.
kozi.

Ili kupata mpangilio wa kupitia masomo, tumia [mwongozo wa masomo](study_guide.md).
Ili kupata amri zinazoweza kurudiwa na mipaka ya kila ukaguzi, tumia
[VALIDATION.md](VALIDATION.md). Ingizo ambalo halijatolewa bado halimaanishi kwamba
mabadiliko tayari yameunganishwa au kutumwa.

## Haijatolewa

Maswali kuhusu kozi na usanidi sasa yanaelekezwa kwenye
[kituo maalum cha Discord](https://aka.ms/foundry/discord).
Hitilafu zinazoweza kurudiwa na maombi ya vipengele bado huwasilishwa kupitia GitHub Issues, na ripoti za usalama
bado huwasilishwa kwa faragha kama ilivyoelezwa kwenye `SECURITY.md`.

Marekebisho haya ya ufuatiliaji wa Studio na maelezo ya uthibitishaji hayakujumuishwa katika
usasaishaji uliounganishwa hapa chini.

### Ufuatiliaji wa Studio

- **Muundo wa PDF**: Iliongeza pambizo za pembeni na kuhakikisha vichwa vya sehemu vinafuatwa na
  maudhui yake ili kuboresha usomaji wa kozi iliyohamishwa.
- **Maelekezo ya kuingia kwenye Studio**: Iliongeza maelekezo ya kuingia kupitia kivinjari kizima na ukaguzi
  unaohakikisha kuwa Studio inatumia akaunti iliyoidhinishwa badala ya kudhani inashiriki utambulisho wa CLI.
  utambulisho.
- **Ushahidi wa uthibitishaji wa huduma**: Ufuatiliaji uliosahihishwa kwenye huduma inayotumika ulithibitisha maombi halali
  na yasiyo sahihi kupitia SDK na HTTPS iliyothibitishwa, pamoja na
  uthibitishaji wa usafishaji wenye upeo maalum. Ushahidi wa kiolesura cha Studio ni tofauti na ukaguzi huu wa
  huduma inayotumika na majaribio ya kurudi nyuma ya ushughulikiaji wa hitilafu nje ya mtandao.
- **Upakiaji wa data kwenye Studio**: Ilisahihisha maelekezo ya CSV pekee kwa ya sasa
  Table (mltable) wizard. Pakia tu folda ya mafunzo iliyoandaliwa, iliyo na
  CSV na maelekezo yake ya `MLTable` usomaji; hifadhi data ya holdout kwenye kifaa chako.
- **Skima ya lengo la uainishaji**: Kisaidizi cha maandalizi sasa kinaweka wazi kuwa
  hubadilishwa `DEATH_EVENT` kuwa nambari kamili kwenye maelekezo ya MLTable. Studio
  ilikataa lebo za desimali zilizokisiwa ingawa thamani zake zilikuwa 0 na 1.
  Marekebisho haya yanahifadhi baiti za CSV na mgawanyo wa data iliyotengwa; vipengee vilivyopo
  vinahitaji toleo jipya badala ya kubadilisha faili zinazotumika. Studio ilithibitisha lengo la Integer
  lililosahihishwa. Mwongozo pia huchagua tena vipengee vilivyosasishwa
  na kukagua upya mikunjo ya uthibitishaji baada ya kubadilisha uteuzi wa data.
- **Vikomo vya kazi za Studio**: Iliandika kiwango cha chini cha dakika 15 cha muda wa kuisha kwa jaribio
  katika kiolesura na kidhibiti tofauti cha stacking. Majaribio ya SDK ya dakika tano na
  kuzima waziwazi mbinu zote mbili za ensemble ni wasifu tofauti;
  muda wa kuisha wa utafutaji wala kundi lenye kiwango cha chini cha sifuri havihakikishi kikomo cha matumizi.
- **Ukaguzi wa matokeo ya Studio**: Ilibadilisha ushahidi wa urambazaji pekee kwa
  jaribio lililokamilika lililowasilishwa kupitia kivinjari, ufafanuzi wa matriksi ya mkanganyiko,
  ukaguzi wa muda wa utekelezaji wa MLflow na usajili wa modeli. Maelekezo ya utumaji
  wa kina sasa yanatofautisha usaidizi wa Entra wa/alama maalum na upatikanaji
  wa toleo halisi la mazingira lililopangwa; toleo lisiloorodheshwa linahitaji
  mbadala wa SDK ulioelezwa wazi, si muda mpya wa utekelezaji ambao haujakaguliwa.
- **Ushahidi wa huduma ya Studio**: Ilithibitisha modeli iliyofunzwa kwenye Studio kupitia SDK
  na HTTPS iliyothibitishwa kwa kutumia maombi halali na yasiyo sahihi. Paneli ya
  Test ya kivinjari badala yake ilionyesha hitilafu ya mtandao; mwongozo unaandika njia hii ya kiolesura ambayo
  haijatatuliwa bila kudai kuwa ukaguzi wa huduma unathibitisha uingizaji wa modeli kwenye kivinjari
  au kupendekeza uthibitishaji dhaifu zaidi.

## 2026-12-11

Usasaishaji wa Kiingereza uliunganishwa katika
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Unahifadhi muundo uliopo wa masomo 20 na mkondo wa kawaida wa Azure Machine Learning
huku ukisasisha mifano, maelezo na uthibitishaji.

Tafsiri na sehemu za tafsiri zinazozalishwa hazijajumuishwa katika usasaishaji huu.
Mazoezi yaliyopo ya wanafunzi yanabaki kuwa mazoezi: TODO zilizowekwa kwa makusudi hazijazwi
ili tu kufanikisha ukaguzi wa kiotomatiki.

### Vilivyoongezwa

- **Mwongozo wa masomo kwa wanaoanza**: Mpangilio wa wiki kumi, vituo vya ukaguzi wa masomo,
  mifano ya Python inayoendelea hatua kwa hatua, maelezo ya mazoezi na kozi za ziada za Microsoft
  kwa wanaoanza, ambazo ni za hiari.
- **Wigo dhahiri wa uthibitishaji**: Orodha zinatofautisha marejeleo yanayoweza kutekelezwa,
  usanidi wa mazoezi, violezo tupu na njia tofauti za R/cloud.
  Utekelezaji wa daftari hutumia kernel mpya na huandika matokeo nje ya
  checkout.
- **Ukaguzi wa kurudi nyuma**: Majaribio yanashughulikia hati za utangulizi, faili za SQL za ndani,
  takwimu, maandalizi ya pandas, hesabu za R, chati, maswali ya kujipima, njia za kivinjari,
  tabia ya grafu, uwasilishaji wa PDF na mikataba ya Azure SDK nje ya mtandao.
- **Vizingiti vya ubora wa Markdown na mtiririko wa kazi**: Ukaguzi wa Kiingereza pekee hushughulikia muundo wa hati
  na marejeleo ya ndani. Ukaguzi wa PR pia huthibitisha mikataba ya mtiririko wa kazi,
  sintaksia ya mtiririko wa kazi na usafishaji wa kivinjari hitilafu inapotokea.
- **Ukaguzi kwa injini halisi ya lahajedwali**: Nakala za muda za vitabu vya kazi
  hukokotolewa upya na chati zake huonyeshwa katika wasifu wa Linux CI; hali za ingizo zilizobadilishwa
  hutambua matokeo ya fomula yaliyopitwa na wakati na mfululizo wa chati.
- **Uthibitishaji wa NoSQL unaowashwa kwa hiari**: Wasifu tofauti wa Cosmos SDK na kiendeshaji hukagua
  uagizaji, maswali na hali za kukataa za somo. PR huendesha ukaguzi wa utenganishaji wa
  faili za majaribio/nje ya mtandao pekee; majaribio ya moja kwa moja yanahitaji
  lengo maalum lililoidhinishwa na umiliki wa wazi wa usafishaji.
- **Wasifu zinazoweza kurudiwa**: Ukaguzi wa Linux na Windows hushughulikia Python 3.12, 3.13
  na kiwango halisi cha ufundishaji cha 3.13.5, pamoja na ukaguzi tofauti wa uoanifu wa pandas 3.
  Kiwango cha zamani kilichowekwa hasa si pendekezo la
  kuepuka masasisho ya sasa ya usalama.

### Vilivyobadilishwa

- **Masomo ya kawaida ya Azure ML**: Ilibadilisha mtiririko wa kazi wa SDK v1 uliopitwa na wakati kwa
  wateja wa SDK v2, ingizo za data zenye matoleo, kazi za AutoML zenye mipaka na mikataba ya
  endpoint iliyothibitishwa. Iliweka wazi ruhusa za cloud, mgao, vikomo vya muda wa utekelezaji na
  usafishaji.
- **Mwongozo wa kujifunza**: Ilisasisha maelekezo ya usanidi, utatuzi wa matatizo na ya walimu,
  yakiwemo kutokuwepo kwa Dev Container iliyohifadhiwa kwenye hazina,
  tabia ya sasa ya kuunda maswali ya kujipima na mahitaji ya mtandao ya Docsify.
- **Muktadha wa zana na huduma**: Ilitofautisha rasilimali za kihistoria na
  huduma zilizositishwa na njia za kujifunza zinazoungwa mkono. Nyenzo zinazohusiana na AI generative
  ni mwendelezo wa hiari, si mbadala wa ML ya kawaida.
- **Mwongozo wa wasimamizi**: Ilisasisha `AGENTS.md` ili kueleza mazingira halisi,
  mipaka ya Kiingereza pekee, orodha za vyanzo na majukumu ya uthibitishaji.
  majukumu.

### Vilivyosahihishwa

- **Uchanganuzi na maandalizi**: Ilisahihisha maelezo ya takwimu, mifano ya SQL,
  jumlisho za pandas, tabia ya/ujazaji wa thamani zinazokosekana, ushughulikiaji wa kalenda na
  njia zilizotegemea saraka ya mwanzo ya terminal. Ujazaji wa wastani sasa unaeleza kwa usahihi wastani wa kila safu wima na safu wima zisizo na thamani kabisa.
  sasa unaeleza kwa usahihi wastani wa kila safu wima na safu wima zisizo na thamani kabisa.
- **Ufafanuzi wa data**: Ilitofautisha idadi ya spishi na msongamano wa
  idadi ya viumbe, Near Threatened na makundi yaliyo hatarini, uhusiano na
  sababu na athari, na hisia katika maandishi na ushahidi kuhusu hali ya akili ya mtu.
- **Uonyeshaji na maswali ya kujipima**: Ilisahihisha miunganisho ya grafu za marejeleo,
  ufafanuzi wa chati na funguo za majibu ya Kiingereza zenye utata au zisizo sahihi huku
  ikihifadhi vitambulisho vya maswali na hali ya kiolezo cha mwanzo iliyowekwa kimakusudi.
- **Uwasilishaji**: Ilibadilisha usanidi wa uelekezaji wa Static Web Apps uliopitwa na wakati,
  ikaunda upya matokeo ya maswali ya kujipima yaliyofuatiliwa na kuimarisha ukaguzi wa viungo vya/PDF.
- **Orodha ya vyanzo**: Iliondoa saraka zilizozalishwa `artifacts` ili matokeo ya ndani
  ya uthibitishaji yasichukuliwe kimakosa kuwa chanzo cha mtaala.
- **Mikataba ya huduma**: Iliongeza adapta ya alama inayozingatia saini ya modeli,
  majibu yaliyopangwa kwa maombi yasiyo sahihi, metadata ya kifaa cha modeli iliyothibitishwa
  na muda wa kusubiri wa shughuli za Azure wenye kikomo. Ushahidi wa moja kwa moja unabaki tofauti na
  majaribio ya kurudi nyuma ya ushughulikiaji wa hitilafu nje ya mtandao.

### Msingi wa usalama na uunganishaji

- **Sharti la awali la usalama**: Kazi hii inajumuisha sasisho la awali la usalama
  katika [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  ikiwemo `css-what` override. Sasisho hilo ni sharti la awali, si marekebisho mapya ya
  usalama yaliyoletwa na rekodi hii ya mabadiliko.
- **Usalama wa utegemezi wa Markdown**: Iwekea utegemezi wa hesabu wa kithibitishaji upeo wa
  KaTeX 0.18.2 yenye viraka na kuongeza ukaguzi wa kurudi nyuma kwa mipangilio ya urithi ya trust
  bila kubadilisha wasifu uliopo wa uoanifu wa frontend.
- **PR moja ya usasaishaji**: Ilichagua maboresho yanayokamilishana kutoka
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  yakaingizwa katika #877. Nakala rudufu ilifungwa huku tawi lake na
  historia yake vikihifadhiwa.
- **Marekebisho ya wachangiaji yaliyohifadhiwa**: Lengo lenye manufaa la
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  la @kmsudhir na
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  la @aman7052 limejumuishwa katika usasaishaji uliounganishwa, ikiwemo
  maelezo ya wastani wa kila safu wima. PR hizi zilifungwa kuwa zimepitwa na wakati baada ya
  ukaguzi na uthibitisho, huku matawi yake yakihifadhiwa.

### Mipaka ya uthibitishaji

- **Ukaguzi wa ndani na huduma za moja kwa moja ni vitu tofauti**: Ujenzi unaofaulu au jaribio la
  SDK nje ya mtandao havithibitishi ruhusa za Azure, usajili wa modeli,
  uandaaji wa modeli au kiolesura cha sasa cha Studio.
- **Tabia ya lahajedwali na kivinjari inahitaji kutekelezwa**: Muundo wa kitabu cha kazi
  si uthibitisho wa kukokotoa upya, na ukurasa tupu wa kivinjari uliofanikiwa si
  uthibitisho kwamba njia na mwingiliano wa kozi vinafanya kazi.
- **Ushahidi unahusu toleo maalum**: Rekodi amri halisi, matoleo ya programu,
  matokeo na ukaguzi ambao haujatatuliwa kwa commit iliyojaribiwa. Tumia
  ushahidi wa sasa wa PR badala ya kuchukulia utekelezaji wa zamani uliofaulu kuwa uthibitisho
  wa mabadiliko yaliyofanywa baadaye.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->