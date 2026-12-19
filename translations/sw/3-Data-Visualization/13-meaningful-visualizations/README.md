# Kutengeneza Taswira Zenye Maana

|![ Mchoro wa sketchnote na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Taswira Zenye Maana - _Mchoro wa sketchnote na [@nitya](https://twitter.com/nitya)_ |

> "Ukiitesa data kwa muda wa kutosha, itakiri chochote" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Mojawapo ya ujuzi wa msingi wa mwanasayansi wa data ni uwezo wa kuunda taswira ya data yenye maana inayosaidia kujibu maswali unayoweza kuwa nayo. Kabla ya kuibua data yako kwa taswira, unahitaji kuhakikisha kuwa imesafishwa na kutayarishwa, kama ulivyofanya katika masomo yaliyotangulia. Baada ya hapo, unaweza kuanza kuamua namna bora ya kuwasilisha data hiyo.

Katika somo hili, utapitia:

1. Jinsi ya kuchagua aina sahihi ya chati
2. Jinsi ya kuepuka chati zinazopotosha
3. Jinsi ya kutumia rangi
4. Jinsi ya kupanga mitindo ya chati zako ili zisomeke kwa urahisi
5. Wakati uhuishaji au 3D husaidia, na wakati unapoficha data
6. Jinsi ya kuunda taswira bunifu

## [Jaribio la Kabla ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Chagua aina sahihi ya chati

Katika masomo yaliyotangulia, ulijaribu kuunda aina mbalimbali za taswira za data zinazovutia kwa kutumia Matplotlib na Seaborn kutengeneza chati. Kwa ujumla, unaweza kuchagua [aina sahihi ya chati](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) kwa swali unalouliza ukitumia jedwali hili:

| Unahitaji:               | Unapaswa kutumia:                 |
| -------------------------- | ------------------------------- |
| Kuonyesha mitindo ya data kadiri muda unavyopita | Mstari                            |
| Kulinganisha kategoria         | Chati ya pau yenye msingi wa sifuri        |
| Kulinganisha jumla na sehemu   | Chati ya pau, chati ya pau zilizorundikwa                |
| Kuonyesha uhusiano         | Tawanyiko; tumia paneli tofauti kulinganisha vikundi |
| Kuonyesha usambazaji         | Histogramu, kisanduku, violin          |
| Kuonyesha uwiano           | Chati ya pau; pai, donati, au waffle kwa sehemu chache za jumla moja |

> ✅ Badilisha maandishi ya nambari kuwa nambari kabla ya kuchora chati, na kagua vipimo na thamani zinazokosekana. Tumia mistari tu pale kuunganisha uchunguzi kunapokuwa na maana, kama vile mfuatano wa muda; majina ya kategoria si kipimo endelevu moja kwa moja.

## Epuka upotoshaji

Hata kama mwanasayansi wa data atachagua kwa uangalifu chati sahihi kwa data husika, kuna njia nyingi za kuwasilisha data ili kuthibitisha hoja fulani, mara nyingi kwa gharama ya kudhoofisha data yenyewe. Kuna mifano mingi ya chati na infografiki zinazopotosha!

[![Jinsi Chati Zinavyodanganya, na Alberto Cairo](../../../../translated_images/sw/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Bofya picha iliyo hapo juu kutazama hotuba ya mkutano kuhusu chati zinazopotosha

Chati hii inageuza mhimili wa X ili kuonyesha kinyume cha ukweli, kwa kutegemea tarehe:

![chati mbaya 1](../../../../translated_images/sw/bad-chart-1.93130f495b748bed.webp)

[Chati hii](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) inapotosha hata zaidi, kwa kuwa jicho huvutiwa kuelekea kulia na kuhitimisha kwamba, kadiri muda unavyopita, visa vya COVID vimepungua katika kaunti mbalimbali. Kwa kweli, ukiangalia tarehe kwa makini, utaona kuwa zimepangwa upya ili kuleta mwelekeo huo wa kushuka unaopotosha.

![chati mbaya 2](../../../../translated_images/sw/bad-chart-2.c20e36dd4e6f617c.webp)

Mfano huu unatumia rangi na mhimili wima uliogeuzwa: idadi kubwa zaidi ya vifo inaonekana chini zaidi kwenye ukurasa. Hilo linaweza kufanya ongezeko lionekane kama punguzo. Kuwekwa kwa sheria kwenye chati hakuthibitishi, peke yake, kuwa sheria hiyo ilisababisha mabadiliko:

![chati mbaya 3](../../../../translated_images/sw/bad-chart-3.6865d0afac4108d7.webp)

Chati hii ya ajabu inaonyesha jinsi uwiano unavyoweza kupotoshwa, kwa matokeo ya kuchekesha:

![chati mbaya 4](../../../../translated_images/sw/bad-chart-4.68cfdf4011b45447.webp)

Uhusiano **wa kimakosa** ni uhusiano wa kitakwimu unaoonekana, lakini hauthibitishi kuwepo kwa uhusiano wa kisababishi wenye maana. [Uhusiano wa Kimakosa](https://tylervigen.com/spurious-correlations) inaonyesha hili kwa kutumia mifululizo ya data isiyohusiana, kama vile viwango vya talaka na matumizi ya majarini. Kundi moja la Reddit pia hukusanya [chati zinazopotosha au kutatanisha](https://www.reddit.com/r/dataisugly/top/?t=all).

Ni muhimu kuelewa jinsi ambavyo chati zinazopotosha zinaweza kudanganya macho kwa urahisi. Hata kama nia ya mwanasayansi wa data ni nzuri, kuchagua aina mbaya ya chati, kama vile chati ya pai inayoonyesha kategoria nyingi mno, kunaweza kupotosha.

## Rangi

Katika chati ya 'vurugu za bunduki Florida' hapo juu, uliona jinsi rangi inavyoweza kuongeza maana nyingine kwenye chati, hasa zile ambazo hazijatengenezwa kwa kutumia maktaba kama Matplotlib na Seaborn, ambazo huja na maktaba na paleti mbalimbali za rangi zilizokaguliwa. Ikiwa unatengeneza chati mwenyewe, jifunze kidogo kuhusu [nadharia ya rangi](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Usitegemee rangi pekee. Ongeza lebo za moja kwa moja, maumbo ya alama au mitindo ya mistari inayotofautiana, utofauti wa kutosha, na muhtasari wa maandishi au jedwali la data. Vidokezo ibukizi viongeze maelezo, visiwe mbadala wa taarifa zinazopatikana bila kuelekeza kipanya.

Maana za rangi hutofautiana kati ya tamaduni na miktadha; nyekundu haimaanishi hatari kila wakati, wala kijani mafanikio. Eleza uhusiano huo kwa kutumia lebo badala ya kutarajia wasomaji wauhitimishe wenyewe.

Chagua paleti kulingana na aina ya kigezo ulicho nacho:

| Kigezo | Paleti | Mfano |
| --- | --- | --- |
| Kategoria zisizopangwa | Rangi tofauti zisizoashiria mpangilio | Aina za ndege |
| Thamani za nambari zilizopangwa | Mfululizo: mpito dhahiri kutoka rangi nyepesi hadi nyeusi | Uzalishaji kuanzia chini hadi juu |
| Thamani zinazozunguka sehemu ya katikati yenye maana | Mielekeo miwili kutoka katikati isiyoegemea upande wowote | Mabadiliko chini au juu ya sifuri |

## Kupanga mitindo ya chati zako ili zisomeke kwa urahisi

Chati hazina maana kama hazisomeki. Chagua ukubwa unaofanya lebo zisomeke kwa urahisi. Ikiwa kigezo cha kategoria kina lebo nyingi ndefu, kama majina ya majimbo, tumia pau za mlalo au gawanya chati katika paneli ndogo.

Weka lebo kwenye mihimili yako, toa ufafanuzi wa alama ikiwa inahitajika, na toa vidokezo ibukizi ili kusaidia kuelewa data.

Lebo zikiwa ndefu, jaribu kuzigawa katika mistari kabla ya kuziegemeza. [Zana ya 3D ya Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) inaweza kuchora data ya vipimo vitatu, lakini mtazamo unaweza kuficha nukta na kupotosha ulinganisho. Pendelea mwonekano wa vipimo viwili au paneli ndogo isipokuwa kipimo cha tatu kijibu swali lako.

![chati za 3D](../../../../translated_images/sw/3d.0cec12bcc60f0ce7.webp)

## Uhuishaji na uwasilishaji wa chati za 3D

Uhuishaji unaweza kuwasaidia wasomaji kufuatilia mabadiliko, lakini pia unaweza kuvuruga au kufanya ulinganisho kuwa mgumu kukumbuka. Toa vidhibiti vya kusitisha, zingatia mapendeleo ya kupunguza mwendo, na toa muhtasari usiotumia uhuishaji unapounda chati iliyohuishwa.

Mfano wa kihistoria ni *Bussed Out*, ya Guardian, inayounganisha ramani na chati shirikishi pamoja na makala inayosogezwa ili kuchunguza programu zinazohamisha watu wasio na makazi katika maeneo mbalimbali ya Marekani. Ichukulie kama mfano wa usimulizi wa hadithi, si mwongozo wa sasa wa usanidi wa maktaba.

![kuhamisha watu](../../../../translated_images/sw/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: Jinsi Marekani Inavyowahamisha Wasio na Makazi" kutoka [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Taswira zimetengenezwa na Nadieh Bremer na Shirley Wu

Ingawa somo hili halitoshi kufundisha kwa kina maktaba hizi zenye nguvu za taswira, jaribu kutumia D3 katika programu ya Vue.js kwa kutumia maktaba kuonyesha kitabu "Dangerous Liaisons" kama mtandao wa kijamii uliohuishwa.

> *Les Liaisons Dangereuses* (1782), cha Choderlos de Laclos, ni **riwaya ya barua**: hadithi inayosimuliwa kupitia barua. Wahusika wake ni pamoja na Vicomte de Valmont na Marquise de Merteuil. Kuchora ramani ya watumaji na wapokeaji hukuwezesha kuchunguza nani anawasiliana na nani bila kuuchukulia mchoro huo kuwa simulizi kamili ya hadithi.

Utakamilisha programu ya wavuti ukitumia [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, na toleo la uoanifu la Vue. A **nodi** inawakilisha mhusika; **kiungo**, au ukingo, unawakilisha barua. Uigaji wa nguvu husogeza nodi ili kuunda mpangilio unaosomeka. Kuburuta nodi hubadilisha nafasi zake, si data ya mawasiliano iliyo msingi wake. Umbali ni chaguo za mpangilio, si vipimo vya urafiki au umuhimu.

Kipengele cha zamani cha mchoro kimehifadhiwa kwa zoezi hili, si kuwasilishwa kama utekelezaji asilia wa Vue 3. Tumia vitegemezi vya mradi vilivyojumuishwa badala ya kubadilisha matoleo kwa yale ya mafunzo ya nje. Mwonekano uliohuishwa hautoi njia mbadala inayofikika kikamilifu: unapoubadilisha kwa matumizi ya wengine, jumuisha jedwali la watumaji na wapokeaji pamoja na muhtasari wa maandishi.

![liaisons](../../../../translated_images/sw/liaisons.7b440b28f6d07ea4.webp)

## Mradi: Tengeneza chati ya kuonyesha mtandao kwa kutumia D3.js

> Folda hii ya somo ina `solution` folda ambamo unaweza kupata mradi uliokamilika kwa marejeleo yako.

1. Fuata maagizo kwenye faili ya README.md iliyo kwenye mzizi wa folda ya mwanzo. Hakikisha NPM na Node.js zinafanya kazi kwenye mashine yako kabla ya kusakinisha vitegemezi vya mradi wako.

2. Fungua `starter/src` folda. Utakuta `assets` folda ambamo unaweza kupata faili ya .json yenye barua zote kutoka kwenye riwaya, zikiwa na nambari pamoja na maelezo ya 'to' na 'from'.

3. Kamilisha msimbo katika `components/Nodes.vue` ili kuwezesha taswira. Tafuta mbinu inayoitwa `createLinks()` na uongeze msimbo ufuatao.

Tengeneza ramani inayohusisha jina la kila mhusika na kitambulisho cha nodi yake, kisha unda kiungo kimoja kwa kila barua. Majina lazima yalingane kikamilifu: seti ya data hutumia kwa uthabiti `Cécile Volanges`, ikijumuisha barua ya 1 (ambayo tahajia yake ya chanzo ilikuwa `Cécile de Volanges`). Kagua ncha zote mbili kabla ya kuunda ukingo; usiwahi kutumia nodi ya sifuri badala yake au kutumia tena ncha za barua iliyotangulia ikiwa jina halijulikani.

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

`Map.has` hutofautisha jina lisilojulikana na kitambulisho halali `0`. Kubadilisha `this.links` pia huzuia viungo vinavyojirudia unapounda upya grafu. Suluhisho la marejeleo linatoa algoriti hii kwenye `src/graph.mjs` ili iweze kujaribiwa bila kivinjari. Ukiwa kwenye saraka hii ya somo, endesha `node --test tests/graph.test.mjs`: seti zote mbili za data lazima zitoe viungo 176 vilivyotambuliwa kwa usahihi katika wahusika 15. Barua zinazorudiwa kati ya wahusika wale wale hubaki kuwa viungo tofauti.

Kwa maelezo ya ziada ya hiari kuhusu safu za JavaScript na matukio ya kivinjari, tazama [Maendeleo ya Wavuti kwa Wanaoanza](https://github.com/microsoft/Web-Dev-For-Beginners). Haya yanaongeza maelezo, lakini hayachukui nafasi ya zoezi la taswira.

Endesha `npm run serve` kutoka kwenye saraka ya mwanzo na ukague grafu. Linganisha viungo kadhaa na rekodi za barua kabla ya kutafsiri mtandao.

## 🚀 Changamoto

Tembelea tovuti mbalimbali ili kugundua taswira zinazopotosha. Mwandishi anamlaghai mtumiaji vipi, na je, ni kwa makusudi? Jaribu kurekebisha taswira ili kuonyesha jinsi zinavyopaswa kuonekana.

## [Jaribio la Baada ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Mapitio na Kujisomea

Hapa kuna baadhi ya makala za kusoma kuhusu taswira za data zinazopotosha:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Chunguza taswira hizi za mali na vitu vya zamani vya kihistoria:

https://handbook.pubpub.org/

Soma makala hii kuhusu jinsi uhuishaji unavyoweza kuboresha taswira zako:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zoezi

[Tengeneza taswira yako maalum](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->