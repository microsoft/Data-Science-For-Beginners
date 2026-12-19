# Kutengeneza Taswira Zenye Maana

|![ Mchoro wa sketchnote umetengenezwa na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sw/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Taswira Zenye Maana - _Mchoro wa sketchnote umetengenezwa na [@nitya](https://twitter.com/nitya)_ |

> “Ukiitesa data kwa muda wa kutosha, itakiri chochote” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Mojawapo ya stadi za msingi za mwanasayansi wa data ni uwezo wa kuunda taswira ya data yenye maana inayosaidia kujibu maswali ambayo huenda unayo. Kabla ya kuibua data yako kwa taswira, unahitaji kuhakikisha kuwa imesafishwa na kutayarishwa, kama ulivyofanya katika masomo yaliyotangulia. Baada ya hapo, unaweza kuanza kuamua jinsi bora ya kuwasilisha data hiyo.

Katika somo hili, utapitia:

1. Jinsi ya kuchagua aina sahihi ya chati
2. Jinsi ya kuepuka chati za kupotosha
3. Jinsi ya kutumia rangi
4. Jinsi ya kupanga mtindo wa chati zako ili zisomeke kwa urahisi
5. Ni lini uhuishaji au 3D husaidia, na ni lini huficha data
6. Jinsi ya kuunda taswira bunifu

## [Jaribio la Kabla ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Chagua aina sahihi ya chati

Katika masomo yaliyotangulia, ulitumia ggplot2 na base R kuunda chati. Chagua [aina sahihi ya chati](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) kwa swali unalouliza ukitumia jedwali hili:

| Unahitaji:               | Unapaswa kutumia:                 |
| -------------------------- | ------------------------------- |
| Kuonyesha mitindo ya data kadiri muda unavyopita | Mstari                            |
| Kulinganisha kategoria         | Chati ya pau yenye msingi wa sifuri        |
| Kulinganisha jumla na sehemu   | Pau, Pau Zilizopangwa kwa Rafu                |
| Kuonyesha mahusiano         | Kitawanyiko; tumia sehemu za chati kulinganisha vikundi |
| Kuonyesha usambazaji         | Histogramu, Kisanduku, Violin          |
| Kuonyesha uwiano           | Pau; Chati ya duara, Donati au Waffle kwa sehemu chache za kitu kizima |

> ✅ Badilisha maandishi ya nambari kuwa nambari kabla ya kuchora chati, na uhakiki vipimo na thamani zinazokosekana. Tumia mistari tu pale ambapo kuunganisha uchunguzi kuna maana, kama vile mfuatano wa wakati; majina ya kategoria si kipimo endelevu moja kwa moja.

## Epuka kupotosha

Hata kama mwanasayansi wa data atachagua kwa uangalifu chati inayofaa kwa data inayofaa, kuna njia nyingi za kuonyesha data ili kuthibitisha hoja fulani, mara nyingi kwa kudhoofisha uaminifu wa data yenyewe. Kuna mifano mingi ya chati na infografia zinazopotosha!

[![Jinsi Chati Zinavyodanganya, na Alberto Cairo](../../../../../translated_images/sw/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Bofya picha iliyo hapo juu ili kutazama hotuba ya mkutano kuhusu chati zinazopotosha

Chati hii hugeuza mhimili wa X ili kuonyesha kinyume cha ukweli, kwa kuzingatia tarehe:

![chati mbaya 1](../../../../../translated_images/sw/bad-chart-1.596bc93425a8ac30.webp)

[Chati hii](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) inapotosha zaidi, kwani macho huvutwa upande wa kulia na kufikia hitimisho kwamba visa vya COVID katika kaunti mbalimbali vimepungua kadiri muda unavyopita. Kwa kweli, ukizichunguza tarehe kwa makini, utagundua kuwa zimepangwa upya ili kutoa mtindo huo wa kupungua unaopotosha.

![chati mbaya 2](../../../../../translated_images/sw/bad-chart-2.62edf4d2f30f4e51.webp)

Mfano huu unatumia rangi na mhimili wima uliogeuzwa: idadi kubwa zaidi ya vifo huonekana chini zaidi kwenye ukurasa. Hilo linaweza kufanya ongezeko lionekane kama upungufu. Kuwepo kwa sheria kwenye chati wakati fulani hakuthibitishi peke yake kwamba sheria hiyo ilisababisha mabadiliko:

![chati mbaya 3](../../../../../translated_images/sw/bad-chart-3.e201e2e915a230bc.webp)

Chati hii ya ajabu inaonyesha jinsi uwiano unavyoweza kuchezewa, kwa matokeo ya kuchekesha:

![chati mbaya 4](../../../../../translated_images/sw/bad-chart-4.8872b2b881ffa96c.webp)

Uhusiano **wa uwongo** ni uhusiano wa kitakwimu unaoonekana, lakini hauthibitishi uhusiano wa maana wa kisababishi. [Uhusiano wa Uwongo](https://tylervigen.com/spurious-correlations) inaonyesha hili kwa kutumia mfululizo wa data usiohusiana, kama vile viwango vya talaka na matumizi ya majarini. Pia kuna kikundi cha Reddit kinachokusanya [chati zinazopotosha au kutatanisha](https://www.reddit.com/r/dataisugly/top/?t=all).

Ni muhimu kuelewa jinsi ilivyo rahisi kudanganywa na chati zinazopotosha. Hata kama nia ya mwanasayansi wa data ni nzuri, kuchagua aina isiyofaa ya chati, kama vile chati ya duara inayoonyesha kategoria nyingi mno, kunaweza kupotosha.

## Rangi

Katika chati ya 'vurugu za bunduki Florida' hapo juu uliona jinsi rangi inavyoweza kuongeza maana nyingine kwenye chati, hasa zile ambazo hazijatengenezwa kwa kutumia maktaba kama ggplot2 na RColorBrewer zinazokuja na maktaba na rangi-mseto mbalimbali zilizothibitishwa. Ikiwa unatengeneza chati kwa mkono, jifunze kidogo kuhusu [nadharia ya rangi](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Usitegemee rangi pekee. Ongeza lebo za moja kwa moja, maumbo ya alama au mitindo ya mistari inayotofautiana, utofauti wa kutosha wa rangi, na muhtasari wa maandishi au jedwali la data. Vidokezo ibukizi viongeze maelezo, visiwe mbadala wa taarifa zinazopatikana bila kuelekeza kishale juu yake.

Maana za rangi hutofautiana kati ya tamaduni na miktadha; nyekundu haimaanishi hatari kila wakati, wala kijani haimaanishi mafanikio. Eleza uhusishaji huo kwa kutumia lebo badala ya kutarajia wasomaji wautambue wenyewe.

Chagua rangi-mseto kulingana na aina ya kigeu ulicho nacho:

| Kigeu | Rangi-mseto | Mfano |
| --- | --- | --- |
| Kategoria zisizopangwa | Rangi tofauti zisizoashiria mpangilio | Aina za ndege |
| Thamani za nambari zilizopangwa | Mfuatano: mpito dhahiri kutoka rangi nyepesi hadi nyeusi | Uzalishaji kutoka kiwango cha chini hadi cha juu |
| Thamani zinazozunguka sehemu ya kati yenye maana | Rangi zinazotofautiana: pande mbili zinazoelekea mbali na sehemu ya kati isiyoegemea upande wowote | Mabadiliko chini au juu ya sifuri |

## Kupanga mtindo wa chati zako ili zisomeke kwa urahisi

Chati hazina maana ikiwa hazisomeki. Chagua ukubwa unaofanya lebo zisomeke kwa urahisi. Ikiwa kigeu cha kategoria kina lebo nyingi ndefu, kama vile majina ya majimbo, tumia chati za pau mlalo au gawanya chati katika paneli ndogo.

Weka lebo kwenye mihimili yako, toa ufafanuzi wa alama ikiwa inahitajika, na toa vidokezo ibukizi ili kurahisisha uelewa wa data.

Ikiwa lebo ni ndefu, jaribu kuzikunja kwenye mistari kabla ya kuzizungusha. Kifurushi cha hiari [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) kinaweza kuchora data ya pande tatu, lakini mtazamo wa pembe unaweza kuficha pointi na kupotosha ulinganisho. Pendelea mwonekano wa pande mbili au paneli ndogo isipokuwa kipimo cha tatu kinajibu swali lako. Somo hili halihitaji usakinishaji wa plot3D.

![chati za 3d](../../../../../translated_images/sw/3d.db1734c151eee87d.webp)

## Uhuishaji na uonyeshaji wa chati za 3D

Uhuishaji unaweza kuwasaidia wasomaji kufuatilia mabadiliko, lakini pia unaweza kuvuruga au kufanya ulinganisho kuwa mgumu kukumbuka. Toa vidhibiti vya kusitisha, heshimu mapendeleo ya kupunguza mwendo, na toa muhtasari tuli unapounda chati iliyohuishwa.

Mfano wa kihistoria ni *Bussed Out*, ya Guardian, inayochanganya ramani na chati shirikishi pamoja na makala inayosogezwa ili kuchunguza programu zinazowahamisha watu wanaokabiliwa na ukosefu wa makazi kote Marekani. Ichukulie kama mfano wa usimulizi wa hadithi, si mwongozo wa sasa wa kusanidi maktaba.

![usafirishaji kwa mabasi](../../../../../translated_images/sw/busing.8157cf1bc89a3f65.webp)

> “Bussed Out: Jinsi Amerika Inavyowahamisha Wasio na Makazi” kutoka [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Taswira zimeundwa na Nadieh Bremer na Shirley Wu

Ingawa somo hili halitoshi kufundisha kwa kina maktaba hizi madhubuti za taswira, jaribu kutumia D3 katika programu ya Vue.js kwa kutumia maktaba inayoonyesha kitabu “Dangerous Liaisons” kama mtandao wa kijamii uliohuishwa.

> *Les Liaisons Dangereuses* (1782), cha Choderlos de Laclos, ni **riwaya ya barua**: hadithi inayosimuliwa kupitia barua. Wahusika wake ni pamoja na Vicomte de Valmont na Marquise de Merteuil. Kuchora ramani ya watumaji na wapokeaji hukuwezesha kuchunguza nani anawasiliana na nani bila kuuchukulia mchoro huo kuwa simulizi kamili ya hadithi.

Utakamilisha programu ya wavuti ukitumia [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 na toleo la uoanifu la Vue. Kila **nodi** inawakilisha mhusika; **kiungo**, au ukingo, kinawakilisha barua. Uigaji wa nguvu husogeza nodi ili kutengeneza mpangilio unaosomeka. Kuburuta nodi hubadilisha nafasi zake, si data ya msingi ya mawasiliano. Umbali ni chaguo za mpangilio, si vipimo vya urafiki au umuhimu.

Kipengele cha zamani cha grafu kimehifadhiwa kwa zoezi hili, si kuwasilishwa kama utekelezaji asilia wa Vue 3. Tumia vitegemezi vya mradi vilivyojumuishwa badala ya kubadilisha matoleo kwa yale ya mafunzo ya nje. Mwonekano uliohuishwa hautoi njia mbadala inayofikika kikamilifu: unapoubadilisha kwa ajili ya wengine, jumuisha jedwali la mtumaji na mpokeaji pamoja na muhtasari wa maandishi.

![liaisons](../../../../../translated_images/sw/liaisons.90ce7360bcf84765.webp)

## Mradi: Jenga chati ya kuonyesha mtandao kwa kutumia D3.js

> Mkondo huu wa R unatumia JavaScript [mradi wa kuanzia](../../13-meaningful-visualizations/starter/README.md) na [suluhisho](../../13-meaningful-visualizations/solution/README.md) pamoja na mkondo wa Python; hakuna programu tofauti za wavuti za ndani.

1. Fuata maagizo katika README ya mradi wa kuanzia iliyoshirikiwa, iliyo kwenye kiungo hapo juu. Hakikisha una npm na toleo linalotumika la Node.js kabla ya kusakinisha vitegemezi vya mradi.

2. Fungua `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Folda yake `assets` ina barua zilizowekewa nambari, pamoja na maelezo ya 'kwa' na 'kutoka'.

3. Kamilisha `createLinks()` katika `components/Nodes.vue` kwa kutumia utafutaji ulio hapa chini. Majina lazima yalingane kabisa; seti zote mbili za data hutumia kwa uthabiti `Cécile Volanges` (ikiwemo barua ya 1, ambayo awali iliandikwa `Cécile de Volanges`).

Tengeneza utafutaji kutoka majina ya wahusika hadi vitambulisho vya nodi, kisha unda ingizo moja katika safu ya `links` kwa kila barua. Kataa majina yasiyotambulika badala ya kuunganisha barua kimyakimya na mhusika asiye sahihi:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Kagua uanachama kwa kutumia `Map.has`: kitambulisho cha nodi `0` ni halali, lakini jina lisilojulikana lazima lisababishe hitilafu badala ya kutumia tena ncha za barua iliyotangulia. Kuunda upya kunabadilisha safu badala ya kunakili kingo. Tazama [somo lililoshirikiwa](../../13-meaningful-visualizations/README.md) kwa amri ya majaribio ya urejeshaji wa grafu na matarajio ya viungo 176 katika nodi 15.

Endesha `npm run serve` kutoka kwenye saraka ya mradi wa kuanzia iliyoshirikiwa na ukague grafu. Linganisha viungo kadhaa na rekodi za barua kabla ya kufasiri mtandao.

## 🚀 Changamoto

Tembelea tovuti mbalimbali ili kugundua taswira zinazopotosha. Mwandishi anamdanganyaje mtumiaji, na je, ni kwa makusudi? Jaribu kusahihisha taswira hizo ili kuonyesha jinsi zinavyopaswa kuonekana.

## [Jaribio la Baada ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Mapitio na Kujisomea

Hapa kuna baadhi ya makala za kusoma kuhusu taswira za data zinazopotosha:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Chunguza taswira hizi za mali na vitu vya kale vya kihistoria:

https://handbook.pubpub.org/

Soma makala hii kuhusu jinsi uhuishaji unavyoweza kuboresha taswira zako:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Kazi

[Jenga taswira yako maalum](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->