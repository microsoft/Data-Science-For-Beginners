# Crearea unor vizualizări cu sens

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ro/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Vizualizări cu sens - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |

> „Dacă torturezi datele suficient de mult, vor mărturisi orice” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Una dintre competențele de bază ale unui specialist în știința datelor este capacitatea de a crea o vizualizare a datelor cu sens, care să ajute la găsirea răspunsurilor la întrebările pe care le-ați putea avea. Înainte de a vizualiza datele, trebuie să vă asigurați că au fost curățate și pregătite, așa cum ați făcut în lecțiile anterioare. După aceea, puteți începe să decideți care este cea mai bună modalitate de a prezenta datele.

În această lecție, veți recapitula:

1. Cum să alegeți tipul potrivit de diagramă
2. Cum să evitați diagramele înșelătoare
3. Cum să lucrați cu culorile
4. Cum să formatați diagramele pentru a fi ușor de citit
5. Când ajută animația sau reprezentarea 3D și când ascund datele
6. Cum să creați o vizualizare creativă

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Alegeți tipul potrivit de diagramă

În lecțiile anterioare, ați folosit ggplot2 și R de bază pentru a crea diagrame. Alegeți [tipul potrivit de diagramă](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pentru întrebarea pe care o adresați, folosind acest tabel:

| Trebuie să:               | Ar trebui să folosiți:                 |
| -------------------------- | ------------------------------- |
| Afișați tendințele datelor în timp | Diagramă liniară                            |
| Comparați categorii         | Diagramă cu bare și bază zero        |
| Comparați totalurile și componentele   | Diagramă cu bare, diagramă cu bare suprapuse                |
| Afișați relații         | Diagramă de dispersie; folosiți fațete pentru a compara grupuri |
| Afișați distribuții         | Histogramă, diagramă boxplot, diagramă violin          |
| Afișați proporții           | Diagramă cu bare; diagramă circulară, inelară sau waffle pentru câteva componente ale unui întreg |

> ✅ Convertiți textul numeric în numere înainte de reprezentare și verificați unitățile și valorile lipsă. Folosiți liniile numai atunci când conectarea observațiilor are sens, de exemplu într-o secvență temporală; numele categoriilor nu formează automat o scară continuă.

## Evitați inducerea în eroare

Chiar dacă un specialist în știința datelor are grijă să aleagă diagrama potrivită pentru datele potrivite, există numeroase moduri de a afișa datele astfel încât să susțină o idee, adesea subminând chiar datele. Există multe exemple de diagrame și infografice înșelătoare!

[![Cum mint diagramele, de Alberto Cairo](../../../../../translated_images/ro/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Faceți clic pe imaginea de mai sus pentru a urmări o prezentare de conferință despre diagramele înșelătoare

Această diagramă inversează axa X pentru a arăta contrariul adevărului, în funcție de dată:

![diagramă greșită 1](../../../../../translated_images/ro/bad-chart-1.596bc93425a8ac30.webp)

[Această diagramă](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) este și mai înșelătoare, deoarece privirea este atrasă spre dreapta, de unde concluzionăm că, de-a lungul timpului, numărul cazurilor de COVID a scăzut în diferite comitate. De fapt, dacă vă uitați cu atenție la date, veți observa că au fost rearanjate pentru a crea această tendință descendentă înșelătoare.

![diagramă greșită 2](../../../../../translated_images/ro/bad-chart-2.62edf4d2f30f4e51.webp)

Acest exemplu folosește culori și o axă verticală inversată: valorile mai mari ale numărului de decese apar mai jos pe pagină. Astfel, o creștere poate părea o scădere. Momentul adoptării unei legi indicat în diagramă nu demonstrează, prin el însuși, că legea a cauzat o schimbare:

![diagramă greșită 3](../../../../../translated_images/ro/bad-chart-3.e201e2e915a230bc.webp)

Această diagramă ciudată arată cum pot fi manipulate proporțiile, cu rezultate hilare:

![diagramă greșită 4](../../../../../translated_images/ro/bad-chart-4.8872b2b881ffa96c.webp)

O **corelație falsă** este o asociere statistică aparentă care nu demonstrează existența unei relații cauzale semnificative. [Corelații false](https://tylervigen.com/spurious-correlations) ilustrează acest lucru prin serii temporale fără legătură, precum ratele divorțurilor și consumul de margarină. Un grup de pe Reddit colectează, de asemenea, [diagrame înșelătoare sau confuze](https://www.reddit.com/r/dataisugly/top/?t=all).

Este important să înțelegeți cât de ușor pot fi păcăliți ochii de diagrame înșelătoare. Chiar dacă intențiile specialistului în știința datelor sunt bune, alegerea unui tip nepotrivit de diagramă, cum ar fi o diagramă circulară cu prea multe categorii, poate induce în eroare.

## Culoare

Ați văzut în diagrama „Violența armată în Florida” de mai sus cum poate culoarea să adauge un strat suplimentar de semnificație diagramelor, mai ales celor create fără biblioteci precum ggplot2 și RColorBrewer, care includ diverse biblioteci și palete de culori verificate. Dacă realizați o diagramă manual, studiați puțin [teoria culorilor](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nu vă bazați doar pe culoare. Adăugați etichete directe, forme de marcatori sau stiluri de linii ușor de distins, contrast suficient și un rezumat textual sau un tabel de date. Sfaturile contextuale la trecerea cursorului ar trebui să completeze informațiile, nu să înlocuiască informațiile disponibile fără a trece cursorul peste elemente.

Semnificațiile culorilor variază în funcție de cultură și context; roșul nu înseamnă întotdeauna pericol, iar verdele nu înseamnă întotdeauna succes. Explicați corespondența prin etichete, în loc să vă așteptați ca cititorii să o deducă.

Alegeți o paletă potrivită tipului de variabilă:

| Variabilă | Paletă | Exemplu |
| --- | --- | --- |
| Categorii fără ordine | Culori distincte, fără o ierarhie implicită | Specii de păsări |
| Valori numerice ordonate | Secvențială: o progresie clară de la deschis la închis | Producție de la mică la mare |
| Valori în jurul unui punct median semnificativ | Divergentă: două direcții pornind de la un centru neutru | Schimbare sub sau peste zero |

## Formatarea diagramelor pentru lizibilitate

Diagramele nu au sens dacă nu sunt lizibile. Alegeți o dimensiune care păstrează etichetele ușor de citit. Dacă o variabilă categorială are multe etichete lungi, cum ar fi numele statelor, folosiți bare orizontale sau împărțiți diagrama în panouri mai mici.

Etichetați axele, adăugați o legendă dacă este necesar și oferiți sfaturi contextuale pentru o înțelegere mai bună a datelor.

Dacă etichetele sunt lungi, încercați să le încadrați pe mai multe rânduri înainte de a le roti. Pachetul opțional [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) poate reprezenta date tridimensionale, dar perspectiva poate ascunde puncte și distorsiona comparațiile. Preferați o vizualizare bidimensională sau panouri mici, cu excepția cazului în care a treia dimensiune vă ajută să răspundeți la întrebare. Această lecție nu necesită instalarea pachetului plot3D.

![diagrame 3D](../../../../../translated_images/ro/3d.db1734c151eee87d.webp)

## Afișarea diagramelor animate și 3D

Animația îi poate ajuta pe cititori să urmărească o tranziție, dar îi poate și distrage sau poate îngreuna memorarea comparațiilor. La crearea unei diagrame animate, oferiți comenzi de pauză, respectați preferințele privind reducerea mișcării și includeți un rezumat static.

Un exemplu istoric este articolul din The Guardian *Bussed Out*, care combină hărți interactive și diagrame cu un articol care se derulează pentru a investiga programele prin care persoane fără adăpost sunt relocate în Statele Unite. Tratați-l ca pe un exemplu de relatare vizuală, nu ca pe un ghid actual de configurare a unei biblioteci.

![transportul cu autobuzul](../../../../../translated_images/ro/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: Cum își mută America persoanele fără adăpost”, publicat de [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizări de Nadieh Bremer și Shirley Wu

Această lecție nu permite aprofundarea predării acestor biblioteci puternice de vizualizare, însă puteți încerca D3 într-o aplicație Vue.js, folosind o bibliotecă pentru a afișa o vizualizare a cărții „Legături primejdioase” sub forma unei rețele sociale animate.

> *Les Liaisons Dangereuses* (1782), de Choderlos de Laclos, este un **roman epistolar**: o poveste relatată prin scrisori. Printre personaje se numără vicontele de Valmont și marchiza de Merteuil. Cartografierea expeditorilor și a destinatarilor vă permite să explorați cine comunică cu cine, fără a trata graful ca pe o reprezentare completă a poveștii.

Veți finaliza o aplicație web folosind [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 și versiunea de compatibilitate Vue. Un **nod** reprezintă un personaj; o **legătură**, sau muchie reprezintă o scrisoare. O simulare de forțe deplasează nodurile pentru a crea o structură lizibilă. Tragerea nodurilor le schimbă pozițiile, nu datele corespondenței. Distanțele sunt alegeri de aranjare, nu măsurători ale prieteniei sau importanței.

Componenta de graf mai veche este păstrată pentru acest exercițiu și nu este prezentată ca o implementare nativă pentru Vue 3. Folosiți dependențele incluse în proiect, în loc să le înlocuiți cu versiuni dintr-un tutorial extern. Vizualizarea animată nu oferă o alternativă accesibilă completă: atunci când o adaptați pentru alte persoane, includeți un tabel expeditor–destinatar și un rezumat textual.

![legături](../../../../../translated_images/ro/liaisons.90ce7360bcf84765.webp)

## Proiect: creați o diagramă pentru a afișa o rețea folosind D3.js

> Această variantă în R folosește același [proiect de pornire](../../13-meaningful-visualizations/starter/README.md) și aceeași [soluție](../../13-meaningful-visualizations/solution/README.md) ca varianta în Python; nu există aplicații web locale separate.

1. Urmați instrucțiunile din fișierul README al proiectului de pornire partajat, indicat mai sus. Asigurați-vă că aveți npm și o versiune acceptată de Node.js înainte de a instala dependențele proiectului.

2. Deschideți `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Dosarul său `assets` conține scrisorile, numerotate și adnotate cu câmpurile „către” și „de la”.

3. Completați `createLinks()` în `components/Nodes.vue` folosind tabelul de căutare de mai jos. Numele trebuie să corespundă exact; ambele seturi de date folosesc în mod consecvent `Cécile Volanges` (inclusiv în cazul scrisorii 1, scrisă inițial `Cécile de Volanges`).

Creați o tabelă de corespondență între numele personajelor și ID-urile nodurilor, apoi adăugați câte o intrare în tabloul `links` pentru fiecare scrisoare. Respingeți numele nerecunoscute, în loc să conectați în tăcere o scrisoare la personajul greșit:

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

Verificați apartenența folosind `Map.has`: ID-ul nodului `0` este valid, dar un nume necunoscut trebuie să genereze o eroare, nu să reutilizeze capetele de legătură ale scrisorii precedente. La reconstruire, înlocuiți tabloul în loc să duplicați muchiile. Consultați [lecția partajată](../../13-meaningful-visualizations/README.md) pentru comanda de testare a regresiei grafului și pentru cele 176 de legături așteptate între 15 noduri.

Rulați `npm run serve` din directorul partajat al proiectului de pornire și inspectați graful. Comparați câteva legături cu înregistrările scrisorilor înainte de a interpreta rețeaua.

## 🚀 Provocare

Explorați internetul în căutarea unor vizualizări înșelătoare. Cum păcălește autorul utilizatorul și este acest lucru intenționat? Încercați să corectați vizualizările pentru a arăta cum ar trebui să arate.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Recapitulare și studiu individual

Iată câteva articole despre vizualizarea înșelătoare a datelor:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explorați aceste vizualizări ale bunurilor și artefactelor istorice:

https://handbook.pubpub.org/

Citiți acest articol despre cum poate animația să vă îmbunătățească vizualizările:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Temă

[Creați-vă propria vizualizare personalizată](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->