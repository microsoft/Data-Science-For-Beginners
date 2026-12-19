# Talaan ng mga pagbabago

Itinatala ng talaang ito ang mga pagbabagong nakikita ng mga mag-aaral sa kurikulum ng English at
sa mga pagsusuring ginagamit upang mapanatili ito. Magsimula sa pinakabagong entry kung
babalik ka sa kurso.

Para sa gabay sa mga aralin, gamitin ang [gabay sa pag-aaral](study_guide.md).
Para sa mga nauulit na command at mga limitasyon ng bawat pagsusuri, gamitin ang
[VALIDATION.md](VALIDATION.md). Hindi nangangahulugan ang isang hindi pa nailalabas na entry na
na-merge o na-deploy na ang mga pagbabago.

## Hindi pa nailalabas

Gumagamit na ngayon ang mga tanong tungkol sa kurso at pag-setup ng
[nakalaang channel sa Discord](https://aka.ms/foundry/discord).
Mananatili sa GitHub Issues ang mga bug na maaaring ulitin at mga kahilingan para sa feature, habang mananatiling pribado ang mga ulat tungkol sa seguridad,
gaya ng inilalarawan sa `SECURITY.md`.

Hindi kasama sa na-merge na pag-refresh sa ibaba ang mga kasunod na pagwawastong ito sa Studio at mga tala sa pagpapatunay.
na-merge sa ibaba.

### Mga kasunod na pagbabago sa Studio

- **Layout ng PDF**: Nagdagdag ng mga margin sa gilid at pinanatiling kasama ng kasunod na
  nilalaman ang mga heading upang mas madaling basahin ang na-export na kurso.
- **Mga tagubilin sa pag-sign in sa Studio**: Nagdagdag ng mga tagubilin at pagsusuri para sa pag-sign in gamit ang buong browser
  upang matiyak na ginagamit ng Studio ang aprubadong account, sa halip na ipagpalagay na kapareho ito ng
  pagkakakilanlan sa CLI.
- **Katibayan ng pagpapatunay sa serving**: Kinumpirma ng isang itinamang kasunod na pagsusuri sa live environment na wasto ang mga kahilingan
  at nasubukan ang mga maling kahilingan sa pamamagitan ng SDK at authenticated HTTPS, at napatunayan ang limitadong paglilinis. Hiwalay sa mga pagsusuring ito sa live serving ang katibayan mula sa Studio UI
  at sa mga regression sa paghawak ng error habang offline.
  —
- **Pag-upload ng data sa Studio**: Itinama ang mga tagubiling CSV lang para sa kasalukuyang
  Table (mltable) wizard. I-upload lamang ang inihandang training folder na naglalaman ng
  CSV at mga tagubilin nito sa `MLTable` pagbasa; panatilihing lokal ang holdout data.
- **Schema ng target para sa classification**: Tahasan na ngayong
  kino-convert `DEATH_EVENT` ng helper sa paghahanda ang target sa integer sa mga tagubilin ng MLTable. Tinanggihan ng Studio
  ang mga label na decimal na hininuha nito kahit 0 at 1 ang mga value ng mga iyon.
  Pinananatili ng pagwawasto ang mga byte ng CSV at ang hinating held-out na data; kailangang gumawa ng bagong bersyon ang mga kasalukuyang asset sa halip na patungan ang mga backing file.
  Kinumpirma ng Studio ang itinamang target na Integer. Pinipili ring muli ng walkthrough ang mga na-update na asset
  at muling sinusuri ang mga validation fold pagkatapos baguhin ang pagpili ng data.
  —
- **Mga limitasyon ng trabaho sa Studio**: Idinokumento ang minimum na 15 minutong timeout ng trial sa interface
  at ang hiwalay nitong stacking control. Magkaibang profile ang limang minutong trial ng SDK at ang tahasang pag-disable sa parehong ensemble method;
  hindi nagbibigay ng garantiya ng limitasyon sa gastos ang mga timeout sa paghahanap o cluster na walang minimum.
  —
- **Pagsisiyasat sa mga resulta sa Studio**: Pinalitan ang ebidensiyang nakatuon lang sa pag-navigate ng isang
  eksperimentong isinumite sa browser at nakumpleto, interpretasyon ng confusion matrix,
  pagsisiyasat sa runtime ng MLflow at pagpaparehistro ng modelo. Tinutukoy na ngayon ng mga advanced na tagubilin sa deployment ang pagkakaiba ng
  suporta ng Entra/para sa custom scoring at pagkakaroon
  ng eksaktong bersyon ng curated environment; kapag wala sa listahan ang isang bersyon, kailangan ang tahasang SDK fallback, hindi ang paggamit ng mas bagong runtime na hindi nasuri.
  —
- **Katibayan ng serving sa Studio**: Sinuri ang modelong sinanay sa Studio sa pamamagitan ng SDK
  at authenticated HTTPS gamit ang mga wasto at maling kahilingan. Sa halip, nagpakita ng error sa network ang Test panel ng browser; itinatala ng walkthrough ang hindi pa nalulutas na UI path na ito nang hindi sinasabing pinatutunayan ng mga pagsusuri sa serbisyo ang inference sa browser
  o nagmumungkahi ng mas mahinang authentication.
  —
  —

## 2026-12-11

Na-merge ang pag-refresh ng English noong
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Pinananatili nito ang kasalukuyang 20-araling kayarian at classical Azure Machine Learning track habang ina-update ang mga halimbawa, paliwanag at pagpapatunay.
—

Hindi saklaw ng pag-refresh na ito ang mga salin at seksiyong ginawa para sa mga salin.
Nananatiling mga pagsasanay ng mag-aaral ang mga kasalukuyang ehersisyo: hindi pinupunan ang mga sinadyang TODO
para lamang makapasa sa mga awtomatikong pagsusuri.

### Idinagdag

- **Gabay sa pag-aaral para sa mga baguhan**: Isang sampung-linggong plano, mga checkpoint sa aralin, sunod-sunod na
  halimbawa sa Python, mga paliwanag para sa pagsasanay at mga opsyonal na kasunod na kurso ng Microsoft para sa mga
  baguhan.
- **Tahasang saklaw ng pagpapatunay**: Ibinubukod sa mga talaan ang mga naisasagawang
  reference, setup ng mga ehersisyo, walang lamang panimulang file at magkakahiwalay na path para sa R/cloud.
  Gumagamit ng mga bagong kernel ang pagpapatakbo ng notebook at isinusulat ang mga resulta sa labas ng
  checkout.
- **Mga pagsusuri sa regression**: Saklaw ng mga test ang mga panimulang script, lokal na SQL fixture,
  estadistika, paghahanda ng pandas, kalkulasyon sa R, mga chart, quiz, mga ruta ng browser, asal ng graph, paghahatid ng PDF at mga kontrata ng Azure SDK habang offline.
  —
- **Mga quality gate para sa Markdown at workflow**: Sinusuri sa mga pagsusuring English-only ang kayarian ng dokumento
  at mga lokal na reference. Sinusuri rin ng mga PR check ang mga kontrata ng workflow,
  syntax ng workflow at paglilinis ng browser kapag pumalya.
- **Mga pagsusuri gamit ang totoong spreadsheet engine**: Muling kinakalkula ang mga kopya ng workbook na maaaring itapon
  at nirender ang mga chart ng mga ito sa Linux CI profile; natutukoy ng mga kasong may binagong input ang mga hindi napapanahong resulta ng formula at serye ng chart.
  —
- **Pagpapatunay sa NoSQL kapag pinili**: Sinusuri ng hiwalay na Cosmos SDK profile at runner
  ang mga import, query at kasong tinatanggihan ng aralin. Tanging mga pagsusuri sa paghihiwalay ng offline
  fixture/lang ang pinapatakbo ng mga PR; kailangan para sa live testing ang awtorisado at nakalaang
  target at tahasang pagtatalaga ng responsibilidad sa paglilinis.
- **Mga profile na maaaring ulitin**: Saklaw ng mga pagsusuri sa Linux at Windows ang Python 3.12, 3.13
  at ang eksaktong baseline na 3.13.5 na ginagamit sa pagtuturo, kasama ang hiwalay na pagsusuri sa compatibility ng pandas 3.
  Hindi rekomendasyon na iwasan ang kasalukuyang mga patch sa seguridad ang mas lumang eksaktong baseline.
  —

### Binago

- **Mga aralin sa classical Azure ML**: Pinalitan ang hindi na ginagamit na SDK v1 workflow ng
  mga SDK v2 client, mga naka-bersyong input ng data, mga limitadong AutoML job at mga kontrata ng authenticated endpoint. Nanatiling tahasan ang mga pahintulot sa cloud, quota, limitasyon sa runtime at
  paglilinis.
  —
- **Gabay sa pag-aaral**: In-update ang mga tagubilin sa pag-setup, pag-troubleshoot at para sa guro,
  kabilang ang kawalan ng naka-check-in na Dev Container,
  kasalukuyang asal ng pagbuo ng quiz at mga pangangailangan sa network ng Docsify.
- **Konteksto ng mga tool at serbisyo**: Nilinaw ang pagkakaiba ng mga makasaysayang resource at
  mga itinigil na serbisyo sa mga suportadong landas ng pag-aaral. Opsyonal na pagpapatuloy ang kaugnay na materyal tungkol sa generative AI,
  hindi kapalit ng classical ML.
- **Gabay para sa mga maintainer**: In-update `AGENTS.md` upang ilarawan ang aktuwal na
  mga environment, mga hangganang English-only, mga talaan ng source at mga responsibilidad sa pagpapatunay.
  —

### Itinama

- **Pagsusuri at paghahanda**: Itinama ang mga paliwanag sa estadistika at mga halimbawa sa SQL,
  pagsasama-sama sa pandas,/asal ng imputation, paghawak sa kalendaryo at mga
  path na nakadepende sa panimulang direktoryo ng terminal. Naipapaliwanag na nang tama ng mean imputation ang mga mean sa bawat column at mga column na ganap na walang laman.
  —
- **Pagpapakahulugan sa data**: Nilinaw ang pagkakaiba ng bilang ng mga species sa densidad ng populasyon,
  ng Near Threatened sa mga kategoryang nanganganib, ng ugnayan sa sanhi at bunga, at ng sentimyento sa teksto sa ebidensiya tungkol sa kalagayang pangkaisipan ng isang tao.
  —
- **Pag-visualize at mga quiz**: Itinama ang mga koneksiyon sa reference graph,
  pagpapakahulugan sa chart at mga malabo o maling sagot sa English habang
  pinananatili ang mga identifier ng quiz at ang sinadyang panimulang kalagayan.
- **Paghahatid**: Pinalitan ang hindi na ginagamit na configuration sa pagruruta ng Static Web Apps,
  muling binuo ang sinusubaybayang output ng quiz at pinahusay ang mga pagsusuri sa link ng/PDF.
- **Talaan ng mga source**: Hindi isinama ang mga nabuong `artifacts` direktoryo upang hindi mapagkamalang source ng kurikulum ang lokal na
  output ng pagpapatunay.
- **Mga kontrata ng serving**: Nagdagdag ng scoring adapter na nakabatay sa model signature,
  mga nakaayos na tugon para sa mga di-wastong kahilingan, beripikadong metadata ng model artifact
  at limitadong paghihintay sa mga operasyon ng Azure. Hiwalay ang live na ebidensiya sa mga regression sa paghawak ng error habang offline.
  —

### Batayang pangseguridad at pagsasama-sama

- **Kinakailangan sa seguridad**: Kasama sa gawaing ito ang naunang update sa seguridad
  sa [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  kabilang ang `css-what` override. Kinakailangan ang update na iyon; hindi ito bagong
  pag-aayos sa seguridad na ipinakilala ng talaang ito ng mga pagbabago.
- **Kaligtasan ng mga dependency sa Markdown**: Nilimitahan ang dependency ng validator para sa math sa
  na-patch na KaTeX 0.18.2 at nagdagdag ng mga pagsusuri sa regression para sa minanang mga setting ng trust
  nang hindi binabago ang kasalukuyang profile ng compatibility ng frontend.
- **Isang PR para sa pag-refresh**: Pinili ang magkakaugnay na mga pagpapahusay mula sa
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  isinama sa #877. Isinara ang duplicate habang pinananatili ang branch at
  kasaysayan nito.
- **Pinanatili ang mga pag-aayos ng mga contributor**: Saklaw ng pinagsama-samang pag-refresh ang kapaki-pakinabang na layunin ng
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  ni @kmsudhir at
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  ni @aman7052, kabilang ang paliwanag tungkol sa mean sa bawat column.
  Isinara ang mga PR na ito bilang napalitan matapos ang pagsusuri at pagkumpirma, habang pinananatili ang mga branch ng mga ito.
  —

### Mga hangganan ng pagpapatunay

- **Magkaiba ang mga lokal na pagsusuri at live na serbisyo**: Ang matagumpay na build o
  offline na SDK test ay hindi nagpapatunay ng mga pahintulot sa Azure, pagpaparehistro ng modelo,
  inference sa naka-deploy na sistema o kasalukuyang interface ng Studio.
- **Kailangang patakbuhin upang masuri ang asal ng spreadsheet at browser**: Hindi patunay ng muling pagkalkula ang kayarian ng workbook,
  at hindi patunay na gumagana ang mga ruta at interaksiyon ng kurso ang matagumpay na pagpapakita ng blangkong pahina sa browser.
  —
- **Nakabatay sa rebisyon ang ebidensiya**: Itala ang eksaktong mga command, bersiyon ng software,
  resulta at mga pagsusuring hindi pa nalulutas para sa commit na sinubukan. Gamitin ang
  kasalukuyang ebidensiya ng PR sa halip na ituring na patunay para sa mga susunod na pag-edit ang mas lumang matagumpay na run.
  —

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->