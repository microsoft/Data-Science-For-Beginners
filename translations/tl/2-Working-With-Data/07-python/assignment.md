# Takdang-aralin para sa Pagproseso ng Data sa Python

Sa takdang-araling ito, hihilingin namin sa iyong palawakin ang code na sinimulan naming buuin sa aming mga hamon. Binubuo ang takdang-aralin ng dalawang bahagi:

## Pagmomodelo sa Pagkalat ng COVID-19

 - [ ] I-plot ang apat na araw na ratio ng paglago ng mga naiulat na kaso sa notebook para sa 5–6 na bansa sa magkatugmang mga petsa; lagyan ito ng label na proxy, hindi isang napatunayang tantiya ng Rₜ
 - [ ] Tingnan kung paano nauugnay ang bilang ng mga namatay at gumaling sa bilang ng mga nahawaang kaso.
 - [ ] Ihambing ang mga inilipat na kurba ng kaso/at pagkamatay, at talakayin ang mga pagkaantala at anomalya sa pag-uulat. Ipaliwanag kung bakit hindi matutukoy ng pinagsama-samang mga kurba ang tagal ng pagkakasakit ng isang indibidwal.
 - [ ] Kalkulahin ang isang deskriptibong ratio ng mga naiulat na pagkamatay sa/mga naiulat na kaso, na may tahasang paghawak sa zero at/nawawalang datos. Ipaliwanag kung bakit hindi ito infection fatality rate at kung paano ito naaapektuhan ng hindi kumpletong pagtukoy sa mga kaso at pagsubaybay.

## Pagsusuri ng mga Papel tungkol sa COVID-19

- [ ] Bumuo ng co-occurrence matrix ng iba't ibang gamot at alamin kung aling mga gamot ang madalas na magkasamang lumilitaw (ibig sabihin, nabanggit sa iisang abstrak). Maaari mong baguhin ang code para sa pagbuo ng co-occurrence matrix ng mga gamot at diyagnosis.
- [ ] Ilarawan ang matrix na ito gamit ang heatmap.
- [ ] Bilang karagdagang hamon, ilarawan ang co-occurrence ng mga gamot gamit ang [chord diagram](https://en.wikipedia.org/wiki/Chord_diagram). [Maaaring makatulong ang library na ito](https://pypi.org/project/chord/) sa pagguhit ng chord diagram.
- [ ] Bilang isa pang karagdagang hamon, kunin ang mga dosis ng iba't ibang gamot (gaya ng **400 mg** sa *uminom ng 400 mg ng chloroquine araw-araw*) gamit ang mga regular expression, at bumuo ng dataframe na nagpapakita ng iba't ibang dosis para sa iba't ibang gamot. **Tandaan**: na isaalang-alang ang mga numerong malapit sa pangalan ng gamot sa teksto.

## Pamantayan sa Pagmamarka

Napakahusay | Katamtaman | Nangangailangan ng Pagpapahusay
--- | --- | -- |
Nakumpleto ang apat na gawain sa time series at ang co-occurrence/heatmap ng mga gamot, iniulat ang pinagmulan at mga limitasyon ng input, at sinuri ang mahahalagang invariant | Nakumpleto ang hindi bababa sa apat na pangunahing gawain gamit ang mga plot na madaling basahin at ilang talakay sa mga limitasyon | Mas kaunti sa apat na pangunahing gawain o mga medikal na/konklusyong sanhi-at-bunga na hindi sinusuportahan ng datos na ito |

Opsyonal ang mga karagdagang hamon at hindi kailangan para makuha ang buong marka. Gamitin ang mga default na sintetikong abstrak o isang malinaw na tinukoy na totoong bersyon ng CORD-19; huwag kailanman ipresenta ang mga sintetikong resulta bilang mga natuklasang biyomedikal.

## Mga pagsusuring sanggunian

Para sa/co-occurrence ng mga gamot, bumuo ng binaryong matrix ng presensya `present = df[medications].gt(0).to_numpy(dtype=int)` at kalkulahin `present.T @ present`. Ang resulta ay 11 × 11, simetriko at hindi negatibo, at katumbas ng bilang ng mga abstrak na bumabanggit sa bawat gamot ang mga elementong nasa diagonal nito. Isang beses lamang bilangin ang paulit-ulit na pagbanggit sa iisang abstrak.

Para sa COVID, ang pinagsama-samang datos ng bawat bansa ayon sa/petsa ay dapat katumbas ng kabuuan ng mga row ng mga lalawigan nito. Panatilihing nawawala ang mga window ng ratio ng paglago kapag zero ang mga denominator o negatibo ang mga pagwawasto sa pag-uulat. Sabihin ang aktuwal na mga petsa ng snapshot at ihiwalay ang mga naiulat na bilang sa nakaraan sa kasalukuyang mga kalagayan. Mas mahalaga ang mahusay na pagpapaliwanag sa kawalang-katiyakan kaysa sa kurbang mukhang makinis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->