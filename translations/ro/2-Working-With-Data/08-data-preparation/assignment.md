# Evaluarea datelor dintr-un formular

Un client testează un [formular simplu](../../../../2-Working-With-Data/08-data-preparation/index.html) pentru a colecta câteva date de bază despre baza sa de clienți. V-a prezentat constatările pentru a valida datele colectate. Puteți deschide `index.html` pagina în browser pentru a arunca o privire asupra formularului.

Vi s-a furnizat un [set de date cu înregistrări csv](../../../../data/form.csv) care conține intrări din formular, precum și câteva vizualizări de bază. Clientul a menționat că unele vizualizări par incorecte, dar nu știe sigur cum să le corecteze. Îl puteți explora în [notebookul temei](assignment.ipynb).

## Instrucțiuni

Folosiți tehnicile din această lecție pentru a formula recomandări privind formularul, astfel încât acesta să colecteze informații exacte și consecvente. 

## Grilă de evaluare

Exemplar | Satisfăcător | Necesită îmbunătățiri
--- | --- | -- |
Identifică stările inconsecvente/lunile și problemele de validare a formularului, propune remedieri accesibile, păstrează valorile brute și explică intrările lipsă/sau ambigue | Identifică cel puțin două probleme și sugerează remedieri plauzibile, dar nu oferă dovezi sau nu abordează ambiguitățile | Tratează fiecare variantă ortografică distinctă ca pe o categorie nouă sau șterge în tăcere/valorile presupuse |

## Abordare de referință

HTML-ul este un **exemplu intenționat defectuos**, , nu un formular de producție care să fie implementat. Rulați notebookul temei din acest director folosind mediul Python rădăcină; acesta încarcă 10 rânduri și 3 coloane din `data/form.csv`.

Inspectați valorile `state` și `birth_month` înainte de curățare. Asociați abrevierile verificate și denumirile complete ale statelor unei singure valori canonice, normalizați spațiile albe/majusculele și minusculele și validați lunile folosind o listă cunoscută. Păstrați coloanele brute, marcați valorile nerezolvate și comparați valorile înainte de/după curățare; totalurile categoriilor plus intrările lipsă trebuie să însumeze în continuare toate cele zece rânduri. Nu inventați statul sau luna nașterii unei persoane.

Recomandați etichete explicite pentru câmpuri, formate clare, controale de selecție potrivite, accesibilitate prin tastatură și mesaje de eroare utile. Validarea în browser îmbunătățește feedbackul, dar într-o aplicație reală trebuie repetată pe server. Colectați doar informațiile necesare unui scop declarat. Predați asocierea valorilor, graficele revizuite și trei recomandări justificate privind formularul; nu predați date reale ale clienților.

## Referință pentru provocarea din notebookul principal

Pentru TODO-ul final separat din `notebook.ipynb`, rândul 13 ar trebui să păstreze `customer_id=13` și `purchase_amount=150.00`și să normalizeze numele la `Diana Prince`, să asocieze `U.S.A.` cu `USA`și să marcheze vârsta 250 ca lipsă până la clarificare. Adăugați-l folosind `pd.concat` și marcați ambele potriviri ale numelui normalizat pentru verificare; nu eliminați noua achiziție și nu presupuneți că cele două înregistrări identifică aceeași persoană. Un răspuns complet explică fiecare transformare și păstrează toate cele 13 ID-uri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->