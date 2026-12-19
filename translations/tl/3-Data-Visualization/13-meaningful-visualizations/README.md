# Paglikha ng Makabuluhang Biswalisasyon

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Mga Makabuluhang Biswalisasyon — _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

> “Kung pahihirapan mo nang sapat ang datos, aaminin nito ang kahit ano” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Isa sa mga pangunahing kasanayan ng isang data scientist ang kakayahang lumikha ng makabuluhang biswalisasyon ng datos na makatutulong sumagot sa mga tanong mo. Bago biswalisahin ang iyong datos, tiyaking nalinis at naihanda na ito, gaya ng ginawa mo sa mga nakaraang aralin. Pagkatapos nito, maaari ka nang magpasya kung paano pinakamainam na ilalahad ang datos.

Sa araling ito, rerepasuhin mo ang mga sumusunod:

1. Paano pumili ng angkop na uri ng tsart
2. Paano iwasan ang mapanlinlang na mga tsart
3. Paano gumamit ng kulay
4. Paano ayusin ang estilo ng iyong mga tsart upang madaling mabasa
5. Kailan nakatutulong ang animasyon o 3D, at kailan nito ikinukubli ang datos
6. Paano bumuo ng malikhaing biswalisasyon

## [Pagsusulit Bago ang Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pumili ng angkop na uri ng tsart

Sa mga nakaraang aralin, sinubukan mong bumuo ng iba’t ibang kawili-wiling biswalisasyon ng datos gamit ang Matplotlib at Seaborn para sa paggawa ng mga tsart. Sa pangkalahatan, maaari mong piliin ang [angkop na uri ng tsart](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) para sa tanong na nais mong sagutin gamit ang talahang ito:

| Kailangan mong:               | Dapat mong gamitin ang:                 |
| -------------------------- | ------------------------------- |
| Ipakita ang mga trend ng datos sa paglipas ng panahon | Linya                            |
| Paghambingin ang mga kategorya         | Bar na may baseline na zero        |
| Paghambingin ang mga kabuuan at bahagi   | Bar, Nakasalansang Bar                |
| Ipakita ang mga ugnayan         | Scatter; gumamit ng mga facet upang paghambingin ang mga pangkat |
| Ipakita ang mga distribusyon         | Histogram, Box, Violin          |
| Ipakita ang mga proporsyon           | Bar; Pie, Donut, o Waffle para sa ilang bahagi ng isang kabuuan |

> ✅ Gawing mga numero ang tekstong naglalaman ng numero bago mag-plot, at tiyakin ang mga yunit at nawawalang halaga. Gumamit lamang ng mga linya kapag may kahulugan ang pagkonekta ng mga obserbasyon, gaya ng pagkakasunod-sunod sa panahon; hindi awtomatikong tuloy-tuloy na iskala ang mga pangalan ng kategorya.

## Iwasan ang panlilinlang

Kahit maingat ang isang data scientist sa pagpili ng angkop na tsart para sa angkop na datos, maraming paraan upang maipakita ang datos sa paraang nagpapatunay ng isang punto, kadalasan kapalit ng pagbaluktot sa mismong datos. Maraming halimbawa ng mapanlinlang na mga tsart at infograpiko!

[![How Charts Lie ni Alberto Cairo](../../../../translated_images/tl/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 I-click ang larawan sa itaas para mapanood ang isang talumpati sa kumperensiya tungkol sa mga mapanlinlang na tsart

Binabaligtad ng tsart na ito ang X axis upang ipakita ang kabaligtaran ng katotohanan batay sa petsa:

![masamang tsart 1](../../../../translated_images/tl/bad-chart-1.93130f495b748bed.webp)

[Ang tsart na ito](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) ay lalo pang mapanlinlang, dahil nahihikayat ang mata na tumingin sa kanan at maghinuha na bumaba ang mga kaso ng COVID sa iba’t ibang county sa paglipas ng panahon. Sa katunayan, kung titingnan mong mabuti ang mga petsa, makikita mong inayos muli ang mga ito upang likhain ang mapanlinlang na pababang trend na iyon.

![masamang tsart 2](../../../../translated_images/tl/bad-chart-2.c20e36dd4e6f617c.webp)

Gumagamit ang halimbawang ito ng kulay at binaligtad na patayong axis: mas mababa sa pahina lumilitaw ang mas maraming namatay. Maaari nitong palabasing pagbaba ang isang pagtaas. Hindi sapat na nasa tsart ang panahon ng pagpasa ng isang batas upang patunayang ang batas ang naging sanhi ng pagbabago:

![masamang tsart 3](../../../../translated_images/tl/bad-chart-3.6865d0afac4108d7.webp)

Ipinakikita ng kakaibang tsart na ito kung paano maaaring manipulahin ang proporsyon, sa nakatatawang epekto:

![masamang tsart 4](../../../../translated_images/tl/bad-chart-4.68cfdf4011b45447.webp)

Ang isang **huwad na korelasyon** ay isang tila estadistikal na ugnayan na hindi nagpapatunay ng makabuluhang ugnayang sanhi at bunga. [Spurious Correlations](https://tylervigen.com/spurious-correlations) ay nagpapakita nito gamit ang mga serye ng datos na walang kaugnayan, gaya ng mga antas ng diborsiyo at pagkonsumo ng margarina. Nangongolekta rin ang isang grupo sa Reddit ng [mga mapanlinlang o nakalilitong tsart](https://www.reddit.com/r/dataisugly/top/?t=all).

Mahalagang maunawaan kung gaano kadaling malinlang ang mata ng mapanlinlang na mga tsart. Kahit mabuti ang intensiyon ng data scientist, maaari pa ring makapanlinlang ang pagpili ng maling uri ng tsart, gaya ng pie chart na nagpapakita ng napakaraming kategorya.

## Kulay

Nakita mo sa tsart na “karahasan sa baril sa Florida” sa itaas kung paano makapagdaragdag ng isa pang antas ng kahulugan sa mga tsart ang kulay, lalo na sa mga hindi ginawa gamit ang mga library gaya ng Matplotlib at Seaborn na may kasamang iba’t ibang nasubok nang library at paleta ng kulay. Kung gagawa ka ng tsart nang mano-mano, mag-aral nang kaunti tungkol sa [teorya ng kulay](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Huwag umasa sa kulay lamang. Magdagdag ng mga direktang label, magkakaibang hugis ng marker o estilo ng linya, sapat na contrast, at buod na teksto o talahanayan ng datos. Dapat pandagdag lamang ang mga tooltip, hindi pamalit sa impormasyong makikita nang hindi nagho-hover.

Nag-iiba ang kahulugan ng mga kulay ayon sa kultura at konteksto; hindi palaging nangangahulugan ng panganib ang pula, ni tagumpay ang berde. Ipaliwanag ang pagtutumbas gamit ang mga label sa halip na asahang mahihinuha ito ng mga mambabasa.

Pumili ng paleta batay sa uri ng baryabol na mayroon ka:

| Baryabol | Paleta | Halimbawa |
| --- | --- | --- |
| Mga kategoryang walang pagkakasunod-sunod | Magkakaibang kulay na hindi nagpapahiwatig ng ranggo | Mga uri ng ibon |
| Mga numerong may pagkakasunod-sunod | Sunud-sunod: malinaw na unti-unting pagbabago mula maliwanag tungo sa madilim | Produksiyon mula mababa hanggang mataas |
| Mga halagang nasa magkabilang panig ng makabuluhang gitnang halaga | Magkakaibang direksiyon mula sa neutral na gitna | Pagbabagong mas mababa o mas mataas sa zero |

## Pag-aayos ng estilo ng mga tsart upang madaling mabasa

Walang saysay ang mga tsart kung hindi mabasa ang mga ito. Pumili ng sukat na nagpapalinaw sa mga label. Kung maraming mahahabang label ang isang kategoryang baryabol, gaya ng mga pangalan ng estado, gumamit ng pahalang na bar o hatiin ang tsart sa mas maliliit na panel.

Lagyan ng label ang mga axis, magbigay ng legend kung kailangan, at gumamit ng mga tooltip upang mas madaling maunawaan ang datos.

Kung mahahaba ang mga label, subukang balutin ang mga ito sa maraming linya bago paikutin. [3D toolkit ng Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) Makapag-plot ito ng datos na may tatlong dimensiyon, ngunit maaaring ikubli ng perspektiba ang mga punto at baluktutin ang mga paghahambing. Mas piliin ang tanawing may dalawang dimensiyon o maliliit na panel, maliban kung nakatutulong ang ikatlong dimensiyon sa pagsagot sa tanong mo.

![Mga 3D plot](../../../../translated_images/tl/3d.0cec12bcc60f0ce7.webp)

## Pagpapakita ng mga tsart gamit ang animasyon at 3D

Makakatulong ang animasyon sa mga mambabasa na sundan ang isang pagbabago, ngunit maaari rin itong makagambala o magpahirap sa pag-alala sa mga paghahambing. Magbigay ng mga kontrol para ihinto ito, igalang ang mga kagustuhan sa pagbawas ng galaw, at maglaan ng nakapirming buod kapag nagdidisenyo ng animated na tsart.

Isang makasaysayang halimbawa ang *Bussed Out*, ng Guardian, na pinagsasama ang mga interactive na mapa at tsart sa isang artikulong nag-i-scroll upang siyasatin ang mga programang naglilipat sa mga taong walang tirahan sa iba’t ibang bahagi ng Estados Unidos. Ituring ito bilang halimbawa ng pagkukuwento, hindi bilang kasalukuyang gabay sa pag-set up ng library.

![paglilipat sakay ng bus](../../../../translated_images/tl/busing.7b9e3b41cd4b981c.webp)

> “Bussed Out: How America Moves its Homeless” mula sa [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Mga biswalisasyon nina Nadieh Bremer at Shirley Wu

Hindi sapat ang lalim ng araling ito upang maituro nang husto ang makapangyarihang mga library na ito, pero subukan mong gamitin ang D3 sa isang Vue.js app gamit ang isang library para magpakita ng biswalisasyon ng aklat na “Dangerous Liaisons” bilang animated na social network.

> *Les Liaisons Dangereuses* (1782), ni Choderlos de Laclos, ay isang **nobelang epistolaryo**: isang kuwentong isinasalaysay sa pamamagitan ng mga liham. Kabilang sa mga tauhan nito sina Vicomte de Valmont at Marquise de Merteuil. Sa pagmamapa sa mga nagpadala at tumanggap, masisiyasat mo kung sino ang nakikipag-ugnayan kanino nang hindi itinuturing ang grap bilang kumpletong salaysay ng kuwento.

Bubuo ka ng isang web app gamit ang [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, at compatibility build ng Vue. Ang isang **node** ay kumakatawan sa isang tauhan; ang isang **link**, o edge ay kumakatawan sa isang liham. Ginagalaw ng force simulation ang mga node upang makabuo ng madaling basahing ayos. Binabago ng pag-drag sa mga node ang posisyon ng mga ito, hindi ang pinagbabatayang datos ng pagsusulatan. Mga pagpili lamang sa layout ang mga distansiya, hindi mga sukat ng pagkakaibigan o kahalagahan.

Ginagamit pa rin sa pagsasanay na ito ang mas lumang graph component; hindi ito inilalahad bilang katutubong implementasyon ng Vue 3. Gamitin ang mga dependency ng proyekto na kasama sa repository sa halip na palitan ang mga ito ng mga bersiyong mula sa panlabas na tutorial. Hindi nagbibigay ang animated na tanawin ng kumpletong alternatibong naa-access: kapag iniangkop ito para sa iba, magsama ng talahanayan ng nagpadala at tumanggap at buod na teksto.

![liaisons](../../../../translated_images/tl/liaisons.7b440b28f6d07ea4.webp)

## Proyekto: Bumuo ng tsart na nagpapakita ng network gamit ang D3.js

> May kasamang `solution` folder sa folder ng araling ito kung saan makikita mo ang natapos na proyekto bilang sanggunian.

1. Sundin ang mga tagubilin sa README.md na file sa pangunahing folder ng starter. Tiyaking naka-install at tumatakbo ang NPM at Node.js sa iyong makina bago i-install ang mga dependency ng proyekto.

2. Buksan ang `starter/src` folder. Makikita mo roon ang isang `assets` folder kung saan makikita mo ang .json file na naglalaman ng lahat ng liham mula sa nobela, na may numero at anotasyong “to” at “from.”

3. Kumpletuhin ang code sa `components/Nodes.vue` upang paganahin ang biswalisasyon. Hanapin ang method na tinatawag na `createLinks()` at idagdag ang sumusunod na code.

Bumuo ng talaan ng paghahanap na nag-uugnay sa pangalan ng bawat tauhan sa node ID nito, pagkatapos ay gumawa ng tig-isang link para sa bawat liham. Dapat eksaktong magkatugma ang mga pangalan: palaging ginagamit ng dataset ang `Cécile Volanges`, pati sa liham 1 (na ang orihinal na baybay ng pinagmulan ay `Cécile de Volanges`). Suriin ang magkabilang dulo bago gumawa ng edge; huwag kailanman gumamit ng node zero bilang pamalit o muling gamitin ang mga endpoint ng naunang liham kapag hindi kilala ang isang pangalan.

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

`Map.has` tumutukoy sa hindi kilalang pangalan, hindi sa valid na ID `0`. Kapag pinalitan ang `this.links` , naiiwasan din ang mga dobleng edge kung bubuuin mong muli ang graph. Inilalabas ng sangguniang solusyon ang algorithm na ito sa `src/graph.mjs` upang masubukan ito nang walang browser. Mula sa direktoryo ng araling ito, patakbuhin ang `node --test tests/graph.test.mjs`: dapat magresulta ang dalawang dataset sa 176 link na natukoy nang tama, sa pagitan ng 15 tauhan. Nananatiling magkakahiwalay na edge ang mga paulit-ulit na liham sa pagitan ng parehong mga tauhan.

Para sa karagdagang kaalaman tungkol sa mga array ng JavaScript at mga event ng browser, tingnan ang [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners)ng Microsoft. Karagdagan ito, hindi pamalit, sa pagsasanay sa biswalisasyon.

Patakbuhin ang `npm run serve` mula sa direktoryo ng starter at suriin ang graph. Ihambing ang ilang link sa mga talaan ng liham bago bigyang-kahulugan ang network.

## 🚀 Hamon

Maglibot sa internet upang tumuklas ng mga mapanlinlang na biswalisasyon. Paano nililinlang ng may-akda ang gumagamit, at sinasadya ba ito? Subukang itama ang mga biswalisasyon upang ipakita kung ano dapat ang hitsura ng mga ito.

## [Pagsusulit Pagkatapos ng Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Pagrepaso at Sariling Pag-aaral

Narito ang ilang artikulong mababasa tungkol sa mapanlinlang na biswalisasyon ng datos:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Siyasatin ang mga biswalisasyong ito ng mga makasaysayang yaman at artifact:

https://handbook.pubpub.org/

Basahin ang artikulong ito tungkol sa kung paano mapagbubuti ng animasyon ang iyong mga biswalisasyon:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Takdang-aralin

[Bumuo ng sarili mong pasadyang biswalisasyon](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->