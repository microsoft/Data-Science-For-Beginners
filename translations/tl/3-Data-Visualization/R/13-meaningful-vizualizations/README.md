# Paggawa ng Makabuluhang Visualization

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/tl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Makabuluhang mga Visualization - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

> “Kung pahihirapan mo nang sapat ang datos, aamin ito sa kahit ano” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Isa sa mga pangunahing kasanayan ng isang data scientist ang kakayahang gumawa ng makabuluhang visualization ng datos na makatutulong sa pagsagot sa mga tanong mo. Bago i-visualize ang iyong datos, tiyaking nalinis at naihanda na ito, gaya ng ginawa mo sa mga nakaraang aralin. Pagkatapos, maaari mo nang pag-isipan kung paano pinakamahusay na ipapakita ang datos.

Sa araling ito, rerepasuhin mo ang mga sumusunod:

1. Paano pumili ng tamang uri ng chart
2. Paano maiwasan ang mapanlinlang na pagbuo ng chart
3. Paano gumamit ng kulay
4. Paano ayusin ang estilo ng mga chart para madaling basahin
5. Kailan nakatutulong ang animation o 3D, at kailan nito natatakpan ang datos
6. Paano bumuo ng malikhaing visualization

## [Pagsusulit Bago ang Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Piliin ang tamang uri ng chart

Sa mga nakaraang aralin, gumamit ka ng ggplot2 at base R para gumawa ng mga chart. Piliin ang [tamang uri ng chart](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) para sa tanong na sinasagot mo gamit ang talahanayang ito:

| Kailangan mong:               | Gamitin ang:                 |
| -------------------------- | ------------------------------- |
| Ipakita ang mga trend ng datos sa paglipas ng panahon | Linya                            |
| Paghambingin ang mga kategorya         | Bar na nagsisimula sa sero        |
| Paghambingin ang mga kabuuan at bahagi   | Bar, Nakasalansang Bar                |
| Ipakita ang mga ugnayan         | Scatter; gumamit ng mga facet para paghambingin ang mga grupo |
| Ipakita ang mga distribusyon         | Histogram, Box, Violin          |
| Ipakita ang mga proporsyon           | Bar; Pie, Donut, o Waffle para sa iilang bahaging bumubuo sa isang kabuuan |

> ✅ Gawing mga numero ang tekstong numeriko bago gumawa ng plot, at tingnan ang mga yunit at nawawalang value. Gumamit lamang ng mga linya kapag may kabuluhan ang pag-uugnay ng mga obserbasyon, gaya ng pagkakasunod-sunod ng panahon; hindi awtomatikong tuloy-tuloy na iskala ang mga pangalan ng kategorya.

## Iwasan ang panlilinlang

Kahit maingat ang isang data scientist sa pagpili ng tamang chart para sa tamang datos, maraming paraan para ipakita ang datos upang patunayan ang isang punto, kadalasan ay kapalit ng pagbaluktot sa mismong datos. Maraming halimbawa ng mapanlinlang na mga chart at infographic!

[![How Charts Lie ni Alberto Cairo](../../../../../translated_images/tl/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 I-click ang larawan sa itaas para mapanood ang isang talumpati sa kumperensiya tungkol sa mga mapanlinlang na chart

Binabaligtad ng chart na ito ang X axis upang ipakita ang kabaligtaran ng katotohanan batay sa petsa:

![masamang chart 1](../../../../../translated_images/tl/bad-chart-1.596bc93425a8ac30.webp)

[Ang chart na ito](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) ay mas mapanlinlang pa, dahil nahihikayat ang mata na tumingin sa kanan at maghinuha na bumaba ang mga kaso ng COVID sa iba’t ibang county sa paglipas ng panahon. Sa katunayan, kung titingnan mong mabuti ang mga petsa, makikita mong inayos muli ang mga ito upang makalikha ng mapanlinlang na pababang trend na iyon.

![masamang chart 2](../../../../../translated_images/tl/bad-chart-2.62edf4d2f30f4e51.webp)

Gumagamit ang halimbawang ito ng kulay at baligtad na patayong axis: mas mababa sa pahina lumilitaw ang mas maraming namatay. Dahil dito, maaaring magmukhang pagbaba ang pagtaas. Hindi sapat na batayan ang pagkakalagay ng petsa ng isang batas sa chart upang patunayang ito ang sanhi ng pagbabago:

![masamang chart 3](../../../../../translated_images/tl/bad-chart-3.e201e2e915a230bc.webp)

Ipinapakita ng kakaibang chart na ito kung paano maaaring manipulahin ang proporsyon, sa paraang katawa-tawa:

![masamang chart 4](../../../../../translated_images/tl/bad-chart-4.8872b2b881ffa96c.webp)

Ang **huwad na korelasyon** ay isang tila estadistikal na ugnayan na hindi nagpapatunay ng makabuluhang ugnayang sanhi at bunga. [Spurious Correlations](https://tylervigen.com/spurious-correlations) ipinapakita ito gamit ang mga serye ng datos na walang kaugnayan, gaya ng mga rate ng diborsiyo at pagkonsumo ng margarina. Nangongolekta rin ang isang grupo sa Reddit ng mga [mapanlinlang o nakalilitong chart](https://www.reddit.com/r/dataisugly/top/?t=all).

Mahalagang maunawaan kung gaano kadaling malinlang ang mata ng mga mapanlinlang na chart. Kahit mabuti ang layunin ng data scientist, maaaring makapanlinlang ang pagpili ng maling uri ng chart, gaya ng pie chart na nagpapakita ng napakaraming kategorya.

## Kulay

Nakita mo sa chart tungkol sa karahasan gamit ang baril sa Florida sa itaas kung paano nakapagdaragdag ng kahulugan sa mga chart ang kulay, lalo na sa mga chart na hindi ginawa gamit ang mga library gaya ng ggplot2 at RColorBrewer, na may iba’t ibang sinubukan at sinuring library at palette ng kulay. Kung mano-mano kang gagawa ng chart, mag-aral muna nang kaunti tungkol sa [teorya ng kulay](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Huwag umasa sa kulay lamang. Magdagdag ng mga direktang label, mga hugis ng marker o estilo ng linya na madaling maiba, sapat na contrast, at buod na teksto o talahanayan ng datos. Dapat pandagdag lamang ang mga tooltip, hindi pamalit sa impormasyong makikita kahit hindi mag-hover.

Nag-iiba ang kahulugan ng mga kulay ayon sa kultura at konteksto; hindi palaging nangangahulugan ng panganib ang pula, ni ng tagumpay ang berde. Ipaliwanag ang pagtutugma ng mga kulay sa pamamagitan ng mga label sa halip na asahang huhulaan ito ng mga mambabasa.

Pumili ng palette ayon sa uri ng variable na mayroon ka:

| Variable | Palette | Halimbawa |
| --- | --- | --- |
| Mga kategoryang walang pagkakasunod-sunod | Magkakaibang kulay na hindi nagpapahiwatig ng ranggo | Mga uri ng ibon |
| Mga numerikong halagang may pagkakasunod-sunod | Sunud-sunod: malinaw na pagbabago mula mapusyaw tungo sa madilim | Produksiyon mula mababa hanggang mataas |
| Mga halagang nakapalibot sa makabuluhang gitnang punto | Magkakaiba sa magkabilang panig: dalawang direksiyong papalayo sa neutral na gitna | Pagbabagong mas mababa o mas mataas sa sero |

## Pag-aayos ng estilo ng mga chart para madaling basahin

Walang kabuluhan ang mga chart kung hindi madaling basahin ang mga ito. Pumili ng sukat na magpapanatiling madaling mabasa ng mga label. Kung maraming mahahabang label ang isang kategoryang variable, gaya ng mga pangalan ng estado, gumamit ng mga pahalang na bar o hatiin ang chart sa mas maliliit na panel.

Lagyan ng label ang mga axis, magbigay ng legend kung kinakailangan, at mag-alok ng mga tooltip para mas madaling maunawaan ang datos.

Kung mahahaba ang mga label, subukang balutin ang mga ito sa maraming linya bago paikutin. Ang opsyonal na [plot3D package](https://cran.r-project.org/web/packages/plot3D/index.html) ay maaaring mag-plot ng three-dimensional na datos, ngunit maaaring matakpan ng perspektiba ang mga punto at mabaluktot ang mga paghahambing. Mas piliin ang two-dimensional na pagtingin o maliliit na panel, maliban kung nasasagot ng ikatlong dimensiyon ang tanong mo. Hindi kailangang i-install ang plot3D para sa araling ito.

![mga 3D plot](../../../../../translated_images/tl/3d.db1734c151eee87d.webp)

## Pagpapakita ng mga chart gamit ang animation at 3D

Makakatulong ang animation para masundan ng mga mambabasa ang isang pagbabago, ngunit maaari rin itong makagambala o magpahirap tandaan ng mga paghahambing. Magbigay ng mga kontrol para ihinto ang animation, igalang ang mga kagustuhang bawasan ang galaw, at magbigay ng buod na hindi gumagalaw kapag nagdidisenyo ng animated na chart.

Isang makasaysayang halimbawa ang *Bussed Out*, ng Guardian, na pinagsasama ang mga interaktibong mapa at chart at isang artikulong nag-i-scroll upang siyasatin ang mga programang naglilipat sa mga taong nakararanas ng kawalan ng tirahan sa iba’t ibang panig ng Estados Unidos. Ituring ito bilang halimbawa ng pagkukuwento, hindi bilang kasalukuyang gabay sa pag-set up ng library.

![paglilipat ng mga taong walang tirahan](../../../../../translated_images/tl/busing.8157cf1bc89a3f65.webp)

> “Bussed Out: How America Moves its Homeless” mula sa [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Mga visualization nina Nadieh Bremer at Shirley Wu

Hindi sapat ang lawak ng araling ito para maituro nang malalim ang mga makapangyarihang library na ito, pero subukan mong gamitin ang D3 sa isang Vue.js app at isang library para ipakita bilang animated na social network ang visualization ng aklat na “Dangerous Liaisons.”

> *Les Liaisons Dangereuses* (1782), ni Choderlos de Laclos, ay isang **nobelang nasa anyong liham**: kuwentong isinasalaysay sa pamamagitan ng mga liham. Kabilang sa mga tauhan nito sina Vicomte de Valmont at Marquise de Merteuil. Sa pagmamapa sa mga nagpadala at tumanggap, matutuklasan mo kung sino ang nakikipag-ugnayan kanino nang hindi itinuturing ang graph bilang kumpletong paglalahad ng kuwento.

Gagawa ka ng isang web app gamit ang [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, at compatibility build ng Vue. Ang isang **node** ay kumakatawan sa isang tauhan; ang isang **link**, o edge ay kumakatawan sa isang liham. Inililipat ng force simulation ang mga node upang makabuo ng madaling basahing layout. Binabago ng pag-drag sa mga node ang mga posisyon ng mga ito, hindi ang pinagbabatayang datos ng mga liham. Mga pagpili lamang sa layout ang mga distansiya, hindi sukat ng pagkakaibigan o kahalagahan.

Pinanatili ang mas lumang graph component para sa pagsasanay na ito; hindi ito ipinapakitang likas na implementasyon ng Vue 3. Gamitin ang mga dependency ng proyekto na kasama sa repository sa halip na palitan ang mga ito ng mga bersiyong mula sa panlabas na tutorial. Hindi nagbibigay ang animated na view ng kumpletong alternatibong naa-access: magsama ng talahanayan ng nagpadala at tumanggap at buod na teksto kapag iaangkop ito para sa iba.

![liaisons](../../../../../translated_images/tl/liaisons.90ce7360bcf84765.webp)

## Proyekto: Bumuo ng chart na nagpapakita ng network gamit ang D3.js

> Ibinabahagi ng track na ito para sa R ang JavaScript [panimulang proyekto](../../13-meaningful-visualizations/starter/README.md) at ang [solusyon](../../13-meaningful-visualizations/solution/README.md) sa track para sa Python; walang magkakahiwalay na lokal na web app.

1. Sundin ang mga tagubilin sa README ng pinagsasaluhang panimulang proyekto na naka-link sa itaas. Tiyaking mayroon kang npm at suportadong bersiyon ng Node.js bago i-install ang mga dependency ng proyekto.

2. Buksan `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Naglalaman ang folder nito ng mga liham na may numero at anotasyong “to” at “from.” `assets` kumpleto

3. Kumpletuhin `createLinks()` sa `components/Nodes.vue` gamit ang lookup sa ibaba. Kailangang eksaktong magtugma ang mga pangalan; pare-pareho ang paggamit ng pangalan sa parehong dataset, `Cécile Volanges` (kabilang ang liham 1, na orihinal na binabaybay `Cécile de Volanges`).

Bumuo ng lookup mula sa mga pangalan ng tauhan papunta sa mga node ID, pagkatapos ay gumawa ng isang entry sa array na `links` para sa bawat liham. Tanggihan ang mga pangalang hindi kinikilala sa halip na tahimik na ikonekta ang isang liham sa maling tauhan:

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

Tingnan kung kabilang ito gamit ang `Map.has`: wasto ang node ID `0` , ngunit dapat magdulot ng error ang hindi kilalang pangalan sa halip na gamitin muli ang mga endpoint ng naunang liham. Palitan ang laman ng array sa muling pagbuo sa halip na magdoble ng mga edge. Tingnan ang [pinagsasaluhang aralin](../../13-meaningful-visualizations/README.md) para sa utos na sumusubok sa graph at inaasahang 176 link sa 15 node.

Patakbuhin `npm run serve` mula sa direktoryo ng pinagsasaluhang panimulang proyekto at siyasatin ang graph. Ihambing ang ilang link sa mga tala ng liham bago bigyang-kahulugan ang network.

## 🚀 Hamon

Maglibot sa internet upang tumuklas ng mga mapanlinlang na visualization. Paano nililinlang ng may-akda ang gumagamit, at sinasadya ba ito? Subukang itama ang mga visualization upang maipakita kung ano dapat ang hitsura ng mga ito.

## [Pagsusulit Pagkatapos ng Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Pagrepaso at Sariling Pag-aaral

Narito ang ilang artikulo tungkol sa mapanlinlang na visualization ng datos na maaari mong basahin:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Siyasatin ang mga visualization na ito ng mga makasaysayang ari-arian at artifact:

https://handbook.pubpub.org/

Basahin ang artikulong ito tungkol sa kung paano mapauunlad ng animation ang iyong mga visualization:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Takdang-Aralin

[Bumuo ng sarili mong pasadyang visualization](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->