# Izrada smislenih vizualizacija

|![ Sketchnote autorice [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/hr/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Smislene vizualizacije – _Sketchnote autorice [@nitya](https://twitter.com/nitya)_ |

> „Ako dovoljno dugo mučite podatke, priznat će bilo što” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jedna od temeljnih vještina podatkovnog znanstvenika jest sposobnost izrade smislene vizualizacije podataka koja pomaže odgovoriti na pitanja koja vas zanimaju. Prije vizualizacije podataka morate se pobrinuti da su očišćeni i pripremljeni, kao što ste učinili u prethodnim lekcijama. Nakon toga možete početi odlučivati kako najbolje prikazati podatke.

U ovoj ćete lekciji ponoviti:

1. kako odabrati pravu vrstu grafikona
2. kako izbjeći zavaravajuće grafikone
3. kako raditi s bojama
4. kako oblikovati grafikone da budu čitljivi
5. kada animacija ili 3D pomažu, a kada skrivaju podatke
6. kako izraditi kreativnu vizualizaciju

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Odaberite pravu vrstu grafikona

U prethodnim ste lekcijama koristili ggplot2 i osnovni R za izradu grafikona. Odaberite [odgovarajuću vrstu grafikona](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) za pitanje koje postavljate, koristeći ovu tablicu:

| Trebate:               | Trebali biste upotrijebiti:                 |
| -------------------------- | ------------------------------- |
| prikazati trendove podataka tijekom vremena | linijski grafikon                            |
| usporediti kategorije         | stupčasti grafikon s osnovnom linijom na nuli        |
| usporediti ukupne vrijednosti i njihove dijelove   | stupčasti ili složeni stupčasti grafikon                |
| prikazati odnose         | raspršeni dijagram; upotrijebite fasete za usporedbu skupina |
| prikazati distribucije         | histogram, okvirni ili violinski dijagram          |
| prikazati udjele           | stupčasti grafikon; kružni, prstenasti ili waffle grafikon za nekoliko dijelova cjeline |

> ✅ Prije crtanja pretvorite tekstualne brojeve u brojeve te provjerite mjerne jedinice i vrijednosti koje nedostaju. Linije upotrebljavajte samo kada povezivanje opažanja ima smisla, primjerice kod vremenskog niza; nazivi kategorija ne predstavljaju automatski kontinuiranu ljestvicu.

## Izbjegavajte obmanjivanje

Čak i kada podatkovni znanstvenik pažljivo odabere pravi grafikon za prave podatke, postoji mnogo načina da se podaci prikažu tako da podupru određenu tvrdnju, često nauštrb samih podataka. Postoji mnogo primjera zavaravajućih grafikona i infografika!

[![Kako grafikoni lažu, Alberto Cairo](../../../../../translated_images/hr/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknite gornju sliku za predavanje na konferenciji o zavaravajućim grafikonima

Ovaj grafikon obrće os X kako bi prikazao suprotno od istine na temelju datuma:

![loš grafikon 1](../../../../../translated_images/hr/bad-chart-1.596bc93425a8ac30.webp)

[Ovaj grafikon](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) još je zavaravajući jer pogled prirodno prati smjer udesno pa se zaključuje da se broj slučajeva bolesti COVID-19 u različitim okruzima s vremenom smanjio. No, ako pažljivo pogledate datume, vidjet ćete da su presloženi kako bi prikazali taj zavaravajući silazni trend.

![loš grafikon 2](../../../../../translated_images/hr/bad-chart-2.62edf4d2f30f4e51.webp)

Ovaj primjer upotrebljava boju i obrnutu okomitu os: veći broj smrtnih slučajeva prikazan je niže na stranici. Zbog toga povećanje može izgledati kao smanjenje. Sam prikaz vremena donošenja zakona na grafikonu ne dokazuje da je zakon uzrokovao promjenu:

![loš grafikon 3](../../../../../translated_images/hr/bad-chart-3.e201e2e915a230bc.webp)

Ovaj neobičan grafikon pokazuje kako se udjelima može manipulirati, uz urnebesan učinak:

![loš grafikon 4](../../../../../translated_images/hr/bad-chart-4.8872b2b881ffa96c.webp)

Lažna **korelacija** prividna je statistička povezanost koja ne dokazuje smislen uzročno-posljedični odnos. [Lažne korelacije](https://tylervigen.com/spurious-correlations) to prikazuju nepovezanim vremenskim nizovima, primjerice stopama razvoda i potrošnjom margarina. Jedna Redditova grupa također prikuplja [zavaravajuće ili zbunjujuće grafikone](https://www.reddit.com/r/dataisugly/top/?t=all).

Važno je razumjeti koliko nas lako mogu prevariti zavaravajući grafikoni. Čak i kada podatkovni znanstvenik ima dobre namjere, odabir pogrešne vrste grafikona, primjerice kružnog grafikona s previše kategorija, može zavarati.

## Boja

Na prethodnom grafikonu „Nasilje oružjem na Floridi” vidjeli ste kako boja može dodati značenje grafikonima, osobito onima koji nisu izrađeni bibliotekama kao što su ggplot2 i RColorBrewer, koje dolaze s raznim provjerenim bibliotekama boja i paletama. Ako grafikon izrađujete ručno, proučite osnove [teorije boja](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nemojte se oslanjati samo na boju. Dodajte izravne oznake, lako razlikovljive oblike oznaka ili stilove linija, dovoljan kontrast te tekstualni sažetak ili tablicu podataka. Opisi koji se prikazuju pri prelasku pokazivačem trebali bi nadopunjavati informacije, a ne ih zamijeniti.

Značenja boja razlikuju se među kulturama i kontekstima; crvena ne znači uvijek opasnost, niti zelena uspjeh. Objasnite što boje označavaju pomoću oznaka umjesto da očekujete od čitatelja da to sami zaključe.

Odaberite paletu prema vrsti varijable koju imate:

| Varijabla | Paleta | Primjer |
| --- | --- | --- |
| Neuređene kategorije | Različite boje bez naznake redoslijeda | Vrste ptica |
| Uređene numeričke vrijednosti | Sekvencijalna: jasan prijelaz od svijetle do tamne boje | Proizvodnja od niske do visoke vrijednosti |
| Vrijednosti oko smislenog središta | Divergentna: dva smjera udaljavanja od neutralne sredine | Promjena ispod ili iznad nule |

## Oblikovanje grafikona radi čitljivosti

Grafikoni nisu smisleni ako nisu čitljivi. Odaberite veličinu pri kojoj su oznake lako čitljive. Ako kategorijska varijabla ima mnogo dugih oznaka, primjerice naziva saveznih država, upotrijebite vodoravne stupce ili podijelite grafikon na manje panele.

Označite osi, po potrebi dodajte legendu i ponudite opise koji se prikazuju pri prelasku pokazivačem kako biste olakšali razumijevanje podataka.

Ako su oznake duge, pokušajte ih prelomiti u više redaka prije nego što ih zakrenete. Neobavezni paket [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) može prikazivati trodimenzionalne podatke, ali perspektiva može sakriti točke i iskriviti usporedbe. Dajte prednost dvodimenzionalnom prikazu ili manjim panelima, osim ako treća dimenzija ne odgovara na vaše pitanje. U ovoj lekciji nije potrebno instalirati plot3D.

![3D grafikoni](../../../../../translated_images/hr/3d.db1734c151eee87d.webp)

## Prikaz animiranih i 3D grafikona

Animacija može pomoći čitateljima da prate promjenu, ali može i odvlačiti pozornost ili otežati pamćenje usporedbi. Pri izradi animiranog grafikona ponudite kontrole za pauziranje, poštujte postavke smanjenog kretanja i prikažite i statični sažetak.

Povijesni primjer je Guardianov *Bussed Out*, koji kombinira interaktivne karte i grafikone s člankom koji se pomiče dok ga čitate kako bi istražio programe preseljenja beskućnika diljem Sjedinjenih Država. Shvatite ovo kao primjer pripovijedanja, a ne kao aktualne upute za postavljanje biblioteke.

![preseljenje autobusom](../../../../../translated_images/hr/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: Kako Amerika premješta svoje beskućnike” iz [Guardiana](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizacije: Nadieh Bremer i Shirley Wu

Ova lekcija ne daje dovoljno prostora za detaljno poučavanje o ovim moćnim bibliotekama za vizualizaciju, no pokušajte se okušati u D3-u u aplikaciji Vue.js koristeći biblioteku za prikaz knjige „Opasne veze” kao animirane društvene mreže.

> *Opasne veze* (1782)Choderlosa de Laclosа (1782.) roman je **u pismima**: — priča ispričana kroz pisma. Među likovima su vikont de Valmont i markiza de Merteuil. Prikaz pošiljatelja i primatelja omogućuje vam da istražite tko s kim komunicira, a da pritom graf ne smatrate cjelovitim prikazom priče.

Izradit ćete web-aplikaciju koristeći [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 i način rada za kompatibilnost s Vueom. Čvor **čvor** predstavlja lik, a veza **veza**, ili brid predstavlja pismo. Simulacija sila pomiče čvorove kako bi se dobio čitljiv raspored. Povlačenjem čvorova mijenjaju se njihovi položaji, a ne temeljni podaci o dopisivanju. Udaljenosti su odabiri rasporeda, eivätkä mittaa ystävyyttä tai tärkeyttä.

Starija komponenta graafia säilytetään tätä harjoitusta varten, eikä sitä esitetä natiivina Vue 3 -toteutuksena. Käytä projektiin sisään kirjattuja riippuvuuksia ulkoisen opetusohjelman versioiden sijaan. Animoitu näkymä ei tarjoa kattavaa saavutettavaa vaihtoehtoa: kun sovitat sitä muiden käyttöön, lisää lähettäjä–vastaanottaja-taulukko ja tekstiyhteenveto.

![liaisons](../../../../../translated_images/hr/liaisons.90ce7360bcf84765.webp)

## Projekti: Rakenna D3.js:llä verkkoa esittävä kaavio

> Tämän R-polun kanssa jaetaan JavaScriptin [aloituspohja](../../13-meaningful-visualizations/starter/README.md) ja [ratkaisu](../../13-meaningful-visualizations/solution/README.md) Python-polun kanssa; erillisiä paikallisia verkkosovelluksia ei ole.

1. Noudata yllä linkitetyn yhteisen aloituspohjan README-tiedoston ohjeita. Varmista ennen projektin riippuvuuksien asentamista, että käytössäsi ovat npm ja tuettu Node.js-versio.

2. Avaa `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Sen `assets` kansiossa ovat kirjeet numeroituina sekä merkintä siitä, kenelle ja keneltä kukin kirje on.

3. Täydennä `createLinks()` kohdassa `components/Nodes.vue` alla olevan hakutaulukon avulla. Nimien on vastattava täsmälleen; molemmissa aineistoissa käytetään johdonmukaisesti nimeä `Cécile Volanges` (myös kirjeessä 1, jonka alkuperäinen kirjoitusasu oli `Cécile de Volanges`).

Luo henkilöhahmojen nimistä solmutunnuksiin yhdistävä hakutaulukko ja lisää sitten taulukkoon yksi alkio kutakin kirjettä kohti. Hylkää tuntemattomat nimet sen sijaan, että yhdistäisit kirjeen huomaamatta väärään henkilöön: `links` taulukkoon kirjettä kohti. Hylkää tuntemattomat nimet sen sijaan, että yhdistäisit kirjeen huomaamatta väärään henkilöön:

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

Tarkista jäsenyys käyttämällä `Map.has`: solmun tunnus `0` on kelvollinen, mutta tuntemattoman nimen on aiheutettava virhe sen sijaan, että käytettäisiin uudelleen edellisen kirjeen päätepisteitä. Taulukon uudelleenrakentaminen korvaa sen aiemman sisällön sen sijaan, että lisäisi kaksoisreunoja. Katso [yhteisestä oppitunnista](../../13-meaningful-visualizations/README.md) graafin regressiotestiä ja odotettua tulosta: 176 yhteyttä 15 solmun välillä.

Suorita `npm run serve` yhteisen aloituspohjan hakemistosta ja tarkastele graafia. Vertaa useita yhteyksiä kirjetietoihin ennen verkoston tulkintaa.

## 🚀 Haaste

Tutustu internetiin ja etsi zavaravajuće vizualizacije. Miten tekijä huijaa käyttäjää, ja onko se tarkoituksellista? Kokeile korjata visualizacije tako da prikazuju podatke na ispravan način.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ponavljanje i samostalno učenje

Evo nekoliko članaka o zavaravajućoj vizualizaciji podataka:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Istražite ove vizualizacije povijesne imovine i artefakata:

https://handbook.pubpub.org/

Pročitajte ovaj članak o tome kako animacija može poboljšati vaše vizualizacije:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadatak

[Izradite vlastitu prilagođenu vizualizaciju](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->