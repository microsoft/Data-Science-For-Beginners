# Pieni diabetestutkimus

Tässä tehtävässä työskentelemme pienellä diabetespotilaiden tietojoukolla, joka on otettu lähteestä [täältä](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Ohjeet

* Avaa [tehtävän muistikirja](assignment.ipynb) Jupyter Notebook -ympäristössä
* Suorita kaikki muistikirjassa luetellut tehtävät, eli:
   * [ ] Laske kaikkien arvojen keskiarvot ja varianssit
   * [ ] Piirrä BMI:n, BP:n ja Y:n laatikkokaaviot tallennetun SEX-luokan mukaan; älä päättele tästä koodista sukupuoli-identiteettiä
   * [ ] Millainen on Age-, Sex-, BMI- ja Y-muuttujien jakauma?
   * [ ] Testaa eri muuttujien ja taudin etenemisen välistä korrelaatiota (Y)
   * [ ] Vertaa Y:n keskiarvoa kahden tallennetun SEX-luokan välillä kaksisuuntaisella Welchin testillä; ilmoita testisuure, p-arvo ja rajoitukset

Suorita tämä oppitunnin hakemistosta juurihakemiston Python-ympäristöä käyttäen. Mukana toimitetussa tietojoukossa on **442 riviä ja 11 saraketta**. Y on taudin etenemistä vuoden kuluttua mittaava kvantitatiivinen suure. SEX on kategorinen muuttuja numeerisesta koodauksestaan huolimatta, joten sen aritmeettisella keskiarvolla ei ole mielekästä fysikaalista tulkintaa. S5 on seerumin triglyseridien logaritmi ja S6 verensokeri.

## Vertailutulos

Tämä [ratkaisumuistikirja](solution/assignment.ipynb) suoritetaan sen `solution` hakemistosta. BMI:llä ja S5:llä on piirteistä suurimmat positiiviset korrelaatiot Y:n kanssa. Welchin testi antaa tulokseksi noin `p = 0.3674`: ennalta valitulla 0,05:n merkitsevyystasolla tämä ei anna riittävästi näyttöä Y:n keskiarvojen eroista, mutta se ei todista keskiarvoja samoiksi eikä osoita syy-yhteyttä. Pelkät histogrammit eivät todista, että muuttujat noudattavat jotakin tiettyä jakaumaperhettä. Tämä historiallinen havainnointitutkimusharjoitus ei ole lääketieteellistä neuvontaa.
   
## Arviointiperusteet

Erinomainen | Riittävä | Parannettavaa
--- | --- | -- |
Kaikki vaaditut tehtävät on suoritettu, havainnollistettu kaavioilla ja selitetty | Suurin osa tehtävistä on suoritettu, mutta kaavioiden selityksiä tai niistä tehtyjä päätelmiä ja/tai saatuja arvoja puuttuu | Vain perustehtävät, kuten keskiarvon laskeminen,/varianssin laskeminen ja peruskaaviot on tehty; aineistosta ei ole tehty johtopäätöksiä

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->