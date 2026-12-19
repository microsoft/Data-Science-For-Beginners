# Pagtatasa sa isang Dataset

Lumapit ang isang kliyente sa inyong team upang humingi ng tulong sa pagsisiyasat sa mga pana-panahong gawi sa paggastos ng isang kostumer ng taxi sa New York City.

Nais nilang malaman: **Mas malaki ba ang ibinibigay na tip ng mga pasahero ng yellow taxi sa New York City sa mga drayber kapag taglamig o tag-init?**

Nasa [Pagkuha](README.md#capturing) yugto kayo ng Siklo ng Data Science, at ikaw ang namamahala sa paghawak sa dataset. Binigyan ka ng isang notebook at [datos](../../../../data/taxi.csv) na susuriin.

Sa direktoryong ito ay may [notebook](notebook.ipynb) na gumagamit ng Python upang i-load ang datos ng mga biyahe ng yellow taxi mula sa [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Maaari mo ring buksan ang file ng datos ng taxi sa isang text editor o spreadsheet software tulad ng Excel.

## Mga Tagubilin

- Suriin kung makatutulong o hindi ang datos sa dataset na ito upang masagot ang tanong.
- Suriin ang [katalogo ng NYC Open Data](https://data.cityofnewyork.us/browse). Tukuyin ang isa pang dataset na posibleng makatulong sa pagsagot sa tanong ng kliyente.
- Sumulat ng tatlong tanong na itatanong mo sa kliyente upang linawin ang problema.

Sumangguni sa [diksyunaryo ng datos](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) at [gabay ng gumagamit](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para sa higit pang impormasyon.

## Rubrik

| Pamantayan | Napakahusay | Katamtaman | Nangangailangan ng Pagpapahusay |
| --- | --- | --- | --- |
| Kaangkupan ng datos | Sinusuri ang mga petsa, yunit, nawawalang halaga at 200-row na sample; ibinubukod ang sample na ito sa lahat ng biyahe sa NYC. Ipinapaliwanag na hindi kasama sa naitalang tip ang mga tip na ibinigay nang cash. | Sinusuri ang mga petsa at kaugnay na column; tumutukoy ng kahit isang limitasyon. | Ipinapalagay na kinakatawan ng sample ang lahat ng biyahe nang hindi ito sinusuri. |
| Karagdagang ebidensiya | Bumabanggit ng karagdagang dataset at ipinapaliwanag ang mga join key nito, saklaw at kung paano ito makatutulong sa pagsagot sa tanong. | Tumutukoy ng kaugnay na dataset at layunin nito. | Walang binanggit na pinagmulan o walang kaugnayan nito sa tanong. |
| Mga tanong para sa stakeholder | Nagtatanong ng tatlong magkakaibang tanong na sumasaklaw sa kahulugan ng “mas malaki” (halaga o porsiyento), populasyon/panahon at nilalayong pagpapasya. | Nagtatanong ng tatlong kaugnay na tanong na may ilang pagkakapareho. | Mas kaunti sa tatlong kaugnay na tanong ang itinatanong. |
| Konklusyon | Nagbibigay-katwiran kung kailangan pa ng karagdagang ebidensiya nang hindi nag-aangking may sanhi-at-bungang epekto ang mga panahon sa tip. | Nagbibigay ng konklusyon na may binanggit na limitasyon. | Nagpapahayag kung aling panahon ang panalo nang walang sapat na batayan. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->