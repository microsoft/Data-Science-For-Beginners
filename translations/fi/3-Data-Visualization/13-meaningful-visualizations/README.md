# Merkityksellisten visualisointien luominen

|![ Sketchnoten tehnyt [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Merkitykselliset visualisoinnit – _Sketchnoten tehnyt [@nitya](https://twitter.com/nitya)_ |

> "Jos kidutat dataa tarpeeksi kauan, se tunnustaa mitä tahansa" – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Yksi datatieteilijän perustaidosta on kyky luoda merkityksellinen datavisualisointi, joka auttaa vastaamaan kysymyksiin. Ennen datan visualisointia sinun on varmistettava, että se on puhdistettu ja valmisteltu, kuten teit aiemmilla oppitunneilla. Sen jälkeen voit alkaa pohtia, miten data kannattaa esittää.

Tällä oppitunnilla käydään läpi:

1. Miten valita oikea kaaviotyyppi
2. Miten välttää harhaanjohtavat kaaviot
3. Miten värejä käytetään
4. Miten kaavioista tehdään helppolukuisia
5. Milloin animaatio tai 3D auttaa ja milloin se peittää datan
6. Miten luodaan luova visualisointi

## [Oppituntia edeltävä tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Valitse oikea kaaviotyyppi

Aiemmilla oppitunneilla kokeilit monenlaisten kiinnostavien datavisualisointien tekemistä Matplotlibilla ja Seabornilla. Yleisesti ottaen voit valita [oikean kaaviotyypin](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) esittämääsi kysymykseen tämän taulukon avulla:

| Tarvitset:               | Käytä:                 |
| -------------------------- | ------------------------------- |
| Datan kehityksen näyttämiseen ajan kuluessa | Viivakaavio                            |
| Luokkien vertailuun         | Pylväskaavio, jonka nollataso on mukana        |
| Kokonaisuuksien ja niiden osien vertailuun   | Pylväskaavio, pinottu pylväskaavio                |
| Suhteiden näyttämiseen         | Hajontakaavio; vertaa ryhmiä fasettien avulla |
| Jakaumien näyttämiseen         | Histogrammi, laatikkokaavio, viulukuvaaja          |
| Osuuksien näyttämiseen           | Pylväskaavio; piirakka-, donitsi- tai vohvelikaavio, kun kokonaisuudessa on vain muutama osa |

> ✅ Muunna numeerinen teksti luvuiksi ennen kaavion piirtämistä ja tarkista yksiköt sekä puuttuvat arvot. Käytä viivoja vain silloin, kun havaintojen yhdistämisellä on merkitys, esimerkiksi aikasarjassa; luokkien nimet eivät automaattisesti muodosta jatkuvaa asteikkoa.

## Vältä harhaanjohtamista

Vaikka datatieteilijä valitsisi huolellisesti oikean kaavion oikealle datalle, dataa voidaan esittää monin tavoin jonkin väitteen tueksi, usein itse datan kustannuksella. Harhaanjohtavista kaavioista ja infografiikoista on paljon esimerkkejä!

[![Alberto Cairon teos How Charts Lie](../../../../translated_images/fi/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Napsauta yllä olevaa kuvaa, niin näet konferenssiesityksen harhaanjohtavista kaavioista

Tässä kaaviossa X-akseli on käännetty, jotta päivämäärien perusteella saadaan totuuden vastainen kuva:

![huono kaavio 1](../../../../translated_images/fi/bad-chart-1.93130f495b748bed.webp)

[Tämä kaavio](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) on vielä harhaanjohtavampi, sillä katse suuntautuu oikealle ja saa päättelemään, että COVID-tapausten määrä on ajan myötä vähentynyt eri piirikunnissa. Päivämääriä tarkemmin katsomalla huomaa, että ne on järjestetty uudelleen harhaanjohtavan laskevan trendin luomiseksi.

![huono kaavio 2](../../../../translated_images/fi/bad-chart-2.c20e36dd4e6f617c.webp)

Tässä esimerkissä käytetään värejä ja käännettyä pystyakselia: suuremmat kuolemantapausmäärät näkyvät alempana sivulla. Näin kasvu voi näyttää vähenemiseltä. Pelkkä lain ajoittuminen kaavioon ei osoita, että laki olisi aiheuttanut muutoksen:

![huono kaavio 3](../../../../translated_images/fi/bad-chart-3.6865d0afac4108d7.webp)

Tämä omituinen kaavio näyttää, miten osuuksia voidaan manipuloida – hulvattomin seurauksin:

![huono kaavio 4](../../../../translated_images/fi/bad-chart-4.68cfdf4011b45447.webp)

Näennäinen **korrelaatio** on tilastollinen yhteys, joka ei osoita merkityksellistä syy-yhteyttä. [Spurious Correlations](https://tylervigen.com/spurious-correlations) havainnollistaa tätä toisiinsa liittymättömillä aikasarjoilla, kuten avioeroluvuilla ja margariinin kulutuksella. Reddit-ryhmä kerää myös [harhaanjohtavia tai sekavia kaavioita](https://www.reddit.com/r/dataisugly/top/?t=all).

On tärkeää ymmärtää, miten helposti harhaanjohtavat kaaviot voivat johtaa katsetta harhaan. Vaikka datatieteilijällä olisi hyvät aikeet, huonon kaaviotyypin valinta voi johtaa harhaan – esimerkiksi piirakkakaavio, jossa on liikaa luokkia.

## Värit

Yllä olevasta ”Florida gun violence” -kaaviosta näit, miten värit voivat tuoda kaavioihin lisämerkityksen. Tämä korostuu etenkin kaavioissa, joita ei ole tehty Matplotlibin ja Seabornin kaltaisilla kirjastoilla, joissa on erilaisia hyväksi havaittuja värikirjastoja ja -paletteja. Jos teet kaavion käsin, perehdy hieman [väriteoriaan](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Älä luota pelkästään väreihin. Lisää suorat merkinnät, toisistaan erottuvat merkkimuodot tai viivatyylit, riittävä kontrasti sekä tekstiyhteenveto tai datataulukko. Vihjetekstien tulee täydentää tietoja, ei korvata niitä silloin, kun osoitinta ei viedä kohteen päälle.

Värien merkitykset vaihtelevat kulttuureittain ja tilanteittain; punainen ei aina tarkoita vaaraa eikä vihreä menestystä. Kerro merkintöjen merkitykset selvästi sen sijaan, että olettaisit lukijoiden päättelevän ne itse.

Valitse käytettävän muuttujan tyypille sopiva paletti:

| Muuttuja | Paletti | Esimerkki |
| --- | --- | --- |
| Järjestämättömät luokat | Erottuvat värit, jotka eivät vihjaa järjestykseen | Lintulajit |
| Järjestetyt numeeriset arvot | Peräkkäinen: selkeä vaaleasta tummaan etenevä asteikko | Tuotanto vähäisestä suureen |
| Arvot merkityksellisen keskipisteen ympärillä | Hajaantuva: kaksi suuntaa neutraalista keskipisteestä poispäin | Muutos nollan ala- tai yläpuolella |

## Kaavioiden muotoilu helppolukuisiksi

Kaaviot eivät ole merkityksellisiä, jos niitä ei pysty lukemaan. Valitse koko, jossa merkinnät erottuvat selvästi. Jos kategorisella muuttujalla on paljon pitkiä nimiä, kuten osavaltioiden nimiä, käytä vaakasuuntaisia pylväitä tai jaa kaavio pienempiin osiin.

Nimeä akselit, lisää tarvittaessa selite ja tarjoa vihjetekstejä, jotta dataa on helpompi ymmärtää.

Jos merkinnät ovat pitkiä, kokeile rivittää ne ennen niiden kääntämistä. [Matplotlibin 3D-työkalupakki](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) voi piirtää kolmiulotteista dataa, mutta perspektiivi voi peittää pisteitä ja vääristää vertailuja. Suosi kaksiulotteista näkymää tai pieniä kaaviopaneeleja, ellei kolmas ulottuvuus auta vastaamaan kysymykseesi.

![3D-kaaviot](../../../../translated_images/fi/3d.0cec12bcc60f0ce7.webp)

## Animaatiot ja 3D-kaavioiden näyttäminen

Animaatio voi auttaa lukijoita seuraamaan muutosta, mutta se voi myös häiritä tai vaikeuttaa vertailujen muistamista. Animoitua kaaviota suunnitellessasi tarjoa pysäytyssäätimet, huomioi vähennetyn liikkeen asetukset ja lisää staattinen yhteenveto.

Historiallinen esimerkki on Guardianin *Bussed Out*, jossa interaktiiviset kartat ja kaaviot yhdistyvät vieritettävään artikkeliin. Siinä tarkastellaan ohjelmia, joissa kodittomia ihmisiä siirretään paikasta toiseen eri puolilla Yhdysvaltoja. Pidä tätä esimerkkinä tarinankerronnasta, älä ajantasaisena kirjaston käyttöönotto-oppaana.

![ihmisten kuljettaminen](../../../../translated_images/fi/busing.7b9e3b41cd4b981c.webp)

> ”Bussed Out: How America Moves its Homeless”, julkaisijana [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisoinnit: Nadieh Bremer ja Shirley Wu

Tämä oppitunti ei riitä näiden tehokkaiden visualisointikirjastojen perusteelliseen opettamiseen, mutta kokeile D3:n käyttöä Vue.js-sovelluksessa ja näytä kirjan ”Dangerous Liaisons” visualisointi animoituna sosiaalisena verkostona.

> *Les Liaisons Dangereuses* (1782), Choderlos de Laclosin teos vuodelta 1782, on **kirjeromaani**: eli kirjeiden kautta kerrottu tarina. Hahmoihin kuuluvat Vicomte de Valmont ja Marquise de Merteuil. Lähettäjien ja vastaanottajien kartoittaminen auttaa tarkastelemaan, ketkä viestivät toisilleen, mutta verkostokaaviota ei pidä pitää tarinan täydellisenä kuvauksena.

Toteutat verkkosovelluksen käyttämällä kirjastoja [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 ja Vuen yhteensopivuuskoontiversio. Yksi **solmu** edustaa hahmoa; **linkki**, eli särmä edustaa kirjettä. Voimasimulaatio siirtelee solmuja luettavan asettelun luomiseksi. Solmujen vetäminen muuttaa niiden sijaintia, ei kirjeenvaihtodataa. Etäisyydet ovat asetteluratkaisuja, eivät ystävyyden tai tärkeyden mittareita.

Vanhempi verkkokaaviokomponentti on mukana tätä harjoitusta varten, eikä sitä esitetä natiivina Vue 3 -toteutuksena. Käytä versionhallintaan lisättyjä projektiriippuvuuksia sen sijaan, että korvaisit ne ulkoisen oppaan versioilla. Animoitu näkymä ei tarjoa täydellistä saavutettavaa vaihtoehtoa: lisää sovittaessasi sitä muille lähettäjä–vastaanottaja-taulukko ja tekstiyhteenveto.

![liaisons](../../../../translated_images/fi/liaisons.7b440b28f6d07ea4.webp)

## Projekti: Rakenna D3.js:llä verkkokaavio

> Tämän oppitunnin kansiossa on `solution` kansio, josta löydät valmiin projektin malliksi.

1. Noudata aloituskansion juuressa olevan README.md-tiedoston ohjeita. Varmista ennen projektin riippuvuuksien asentamista, että NPM ja Node.js ovat käytettävissä koneellasi.

2. Avaa `starter/src` kansio. Sieltä löydät `assets` kansion, jossa on .json-tiedosto, joka sisältää kaikki romaanin kirjeet numeroituina sekä 'to'- ja 'from'-merkinnöillä.

3. Täydennä koodia tiedostossa `components/Nodes.vue` visualisoinnin käyttöön ottamiseksi. Etsi metodi nimeltä `createLinks()` ja lisää seuraava koodi.

Luo hakutaulukko, joka yhdistää kunkin hahmon nimen sen solmun tunnukseen, ja luo sitten yksi linkki jokaista kirjettä kohti. Nimien on vastattava täsmälleen: aineistossa käytetään johdonmukaisesti `Cécile Volanges`, myös kirjeessä 1 (jonka lähteen kirjoitusasu oli `Cécile de Volanges`). Tarkista molemmat päätepisteet ennen särmän luomista; älä koskaan korvaa tuntematonta solmua nollasolmulla tai käytä edellisen kirjeen päätepisteitä.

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

`Map.has` erottaa tuntemattoman nimen kelvollisesta tunnuksesta `0`. Korvaamalla `this.links` estetään myös kaksoissärmien synty, jos verkko rakennetaan uudelleen. Malliratkaisussa tämä algoritmi on erotettu omaan funktioonsa nimeltä `src/graph.mjs` , jotta sitä voidaan testata ilman selainta. Suorita oppitunnin hakemistosta komento `node --test tests/graph.test.mjs`: molemmissa aineistoissa tulee olla 176 oikein tunnistettua linkkiä 15 hahmon välillä. Saman hahmoparin väliset toistuvat kirjeet jäävät erillisiksi särmiksi.

Jos haluat tutustua valinnaisesti JavaScript-taulukoihin ja selaintapahtumiin, katso Microsoftin opasta [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Se täydentää visualisointiharjoitusta, mutta ei korvaa sitä.

Suorita `npm run serve` aloituskansiosta ja tarkastele verkostokaaviota. Vertaa useita linkkejä kirjetietueisiin ennen kuin tulkitset verkostoa.

## 🚀 Haaste

Tutki internetiä ja etsi harhaanjohtavia visualisointeja. Miten tekijä johtaa katsojaa harhaan, ja onko se tarkoituksellista? Kokeile korjata visualisointeja niin, että ne esittävät asiat asianmukaisesti.

## [Oppitunnin jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Kertaus ja itsenäinen opiskelu

Tässä on artikkeleita harhaanjohtavista datavisualisoinneista:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Tutustu näihin historiallisten esineiden ja artefaktien visualisointeihin:

https://handbook.pubpub.org/

Lue tästä artikkelista, miten animaatio voi parantaa visualisointeja:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tehtävä

[Rakenna oma mukautettu visualisointisi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->