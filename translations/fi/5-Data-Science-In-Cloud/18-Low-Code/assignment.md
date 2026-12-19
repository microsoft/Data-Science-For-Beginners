# Suunnittele ja arvioi vähäkoodinen luokittelukoe

## Ohjeet

Käytä oppitunnin aineistoa tai ehdota lisensoitua, ei-yksityistä taulukkomuotoista aineistoa.
Kuvaile kohde, ennustamisajankohta, lähde/lisenssi, saraketyypit ja tietovuodon
riskit. Valmistele erilliset koulutus- ja lopputestiaineistot ja perustele arviointi-
mittari ja yksinkertainen vertailutaso.

Määritä (tai jos käyttöoikeutta ei ole, dokumentoi) rajattu Azure ML Studio AutoML -työ:
versioitu aineisto, nollan/vähimmäiskoulutussolmu, yksi samanaikainen kokeilu ja
nimenomaiset aika- ja/kokeilurajat. Suorittaminen käytännössä edellyttää hyväksyttyä työtilaa, rooleja,
kiintiötä ja budjettia. Tallenna todelliset aineiston/mallin/ympäristön/ja työn tunnukset sekä mittarit vain
jos ajoit sen; muussa tapauksessa merkitse kyseiset vaiheet **estyneiksi**.

Hallittu HTTPS-käyttöönotto on valinnainen ja sille on varattava erillinen budjetti. Jos se tehdään,
tarkista todennetun pyynnön/vastauksen muoto ja virheellisten syötteiden käsittely, arvioi
lopullinen pidätysotos ilman uudelleensäätöä ja varmista rajattu siivous. Selitä, miksi
malli ei ole kliininen työkalu. Älä väitä, että tietty algoritmi tai luokkamerkintä olisi
taattu.

## Arviointiperusteet

| Kriteeri | Erinomainen | Tyydyttävä | Parannettavaa |
| --- | --- | --- | --- |
| Aineistosopimus | Ilmoittaa lisenssin/ja lähteen, tarkistaa skeeman ja versiot sekä selittää ennustamisajankohdan ja pois jätetyn tietovuodon. | Määrittää kohteen ja tarkistaa useimmat sarakkeet. | Alkuperätiedot puuttuvat tai mukana on tulevan/kohteen tietovuotoa. |
| Koe | Toistettavat, rajatut asetukset, perustellut validointi-/ja pidätysotokset sekä vertailutaso; tallentaa suorittamisesta näyttöä tai ilmoittaa esteet selvästi. | Kuvailee keskeiset asetukset, mutta joitakin rajoja tai näyttöä puuttuu. | Käyttää hallitsemattomia oletusasetuksia tai keksii onnistuneen suorituksen. |
| Tulkinta | Selittää mittarin, luokkien epätasapainon, epävarmuuden ja ei-kausaaliset selitykset. | Raportoi tulokset ja yhden rajoitteen. | Pitää tulostaulukon voittajaa todisteena todellisesta turvallisuudesta. |
| Käyttö | Valinnainen palvelun tarjoaminen on hyväksytty; rajattu siivous ja jäljelle jäävät kustannukset kirjataan tai suunnitellaan rehellisesti mutta niitä ei toteuteta. | Sisältää siivouksen, mutta joitakin resursseja jää huomaamatta. | Jättää käynnissä olevat resurssit huomioimatta tai ehdottaa laajaa poistamista. |

## Valinnainen lisäopiskelu

Lue Microsoftin [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
ja vertaile sisällön tuottamista taulukkomuotoisen luokittelukohteen ennustamiseen.
Tätä erillistä aihetta ei arvioida tässä, eikä se vaadi lisäkäyttöönottoa;
pidä tämä tehtävä perinteisessä Azure ML Studiossa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->