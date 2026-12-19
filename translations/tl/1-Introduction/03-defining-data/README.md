# Pagbibigay Kahulugan sa Datos

|![ Sketchnote mula kay [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Pagbibigay Kahulugan sa Datos - _Sketchnote mula kay [@nitya](https://twitter.com/nitya)_ |

Ang datos ay binubuo ng mga katotohanan, obserbasyon, at sukat na ginagamit upang siyasatin ang mga tanong at suportahan ang mga pinagbatayang desisyon. Ang isang **punto ng datos** ay iisang obserbasyon o halaga sa loob ng isang **set ng datos**, isang koleksyon ng magkakaugnay na datos. Nagkakaiba ang mga format at estruktura ng mga set ng datos depende sa pinagmulan at layunin ng mga ito. Halimbawa, maaaring ilagay sa isang spreadsheet ang buwanang kita, samantalang maaaring magtala ang isang smartwatch ng mga sukat ng tibok ng puso sa JavaScript Object Notation (**JSON**), isang format ng teksto para sa mga pinangalanang halaga at mga naka-nest na object. Maaaring maglaman ang isang set ng datos ng ilang uri ng datos.

Ang araling ito ay nakatuon sa pagtukoy at pagsuri ng datos ayon sa mga katangian nito at pinagmulan.

## Mga layunin sa pagkatuto at mga paunang kinakailangan

Pagkatapos ng mga panimulang aralin, uuriin mo ang mga representasyon, pagbubukurin ang mga dami at mga code ng kategorya, at ipaliliwanag ang pagkakaiba ng pangunahin at pangalawang datos mula sa pananaw ng isang imbestigador. Hindi kailangan ng programming. Magsanay na bigyang-katwiran ang isang pag-uuri sa halip na isaulo ang mga extension.

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Paano Inilalarawan ang Datos

### Raw Data

Ang hilaw na datos ay datos na pinananatili sa anyo kung paano ito nakolekta, bago isagawa ang mga pagbabagong ginagamit sa pagsusuri. Maaari na itong may estruktura: hilaw na datos pa rin ang orihinal na CSV export ng isang sensor. Suriin ang source format, mga yunit at nawawalang halaga bago ito baguhin, at magtabi ng orihinal na kopya. Inilalarawan ng structured, semi-structured at unstructured ang pagkakaayos ng datos, hindi kung nasuri na ito.

### Quantitative Data

Ang quantitative data ay mga numerikal na obserbasyon sa loob ng isang dataset at karaniwang maaaring pag-aralan, sukatin, at gamitin sa matematika. Ilan sa mga halimbawa ng quantitative data ay: populasyon ng isang bansa, taas ng isang tao, o kita ng isang kumpanya kada quarter. Sa karagdagang pagsusuri, ang quantitative data ay maaaring gamitin upang tuklasin ang mga seasonal na trend ng Air Quality Index (AQI) o tantiyahin ang posibilidad ng trapiko tuwing rush hour sa isang tipikal na araw ng trabaho.

### Qualitative Data

Inilalarawan ng kwalitatibong datos ang mga kategorya o katangian, sa halip na mga dami. Maaaring itala nang obhetibo ang mga kategorya (modelo ng kotse) o subhetibo (opinyon ng isang tao). Ang numero ng telepono ay isang identifier, hindi isang dami: walang kapaki-pakinabang na kahulugan ang pagkuha ng average ng mga numero ng telepono. Iimbak ang mga identifier bilang mga string upang mapanatili ang mga serong nasa unahan at mga internasyonal na prefix. Temporal na datos ang mga timestamp: masusukat ng mga pagkakaiba sa pagitan ng mga timestamp ang mga tagal. Kwalitatibong nilalaman ang mga komentong malayang teksto, ngunit hindi nangangahulugang bahagi ang mga ito ng isang nakapirming hanay ng mga kategorya.

### Structured Data

Ang nakaayos na datos ay sumusunod sa isang itinakdang iskema, karaniwang mga hanay at kolum. May tiyak na kahulugan at inaasahang uri ang bawat kolum. Nakakatulong ang mga panuntunan sa pagpapatunay upang matiyak na kapaki-pakinabang ang mga halaga: maaaring kailanganin sa isang field ng numero ng telepono ang internasyonal na prefix at ang angkop na bilang ng digit, habang iniimbak ang halaga bilang teksto upang mapanatili `+` at ang mga nauunang sero. Dapat naaayon ang isang panuntunan sa layunin at sa mga taong kinakatawan, sa halip na ipagpalagay na magkakapareho ang format sa bawat bansa.

Isang benepisyo ng structured data ay maaari itong ayusin sa paraan na maiuugnay ito sa ibang structured data. Gayunpaman, dahil ang datos ay disenyo na maayos sa isang partikular na paraan, ang paggawa ng mga pagbabago sa kabuuang estruktura nito ay maaaring mangailangan ng maraming pagsisikap. Halimbawa, ang pagdagdag ng isang email column sa spreadsheet ng customer na hindi maaaring maging walang laman ay nangangahulugang kailangan mong planuhin kung paano mo idaragdag ang mga halagang ito sa mga kasalukuyang hilera ng mga customer sa dataset. 

Mga halimbawa ng nakaayos na datos: isang spreadsheet na pare-parehong nakaayos sa mga talahanayan, isang relational na talahanayan, o mga na-export na transaksiyon sa bangko na may nakapirming schema. Ang numero ng telepono ay isang value ng field, hindi isang istruktura ng dataset; ang na-scan na statement ng bangko ay isang larawan, hindi isang talahanayan, hangga't hindi kinukuha ang nilalaman nito.

### Unstructured Data

Hindi tuwirang maipapasok ang hindi nakabalangkas na nilalaman sa isang nakapirming talahanayan ng mga field. Kabilang sa mga halimbawa ang prosa sa komento ng customer, isang audio recording o isang litrato. Mayroon pa ring mga teknikal na format at tuntunin sa encoding ang mga file na ito; hindi nangangahulugan ang “hindi nakabalangkas” na “walang anumang estruktura.”

Upang suriin ang nilalamang ito bilang isang talahanayan, maaari mo munang kunin ang mga katangian gaya ng bilang ng mga salita o sukat ng larawan. Panatilihin ang orihinal na nilalaman at idokumento kung paano nakuha ang mga katangiang iyon. Karaniwang structured o semi-structured ang isang tala ng sensor na may mga pinangalanang field para sa temperatura at presyon, kahit may ilang halagang nawawala o hindi wasto.

Mga halimbawa ng unstructured data: mga text file, mga text message, mga video file

### Semi-structured

Ang semi-structured data ay may mga katangian na pinagsasama ang structured at unstructured data. Karaniwan, hindi ito sumusunod sa format ng mga hilera at kolum ngunit inaayos sa paraang itinuturing na structured at maaaring sumunod sa isang tiyak na format o set ng mga patakaran. Ang estruktura ay nag-iiba sa bawat pinagmulan, tulad ng isang malinaw na hierarchy hanggang sa isang mas flexible na format na nagpapadali ng integrasyon ng bagong impormasyon. Ang metadata ay mga tagapagpahiwatig na tumutulong tukuyin kung paano inaayos at iniimbak ang datos at may iba't ibang pangalan depende sa uri ng datos. Ilan sa mga karaniwang tawag sa metadata ay tags, elements, entities, at attributes. Halimbawa, ang isang tipikal na email message ay may subject, body, at set ng mga recipient at maaaring iayos ayon sa sino o kailan ito ipinadala. 

Mga halimbawa ng bahagyang nakaayos na data: HTML at naka-nest na JavaScript Object Notation (JSON). Karaniwang itinuturing na nakaayos na tabular na data ang CSV na may magkakatugmang column; maaari ring sumunod sa mahigpit na schema ang isang dokumentong JSON. Uriin ang aktuwal na representasyon at mga field, hindi lamang ang extension ng filename. Maaaring maglaman ang isang dataset ng magkakasamang daming kuwantitatibo, mga kategoryang identifier, at mga komentong walang istruktura.

## Mga Pinagmulan ng Datos 

Ang pinagmumulan ng datos ay kung saan nalikha o nakuha ang datos. **Pangunahing datos** ay direktang kinokolekta para sa kasalukuyang pag-aaral ng mananaliksik; **sekundaryang datos** ay nakolekta na dati o ng ibang tao at muling ginagamit. Nakadepende ang pagkakaiba kung sino ang nagtatanong at kung bakit kinolekta ang datos, hindi kung dumating ito sa pamamagitan ng API o file. Maaaring pangunahing datos ang mga obserbasyon sa rainforest para sa pangkat ng pananaliksik sa larangan at sekundaryang datos para sa ibang pangkat na muling gumagamit ng mga ito.

Ang mga database ay isang karaniwang pinagmulan at umaasa sa database management system upang i-host at panatilihin ang datos kung saan gumagamit ang mga user ng mga komang tinatawag na queries upang tuklasin ang datos. Ang mga file bilang pinagmulan ng datos ay maaaring audio, imahe, at video files pati na rin mga spreadsheet tulad ng Excel. Ang mga internet source ay isang karaniwang lokasyon para mag-host ng datos, kung saan makikita ang mga database pati na rin mga file. Ang application programming interfaces, kilala rin bilang APIs, ay nagpapahintulot sa mga programmer na gumawa ng mga paraan upang ibahagi ang datos sa panlabas na mga user sa pamamagitan ng internet, habang ang proseso ng web scraping ay kumukuha ng datos mula sa isang web page. Ang [mga aralin sa Paggamit ng Data](../../../../../../../../../2-Working-With-Data) ay nakatuon sa kung paano gamitin ang iba't ibang mga pinagmulan ng datos. 

## Konklusyon

Sa araling ito natutunan natin:

- Ano ang datos
- Paano inilalarawan ang datos
- Paano ikinakategorya at iniuri ang datos
- Saan maaaring matagpuan ang datos

## 🚀 Hamon

Gamitin ang Kaggle [tool sa paghahanap ng dataset](https://www.kaggle.com/datasets) upang makahanap ng 3–5 dataset. Suriin ang lisensya at mga kinakailangan sa pag-access ng bawat dataset, pagkatapos ay uriin ang aktuwal na nilalaman ng mga ito:

- Aling mga field ang kwantitatibo, kwalitatibo, o temporal? Maaaring maglaman ang isang dataset ng tatlo.
- Structured, unstructured, o semi-structured ba ang data?

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Repaso at Sariling Pag-aaral

- Ang yunit ng Microsoft Learn na ito, na may pamagat na [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) ay may detalyadong pagtalakay sa structured, semi-structured, at unstructured data.

## Takdang Aralin

[Pag-uuri ng mga Dataset](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->