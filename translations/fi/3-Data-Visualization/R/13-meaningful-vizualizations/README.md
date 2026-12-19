# Merkityksellisten visualisointien luominen

|![ Luonnosmuistiinpanot: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fi/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Merkitykselliset visualisoinnit – _Luonnosmuistiinpanot: [@nitya](https://twitter.com/nitya)_ |

> "Jos kidutat dataa tarpeeksi pitkään, se tunnustaa mitä tahansa" – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Datatieteilijän perustaitoihin kuuluu kyky luoda merkityksellinen datan visualisointi, joka auttaa vastaamaan kysymyksiin. Ennen datan visualisointia sinun on varmistettava, että se on puhdistettu ja valmisteltu, kuten teit aiemmilla oppitunneilla. Sen jälkeen voit alkaa pohtia, miten data kannattaa esittää.

Tällä oppitunnilla kerrataan seuraavia asioita:

1. Miten valita oikea kaaviotyyppi
2. Miten välttää harhaanjohtavia kaavioita
3. Miten värejä käytetään
4. Miten kaaviot muotoillaan helposti luettaviksi
5. Milloin animaatio tai 3D auttaa ja milloin se peittää dataa
6. Miten luodaan luova visualisointi

## [Ennakkotesti](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Valitse oikea kaaviotyyppi

Aiemmilla oppitunneilla loit kaavioita ggplot2:lla ja perus-R:llä. Valitse [oikeanlainen kaavio](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) esitettävän kysymyksen perusteella tämän taulukon avulla:

| Tarve:               | Käytä:                 |
| -------------------------- | ------------------------------- |
| Näytä datan kehitys ajan mittaan | Viivakaavio                            |
| Vertaa luokkia         | Pylväskaavio, jonka nollataso on nolla        |
| Vertaa kokonaisuuksia ja niiden osia   | Pylväskaavio, pinottu pylväskaavio                |
| Näytä suhteet         | Pistekaavio; vertaa ryhmiä pienoiskaavioiden avulla |
| Näytä jakaumat         | Histogrammi, laatikkokaavio, viulukuvaaja          |
| Näytä osuudet           | Pylväskaavio; ympyrä-, donitsi- tai vohvelikaavio, kun kokonaisuudessa on vain muutama osa |

> ✅ Muunna numeeriset tekstiarvot luvuiksi ennen kaavion piirtämistä ja tarkista yksiköt sekä puuttuvat arvot. Käytä viivoja vain silloin, kun havaintojen yhdistämisellä on merkitystä, esimerkiksi aikasarjassa; luokkien nimet eivät automaattisesti muodosta jatkuvaa asteikkoa.

## Vältä harhaanjohtamista

Vaikka datatieteilijä valitsisi oikean kaavion oikealle datalle huolellisesti, dataa voi esittää monin tavoin jonkin väitteen todistamiseksi – usein itse datan kustannuksella. Harhaanjohtavista kaavioista ja infografiikoista on paljon esimerkkejä!

[![Alberto Cairon teos How Charts Lie](../../../../../translated_images/fi/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Katso yllä olevaa kuvaa napsauttamalla esitys harhaanjohtavista kaavioista

Tässä kaaviossa X-akseli on käännetty näyttämään päivämäärien perusteella totuuden vastainen suunta:

![huono kaavio 1](../../../../../translated_images/fi/bad-chart-1.596bc93425a8ac30.webp)

[Tämä kaavio](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) on vielä harhaanjohtavampi, sillä katse hakeutuu oikealle ja saa päättelemään, että COVID-tapausten määrä on ajan myötä vähentynyt eri piirikunnissa. Päivämääriä tarkemmin katsomalla huomaa, että ne on järjestetty uudelleen, jotta saadaan aikaan harhaanjohtava laskeva trendi.

![huono kaavio 2](../../../../../translated_images/fi/bad-chart-2.62edf4d2f30f4e51.webp)

Tässä esimerkissä käytetään värejä ja käännettyä pystyakselia: suuremmat kuolinmäärät näkyvät sivun alaosassa. Näin kasvu voi näyttää laskulta. Kaavioon merkitty laki ei yksinään osoita, että laki olisi aiheuttanut muutoksen:

![huono kaavio 3](../../../../../translated_images/fi/bad-chart-3.e201e2e915a230bc.webp)

Tämä erikoinen kaavio näyttää, miten osuuksia voidaan manipuloida hulvattomaan tapaan:

![huono kaavio 4](../../../../../translated_images/fi/bad-chart-4.8872b2b881ffa96c.webp)

Näennäinen **korrelaatio** on havaittu tilastollinen yhteys, joka ei osoita merkityksellistä syy-seuraussuhdetta. [Spurious Correlations -sivusto](https://tylervigen.com/spurious-correlations) havainnollistaa asiaa toisiinsa liittymättömillä aikasarjoilla, kuten avioerojen määrällä ja margariinin kulutuksella. Reddit-ryhmä kerää myös [harhaanjohtavia tai sekavia kaavioita](https://www.reddit.com/r/dataisugly/top/?t=all).

On tärkeää ymmärtää, miten helposti harhaanjohtavat kaaviot voivat hämätä katsojaa. Vaikka datatieteilijän tarkoitus olisi hyvä, väärän kaaviotyypin valinta – esimerkiksi piirakkakaavio, jossa on liikaa luokkia – voi johtaa harhaan.

## Värit

Yllä olevasta ”Florida gun violence” -kaaviosta näit, miten värit voivat tuoda kaavioihin lisää merkityksiä. Tämä pätee etenkin kaavioihin, joita ei ole tehty ggplot2:n ja RColorBrewerin kaltaisilla kirjastoilla, joissa on valmiina erilaisia testattuja värikirjastoja ja -paletteja. Jos teet kaavion käsin, perehdy hieman [väriteoriaan](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Älä luota pelkästään väreihin. Lisää suorat selitteet, toisistaan erottuvat merkkien muodot tai viivatyylit, riittävä kontrasti sekä tekstiyhteenveto tai datataulukko. Työkaluvihjeiden tulee täydentää tietoja, ei korvata niitä.

Värien merkitykset vaihtelevat kulttuurin ja asiayhteyden mukaan; punainen ei aina tarkoita vaaraa eikä vihreä menestystä. Selitä värien merkitykset selitteillä sen sijaan, että odottaisit lukijoiden päättelevän ne itse.

Valitse paletti muuttujan tyypin mukaan:

| Muuttuja | Paletti | Esimerkki |
| --- | --- | --- |
| Järjestämättömät luokat | Erottuvat värit, jotka eivät viittaa järjestykseen | Lintulajit |
| Järjestetyt lukuarvot | Jatkuva: selkeä eteneminen vaaleasta tummaan | Tuotannon määrä pienestä suureen |
| Arvot merkityksellisen keskipisteen ympärillä | Kaksisuuntainen: kaksi suuntaa neutraalista keskipisteestä poispäin | Muutos nollan alapuolella tai yläpuolella |

## Kaavioiden muotoilu helposti luettaviksi

Kaaviot eivät ole merkityksellisiä, jos niitä ei voi lukea. Valitse koko, jossa selitteet pysyvät luettavina. Jos luokittaisella muuttujalla on paljon pitkiä nimiä, kuten osavaltioiden nimet, käytä vaakasuuntaisia pylväitä tai jaa kaavio pienempiin osiin.

Nimeä akselit, lisää tarvittaessa selite ja tarjoa työkaluvihjeitä, jotta dataa on helpompi ymmärtää.

Jos selitteet ovat pitkiä, kokeile rivittää ne ennen niiden kiertämistä. Valinnainen [plot3D-paketti](https://cran.r-project.org/web/packages/plot3D/index.html) voi piirtää kolmiulotteista dataa, mutta perspektiivi voi peittää pisteitä ja vääristää vertailuja. Suosi kaksiulotteista näkymää tai pienoiskaavioita, ellei kolmas ulottuvuus vastaa kysymykseesi. Tällä oppitunnilla ei tarvitse asentaa plot3D:tä.

![3D-kaaviot](../../../../../translated_images/fi/3d.db1734c151eee87d.webp)

## Animaatio ja 3D-kaavioiden esittäminen

Animaatio voi auttaa lukijoita seuraamaan muutosta, mutta se voi myös häiritä tai vaikeuttaa vertailujen muistamista. Animoitua kaaviota suunnitellessasi tarjoa taukopainikkeet, huomioi vähäisemmän liikkeen asetukset ja lisää staattinen yhteenveto.

Historiallinen esimerkki on Guardianin *Bussed Out*, joka yhdistää vuorovaikutteiset kartat ja kaaviot vieritettävään artikkeliin ja tutkii ohjelmia, joissa asunnottomia ihmisiä siirretään paikasta toiseen Yhdysvalloissa. Pidä tätä tarinankerronnan esimerkkinä, älä ajantasaisena kirjaston määritysoppaana.

![ihmisten kuljetus](../../../../../translated_images/fi/busing.8157cf1bc89a3f65.webp)

> ”Bussed Out: How America Moves its Homeless”, jonka julkaisi [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisoinnit: Nadieh Bremer ja Shirley Wu

Tällä oppitunnilla ei ole mahdollista perehtyä näiden tehokkaiden visualisointikirjastojen opettamiseen perusteellisesti, mutta kokeile D3:n käyttöä Vue.js-sovelluksessa kirjan ”Dangerous Liaisons” visualisoimiseksi animoituna sosiaalisena verkostona.

> *Vaaralliset suhteet* (1782), Choderlos de Laclos’n teos (1782), on **kirjeromaani**: eli kirjeiden kautta kerrottu tarina. Hahmoihin kuuluvat varakreivi de Valmont ja markiisi de Merteuil. Lähettäjien ja vastaanottajien kuvaaminen auttaa tutkimaan, kuka viestii kenelle, mutta kaaviota ei pidä pitää tarinan täydellisenä kuvauksena.

Toteutat verkkosovelluksen käyttäen [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3:a ja Vuen yhteensopivuusversiota. Yksi **solmu** vastaa yhtä hahmoa; yksi **linkki**, eli särmä vastaa yhtä kirjettä. Voimasimulaatio siirtää solmuja niin, että asettelu on helposti luettava. Solmujen vetäminen muuttaa niiden sijaintia, ei kirjeenvaihtodataa. Etäisyydet ovat asetteluratkaisuja, eivät ystävyyden tai tärkeyden mittareita.

Vanhempi verkkokaaviokomponentti on mukana tässä harjoituksessa, eikä sitä esitetä natiivina Vue 3 -toteutuksena. Käytä projektiin kirjattuja riippuvuuksia sen sijaan, että korvaisit ne ulkoisen oppaan versioilla. Animoitu näkymä ei tarjoa täysin saavutettavaa vaihtoehtoa: lisää sovellusta muille sovittaessasi lähettäjä–vastaanottaja-taulukko ja tekstiyhteenveto.

![vaaralliset suhteet](../../../../../translated_images/fi/liaisons.90ce7360bcf84765.webp)

## Projekti: Rakenna D3.js:llä verkostoa kuvaava kaavio

> Tässä R-polussa käytetään samoja JavaScript-osion [aloitusmateriaaleja](../../13-meaningful-visualizations/starter/README.md) ja [ratkaisua](../../13-meaningful-visualizations/solution/README.md) kuin Python-polussa; erillisiä paikallisia verkkosovelluksia ei ole.

1. Noudata yllä linkitetyn yhteisen aloitusmateriaalin README-tiedoston ohjeita. Varmista ennen projektin riippuvuuksien asentamista, että sinulla on npm ja tuettu Node.js-versio.

2. Avaa `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Sen `assets` kansiossa ovat kirjeet numeroituina, ja niissä on ”to”- ja ”from”-merkinnät.

3. Täydennä `createLinks()` tiedostossa `components/Nodes.vue` alla olevan hakutaulukon avulla. Nimien on vastattava täsmälleen toisiaan; molemmat tietojoukot käyttävät johdonmukaisesti muotoa `Cécile Volanges` (myös kirjeessä 1, jonka kirjoitusasua on alun perin käytetty `Cécile de Volanges`).

Luo hahmojen nimistä solmujen tunnuksiin yhdistävä hakutaulukko ja lisää sitten taulukkoon yksi tietue kutakin kirjettä kohti. Hylkää tuntemattomat nimet sen sijaan, että yhdistäisit kirjeen huomaamatta väärään hahmoon: `links` -taulukkoon

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Tarkista jäsenyys komennolla `Map.has`: solmun tunnus `0` on kelvollinen, mutta tuntemattoman nimen on aiheutettava virhe sen sijaan, että käytettäisiin edellisen kirjeen päätepisteitä uudelleen. Taulukon uudelleenluominen korvaa vanhan taulukon reunojen monistamisen sijaan. Katso [yhteisestä oppitunnista](../../13-meaningful-visualizations/README.md) verkon regressiotestikomento ja odotetut 176 linkkiä 15 solmun välillä.

Suorita `npm run serve` yhteisestä aloitusmateriaalikansiosta ja tarkastele verkostoa. Vertaa useita linkkejä kirjetietueisiin ennen kuin tulkitset verkostoa.

## 🚀 Haaste

Tutki internetiä ja etsi harhaanjohtavia visualisointeja. Miten tekijä johtaa katsojaa harhaan, ja onko se tarkoituksellista? Kokeile korjata visualisointeja niin, että ne näyttävät siltä kuin niiden pitäisi.

## [Lopputesti](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Kertaus ja itsenäinen opiskelu

Tässä on luettavaa harhaanjohtavista datan visualisoinneista:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Tutustu näihin historiallisen omaisuuden ja esineistön visualisointeihin:

https://handbook.pubpub.org/

Lue tästä artikkelista, miten animaatio voi parantaa visualisointeja:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tehtävä

[Luo oma mukautettu visualisointi](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->