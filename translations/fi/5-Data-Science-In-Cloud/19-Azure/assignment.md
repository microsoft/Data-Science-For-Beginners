# Toistettava Azure ML SDK v2 -kokeilu

## Ohjeet

Käytä oppitunnin sydämen vajaatoimintaa koskevaa aineistoa tai ehdota muuta lisensoitua taulukkomuotoista
luokitteluaineistoa, jossa kohdemuuttuja ja ennustamisajankohta on määritelty selkeästi. Älä käytä
lähde-/lisenssi-/tai tarkistussummaa,
koulutus/testijakoa ja perustelua vuotavan tiedon poissulkemiselle.

Suorita paikallisen skeeman/ja hyötykuorman testit ja rakenna SDK v2 AutoML -työ
käyttäen eksplisiittisiä aineistoversioita, validointimittaria ja rajattuja laskenta-/aika-asetuksia.
Selitä, miten vertaisit tuloksia yksinkertaiseen perustasomalliin. Älä käytä lopullista testijoukkoa
mallin valintaan.

Suorita koulutus ja rekisteröi valittu malli vain, jos työtila, käyttöoikeudet, kiintiö ja budjetti on hyväksytty.
Kirjaa lähde-/jaon tiivisteet, aineistoversio, emo-
ja lapsitöiden tunnukset, ratkaistun ympäristön versio, mittari ja malliversio.
Valinnainen hallittu HTTPS-käyttöönotto edellyttää erillistä budjetin hyväksyntää, kelvollisia
pyyntö-/ja vastaustarkistuksia sekä näyttöä rajatusta siivouksesta. Selitä mallin rajoitukset;
älä väitä kyseessä olevan kliininen ennustejärjestelmä tai että tunnisteet ovat taattuja.

Jos käyttöoikeutta ei ole, toimita paikalliset todisteet ja merkitse jokainen pilvessä suoritettava vaihe **estetyksi**.
Rehellinen offline-toimitus voi täyttää oppimistavoitteiden arviointikriteerit; se ei ole pilvipalvelussa
hyväksytty suoritus. Vertaa työtäsi [vertailuratkaisuun](solution/notebook.ipynb).

## Arviointiperusteet

| Kriteeri | Erinomainen | Riittävä | Parannettavaa |
| --- | --- | --- | --- |
| Aineiston/arviointiasetelma | Ilmoittaa lisenssin ja tarkistussumman; perustelee piirteet, ennustamisajankohdan, jaon, mittarin ja perustasomallin. | Määrittelee kohdemuuttujan ja jaon sekä tuo esiin joitakin rajoituksia. | Vuotaa kohdemuuttujan/tulevaa tietoa tai aineiston alkuperätiedot puuttuvat. |
| SDK:n/toistettavuus | Käyttää SDK v2:ta ja eksplisiittisiä versioita sekä läpäisee offline-skeeman/API-tarkistukset; kirjaa suoritetun työn linjatiedot tai osoittaa selkeästi estetyt vaiheet. | Rakentaa kelvollisen työn ja kirjaa useimmat syötteet. | Käyttää vanhentuneita rajapintoja tai väittää suorittamattomien vaiheiden onnistuneen. |
| Tulkinta | Selittää epävarmuuden, luokkien epätasapainon ja pidossa olevan aineiston käytön lupaamatta taattuja tuloksia. | Raportoi tulokset ja mainitsee yhden rajoituksen. | Pitää järjestysmittareita osoituksena kliinisestä pätevyydestä tai syy-yhteydestä. |
| Kustannus-/toiminnot | Käyttää koulutuksessa nollaminimiasetusta, rajattua hakua, valinnaista tarjoilua ja rajatun siivouksen (kuittausta tai nimenomaista suunnitelmaa siivouksesta, jota ei ole toteutettu). | Kuvaa laskennan ja siivouksen, mutta ei huomioi kaikkia jäljelle jääviä kustannuksia. | Jättää maksulliset resurssit huomioimatta tai ehdottaa laajamittaista poistamista. |

## Valinnaista lisäopiskelua

Microsoftin [Generatiivinen tekoäly aloittelijoille](https://github.com/microsoft/generative-ai-for-beginners)
tarjoaa erillisen sovelluskehityspolun. Arvosanaan vaikuttamattomana lukutehtävänä
vertaa sen arviointikysymyksiä tämän luokittelutehtävän mittareihin ja
pidossa olevaan testijoukkoon. Älä korvaa sillä Azure ML SDK v2 -työnkulkua äläkä ota käyttöön
lisäresursseja tätä vertailua varten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->