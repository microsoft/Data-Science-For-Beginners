# Pythonin datankäsittelytehtävä

Tässä tehtävässä pyydämme sinua jatkamaan koodia, jonka kehittämisen aloitimme haasteissamme. Tehtävä koostuu kahdesta osasta:

## COVID-19:n leviämisen mallintaminen

 - [ ] Piirrä muistikirjan 5–6 maan neljän päivän raportoitujen tapausten kasvusuhde samoilta päivämääriltä; merkitse se suuntaa-antavaksi mittariksi, älä validoiduksi Rₜ-arvioksi
 - [ ] Tarkastele, miten kuolemien ja parantumisten määrä korreloi tartuntatapausten määrän kanssa.
 - [ ] Vertaa siirrettyjä tapaus-/ja kuolemien kehityskäyriä ja käsittele raportointiviiveitä ja poikkeamia. Selitä, miksi aggregaattikäyrien perusteella ei voida määrittää yksittäisen henkilön sairauden kestoa.
 - [ ] Laske kuvaileva raportoitujen kuolemien ja/raportoitujen tapausten suhde ja käsittele nollat/ja puuttuvat arvot eksplisiittisesti. Selitä, miksi kyseessä ei ole infektiokuolleisuus ja miten tapausten puutteellinen havaitseminen ja seuranta vaikuttavat siihen.

## COVID-19-julkaisujen analyysi

- [ ] Muodosta eri lääkkeiden yhteisesiintymismatriisi ja selvitä, mitkä lääkkeet esiintyvät usein yhdessä (eli jotka mainitaan samassa tiivistelmässä). Voit muokata lääkkeiden ja diagnoosien yhteisesiintymismatriisin muodostavaa koodia.
- [ ] Visualisoi tämä matriisi lämpökarttana.
- [ ] Lisätavoitteena voit visualisoida lääkkeiden yhteisesiintymistä käyttämällä [jännediagrammia](https://en.wikipedia.org/wiki/Chord_diagram). [Tämä kirjasto](https://pypi.org/project/chord/) voi auttaa jännediagrammin piirtämisessä.
- [ ] Toisena lisätavoitteena voit poimia eri lääkkeiden annostuksia (esimerkiksi **400 mg** ilmauksessa *ota päivittäin 400 mg klorokiinia*) säännöllisillä lausekkeilla ja muodostaa datakehyksen, joka näyttää eri lääkkeiden eri annostukset. **Huomaa, että**: ota huomioon lääkkeen nimen välittömässä tekstiyhteydessä olevat numeeriset arvot.

## Arviointiperusteet

Kiitettävä | Hyväksyttävä | Parannettavaa
--- | --- | -- |
Suorittaa neljä aikasarjatehtävää ja lääkkeiden yhteisesiintymisen/lämpökartan, ilmoittaa syötteen alkuperän ja rajoitukset sekä tarkistaa mielekkäät invariantit | Suorittaa vähintään neljä perustehtävää selkeillä kuvaajilla ja tuo esiin joitakin rajoituksia | Alle neljä perustehtävää tai lääketieteellisiä/syy-seurauspäätelmiä, joita nämä tiedot eivät tue |

Lisätavoitteet ovat valinnaisia, eikä niitä tarvita täydellisiin pisteisiin. Käytä oletusarvoisia synteettisiä tiivistelmiä tai selkeästi yksilöityä todellista CORD-19-julkaisua; älä koskaan esitä synteettisiä tuloksia biolääketieteellisinä havaintoina.

## Viitetarkistukset

Lääkkeiden/yhteisesiintyvyyttä varten muodosta binäärinen läsnäolomatriisi `present = df[medications].gt(0).to_numpy(dtype=int)` ja laske `present.T @ present`. Tuloksena on 11 × 11 -matriisi, joka on symmetrinen ja epänegatiivinen ja jonka diagonaalilla on kunkin lääkkeen mainitsevien tiivistelmien määrä. Saman lääkkeen toistuvat maininnat yhdessä tiivistelmässä lasketaan vain kerran.

COVID-19:n osalta kunkin maan/päiväkohtaisen aggregaatin on vastattava sen maakuntarivien summaa. Jätä puuttuviksi kasvusuhteen aikaikkunat, joissa nimittäjä on nolla tai raportoinnin korjaukset ovat negatiivisia. Ilmoita todelliset tilannekuvan päivämäärät ja erota historialliset raportoidut määrät nykytilanteesta. Hyvä epävarmuuden selitys on visuaalisesti tasaista käyrää tärkeämpi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->