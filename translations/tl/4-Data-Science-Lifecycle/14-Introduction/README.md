# Panimula sa Siklo ng Buhay ng Data Science

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Panimula sa Siklo ng Buhay ng Data Science - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

## [Pagsusulit Bago ang Leksyon](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Mga layunin sa pagkatuto at mga paunang kinakailangan

Bumuo sa mga aralin 1–8: pag-ibahin ang mga desisyon sa pagkuha, pagproseso at pagpapanatili;
magtanong sa mga stakeholder ng mga tanong na masusukat; at tasahin kung sinusuportahan ng isang dataset ang mga ito.
Gagamitin sa takdang-aralin ang kasamang taxi CSV at ang mga batayan ng pandas mula sa aralin 7
(o isang viewer ng spreadsheet). Hindi mo kailangan ng cloud account.

Sa puntong ito, malamang na napagtanto mo na ang data science ay isang proseso. Maaaring hatiin ang prosesong ito sa 5 yugto:

- Pagkuha
- Pagproseso
- Pagsusuri
- Komunikasyon
- Pagpapanatili


Nakatuon ang araling ito sa 3 bahagi ng siklo ng buhay: pagkuha, pagproseso at pagpapanatili.

![Diagram ng siklo ng buhay ng data science](../../../../translated_images/tl/data-science-lifecycle.a1e362637503c4fb.webp)
> Larawan ni [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Pagkuha

Bago simulan ang takdang-aralin, gamitin ang Python environment ng kurso at buksan
`notebook.ipynb` na ang direktoryo ng araling ito ang working directory. Hindi kailangan ng Azure
account: kasama na sa repository ang sample na taxi.

Napakahalaga ng unang yugto ng siklo ng buhay dahil nakasalalay dito ang mga susunod na yugto. Halos dalawang yugto ito na pinagsama: ang pagkuha ng data at ang pagtukoy sa layunin at mga problemang kailangang tugunan. 
Nangangailangan ng mas malalim na konteksto tungkol sa problema o tanong ang pagtukoy sa mga layunin ng proyekto. Una, kailangan nating tukuyin at kunin ang tulong ng mga taong kailangang malutas ang problema. Maaaring mga stakeholder sila sa isang negosyo o mga sponsor ng proyekto na makatutulong na tukuyin kung sino o ano ang makikinabang sa proyektong ito, gayundin kung ano ang kailangan nila at kung bakit. Dapat masusukat at mabibilang ang isang malinaw na tinukoy na layunin upang matukoy ang katanggap-tanggap na resulta. 

Mga tanong na maaaring itanong ng isang data scientist:

-	Nasubukan na bang tugunan ang problemang ito noon? Ano ang natuklasan?
-	Nauunawaan ba ng lahat ng kasangkot ang layunin at pakay?
-	May kalabuan ba, at paano ito mababawasan?
-	Ano ang mga limitasyon?
-	Ano kaya ang magiging hitsura ng huling resulta?
-	Gaano karaming mapagkukunan ((oras, tao, kakayahan sa pag-compute)) ang mayroon?

Susunod, tukuyin at kolektahin, at pagkatapos ay suriin, ang data na kailangan upang makamit ang mga tinukoy na layuning ito. Sa yugtong ito ng pagkuha, kailangan ding tasahin ng mga data scientist ang dami at kalidad ng data. Nangangailangan ito ng paunang pagsusuri sa data upang matiyak na susuporta sa pagkamit ng ninanais na resulta ang nakuhang data.  

Mga tanong na maaaring itanong ng isang data scientist tungkol sa data:

-	Anong data ang mayroon na ako?
-	Sino ang nagmamay-ari ng data na ito?
-	Ano ang mga alalahanin sa privacy? 
-	Sapat ba ang mayroon ako upang malutas ang problemang ito?
-	Katanggap-tanggap ba ang kalidad ng data para sa problemang ito?
-	Kung may matuklasan akong karagdagang impormasyon sa pamamagitan ng data na ito, dapat ba nating isaalang-alang ang pagbabago o muling pagtukoy sa mga layunin?

## Pagproseso

Nakatuon ang yugto ng pagproseso sa siklo ng buhay sa pagtuklas ng mga pattern sa data at sa pagbuo ng mga modelo. Nangangailangan ng mga pamamaraang pang-estadistika ang ilang teknik na ginagamit sa yugtong ito upang matuklasan ang mga pattern. Karaniwan, magiging nakakapagod para sa tao ang gawaing ito kapag malaki ang dataset, kaya umaasa ito sa mga computer na gagawa ng mabibigat na kalkulasyon upang mapabilis ang proseso. Dito rin nagtatagpo ang data science at machine learning. Gaya ng natutuhan mo sa unang aralin, proseso ang machine learning ng pagbuo ng mga modelo upang maunawaan ang data. Kinakatawan ng mga modelo ang ugnayan ng mga variable sa data at nakatutulong ang mga ito sa paghula ng mga resulta.

Tinalakay sa kurikulum ng ML for Beginners ang mga karaniwang teknik na ginagamit sa yugtong ito. Sundan ang mga link upang matuto pa tungkol sa mga ito:

- [Pag-uuri](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Pagsasaayos ng data sa mga kategorya upang mas mahusay itong magamit.
- [Pagkaklaster](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Pagpapangkat ng data sa magkakatulad na pangkat.
- [Regresyon](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Pagtukoy sa mga ugnayan ng mga variable upang makahula o makataya ng mga halaga.

## Pagpapanatili

Maaaring napansin mo sa diagram ng siklo ng buhay na nasa pagitan ng pagkuha at pagproseso ang pagpapanatili. Tuloy-tuloy na proseso ang pagpapanatili ng pamamahala, pag-iimbak at pagprotekta sa data sa buong proyekto, at dapat itong isaalang-alang sa kabuuan ng proyekto. 

### Pag-iimbak ng Data

Maaaring makaapekto sa gastos ng pag-iimbak ng data at sa bilis ng pag-access dito ang mga pagpapasya kung paano at saan ito iimbak. Malamang na hindi lamang data scientist ang magpapasya sa mga ito, ngunit maaaring kailanganin nilang pumili kung paano gagamitin ang data batay sa paraan ng pag-iimbak nito.

Narito ang ilang aspeto ng mga modernong sistema ng pag-iimbak ng data na maaaring makaapekto sa mga pagpiling ito: 

**Nasa lokal na lugar kumpara sa labas ng lokal na lugar kumpara sa pampubliko o pribadong cloud**

**Nasa lokal na lugar** ang ibig sabihin nito ay pagho-host at pamamahala ng data sa imprastraktura sa lokasyon ng iyong organisasyon; **nasa labas ng lokal na lugar** ang ibig sabihin nito ay pagho-host nito sa ibang lugar. Ibinabahagi ng mga provider ng pampublikong cloud ang batayang imprastraktura sa iba't ibang customer habang lohikal na pinaghihiwalay ang kanilang mga mapagkukunan. Kailangan mo pa ring pumili ng mga angkop na rehiyon, kontrol sa pag-access, setting ng pagpapanatili ng data at mga hakbang sa proteksyon ng data; hindi inaalis ng paggamit ng cloud ang mga responsibilidad na iyon. Iisang organisasyon ang pinaglilingkuran ng pribadong cloud at maaari itong i-host sa loob o labas ng lokal na lugar. Pag-aaralan mo ang mga pagpiling ito sa [mga aralin tungkol sa cloud](../../5-Data-Science-In-Cloud/README.md).

**Malamig kumpara sa mainit na data**

Kapag sinasanay mo ang iyong mga modelo, maaaring mangailangan ka ng mas maraming data para sa pagsasanay. Kung kuntento ka na sa iyong modelo, patuloy na darating ang mas maraming data upang magamit ng modelo sa layunin nito. Sa alinmang kaso, tataas ang gastos sa pag-iimbak at pag-access ng data habang nadaragdagan ito. Maaaring mas murang opsyon sa pag-iimbak ng data, gamit ang mga serbisyo ng hardware o software, ang paghihiwalay ng data na bihirang gamitin, na tinatawag na malamig na data, mula sa madalas i-access na mainit na data. Kung kailangang i-access ang malamig na data, maaaring mas matagal itong makuha kumpara sa mainit na data.

### Pamamahala ng Data

Habang ginagamit mo ang data, maaari mong matuklasan na kailangang linisin ang ilan dito gamit ang mga teknik na tinalakay sa araling nakatuon sa [paghahanda ng data](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) upang makabuo ng mga tumpak na modelo. Kapag may bagong data, kakailanganing gumamit ng ilan sa mga parehong pamamaraan upang mapanatili ang pare-parehong kalidad. Kabilang sa ilang proyekto ang paggamit ng awtomatikong tool para sa paglilinis, pagsasama-sama at pag-compress bago ilipat ang data sa huling lokasyon nito. Halimbawa ng ganitong tool ang Azure Data Factory.

### Pagprotekta sa Data

Isa sa mga pangunahing layunin ng pagprotekta sa data ang pagtiyak na kontrolado ng mga taong gumagamit nito kung ano ang kinokolekta at kung sa anong konteksto ito ginagamit. Kabilang sa pagpapanatiling ligtas ng data ang paglilimita sa pag-access sa mga taong nangangailangan nito lamang, pagsunod sa mga lokal na batas at regulasyon, at pagpapanatili ng mga pamantayang etikal, gaya ng tinalakay sa [aralin tungkol sa etika](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Narito ang ilang hakbang na maaaring gawin ng isang pangkat para mapanatili ang seguridad:

- Tiyaking naka-encrypt ang lahat ng data
- Ipaalam sa mga customer kung paano ginagamit ang kanilang data
- Alisin ang access sa data ng mga umalis na sa proyekto 
- Ilang miyembro lamang ng proyekto ang pahintulutang magbago ng data


## 🚀 Hamon

Maraming bersyon ng Siklo ng Buhay ng Data Science. Maaaring magkaiba ang mga pangalan at bilang ng mga yugto sa bawat hakbang, ngunit taglay ng mga ito ang parehong prosesong binanggit sa araling ito.

Suriin ang [siklo ng buhay ng Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) at ang [pamantayang proseso ng mga industriya para sa data mining](https://www.datascience-pm.com/crisp-dm-2/). Magbanggit ng 3 pagkakatulad at pagkakaiba ng dalawa.

|Team Data Science Process (TDSP)|Pamantayang proseso ng mga industriya para sa data mining (CRISP-DM)|
|--|--|
|![Siklo ng Buhay ng Team Data Science](../../../../translated_images/tl/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Larawan ng Data Science Process Alliance](../../../../translated_images/tl/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Larawan ni [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Larawan ni [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Pagsusulit Pagkatapos ng Leksyon](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Pagbabalik-aral at Sariling Pag-aaral

Kabilang sa pagsasagawa ng Siklo ng Buhay ng Data Science ang maraming tungkulin at gawain, at maaaring tumuon ang ilan sa mga ito sa mga partikular na bahagi ng bawat yugto. Nagbibigay ang Team Data Science Process ng ilang sangguniang nagpapaliwanag sa mga uri ng tungkulin at gawaing maaaring gampanan ng isang tao sa isang proyekto.

* [Mga tungkulin at gawain sa Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Magsagawa ng mga gawain sa data science: pagsusuri, pagmomodelo at pag-deploy](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Takdang-aralin

[Pagtatasa sa isang Dataset](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->