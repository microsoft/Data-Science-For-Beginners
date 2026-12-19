# Faida za Soda

## Maelekezo

Lahajedwali la [Kampuni ya Coca Cola](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) halina baadhi ya hesabu. Kwanza, fungua nakala tofauti katika Excel au LibreOffice Calc. Utoaji wa msingi na `AVERAGE` vinatumika katika zote mbili, ingawa uumbizaji unaweza kutofautiana. Acha makro zizimwe; zoezi hili halihitaji makro.

Kazi yako ni:

1. Kukokotoa faida ghafi za FY '15, '16, '17 na '18
    - Faida Ghafi = Mapato halisi ya uendeshaji - Gharama ya bidhaa zilizouzwa
1. Kukokotoa wastani wa faida ghafi zote. Jaribu kutumia fomula.
    - Wastani = Jumla ya faida ghafi ikigawanywa kwa idadi ya miaka ya fedha (10)
    - Nyaraka kuhusu [kitendakazi cha AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Chanzo cha data: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Vigezo vya tathmini

Bora kabisa | Inatosha | Inahitaji kuboreshwa
--- | --- | -- |
Faida zote nne zilizokosekana zinakokotolewa kwa kutumia fomula, wastani wa miaka kumi unarejelea faida kumi za nambari, na matokeo moja yanakaguliwa kivyake | Faida na wastani ni sahihi, lakini fomula au ukaguzi wa kujitegemea haupo | Miaka haipo, utoaji si sahihi, au wastani umekokotolewa kwa masafa yasiyofaa |

## Mbinu ya marejeo

Kwa kila safu ya mwaka wa fedha, weka `=<revenue cell>-<cost cell>` katika safu yake ya Faida Ghafi, kisha nakili kwenye miaka minne iliyokosekana. Tumia `=AVERAGE(<ten gross-profit cells>)` kwa muhtasari, ukihakikisha kuwa masafa yana nambari kumi badala ya lebo au visanduku tupu. Chagua kisanduku kilichojazwa ili kuthibitisha kwamba marejeo yanaelekeza kwenye **mwaka huohuo**. `SUM` ya faida hizo kumi ikigawanywa kwa 10 inapaswa kulingana na `AVERAGE`.

Katika kitabu cha kazi kilichojumuishwa, weka `=I4-I5` katika `I6` na ujaze hadi `L6`. Faida zinazotarajiwa (milioni za USD) ni **26,812**, **25,398**, **22,155**, na **20,086**. Katika `C8`, `=AVERAGE(C6:L6)` hutoa **25,061.2 milioni za USD**. Kagua `=SUM(C6:L6)/10` matokeo kwa kujitegemea. Thamani hizi zinahusu FY 2009–2018, wala si hali ya sasa ya fedha za kampuni.

Hifadhi kitabu tofauti cha kazi kilichokamilishwa na uwasilishe faida hizo nne, wastani wa miaka kumi, marejeo ya fomula, na picha ya skrini au matokeo ya maandishi yanayoweza kufikiwa. Kufungua kontena la ZIP kwa mafanikio hakuthibitishi kwamba fomula zimekokotolewa upya.

Ili kufanya ukaguzi unaoweza kurudiwa na wasimamizi, endesha `python 2-Working-With-Data/tests/validate_spreadsheets.py` kutoka kwenye mzizi wa hazina ukiwa na LibreOffice Calc na Poppler (`pdftotext` na `pdftoppm`) zikiwa zimesakinishwa. Hukamilisha na kukokotoa upya nakala za muda, hubadilisha ingizo moja la mapato ili kuangalia kama matokeo tegemezi yanasasishwa, na hukagua kivyake mfano wa chati wa somo la 16. Ripoti na vizalia vilivyotolewa huwekwa kwenye `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->