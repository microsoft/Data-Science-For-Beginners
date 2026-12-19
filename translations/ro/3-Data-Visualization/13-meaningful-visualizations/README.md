# Crearea unor vizualizări cu sens

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Vizualizări cu sens - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |

> „Dacă torturezi datele suficient de mult, vor mărturisi orice” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Una dintre competențele de bază ale unui specialist în știința datelor este capacitatea de a crea o vizualizare relevantă a datelor, care să ajute la găsirea răspunsurilor la întrebările pe care le-ai putea avea. Înainte de a-ți vizualiza datele, trebuie să te asiguri că au fost curățate și pregătite, așa cum ai făcut în lecțiile anterioare. După aceea, poți începe să decizi care este cea mai bună modalitate de a prezenta datele.

În această lecție, vei recapitula:

1. Cum să alegi tipul potrivit de diagramă
2. Cum să eviți reprezentările grafice înșelătoare
3. Cum să lucrezi cu culorile
4. Cum să stilizezi diagramele pentru a fi ușor de citit
5. Când ajută animația sau 3D-ul și când ascund datele
6. Cum să creezi o vizualizare creativă

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Alege tipul potrivit de diagramă

În lecțiile anterioare, ai experimentat construind tot felul de vizualizări interesante ale datelor, folosind Matplotlib și Seaborn pentru reprezentarea grafică. În general, poți selecta [tipul potrivit de diagramă](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pentru întrebarea pe care o adresezi, folosind acest tabel:

| Trebuie să:               | Folosește:                 |
| -------------------------- | ------------------------------- |
| Afișezi tendințele datelor în timp | Diagramă liniară                            |
| Compari categorii         | Diagramă cu bare, cu baza la zero        |
| Compari totalurile și părțile   | Diagramă cu bare, diagramă cu bare stivuite                |
| Afișezi relații         | Diagramă de dispersie; folosește panouri separate pentru a compara grupuri |
| Afișezi distribuții         | Histogramă, diagramă cu cutii, diagramă violină          |
| Afișezi proporții           | Diagramă cu bare; diagramă circulară, inelară sau waffle pentru câteva părți ale unui întreg |

> ✅ Convertește textul numeric în numere înainte de reprezentarea grafică și verifică unitățile și valorile lipsă. Folosește linii numai când conectarea observațiilor are sens, de exemplu, într-o succesiune temporală; numele categoriilor nu formează automat o scară continuă.

## Evită să induci în eroare

Chiar și atunci când un specialist în știința datelor alege cu grijă diagrama potrivită pentru datele potrivite, există multe modalități de a afișa datele astfel încât să susțină un punct de vedere, adesea subminând chiar datele. Există numeroase exemple de diagrame și infografice înșelătoare!

[![Cum mint diagramele, de Alberto Cairo](../../../../translated_images/ro/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Dă clic pe imaginea de mai sus pentru o prezentare despre diagrame înșelătoare

Această diagramă inversează axa X pentru a arăta opusul adevărului, în funcție de dată:

![diagramă greșită 1](../../../../translated_images/ro/bad-chart-1.93130f495b748bed.webp)

[Această diagramă](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) este și mai înșelătoare, deoarece privirea este atrasă spre dreapta și trage concluzia că, în timp, numărul cazurilor de COVID a scăzut în diferite comitate. De fapt, dacă te uiți cu atenție la date, vei vedea că acestea au fost reordonate pentru a crea această tendință descendentă înșelătoare.

![diagramă greșită 2](../../../../translated_images/ro/bad-chart-2.c20e36dd4e6f617c.webp)

Acest exemplu folosește culoarea și o axă verticală inversată: valorile mai mari ale deceselor apar în partea de jos a paginii. Astfel, o creștere poate părea o scădere. Simplul fapt că pe diagramă este indicată data unei legi nu demonstrează că legea a provocat o schimbare:

![diagramă greșită 3](../../../../translated_images/ro/bad-chart-3.6865d0afac4108d7.webp)

Această diagramă ciudată arată cum pot fi manipulate proporțiile, cu rezultate hilare:

![diagramă greșită 4](../../../../translated_images/ro/bad-chart-4.68cfdf4011b45447.webp)

O **corelație falsă** este o asociere statistică aparentă care nu demonstrează existența unei relații cauzale semnificative. [Corelații false](https://tylervigen.com/spurious-correlations) ilustrează acest lucru prin serii temporale fără legătură între ele, precum ratele divorțurilor și consumul de margarină. Un grup Reddit adună, de asemenea, [diagrame înșelătoare sau confuze](https://www.reddit.com/r/dataisugly/top/?t=all).

Este important să înțelegi cât de ușor poate fi păcălită privirea de diagrame înșelătoare. Chiar dacă intenția specialistului în știința datelor este bună, alegerea unui tip nepotrivit de diagramă, cum ar fi o diagramă circulară cu prea multe categorii, poate induce în eroare.

## Culoarea

Ai văzut în diagrama „Violența armată în Florida” de mai sus cum poate culoarea să adauge un nivel suplimentar de semnificație diagramelor, mai ales celor care nu sunt create folosind biblioteci precum Matplotlib și Seaborn, care includ diverse biblioteci și palete de culori verificate. Dacă creezi manual o diagramă, studiază puțin [teoria culorilor](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nu te baza doar pe culoare. Adaugă etichete directe, forme distincte pentru marcatori sau stiluri de linie, contrast adecvat și un rezumat textual sau un tabel de date. Sfaturile afișate la trecerea cursorului ar trebui să completeze informațiile, nu să le înlocuiască pe cele disponibile fără trecerea cursorului.

Semnificațiile culorilor variază în funcție de cultură și context; roșul nu înseamnă întotdeauna pericol, iar verdele nu înseamnă întotdeauna succes. Explică semnificația culorilor prin etichete, în loc să te aștepți ca cititorii să o deducă.

Alege o paletă potrivită tipului de variabilă pe care îl ai:

| Variabilă | Paletă | Exemplu |
| --- | --- | --- |
| Categorii neordonate | Culori distincte, fără să sugereze o ierarhie | Specii de păsări |
| Valori numerice ordonate | Secvențială: progresie clară de la deschis la închis | Producție de la mică la mare |
| Valori în jurul unui punct median semnificativ | Divergentă: două direcții care pornesc de la un centru neutru | Modificare sub sau peste zero |

## Stilizarea diagramelor pentru a fi ușor de citit

Diagramele nu au sens dacă nu pot fi citite. Alege o dimensiune care să păstreze etichetele lizibile. Dacă o variabilă categorială are multe etichete lungi, precum numele statelor, folosește bare orizontale sau împarte diagrama în panouri mai mici.

Etichetează axele, adaugă o legendă dacă este necesar și oferă sfaturi afișate la trecerea cursorului pentru o mai bună înțelegere a datelor.

Dacă etichetele sunt lungi, încearcă să le încadrezi pe mai multe rânduri înainte de a le roti. [Setul de instrumente 3D al Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) poate reprezenta date tridimensionale, dar perspectiva poate ascunde puncte și distorsiona comparațiile. Preferă o vizualizare bidimensională sau panouri mici, cu excepția cazului în care a treia dimensiune răspunde întrebării tale.

![diagrame 3D](../../../../translated_images/ro/3d.0cec12bcc60f0ce7.webp)

## Afișarea diagramelor animate și 3D

Animația îi poate ajuta pe cititori să urmărească o tranziție, dar îi poate și distrage sau le poate îngreuna memorarea comparațiilor. Oferă comenzi de pauză, respectă preferințele pentru reducerea mișcării și include un rezumat static atunci când creezi o diagramă animată.

Un exemplu istoric este proiectul Guardian *Bussed Out*, care combină hărți și diagrame interactive cu un articol cu derulare pentru a investiga programele care relocă persoane fără adăpost în Statele Unite. Consideră-l un exemplu de povestire vizuală, nu un ghid actual de configurare a unei biblioteci.

![transportul cu autobuzul](../../../../translated_images/ro/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: Cum îi mută America pe oamenii fără adăpost”, de la [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizări realizate de Nadieh Bremer și Shirley Wu

Deși această lecție nu este suficientă pentru a preda în profunzime aceste biblioteci puternice de vizualizare, încearcă să folosești D3 într-o aplicație Vue.js cu ajutorul unei biblioteci, pentru a afișa o vizualizare animată a rețelei sociale din cartea „Legături primejdioase”.

> *Legăturile primejdioase* (1782), de Choderlos de Laclos, este un **roman epistolar**: o poveste relatată prin scrisori. Printre personaje se numără vicontele de Valmont și marchiza de Merteuil. Reprezentarea expeditorilor și destinatarilor îți permite să explorezi cine comunică cu cine, fără a trata graful ca pe o relatare completă a poveștii.

Vei finaliza o aplicație web folosind [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 și versiunea de compatibilitate Vue. Un **nod** reprezintă un personaj; o **legătură**, sau muchie reprezintă o scrisoare. O simulare de forțe deplasează nodurile pentru a crea o dispunere lizibilă. Tragerea nodurilor le schimbă pozițiile, nu datele corespondenței subiacente. Distanțele sunt alegeri de aranjare, nu măsurători ale prieteniei sau importanței.

Componenta mai veche pentru grafuri este păstrată pentru acest exercițiu și nu este prezentată ca o implementare Vue 3 nativă. Folosește dependențele incluse în proiect, în loc să le înlocuiești cu versiuni dintr-un tutorial extern. Vizualizarea animată nu oferă o alternativă accesibilă completă: când o adaptezi pentru alte persoane, include un tabel expeditor–destinatar și un rezumat textual.

![legături](../../../../translated_images/ro/liaisons.7b440b28f6d07ea4.webp)

## Proiect: Construiește o diagramă pentru a afișa o rețea folosind D3.js

> Dosarul acestei lecții include un `solution` dosar în care poți găsi proiectul complet, ca referință.

1. Urmează instrucțiunile din fișierul README.md din directorul rădăcină al dosarului de pornire. Asigură-te că NPM și Node.js sunt instalate și funcționează pe calculatorul tău înainte de a instala dependențele proiectului.

2. Deschide `starter/src` dosarul. Vei găsi un `assets` dosar în care se află un fișier .json cu toate scrisorile din roman, numerotate și adnotate cu „to” și „from”.

3. Completează codul din `components/Nodes.vue` pentru a activa vizualizarea. Caută metoda numită `createLinks()` și adaugă codul următor.

Construiește o mapare de la numele fiecărui personaj la ID-ul nodului său, apoi creează câte o legătură pentru fiecare scrisoare. Numele trebuie să corespundă exact: setul de date folosește consecvent `Cécile Volanges`, inclusiv în cazul scrisorii 1 (a cărei grafie în sursă era `Cécile de Volanges`). Verifică ambele extremități înainte de a crea o muchie; nu înlocui niciodată cu nodul zero și nu reutiliza extremitățile scrisorii precedente atunci când un nume nu este găsit.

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

`Map.has` distinge un nume necunoscut de un ID valid `0`. Înlocuirea `this.links` previne, de asemenea, muchiile duplicate atunci când reconstruiești graful. Soluția de referință extrage acest algoritm într-un `src/graph.mjs` astfel încât să poată fi testat fără un browser. Din directorul acestei lecții, rulează `node --test tests/graph.test.mjs`: ambele seturi de date trebuie să producă 176 de legături identificate corect între 15 personaje. Scrisorile repetate între aceleași personaje rămân muchii separate.

Pentru informații opționale despre tablourile JavaScript și evenimentele din browser, consultă resursa Microsoft [Dezvoltare web pentru începători](https://github.com/microsoft/Web-Dev-For-Beginners). Aceasta completează exercițiul de vizualizare, nu îl înlocuiește.

Rulează `npm run serve` din directorul de pornire și inspectează graful. Compară câteva legături cu înregistrările scrisorilor înainte de a interpreta rețeaua.

## 🚀 Provocare

Explorează internetul pentru a descoperi vizualizări înșelătoare. Cum păcălește autorul utilizatorul și este intenționat? Încearcă să corectezi vizualizările pentru a arăta cum ar trebui să arate.

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Recapitulare și studiu individual

Iată câteva articole despre vizualizarea înșelătoare a datelor:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explorează aceste vizualizări ale bunurilor și artefactelor istorice:

https://handbook.pubpub.org/

Citește acest articol despre modul în care animația poate îmbunătăți vizualizările:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Temă

[Construiește propria vizualizare personalizată](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->