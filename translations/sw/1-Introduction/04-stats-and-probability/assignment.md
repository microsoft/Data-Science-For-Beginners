# Utafiti Mdogo wa Kisukari

Katika zoezi hili, tutafanya kazi na seti ndogo ya data ya wagonjwa wa kisukari iliyochukuliwa kutoka [hapa](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Maelekezo

* Fungua [daftari la zoezi](assignment.ipynb) katika mazingira ya daftari la Jupyter
* Kamilisha kazi zote zilizoorodheshwa kwenye daftari, yaani:
   * [ ] Kokotoa wastani na tofauti kwa thamani zote
   * [ ] Chora grafu za visanduku za BMI, BP na Y kwa kila kategoria ya SEX iliyorekodiwa; usikisie utambulisho wa kijinsia kutokana na msimbo huu
   * [ ] Usambazaji wa vigezo vya Age, Sex, BMI na Y ukoje?
   * [ ] Jaribu uhusiano kati ya vigezo tofauti na maendeleo ya ugonjwa (Y)
   * [ ] Tumia jaribio la Welch la pande mbili kulinganisha wastani wa Y katika kategoria mbili za SEX zilizorekodiwa; ripoti takwimu ya jaribio, thamani ya p na mapungufu

Tekeleza kutoka kwenye saraka hii ya somo ukitumia mazingira ya Python ya mzizi. Seti ya data iliyojumuishwa ina **safu 442 na safu wima 11**. Y ni kipimo cha kiasi cha maendeleo ya ugonjwa baada ya mwaka mmoja. SEX ni kigezo cha kategoria licha ya kupewa msimbo wa nambari, kwa hiyo wastani wake wa kihesabu hauna maana kama kiasi halisi. S5 ni logi ya triglyceridi za seramu na S6 ni sukari ya damu.

## Matokeo ya rejea

Daftari la [suluhisho](solution/assignment.ipynb) huendeshwa kutoka kwenye `solution` saraka yake. BMI na S5 zina uhusiano chanya mkubwa zaidi na Y miongoni mwa vipengele. Jaribio la Welch linatoa takriban `p = 0.3674`: kwa kizingiti kilichochaguliwa awali cha 0.05, hii haitoi ushahidi wa kutosha kwamba wastani wa Y unatofautiana; haithibitishi kuwa wastani ni sawa wala haitoi ushahidi kuhusu visababishi. Histogramu pekee hazithibitishi aina fulani ya usambazaji. Zoezi hili la kihistoria la uchunguzi si ushauri wa kitabibu.
   
## Vigezo vya tathmini

Bora kabisa | Inatosha | Inahitaji kuboreshwa
--- | --- | -- |
Kazi zote zinazohitajika zimekamilishwa, zimeonyeshwa kwa michoro na kuelezwa | Kazi nyingi zimekamilishwa, lakini maelezo au hitimisho kutoka kwenye grafu na/au thamani zilizopatikana hazipo | Ni kazi za msingi pekee, kama vile kukokotoa wastani/tofauti na kuchora grafu za msingi, ndizo zilizokamilishwa; hakuna hitimisho linalotolewa kutokana na data

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->