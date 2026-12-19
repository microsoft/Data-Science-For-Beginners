# Mga Kita ng Soda

## Mga Tagubilin

Ang [spreadsheet ng Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) ay kulang sa ilang kalkulasyon. Una, magbukas ng hiwalay na kopya sa Excel o LibreOffice Calc. Sinusuportahan sa pareho ang pangunahing pagbabawas at `AVERAGE` , bagaman maaaring magkaiba ang pag-format. Panatilihing naka-disable ang mga macro; hindi kailangan ang mga ito sa pagsasanay na ito.

Ang iyong gawain ay:

1. Kalkulahin ang Gross Profit para sa FY '15, '16, '17, at '18
    - Gross Profit = Net Operating revenues - Cost of goods sold
1. Kalkulahin ang average ng lahat ng gross profit. Subukang gumamit ng function.
    - Average = Sum of gross profits divided by the number of fiscal years (10)
    - Dokumentasyon tungkol sa [AVERAGE function](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Pagkilala kay Yiyi Wang bilang pinagmulan ng data](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Pamantayan sa pagmamarka

Napakahusay | Sapat | Kailangan pang pagbutihin
--- | --- | -- |
Lahat ng apat na nawawalang kita ay gumagamit ng mga formula, tumutukoy ang sampung-taong average sa sampung numerong kita, at independiyenteng sinusuri ang isang resulta | Tama ang mga kita at average, ngunit walang mga formula o independiyenteng pagsusuri | May nawawalang mga taon, maling pagbabawas, o average sa maling saklaw |

## Paraan ng sanggunian

Para sa bawat column ng taon ng pananalapi, ilagay ang `=<revenue cell>-<cost cell>` sa hanay nitong Gross Profit, pagkatapos ay i-fill pakanan sa apat na nawawalang taon. Gamitin ang `=AVERAGE(<ten gross-profit cells>)` para sa buod, tiyaking sampung numero ang saklaw at hindi mga label o blangkong cell. Pumili ng cell na may laman upang tiyaking tumutukoy ang mga reference sa **parehong taon**. `SUM` ng sampung kitang ito na hinati sa 10 ay dapat tumugma sa `AVERAGE`.

Sa naka-bundle na workbook, ilagay ang `=I4-I5` sa `I6` at i-fill hanggang `L6`. Inaasahang mga kita (milyong USD) ay **26,812**, **25,398**, **22,155**, at **20,086**. Sa `C8`, `=AVERAGE(C6:L6)` ay nagbibigay ng **25,061.2 milyong USD**. Suriin `=SUM(C6:L6)/10` nang nakapag-iisa. Inilalarawan ng mga halagang ito ang FY 2009–2018, hindi ang kasalukuyang pananalapi ng kumpanya.

Mag-save ng hiwalay na nakumpletong workbook at isumite ang apat na kita, sampung-taong mean, mga reference ng formula, at screenshot o naa-access na text export. Hindi nagpapatunay sa muling pagkalkula ng mga formula ang matagumpay na pagbubukas ng ZIP container.

Para sa mga nauulit na pagsusuri ng maintainer, patakbuhin ang `python 2-Working-With-Data/tests/validate_spreadsheets.py` mula sa root ng repository na may naka-install na LibreOffice Calc at Poppler (`pdftotext` at `pdftoppm`) naka-install. Kinukumpleto at muling kinakalkula nito ang mga disposable na kopya, binabago ang isang input ng kita upang tiyaking nag-a-update ang mga nakadependeng resulta, at hiwalay na sinusuri ang halimbawa ng chart sa lesson 16. Napupunta ang mga ulat at ni-render na artifact sa `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->