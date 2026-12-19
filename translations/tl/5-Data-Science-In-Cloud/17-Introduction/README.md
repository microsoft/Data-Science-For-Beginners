# Panimula sa Data Science sa Cloud

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Data Science sa Cloud: Panimula - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |


Sa araling ito, matututuhan mo ang mga pangunahing prinsipyo ng Cloud, pagkatapos ay makikita mo kung bakit maaaring maging kapaki-pakinabang sa iyo ang paggamit ng mga serbisyo ng Cloud para patakbuhin ang iyong mga proyekto sa data science. Titingnan din natin ang ilang halimbawa ng mga proyekto sa data science na pinatakbo sa Cloud. 


## [Pagsusulit Bago ang Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Ano ang Cloud?

Ang Cloud, o Cloud Computing, ay ang paghahatid ng malawak na hanay ng mga serbisyo sa computing na naka-host sa isang imprastraktura sa internet at binabayaran batay sa aktuwal na paggamit. Kabilang sa mga serbisyo ang mga solusyon gaya ng storage, database, networking, software, analytics, at mga serbisyong matalino. 

Karaniwan nating pinag-iiba ang Public, Private, at Hybrid cloud gaya ng sumusunod: 

* Public cloud: pagmamay-ari at pinamamahalaan ng third-party na provider ng serbisyo sa cloud ang isang public cloud. Inihahatid nito sa publiko ang mga mapagkukunan nito sa computing sa pamamagitan ng Internet. 
* Private cloud: tumutukoy ito sa mga mapagkukunan sa cloud computing na eksklusibong ginagamit ng iisang negosyo o organisasyon, na may mga serbisyo at imprastrakturang pinananatili sa isang pribadong network. 
* Hybrid cloud: pinag-uugnay nito ang imprastraktura ng private cloud o nasa lokal na lugar at ang mga serbisyo ng public cloud. Dahil dito, maaaring piliin ng mga organisasyon kung saan ilalagay ang magkakaibang workload at data.

Nabibilang sa tatlong kategorya ang karamihan sa mga serbisyo ng cloud computing: Infrastructure as a Service (IaaS), Platform as a Service (PaaS) at Software as a Service (SaaS).

* Infrastructure as a Service (IaaS): umuupa ang mga user ng imprastraktura ng IT gaya ng mga server at virtual machine (VM), storage, network, at operating system 
* Platform as a Service (PaaS): umuupa ang mga user ng kapaligiran para bumuo, sumubok, maghatid, at mamahala ng mga software application. Hindi kailangang mag-alala ng mga user sa pagse-set up o pamamahala sa pinagbabatayang imprastraktura ng mga server, storage, network, at database na kailangan sa pagbuo. 
* Software as a Service (SaaS): nagkakaroon ang mga user ng access sa mga software application sa Internet kapag kinakailangan at karaniwan ay sa pamamagitan ng subscription. Hindi kailangang mag-alala ng mga user sa pagho-host at pamamahala ng software application, ng pinagbabatayang imprastraktura, o ng pagpapanatili rito, gaya ng mga upgrade ng software at paglalapat ng mga security patch. 

Kabilang sa pinakamalalaking provider ng Cloud ang Amazon Web Services, Google Cloud Platform, at Microsoft Azure.

Pinaghahatian ang responsibilidad: kahit pinamamahalaan ng provider ang mga server at update ng software
mo, kailangan mo pa ring magtakda ng naaangkop na pahintulot sa data, mga kontrol sa pag-access,
mga pasiya sa configuration at pagpapanatili. Hindi nililimitahan ng bayad batay sa paggamit ang paggasta.
Maaaring patuloy na masingil ang storage at isang naka-configure na inference endpoint kahit walang
training job na tumatakbo.

## Bakit Piliin ang Cloud para sa Data Science? 

Pinipili ng mga developer at propesyonal sa IT na magtrabaho gamit ang Cloud sa maraming dahilan, kabilang ang mga sumusunod:

* Inobasyon: mapapagana mo ang iyong mga application sa pamamagitan ng direktang pagsasama sa mga app mo ng mga makabagong serbisyong ginawa ng mga provider ng Cloud.
* Kakayahang umangkop: magbabayad ka lamang para sa mga serbisyong kailangan mo at makapipili ka mula sa malawak na hanay ng mga serbisyo. Karaniwan kang nagbabayad batay sa paggamit at inaangkop ang mga serbisyo mo ayon sa nagbabagong pangangailangan mo. 
* Badyet: hindi mo kailangang mamuhunan sa simula para bumili ng hardware at software, mag-set up at magpatakbo ng mga datacenter sa lugar. Magbabayad ka lang para sa ginagamit mo. 
* Scalability: maaaring palakihin o paliitin ang iyong mga mapagkukunan ayon sa pangangailangan ng proyekto mo. Ibig sabihin, maaaring gumamit ang mga app mo ng mas marami o mas kaunting computing power, storage, at bandwidth, batay sa mga panlabas na salik anumang oras. 
* Produktibidad: maaari kang magtuon sa negosyo mo sa halip na mag-aksaya ng oras sa mga gawaing kayang pamahalaan ng iba, gaya ng pamamahala ng mga datacenter. 
* Pagiging maaasahan: nag-aalok ang Cloud Computing ng ilang paraan para patuloy na mag-back up ng data, at maaari kang mag-set up ng mga plano sa disaster recovery para magpatuloy ang negosyo at mga serbisyo mo kahit sa panahon ng krisis.
* Seguridad: maaari kang makinabang sa mga patakaran, teknolohiya, at kontrol na nagpapalakas sa seguridad ng proyekto mo. 

 Ilan lamang ito sa mga pinakakaraniwang dahilan kung bakit pinipili ng mga tao ang mga serbisyo ng Cloud. Ngayong mas nauunawaan na natin kung ano ang Cloud at kung ano ang mga pangunahing pakinabang nito, tingnan naman natin nang mas partikular ang mga gawain ng mga data scientist at developer na nagtatrabaho sa data, at kung paano sila matutulungan ng Cloud sa ilang hamong maaari nilang kaharapin: 

* Pag-iimbak ng maraming data: sa halip na bumili, mamahala, at magprotekta ng malalaking server, maaari mong direktang iimbak ang data mo sa cloud gamit ang mga solusyon gaya ng Azure Cosmos DB, Azure SQL Database, at Azure Data Lake Storage.
* Pagsasagawa ng Data Integration: mahalagang bahagi ng Data Science ang data integration na nagbibigay-daan sa paglipat mula sa pagkolekta ng data tungo sa pagkilos. Sa mga serbisyo ng data integration na iniaalok sa cloud, maaari kang mangolekta, mag-transform, at magsama-sama ng data mula sa iba't ibang pinagmulan sa iisang data warehouse gamit ang Data Factory. 
* Pagproseso ng data: nangangailangan ng malaking computing power ang pagproseso ng napakaraming data, at hindi lahat ay may access sa mga makinang sapat ang lakas para rito. Kaya pinipili ng marami na direktang gamitin ang napakalaking computing power ng cloud para patakbuhin at i-deploy ang kanilang mga solusyon. 
* Paggamit ng mga serbisyo sa data analytics: makatutulong sa iyo ang mga serbisyo ng cloud gaya ng Azure Synapse Analytics, Azure Stream Analytics, at Azure Databricks na gawing mga kapaki-pakinabang na kaalaman ang data mo. 
* Paggamit ng mga serbisyo sa Machine Learning at data intelligence: sa halip na magsimula sa wala, maaari mong gamitin ang mga algorithm ng machine learning na iniaalok ng provider ng cloud, gamit ang mga serbisyo gaya ng AzureML. Maaari ka ring gumamit ng mga cognitive service gaya ng speech-to-text, text to speech, computer vision, at iba pa.

## Mga layunin sa pagkatuto at mga kailangan bago magsimula

Gamitin ang lifecycle ng data para ipaliwanag kung kailan kapaki-pakinabang ang remote compute/at storage;
ihambing ang mga responsibilidad at gastos sa mga serbisyo ng cloud, at tukuyin kung kailan sapat na ang lokal na
pagsusuri. Isa itong araling pananaliksik na binubuo ng babasahin: hindi kailangan ng account, deployment,/o mga bayad na mapagkukunan. Mananatili sa Azure Machine
Learning para sa klasikong tabular ML ang susunod na dalawang aralin.
Mga Halimbawa ng Data Science sa Cloud

## Gawing mas kongkreto ito sa pamamagitan ng pagtingin sa ilang sitwasyon. 

Pagsusuri ng sentimyento sa social media nang real time 
 
### Isa itong ilustrasyon ng makasaysayang arkitektura, hindi ehersisyong maaaring patakbuhin. Sa panahon ng

pagsusuri sa kursong ito noong
11 Disyembre 2026 (, nangangailangan ang live na data mula sa X)Twitter ng hiwalay at/beripikadong API access, pagsunod sa mga tuntunin, pagsasaalang-alang sa privacy,
mga pasiya tungkol sa pahintulot at pagpepresyo. Maaari ring magkaroon ng gastos ang mga streaming/resource ng Azure. Huwag maglaan ng mga ito para sa takdang-araling pananaliksik na ito; gumamit ng static na sample na may naaangkop na lisensya para talakayin ang disenyo.
Magsisimula tayo sa isang sitwasyong karaniwang pinag-aaralan ng mga nagsisimula sa machine learning: pagsusuri ng sentimyento sa social media nang real time.
Ipagpalagay nating nagpapatakbo ka ng website ng balita at gusto mong gamitin ang live na data para maunawaan kung anong nilalaman ang maaaring magustuhan ng mga mambabasa mo. Para malaman ito, maaari kang bumuo ng programang nagsasagawa ng real-time na pagsusuri ng sentimyento sa data mula sa mga post sa Twitter tungkol sa mga paksang mahalaga sa mga mambabasa mo.

Ang mga pangunahing palatandaang titingnan mo ay ang dami ng tweet tungkol sa mga partikular na paksa 

mga hashtag 

at sentimyento, na tinutukoy gamit ang mga tool sa analytics na nagsasagawa ng pagsusuri ng sentimyento tungkol sa mga tinukoy na paksa. (Ang mga hakbang na kailangan para gawin ang proyektong ito ay ang mga sumusunod:) Gumawa ng event hub para sa streaming input na mangongolekta ng data mula sa Twitter 

I-configure at simulan ang isang Twitter client application na tatawag sa Twitter Streaming APIs 

* Gumawa ng Stream Analytics job 
* Tukuyin ang input at query ng job 
* Gumawa ng output sink at tukuyin ang output ng job 
* Simulan ang job 
* Para makita ang buong proseso, tingnan ang 
* dokumentasyon 

Pagsusuri ng mga siyentipikong papel [Tingnan natin ang isa pang halimbawa ng proyektong ginawa ni](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Dmitry Soshnikov

, isa sa mga may-akda ng kurikulum na ito. [Gumawa si Dmitry ng tool na nagsusuri ng mga papel tungkol sa COVID. Sa pagrepaso sa proyektong ito, makikita mo kung paano gumawa ng tool na kumukuha ng kaalaman mula sa mga siyentipikong papel, nakakakuha ng mga kapaki-pakinabang na pananaw, at tumutulong sa mga mananaliksik na mahusay na maghanap sa malalaking koleksiyon ng mga papel.](http://soshnikov.com)Tingnan natin ang iba't ibang hakbang na ginamit dito: 

Pagkuha at paunang pagproseso ng impormasyon gamit ang

Text Analytics for Health 

* Paggamit ng [Azure ML](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* para maisagawa nang magkakasabay ang pagproseso [Pag-iimbak at pag-query ng impormasyon gamit ang](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) Cosmos DB
* Gumawa ng interactive na dashboard para sa pagsusuri at biswalisasyon ng data gamit ang Power BI [Para makita ang buong proseso, bisitahin ang](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* blog ni Dmitry

Gaya ng nakikita mo, maraming paraan para magamit ang mga serbisyo ng Cloud sa pagsasagawa ng Data Science. [Talababa](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Mga Pinagmulan: 

## Pagsusulit Pagkatapos ng Aralin

Pagsusulit pagkatapos ng aralin

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Takdang-aralin

## [Pagsasaliksik sa Merkado](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Sangguniang-babala

[Pagsasaliksik sa Merkado](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->