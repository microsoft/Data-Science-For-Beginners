# Pagsusuri upang makahanap ng mga sagot

Ito ay pagpapatuloy ng gawain sa nakaraang aralin, ang [takdang-aralin](../14-Introduction/assignment.md), kung saan sandali nating sinuri ang dataset. Ngayon, susuriin natin nang mas malalim ang datos.

Muli, ang tanong na gustong malaman ng kliyente: **Mas malaki ba ang tip ng mga pasahero ng yellow taxi sa New York City sa mga drayber tuwing taglamig o tag-init?**

Ang iyong pangkat ay nasa [Pagsusuri](README.md) na yugto ng Siklo ng Data Science, kung saan responsable ka sa pagsasagawa ng eksploratoryong pagsusuri ng datos sa dataset. Binigyan ka ng notebook at dataset na naglalaman ng 200 transaksiyon ng taxi mula Enero at Hulyo 2019.

## Mga Tagubilin

Sa direktoryong ito ay may [notebook](assignment.ipynb) at datos mula sa [Komisyon sa Taxi at Limousine](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Sumangguni sa [diksyunaryo ng dataset](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) at [gabay ng gumagamit](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para sa higit pang impormasyon tungkol sa datos.


Gamitin ang ilan sa mga teknik sa araling ito upang magsagawa ng sarili mong EDA sa notebook (magdagdag ng mga cell kung gusto mo) at sagutin ang mga sumusunod na tanong:

- Ano pang mga salik sa datos ang maaaring makaapekto sa halaga ng tip?
- Aling mga column ang malamang na hindi kakailanganin upang masagot ang mga tanong ng kliyente?
- Batay sa impormasyong naibigay sa ngayon, tila ba may anumang ebidensiya sa datos ng pana-panahong gawi sa pagbibigay ng tip?


## Pamantayan sa Pagmamarka

| Pamantayan | Napakahusay | Sapat | Nangangailangan ng Pagpapahusay |
| --- | --- | --- | --- |
| Muling maisasagawang pagsusuri | Tumatakbo ang notebook mula sa direktoryong ito; sinusuri ang 200 row, mga petsa, nawawalang value at mga yunit, at itinatala ang anumang pag-filter. | Tumatakbo ang code at may mga pangunahing buod. | Hindi maaaring ulitin ang mga resulta o hindi ipinaliwanag ang mga filter. |
| Mga Paghahambing | Inihahambing ang Enero at Hulyo gamit ang mga buod at isang chart na may mga label; pinag-iiba ang halaga ng tip at porsiyento ng tip at tahasang pinangangasiwaan ang mga pamasahe na sero. | Gumagawa ng paghahambing na may label gamit ang isang angkop na buod. | Naghahambing ng mga daming hindi magkatugma o hindi nililinaw ang mga yunit. |
| Pagkiling at nakalilitong mga salik | Tinatalakay ang uri ng pagbabayad (hindi naitatala ang mga tip na cash), mga pamasahe/haba ng biyahe at ang maliit at hindi kumakatawang sampol. | Nagpapaliwanag ng kahit isang mahalagang nakalilitong salik o limitasyon sa pagsasampol. | Itinuturing ang ugnayan bilang patunay na panahon ang sanhi ng pagbibigay ng tip. |
| Sagot | Sinasagot ang lahat ng tatlong tanong gamit ang ebidensiya at pagkilala sa kawalang-katiyakan; katanggap-tanggap ang “hindi sapat ang ebidensiya.” | Sinasagot ang mga tanong gamit ang ilang ebidensiya. | Nagpipilit ng konklusyong taglamig/o tag-init nang walang suporta. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->