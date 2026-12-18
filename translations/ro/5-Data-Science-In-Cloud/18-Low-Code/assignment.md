# Planificați și evaluați un experiment de clasificare low-code

## Instrucțiuni

Folosiți setul de date al lecției sau propuneți un set de date tabelar licențiat și neprivat.
Descrieți ținta, momentul predicției, sursa/și licența, tipurile de coloane și riscurile de scurgere a datelor
. Pregătiți seturi separate pentru antrenare și testare finală și justificați o
metrică de evaluare și un model de referință simplu.

Configurați (sau, dacă nu aveți acces, documentați) o lucrare AutoML cu limite definite în Azure ML Studio:
date cu versiuni, un număr minim de noduri de antrenare de zero,/un număr maxim de noduri de antrenare, un singur test concomitent și
limite explicite de timp/și de teste. Executarea efectivă necesită un spațiu de lucru aprobat, roluri,
cota și bugetul. Înregistrați datele efective,/modelul,/mediul,/ID-urile lucrărilor și valorile metricilor numai
dacă ați executat lucrarea; în caz contrar, marcați acești pași drept **blocați**.

Implementarea opțională a unui serviciu HTTPS gestionat necesită un buget separat. Dacă o realizați,
verificați forma răspunsului la/o solicitare autentificată și tratarea intrărilor malformate, evaluați
setul final de validare fără a reajusta modelul și verificați ștergerea limitată la resursele relevante. Explicați de ce
modelul nu este un instrument clinic. Nu afirmați că un anumit algoritm sau o anumită etichetă este
garantată.

## Grilă de evaluare

| Criteriu | Excelent | Satisfăcător | Necesită îmbunătățiri |
| --- | --- | --- | --- |
| Contractul datelor | Citează licența,/sursa, verifică schema și versiunile, explică momentul predicției și scurgerea de date exclusă. | Definește ținta și verifică majoritatea coloanelor. | Nu precizează proveniența sau include scurgerea/țintei din viitor. |
| Experiment | Setări reproductibile și cu limite, validare justificată,/set de testare și model de referință; înregistrează dovezi ale execuției sau obstacolele explicite. | Descrie setările de bază, dar omite unele limite sau dovezi. | Folosește setări implicite necontrolate sau inventează o execuție reușită. |
| Interpretare | Explică metrica, dezechilibrul, incertitudinea și explicațiile noncauzale. | Prezintă rezultatele și o limitare. | Consideră că un rezultat câștigător în clasament dovedește siguranța în lumea reală. |
| Operațiuni | Servirea opțională este autorizată; ștergerea limitată la resursele relevante și costurile reziduale sunt înregistrate sau planificate cu sinceritate, dar neexecutate. | Include ștergerea, dar omite unele resurse. | Lasă resurse active fără a le contabiliza sau propune o ștergere extinsă. |

## Învățare suplimentară opțională

Citiți materialul Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
pentru a compara generarea de conținut cu predicția unei ținte de clasificare tabulară.
Acest subiect separat nu este evaluat aici și nu necesită o implementare suplimentară;
concentrați această temă asupra Azure ML Studio clasic.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->