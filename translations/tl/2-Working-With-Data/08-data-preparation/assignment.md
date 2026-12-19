# Pagsusuri sa Data mula sa isang Form

Sinusubukan ng isang kliyente ang isang [simpleng form](../../../../2-Working-With-Data/08-data-preparation/index.html) upang mangalap ng ilang pangunahing data tungkol sa kanilang mga kliyente. Iniharap nila sa iyo ang kanilang mga natuklasan upang mapatunayan ang nakalap nilang data. Maaari mong buksan ang `index.html` pahina sa browser upang tingnan ang form.

Binigyan ka ng isang [dataset ng mga CSV record](../../../../data/form.csv) na naglalaman ng mga entry mula sa form at ilang pangunahing visualization. Itinuro ng kliyente na may ilang visualization na mukhang mali, pero hindi nila matukoy kung paano ito itatama. Maaari mo itong suriin sa [notebook ng takdang-aralin](assignment.ipynb).

## Mga Tagubilin

Gamitin ang mga teknik sa araling ito upang magrekomenda ng mga pagbabago sa form para makakuha ito ng tumpak at pare-parehong impormasyon. 

## Rubrik

Napakahusay | Katamtaman | Nangangailangan ng Pagpapabuti
--- | --- | -- |
Tinutukoy ang mga hindi pare-parehong estado/at buwan, pati mga isyu sa pagpapatunay ng form; nagmumungkahi ng mga pagwawastong madaling gamitin ng lahat, pinananatili ang mga raw value, at ipinapaliwanag ang mga nawawalang/malabo o hindi tiyak na entry | Nakakahanap ng hindi bababa sa dalawang isyu at nagmumungkahi ng mga kapani-paniwalang pagwawasto, ngunit kulang sa ebidensya o hindi tinutugunan ang kalabuan | Itinuturing na bagong kategorya ang bawat magkakaibang baybay o tahimik na binubura ang mga/halagang hinulaan |

## Pamamaraang sanggunian

Ang HTML ay isang **sadyang may depektong halimbawa**, hindi isang form na handang gamitin sa produksyon. Patakbuhin ang notebook ng takdang-aralin mula sa direktoryong ito gamit ang root Python environment; naglo-load ito ng 10 row at 3 column mula sa `data/form.csv`.

Siyasatin ang mga natatanging `state` at `birth_month` value bago maglinis. Itugma ang mga napatunayang daglat at buong pangalan ng estado sa iisang kanonikong value, gawing pare-pareho ang mga whitespace/at laki ng titik, at patunayan ang mga buwan gamit ang kilalang listahan. Panatilihin ang mga raw column, markahan ang mga value na hindi pa nalulutas, at paghambingin ang mga bilang bago/at pagkatapos; dapat pa ring katumbas ng sampung row ang kabuuan ng mga kategorya at nawawalang entry. Huwag mag-imbento ng estado o buwan ng kapanganakan ng sinuman.

Magrekomenda ng mga tahasang label ng field, malinaw na format, angkop na select control, paggamit sa pamamagitan ng keyboard, at kapaki-pakinabang na mensahe ng error. Pinapahusay ng pagpapatunay sa browser ang feedback, pero dapat din itong ulitin sa server sa isang totoong application. Mangolekta lamang ng impormasyong kailangan para sa nakasaad na layunin. Isumite ang iyong mapping, binagong chart, at tatlong rekomendasyon para sa form na may mga paliwanag; huwag magsumite ng totoong data ng customer.

## Sanggunian para sa hamon sa main notebook

Para sa hiwalay na huling TODO sa `notebook.ipynb`, dapat panatilihin ng row 13 ang `customer_id=13` at `purchase_amount=150.00`, gawing `Diana Prince`ang pangalan, itugma ang `U.S.A.` sa `USA`, at markahan ang edad na 250 bilang nawawala habang hinihintay ang paglilinaw. Idagdag ito gamit ang `pd.concat` at markahan para masuri ang parehong tugma ng na-normalize na pangalan; huwag itapon ang bagong pagbili o ipagpalagay na iisang tao ang tinutukoy ng dalawang record. Ipinapaliwanag ng kumpletong sagot ang bawat pagbabago at pinananatili ang lahat ng 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->