# Ustvarjanje smiselnih vizualizacij

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Smiselne vizualizacije – _Sketchnote avtorice [@nitya](https://twitter.com/nitya)_ |

> »Če podatke dovolj dolgo mučite, bodo priznali karkoli.« — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Ena od osnovnih veščin podatkovnega znanstvenika je sposobnost ustvariti smiselno vizualizacijo podatkov, ki pomaga odgovoriti na vprašanja, ki si jih zastavljate. Preden podatke vizualizirate, se morate prepričati, da so očiščeni in pripravljeni, kot ste to storili v prejšnjih lekcijah. Nato lahko začnete odločati, kako jih najbolje predstaviti.

V tej lekciji boste ponovili:

1. kako izbrati ustrezno vrsto grafikona
2. kako se izogniti zavajajočim grafikonom
3. kako delati z barvami
4. kako oblikovati grafikone, da bodo berljivi
5. kdaj animacija ali 3D pomaga in kdaj zakrije podatke
6. kako ustvariti ustvarjalno vizualizacijo

## [Preverjanje znanja pred lekcijo](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Izberite ustrezno vrsto grafikona

V prejšnjih lekcijah ste za ustvarjanje grafikonov uporabljali ggplot2 in osnovni R. Izberite [ustrezno vrsto grafikona](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) za vprašanje, ki si ga zastavljate, s pomočjo te tabele:

| Potrebujete:               | Uporabite:                 |
| -------------------------- | ------------------------------- |
| Prikazati trende v podatkih skozi čas | Črtni grafikon                            |
| Primerjati kategorije         | Stolpčni grafikon z ničelno osnovno črto        |
| Primerjati vsote in dele   | Stolpčni ali zloženi stolpčni grafikon                |
| Prikazati odnose         | Raztreseni grafikon; za primerjavo skupin uporabite fasete |
| Prikazati porazdelitve         | Histogram, škatlasti ali violinski grafikon          |
| Prikazati deleže           | Stolpčni grafikon; tortni, krožni ali vafeljni grafikon za nekaj delov celote |

> ✅ Pred risanjem grafikona pretvorite številsko besedilo v števila ter preverite enote in manjkajoče vrednosti. Črte uporabite le, kadar povezovanje opazovanj nekaj pomeni, na primer pri časovnem zaporedju; imena kategorij niso samodejno zvezna lestvica.

## Izogibajte se zavajanju

Tudi če podatkovni znanstvenik skrbno izbere ustrezen grafikon za ustrezne podatke, obstaja veliko načinov, kako jih prikazati tako, da podprejo določeno trditev, pogosto na račun same verodostojnosti podatkov. Obstaja veliko primerov zavajajočih grafikonov in infografik!

[![Kako grafikoni lažejo, Alberto Cairo](../../../../../translated_images/sl/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknite zgornjo sliko za ogled predavanja o zavajajočih grafikonih

Ta grafikon obrne os X, da bi prikazal nasprotno od resnice glede na datum:

![slab grafikon 1](../../../../../translated_images/sl/bad-chart-1.596bc93425a8ac30.webp)

[Ta grafikon](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) je še bolj zavajajoč, saj pogled pritegne v desno in nas napelje k sklepu, da se je število primerov COVID-a v različnih okrožjih sčasoma zmanjšalo. Če natančno pogledate datume, boste ugotovili, da so bili prerazporejeni, da bi ustvarili ta zavajajoči padajoči trend.

![slab grafikon 2](../../../../../translated_images/sl/bad-chart-2.62edf4d2f30f4e51.webp)

Ta primer uporablja barve in obrnjeno navpično os: večje število smrti je prikazano nižje na strani. Zaradi tega je lahko povečanje videti kot zmanjšanje. Časovna umestitev zakona na grafikonu sama po sebi ne dokazuje, da je zakon povzročil spremembo:

![slab grafikon 3](../../../../../translated_images/sl/bad-chart-3.e201e2e915a230bc.webp)

Ta nenavadni grafikon kaže, kako je mogoče manipulirati z deleži, in sicer s komičnim učinkom:

![slab grafikon 4](../../../../../translated_images/sl/bad-chart-4.8872b2b881ffa96c.webp)

Lažna **korelacija** je navidezna statistična povezanost, ki ne dokazuje smiselne vzročne zveze. [Lažne korelacije](https://tylervigen.com/spurious-correlations) to ponazarjajo z nepovezanimi časovnimi vrstami, kot sta stopnja ločitev in poraba margarine. Tudi skupina na Redditu zbira [zavajajoče ali nejasne grafikone](https://www.reddit.com/r/dataisugly/top/?t=all).

Pomembno je razumeti, kako zlahka nas lahko zavajajoči grafikoni preslepijo. Tudi če ima podatkovni znanstvenik dobre namene, je lahko izbira neustrezne vrste grafikona, na primer tortnega grafikona s preveč kategorijami, zavajajoča.

## Barve

Na zgornjem grafikonu »Oboroženo nasilje na Floridi« ste videli, kako lahko barve grafikonom dodajo še eno pomensko plast, zlasti tistim, ki niso izdelani z uporabo knjižnic, kot sta ggplot2 in RColorBrewer, ki vključujeta različne preverjene barvne knjižnice in palete. Če grafikon izdelujete ročno, se malo poučite o [teoriji barv](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ne zanašajte se samo na barve. Dodajte neposredne oznake, jasno razločljive oblike oznak ali sloge črt, zadosten kontrast ter besedilni povzetek ali podatkovno tabelo. Namigi ob prehodu miške naj dopolnjujejo informacije, ne pa jih nadomeščajo.

Pomen barv se razlikuje med kulturami in konteksti; rdeča ne pomeni vedno nevarnosti, zelena pa ne vedno uspeha. Pomen barv pojasnite z oznakami, namesto da pričakujete, da ga bodo bralci razbrali sami.

Izberite paleto glede na vrsto spremenljivke:

| Spremenljivka | Paleta | Primer |
| --- | --- | --- |
| Neurejene kategorije | Različne barve brez nakazane razvrstitve | Vrste ptic |
| Urejene številske vrednosti | Zvezna: jasen prehod od svetle do temne | Proizvodnja od nizke do visoke |
| Vrednosti okoli smiselne sredine | Razhajajoča se: dve smeri od nevtralnega središča | Sprememba pod ničlo ali nad njo |

## Oblikovanje berljivih grafikonov

Grafikoni niso smiselni, če niso berljivi. Izberite velikost, pri kateri so oznake dobro čitljive. Če ima kategorična spremenljivka veliko dolgih oznak, na primer imena zveznih držav, uporabite vodoravne stolpce ali grafikon razdelite na manjše panele.

Označite osi, po potrebi dodajte legendo in ponudite namige ob prehodu miške, da bodo podatki razumljivejši.

Če so oznake dolge, jih poskusite prelomi­ti v več vrstic, preden jih zasukate. Izbirni paket [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) lahko prikazuje tridimenzionalne podatke, vendar lahko perspektiva skrije točke in popači primerjave. Raje uporabite dvodimenzionalni prikaz ali manjše panele, razen če tretja dimenzija pomaga odgovoriti na vaše vprašanje. Ta lekcija ne zahteva namestitve paketa plot3D.

![3D-grafikoni](../../../../../translated_images/sl/3d.db1734c151eee87d.webp)

## Prikaz animiranih in 3D-grafikonov

Animacija lahko bralcem pomaga slediti spremembam, vendar jih lahko tudi zmoti ali oteži pomnjenje primerjav. Pri oblikovanju animiranega grafikona ponudite gumbe za zaustavitev, upoštevajte nastavitve za zmanjšanje gibanja in zagotovite statični povzetek.

Zgodovinski primer je Guardianov projekt *Bussed Out*, ki združuje interaktivne zemljevide in grafikone z drsečim člankom za raziskovanje programov, ki ljudi brez doma preseljujejo po Združenih državah. Obravnavajte ga kot primer pripovedovanja zgodb, ne kot aktualna navodila za nastavitev knjižnice.

![prevažanje z avtobusi](../../../../../translated_images/sl/busing.8157cf1bc89a3f65.webp)

> »Bussed Out: How America Moves its Homeless« iz časopisa [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizaciji sta ustvarili Nadieh Bremer in Shirley Wu

Čeprav ta lekcija ne omogoča poglobljenega poučevanja teh zmogljivih knjižnic za vizualizacijo, lahko v aplikaciji Vue.js preizkusite D3 in s knjižnico prikažete knjigo »Nevarna razmerja« kot animirano družbeno omrežje.

> *Nevarna razmerja* (1782), delo Choderlosa de Laclosja, je **epistolarni roman**: zgodba, pripovedovana skozi pisma. Med liki sta vikont de Valmont in markiza de Merteuil. S preslikavo pošiljateljev in prejemnikov lahko raziščete, kdo komunicira s kom, ne da bi graf obravnavali kot popoln prikaz zgodbe.

Dokončali boste spletno aplikacijo z uporabo knjižnice [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 in združljive gradnje Vue. Vozlišče **node** predstavlja lik, povezava **link**, oziroma rob pa predstavlja pismo. Simulacija sil premika vozlišča, da ustvari berljivo postavitev. Z vlečenjem vozlišč spremenite njihove položaje, ne pa osnovnih podatkov o korespondenci. Razdalje so izbire pri postavitvi, ne meritve prijateljstva ali pomembnosti.

Starejša komponenta za grafe je ohranjena za to vajo in ni predstavljena kot izvorna implementacija za Vue 3. Uporabite odvisnosti projekta, ki so vključene v repozitorij, namesto da bi jih zamenjali z različicami iz zunanjih navodil. Animirani prikaz ne ponuja popolne dostopne alternative: če ga prilagajate za druge, vključite tabelo pošiljateljev in prejemnikov ter besedilni povzetek.

![razmerja](../../../../../translated_images/sl/liaisons.90ce7360bcf84765.webp)

## Projekt: ustvarite grafikon omrežja z D3.js

> Ta učna pot za R uporablja isto datoteko JavaScript [začetni projekt](../../13-meaningful-visualizations/starter/README.md) in [rešitev](../../13-meaningful-visualizations/solution/README.md) kot učna pot za Python; ločenih lokalnih spletnih aplikacij ni.

1. Upoštevajte navodila v datoteki README skupnega začetnega projekta, na katero kaže zgornja povezava. Pred namestitvijo odvisnosti projekta preverite, ali imate npm in podprto različico Node.js.

2. Odprite `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Njegova `assets` mapa vsebuje oštevilčena pisma z oznakama »to« in »from«.

3. Dopolnite `createLinks()` v `components/Nodes.vue` z uporabo spodnjega seznama. Imena se morajo natančno ujemati; oba nabora podatkov dosledno uporabljata zapis `Cécile Volanges` (vključno s prvotno zapisanim imenom v pismu 1 `Cécile de Volanges`).

Ustvarite seznam, ki preslika imena likov v ID-je vozlišč, nato pa v polju `links` ustvarite en vnos za vsako pismo. Neznana imena zavrnite, namesto da bi pismo tiho povezali z napačnim likom:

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

Članstvo preverite z `Map.has`: ID vozlišča `0` je veljaven, vendar mora neznano ime sprožiti napako, namesto da bi ponovno uporabili končni točki prejšnjega pisma. Pri ponovni izgradnji zamenjajte polje, namesto da podvojite povezave. Za ukaz za regresijsko testiranje grafa in pričakovanih 176 povezav med 15 vozlišči glejte [skupno lekcijo](../../13-meaningful-visualizations/README.md) .

Zaženite `npm run serve` iz mape skupnega začetnega projekta in preglejte graf. Preden razlagate omrežje, primerjajte več povezav z zapisi pisem.

## 🚀 Izziv

Raziščite splet in poiščite zavajajoče vizualizacije. Kako avtor preslepi uporabnika in ali je to namerno? Poskusite popraviti vizualizacije, da bodo prikazovale podatke tako, kot bi jih morale.

## [Preverjanje znanja po lekciji](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ponovitev in samostojno učenje

Tukaj je nekaj člankov o zavajajočem prikazovanju podatkov:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Raziščite te vizualizacije zgodovinskih sredstev in artefaktov:

https://handbook.pubpub.org/

Preberite ta članek o tem, kako lahko animacija izboljša vaše vizualizacije:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Naloga

[Ustvarite svojo vizualizacijo po meri](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->