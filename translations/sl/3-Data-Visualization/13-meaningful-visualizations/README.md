# Ustvarjanje smiselnih vizualizacij

|![ Slikovni zapiski avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Smiselne vizualizacije – _Slikovni zapiski avtorice [@nitya](https://twitter.com/nitya)_ |

> »Če podatke dovolj dolgo mučite, bodo priznali karkoli« – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Ena od osnovnih veščin podatkovnega znanstvenika je zmožnost ustvarjanja smiselnih vizualizacij podatkov, ki pomagajo odgovoriti na vprašanja, ki si jih zastavljate. Preden vizualizirate podatke, se morate prepričati, da so očiščeni in pripravljeni, kot ste to storili v prejšnjih lekcijah. Nato lahko začnete odločati, kako podatke najbolje predstaviti.

V tej lekciji boste ponovili:

1. kako izbrati ustrezno vrsto grafikona
2. kako se izogniti zavajajočim grafikonom
3. kako uporabljati barve
4. kako oblikovati grafikone, da bodo berljivi
5. kdaj animacija ali 3D-prikaz pomagata in kdaj zakrijeta podatke
6. kako ustvariti izvirno vizualizacijo

## [Kviz pred lekcijo](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Izberite ustrezno vrsto grafikona

V prejšnjih lekcijah ste z uporabo Matplotlib in Seaborn za ustvarjanje grafikonov preizkusili izdelavo najrazličnejših zanimivih vizualizacij podatkov. Na splošno lahko izberete [ustrezno vrsto grafikona](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) za vprašanje, ki si ga zastavljate, s pomočjo te preglednice:

| Želite:               | uporabite:                 |
| -------------------------- | ------------------------------- |
| Prikazati trende podatkov skozi čas | Črtni grafikon                            |
| Primerjati kategorije         | Stolpčni grafikon z izhodiščem pri ničli        |
| Primerjati celote in dele   | Stolpčni ali zloženi stolpčni grafikon                |
| Prikazati odnose         | Razsevni grafikon; za primerjavo skupin uporabite majhne večkratnike |
| Prikazati porazdelitve         | Histogram, škatlasti grafikon ali violinski grafikon          |
| Prikazati deleže           | Stolpčni grafikon; za nekaj delov ene celote uporabite tortni, kolobarni ali vafeljski grafikon |

> ✅ Pred izrisom pretvorite številsko besedilo v števila ter preverite merske enote in manjkajoče vrednosti. Črte uporabite le, kadar povezovanje opazovanj nekaj pomeni, na primer pri časovnem zaporedju; imena kategorij sama po sebi ne tvorijo zvezne lestvice.

## Izogibajte se zavajanju

Tudi če podatkovni znanstvenik skrbno izbere ustrezen grafikon za ustrezne podatke, obstaja veliko načinov za prikaz podatkov, s katerim želimo dokazati določeno trditev, pogosto na račun izkrivljanja samih podatkov. Obstaja veliko primerov zavajajočih grafikonov in infografik!

[![Kako grafikoni lažejo, Alberto Cairo](../../../../translated_images/sl/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknite zgornjo sliko za ogled predavanja na konferenci o zavajajočih grafikonih

Ta grafikon obrne os X in glede na datume prikaže nasprotno od resnice:

![zavajajoči grafikon 1](../../../../translated_images/sl/bad-chart-1.93130f495b748bed.webp)

[Ta grafikon](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) je še bolj zavajajoč, saj pogled usmeri v desno in nas napelje k sklepu, da se je število primerov covida v različnih okrožjih sčasoma zmanjšalo. Če pozorno pogledate datume, pa ugotovite, da so bili preurejeni, da bi ustvarili ta zavajajoči padajoči trend.

![zavajajoči grafikon 2](../../../../translated_images/sl/bad-chart-2.c20e36dd4e6f617c.webp)

Ta primer uporablja barve in obrnjeno navpično os: večje število smrti je prikazano nižje na strani. Zaradi tega je lahko povečanje videti kot zmanjšanje. Sam prikaz časa sprejetja zakona na grafikonu še ne dokazuje, da je zakon povzročil spremembo:

![zavajajoči grafikon 3](../../../../translated_images/sl/bad-chart-3.6865d0afac4108d7.webp)

Ta nenavaden grafikon prikazuje, kako je mogoče manipulirati z deleži, in to s komičnim učinkom:

![zavajajoči grafikon 4](../../../../translated_images/sl/bad-chart-4.68cfdf4011b45447.webp)

Navidezna **korelacija** je na videz statistična povezava, ki pa ne dokazuje smiselnega vzročno-posledičnega odnosa. [Navidezne korelacije](https://tylervigen.com/spurious-correlations) to ponazarjajo z nepovezanimi časovnimi vrstami, na primer s stopnjo ločitev in porabo margarine. Skupina na Redditu zbira tudi [zavajajoče ali nejasne grafikone](https://www.reddit.com/r/dataisugly/top/?t=all).

Pomembno je razumeti, kako zlahka nas lahko zavajajoči grafikoni preslepijo. Tudi če ima podatkovni znanstvenik dobre namene, je lahko izbira neustrezne vrste grafikona, na primer tortnega grafikona s preveč kategorijami, zavajajoča.

## Barve

Na zgornjem grafikonu o nasilju z orožjem na Floridi ste videli, kako lahko barve grafikonom dodajo dodatno raven pomena, zlasti tistim, ki niso izdelani z uporabo knjižnic, kot sta Matplotlib in Seaborn, ki vključujeta različne preverjene barvne knjižnice in palete. Če grafikon izdelujete ročno, se nekoliko poučite o [teoriji barv](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ne zanašajte se samo na barve. Dodajte neposredne oznake, razločne oblike oznak ali sloge črt, zadosten kontrast ter besedilni povzetek ali podatkovno preglednico. Namigi ob pomiku miške naj dopolnjujejo informacije, ne pa jih nadomeščajo.

Pomen barv se razlikuje glede na kulturo in kontekst; rdeča ne pomeni vedno nevarnosti, zelena pa ne vedno uspeha. Povezavo med barvami in podatki pojasnite z oznakami, namesto da bi pričakovali, da jo bodo bralci sami razbrali.

Izberite paleto glede na vrsto spremenljivke:

| Spremenljivka | Paleta | Primer |
| --- | --- | --- |
| Neurejene kategorije | Različne barve brez nakazanega vrstnega reda | Vrste ptic |
| Urejene številske vrednosti | Zaporedna: jasen prehod od svetlega do temnega | Proizvodnja od nizke do visoke |
| Vrednosti okoli smiselne sredinske točke | Razhajajoča se: dve smeri od nevtralnega središča | Sprememba pod ali nad ničlo |

## Oblikovanje berljivih grafikonov

Grafikoni niso smiselni, če niso berljivi. Izberite velikost, pri kateri so oznake dobro berljive. Če ima kategorična spremenljivka veliko dolgih oznak, kot so imena zveznih držav, uporabite vodoravne stolpce ali grafikon razdelite na manjše panele.

Označite osi, po potrebi dodajte legendo in ponudite namige ob pomiku miške, da bodo podatki lažje razumljivi.

Če so oznake dolge, jih poskusite pred obračanjem preliti v več vrstic. [Orodje Matplotlib za 3D-prikaze](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) lahko prikaže tridimenzionalne podatke, vendar lahko perspektiva skrije točke in popači primerjave. Raje uporabite dvodimenzionalni prikaz ali manjše panele, razen če tretja dimenzija odgovarja na vaše vprašanje.

![3D-grafikoni](../../../../translated_images/sl/3d.0cec12bcc60f0ce7.webp)

## Animacije in 3D-prikaz grafikonov

Animacija lahko bralcem pomaga spremljati spremembo, lahko pa jih tudi zmoti ali oteži pomnjenje primerjav. Pri oblikovanju animiranega grafikona ponudite kontrolnike za premor, upoštevajte nastavitve za zmanjšano gibanje in zagotovite statični povzetek.

Zgodovinski primer je Guardianov projekt *Bussed Out*, ki združuje interaktivne zemljevide in grafikone s člankom, po katerem se pomikamo, da bi raziskali programe, ki ljudi brez doma preseljujejo po Združenih državah. Obravnavajte ga kot primer pripovedovanja zgodbe, ne kot aktualna navodila za nastavitev knjižnice.

![prevozi](../../../../translated_images/sl/busing.7b9e3b41cd4b981c.webp)

> »Bussed Out: Kako Amerika preseljuje ljudi brez doma« iz časopisa [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizaciji sta pripravili Nadieh Bremer in Shirley Wu

Čeprav ta lekcija ne omogoča poglobljenega poučevanja teh zmogljivih knjižnic za vizualizacijo, poskusite uporabiti D3 v aplikaciji Vue.js s knjižnico za prikaz knjige »Nevarna razmerja« kot animiranega družabnega omrežja.

> *Les Liaisons Dangereuses* (1782), delo Choderlosa de Laclosja, je **epistolarni roman**: zgodba, pripovedovana s pismi. Med liki sta vikont de Valmont in markiza de Merteuil. S prikazom pošiljateljev in prejemnikov lahko raziščete, kdo komunicira s kom, ne da bi graf obravnavali kot celovit prikaz zgodbe.

Spletno aplikacijo boste izdelali z uporabo [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 in združljive gradnje za Vue. Vozlišče **node** predstavlja lik, povezava **link**, oziroma rob pa predstavlja pismo. Simulacija sil premika vozlišča in tako ustvari berljivo postavitev. Z vlečenjem vozlišč spremenite njihov položaj, ne pa osnovnih podatkov o korespondenci. Razdalje so zgolj izbira postavitve, ne merilo prijateljstva ali pomembnosti.

Starejša komponenta za grafe je ohranjena za to vajo in ni predstavljena kot izvorna izvedba za Vue 3. Uporabite odvisnosti projekta, vključene v repozitorij, namesto da bi jih zamenjali z različicami iz zunanjih navodil. Animirani prikaz ne zagotavlja popolne dostopne alternative: če ga prilagodite za druge, vključite tabelo pošiljateljev in prejemnikov ter besedilni povzetek.

![razmerja](../../../../translated_images/sl/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Ustvarite grafikon omrežja z uporabo D3.js

> Ta mapa lekcije vsebuje `solution` mapo, v kateri najdete dokončan projekt za zgled.

1. Upoštevajte navodila v datoteki README.md v korenski mapi začetnega projekta. Pred namestitvijo odvisnosti projekta preverite, ali sta na vašem računalniku nameščena NPM in Node.js.

2. Odprite `starter/src` mapo. V njej boste našli `assets` mapo z datoteko .json, ki vsebuje vsa oštevilčena pisma iz romana z oznakama »to« in »from«.

3. Dopolnite kodo v datoteki `components/Nodes.vue` za omogočanje vizualizacije. Poiščite metodo z imenom `createLinks()` in dodajte naslednjo kodo.

Ustvarite preslikavo imen likov v ID-je njihovih vozlišč, nato pa ustvarite po eno povezavo za vsako pismo. Imena se morajo natančno ujemati: nabor podatkov dosledno uporablja `Cécile Volanges`, vključno s pismom 1 (katerega zapis imena v izvirniku je bil `Cécile de Volanges`). Preden ustvarite povezavo, preverite obe krajišči; če ime ni prepoznano, nikoli ne uporabite vozlišča z ID-jem nič ali ponovno uporabite krajišč iz prejšnjega pisma.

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

`Map.has` razlikuje neznano ime od veljavnega ID-ja `0`. Zamenjava `this.links` prav tako prepreči podvojene povezave ob ponovni izdelavi grafa. Referenčna rešitev ta algoritem izloči v `src/graph.mjs` da ga je mogoče preizkusiti brez brskalnika. V tej mapi lekcije zaženite `node --test tests/graph.test.mjs`: oba nabora podatkov morata ustvariti 176 pravilno določenih povezav med 15 liki. Ponavljajoča se pisma med istima likoma ostanejo ločene povezave.

Za dodatno gradivo o poljih JavaScript in dogodkih brskalnika si oglejte Microsoftov tečaj [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Ta dopolnjuje vajo vizualizacije, ne nadomešča pa je.

Zaženite `npm run serve` iz začetne mape in preglejte graf. Preden si razlagate omrežje, primerjajte več povezav z zapisi pisem.

## 🚀 Izziv

Raziščite internet in poiščite zavajajoče vizualizacije. Kako avtor zavede uporabnika in ali je to namerno? Poskusite popraviti vizualizacije, da bodo prikazovale podatke na ustrezen način.

## [Kviz po lekciji](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ponovitev in samostojno učenje

Tukaj je nekaj člankov o zavajajočih vizualizacijah podatkov:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Raziščite te vizualizacije zgodovinskih predmetov in artefaktov:

https://handbook.pubpub.org/

Preberite ta članek o tem, kako lahko animacija izboljša vaše vizualizacije:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Naloga

[Ustvarite lastno vizualizacijo po meri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->