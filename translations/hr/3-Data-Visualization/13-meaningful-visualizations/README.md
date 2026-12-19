# Izrada smislenih vizualizacija

|![ Sketchnote izradio/la [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Smislene vizualizacije – _Sketchnote izradio/la [@nitya](https://twitter.com/nitya)_ |

> „Ako dovoljno dugo mučite podatke, priznat će bilo što” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jedna od osnovnih vještina podatkovnog znanstvenika jest sposobnost izrade smislene vizualizacije podataka koja pomaže odgovoriti na pitanja koja možda imate. Prije vizualizacije podataka morate se pobrinuti da su očišćeni i pripremljeni, kao što ste učinili u prethodnim lekcijama. Nakon toga možete početi odlučivati kako najbolje prikazati podatke.

U ovoj ćete lekciji ponoviti:

1. Kako odabrati odgovarajuću vrstu grafikona
2. Kako izbjeći obmanjujuće grafikone
3. Kako raditi s bojama
4. Kako oblikovati grafikone da budu čitljivi
5. Kada animacija ili 3D pomažu, a kada zaklanjaju podatke
6. Kako izraditi kreativnu vizualizaciju

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Odaberite odgovarajuću vrstu grafikona

U prethodnim ste lekcijama eksperimentirali s izradom raznih zanimljivih vizualizacija podataka pomoću Matplotliba i Seaborna za izradu grafikona. Općenito, možete odabrati [odgovarajuću vrstu grafikona](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) za pitanje koje postavljate pomoću ove tablice:

| Trebate:               | Trebali biste upotrijebiti:                 |
| -------------------------- | ------------------------------- |
| Prikazati trendove podataka tijekom vremena | Linijski grafikon                            |
| Usporediti kategorije         | Stupčasti grafikon s nulom kao osnovnom vrijednošću        |
| Usporediti ukupne vrijednosti i njihove dijelove   | Stupčasti ili složeni stupčasti grafikon                |
| Prikazati odnose         | Dijagram raspršenja; upotrijebite odvojene panele za usporedbu skupina |
| Prikazati distribucije         | Histogram, okvirni ili violinski grafikon          |
| Prikazati udjele           | Stupčasti grafikon; kružni, prstenasti ili waffle grafikon za nekoliko dijelova cjeline |

> ✅ Pretvorite tekstualne numeričke vrijednosti u brojeve prije crtanja grafikona te provjerite mjerne jedinice i nedostajuće vrijednosti. Povezujte točke linijama samo kada njihovo povezivanje ima smisla, primjerice u vremenskom nizu; nazivi kategorija ne tvore automatski kontinuiranu ljestvicu.

## Izbjegavajte obmanjivanje

Čak i ako podatkovni znanstvenik pažljivo odabere odgovarajući grafikon za odgovarajuće podatke, postoje brojni načini prikazivanja podataka kojima se može dokazivati neka tvrdnja, često nauštrb samih podataka. Mnogo je primjera obmanjujućih grafikona i infografika!

[![Kako grafikoni lažu, Alberto Cairo](../../../../translated_images/hr/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknite gornju sliku za predavanje na konferenciji o obmanjujućim grafikonima

Ovaj grafikon obrće os X kako bi prikazao suprotno od istine, prema datumu:

![loš grafikon 1](../../../../translated_images/hr/bad-chart-1.93130f495b748bed.webp)

[Ovaj grafikon](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) još je obmanjujući jer pogled privlači udesno, pa se zaključuje da se broj slučajeva bolesti COVID-19 u različitim okruzima s vremenom smanjio. No, ako pažljivo pogledate datume, vidjet ćete da su presloženi kako bi stvorili taj obmanjujući silazni trend.

![loš grafikon 2](../../../../translated_images/hr/bad-chart-2.c20e36dd4e6f617c.webp)

Ovaj primjer upotrebljava boju i obrnutu okomitu os: veći broj smrtnih slučajeva prikazan je niže na stranici. Zbog toga porast može izgledati kao pad. Sam vremenski položaj zakona na grafikonu ne dokazuje da je zakon uzrokovao promjenu:

![loš grafikon 3](../../../../translated_images/hr/bad-chart-3.6865d0afac4108d7.webp)

Ovaj neobičan grafikon pokazuje kako se udjelima može manipulirati, i to s urnebesnim učinkom:

![loš grafikon 4](../../../../translated_images/hr/bad-chart-4.68cfdf4011b45447.webp)

Lažna **korelacija** prividna je statistička povezanost koja ne dokazuje smislen uzročno-posljedični odnos. [Lažne korelacije](https://tylervigen.com/spurious-correlations) to prikazuju nepovezanim vremenskim nizovima, primjerice stopama razvoda i potrošnjom margarina. Jedna grupa na Redditu također prikuplja [obmanjujuće ili zbunjujuće grafikone](https://www.reddit.com/r/dataisugly/top/?t=all).

Važno je razumjeti koliko je lako zavarati oko obmanjujućim grafikonima. Čak i ako podatkovni znanstvenik ima dobre namjere, odabir pogrešne vrste grafikona, primjerice kružnog grafikona s previše kategorija, može zavarati.

## Boja

Na gornjem grafikonu „Nasilje oružjem na Floridi” vidjeli ste kako boja može dodati još jedan sloj značenja grafikonima, osobito onima koji nisu izrađeni bibliotekama kao što su Matplotlib i Seaborn, a koje sadrže razne provjerene biblioteke i palete boja. Ako grafikon izrađujete ručno, proučite malo [teoriju boja](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nemojte se oslanjati samo na boju. Dodajte izravne oznake, jasno različite oblike oznaka ili stilove linija, odgovarajući kontrast te tekstualni sažetak ili tablicu podataka. Opisi koji se pojavljuju pri prelasku pokazivačem trebali bi nadopunjavati informacije, a ne zamjenjivati one dostupne bez prelaska pokazivačem.

Značenja boja razlikuju se među kulturama i kontekstima; crvena ne znači uvijek opasnost, a zelena uspjeh. Objasnite što boje predstavljaju pomoću oznaka, umjesto da očekujete od čitatelja da to sami zaključe.

Odaberite paletu prema vrsti varijable koju imate:

| Varijabla | Paleta | Primjer |
| --- | --- | --- |
| Neuređene kategorije | Različite boje bez naznake poretka | Vrste ptica |
| Uređene numeričke vrijednosti | Sekvencijalna: jasan prijelaz od svijetlog prema tamnom | Proizvodnja od niske do visoke vrijednosti |
| Vrijednosti oko smislene središnje točke | Divergentna: dva smjera udaljavanja od neutralne sredine | Promjena ispod ili iznad nule |

## Oblikovanje grafikona radi čitljivosti

Grafikoni nisu smisleni ako nisu čitljivi. Odaberite veličinu koja omogućuje lako čitanje oznaka. Ako kategorijska varijabla ima mnogo dugih oznaka, primjerice nazive saveznih država, upotrijebite vodoravne stupce ili podijelite grafikon na manje panele.

Označite osi, dodajte legendu ako je potrebno i ponudite opise koji se pojavljuju pri prelasku pokazivačem kako biste olakšali razumijevanje podataka.

Ako su oznake duge, pokušajte ih prelomiti u više redaka prije nego što ih zakrenete. [Matplotlibov 3D alatni skup](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) može prikazati trodimenzionalne podatke, ali perspektiva može sakriti točke i iskriviti usporedbe. Dajte prednost dvodimenzionalnom prikazu ili manjim panelima, osim ako treća dimenzija pomaže odgovoriti na vaše pitanje.

![3D grafikoni](../../../../translated_images/hr/3d.0cec12bcc60f0ce7.webp)

## Animacija i 3D prikaz grafikona

Animacija može pomoći čitateljima da prate promjenu, ali može i odvlačiti pažnju ili otežati pamćenje usporedbi. Pri izradi animiranog grafikona omogućite pauziranje, poštujte postavke za smanjeno kretanje i ponudite statičan sažetak.

Povijesni je primjer Guardianov projekt *Autobusom odvezeni*, koji spaja interaktivne karte i grafikone s člankom koji se pomiče pri listanju kako bi istražio programe preseljenja osoba koje su ostale bez doma diljem Sjedinjenih Država. Promatrajte ga kao primjer pripovijedanja, a ne kao aktualni vodič za postavljanje biblioteke.

![prijevoz autobusima](../../../../translated_images/hr/busing.7b9e3b41cd4b981c.webp)

> „Autobusom odvezeni: kako Amerika premješta ljude bez doma” iz [Guardiana](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizacije su izradile Nadieh Bremer i Shirley Wu

Ova lekcija nije dovoljno opsežna da bi podučila ove moćne biblioteke za vizualizaciju, no okušajte se u radu s D3-om u aplikaciji Vue.js pomoću biblioteke za prikaz vizualizacije knjige „Opasne veze” kao animirane društvene mreže.

> *Opasne veze* (1782), autora Choderlosa de Laclosа, epistolarni je **roman**: odnosno priča ispričana pismima. Među likovima su vikont de Valmont i markiza de Merteuil. Prikaz pošiljatelja i primatelja omogućuje vam da istražite tko s kim komunicira, a da pritom graf ne smatrate cjelovitim prikazom priče.

Izradit ćete web-aplikaciju pomoću [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3-a i kompatibilnog izdanja Vuea. Čvor **predstavlja** lik; veza **ili brid**, predstavlja pismo. Simulacija sila pomiče čvorove kako bi se dobio čitljiv raspored. Povlačenjem čvorova mijenjaju se njihovi položaji, a ne temeljni podaci o korespondenciji. Udaljenosti su odabir rasporeda, a ne mjera prijateljstva ili važnosti.

Starija komponenta za graf zadržana je za ovu vježbu; ne predstavlja izvornu implementaciju za Vue 3. Upotrijebite ovisnosti uključene u projekt, umjesto da ih zamjenjujete verzijama iz vanjskog vodiča. Animirani prikaz ne nudi cjelovitu pristupačnu alternativu: pri prilagodbi za druge uključite tablicu pošiljatelja i primatelja te tekstualni sažetak.

![opasne veze](../../../../translated_images/hr/liaisons.7b440b28f6d07ea4.webp)

## Projekt: izradite grafikon mreže pomoću D3.js-a

> Ova mapa lekcije sadrži `solution` mapu u kojoj možete pronaći dovršeni projekt za referencu.

1. Slijedite upute u datoteci README.md u korijenskoj mapi početnog projekta. Prije instalacije ovisnosti projekta provjerite jesu li NPM i Node.js pokrenuti na vašem računalu.

2. Otvorite `starter/src` mapu. Pronaći ćete `assets` mapu u kojoj se nalazi datoteka .json sa svim pismima iz romana, numeriranima i označenima poljima „to” i „from”.

3. Dovršite kod u `components/Nodes.vue` kako biste omogućili vizualizaciju. Pronađite metodu naziva `createLinks()` i dodajte sljedeći kod.

Izradite preslikavanje od imena svakog lika do ID-a njegova čvora, a zatim izradite jednu vezu za svako pismo. Imena se moraju točno podudarati: skup podataka dosljedno upotrebljava `Cécile Volanges`, uključujući pismo 1 (čiji je izvorni zapis bio `Cécile de Volanges`). Prije stvaranja brida provjerite obje krajnje točke; nikada nemojte zamijeniti nepoznato ime čvorom nula niti ponovno upotrijebiti krajnje točke prethodnog pisma.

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

`Map.has` razlikuje nepoznato ime od valjanog ID-a `0`. Zamjena `this.links` također sprječava dupliciranje bridova pri ponovnoj izgradnji grafa. Referentno rješenje izdvaja ovaj algoritam u `src/graph.mjs` kako bi se mogao testirati bez preglednika. Iz direktorija ove lekcije pokrenite `node --test tests/graph.test.mjs`: oba skupa podataka moraju dati 176 ispravno identificiranih veza među 15 likova. Ponavljana pisma između istih likova i dalje su zasebni bridovi.

Dodatne informacije o JavaScriptovim poljima i događajima preglednika potražite u Microsoftovu materijalu [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). To je dodatak vježbi vizualizacije, a ne njezina zamjena.

Pokrenite `npm run serve` iz direktorija početnog projekta i pregledajte graf. Usporedite nekoliko veza s podacima o pismima prije nego što protumačite mrežu.

## 🚀 Izazov

Istražite internet i pronađite obmanjujuće vizualizacije. Kako autor zavarava korisnika i je li to namjerno? Pokušajte ispraviti vizualizacije kako biste prikazali kako bi trebale izgledati.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ponavljanje i samostalno učenje

Evo nekoliko članaka o obmanjujućoj vizualizaciji podataka koje možete pročitati:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Istražite ove vizualizacije povijesne imovine i artefakata:

https://handbook.pubpub.org/

Pročitajte ovaj članak o tome kako animacija može poboljšati vaše vizualizacije:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadatak

[Izradite vlastitu prilagođenu vizualizaciju](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->