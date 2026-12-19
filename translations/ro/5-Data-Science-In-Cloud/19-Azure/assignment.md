# Un experiment reproductibil cu Azure ML SDK v2

## Instrucțiuni

Folosiți datele despre insuficiența cardiacă din lecție sau propuneți un alt set de date tabelar cu licență
pentru clasificare, cu o țintă explicită și un moment de predicție. Nu folosiți
dosare medicale private. Pregătiți un dicționar de date, sursa/licența/suma de control,
antrenare/testare

Rulați testele locale pentru schema/payload și construiți o sarcină AutoML cu SDK v2, având
versiuni explicite ale datelor, o metrică de validare și setări cu timp de calcul limitat./explicite ale datelor, o metrică de validare și setări cu timp de calcul limitat.
Explicați cum ați compara rezultatele cu o bază de referință simplă. Nu includeți setul final de testare
în selecția modelului.

Numai cu un spațiu de lucru aprobat, permisiuni, cotă și buget, rulați antrenarea și
înregistrați modelul selectat. Înregistrați sursa/hashurile partițiilor, versiunea datelor, ID-urile joburilor părinte
și copil, versiunea rezolvată a mediului, metrica și versiunea modelului.
Implementarea opțională ca serviciu HTTPS gestionat necesită aprobarea separată a bugetului, verificări valide ale
cererii/și răspunsului, precum și dovezi privind curățarea cu domeniu delimitat. Explicați limitările modelului;
nu pretindeți că este un sistem de predicție clinică sau că etichetele sunt garantate.

Fără acces, trimiteți dovezile locale și marcați fiecare etapă live ca fiind **blocată**.
O temă sinceră realizată offline poate îndeplini criteriile de evaluare; nu reprezintă o acceptare
în cloud. Comparați-vă munca cu [materialul de referință](solution/notebook.ipynb).

## Criterii de evaluare

| Criteriu | Exemplar | Adecvat | Necesită îmbunătățiri |
| --- | --- | --- | --- |
| Date/proiectarea evaluării | Citează licența și suma de control; justifică caracteristicile, momentul predicției, partiția, metrica și baza de referință. | Definește ținta și partiția, menționând unele limitări. | Include scurgeri ale țintei/sau ale informațiilor viitoare ori nu indică proveniența. |
| Reproductibilitate/cu SDK | Folosește SDK v2, versiuni explicite și verificări offline pentru schema/și API care trec; înregistrează proveniența live sau indică clar etapele blocate. | Construiește un job valid și înregistrează majoritatea intrărilor. | Folosește API-uri învechite sau susține că etapele neexecutate au trecut. |
| Interpretare | Explică incertitudinea, dezechilibrul claselor și utilizarea setului de validare, fără a garanta rezultatele. | Prezintă rezultatele și menționează o limitare. | Consideră că metricile de clasare dovedesc validitatea clinică sau cauzalitatea. |
| Cost/și operare | Folosește antrenare de zero minute, căutare limitată, servire opțională și o dovadă a curățării cu domeniu delimitat (sau un plan explicit de curățare neexecutat). | Descrie calculul și curățarea, dar nu menționează costurile reziduale. | Lasă resursele plătite fără o contabilizare a costurilor sau propune ștergerea pe scară largă. |

## Învățare suplimentară opțională

Cursul Microsoft [Inteligență artificială generativă pentru începători](https://github.com/microsoft/generative-ai-for-beginners)
oferă o cale separată pentru crearea de aplicații. Ca exercițiu de lectură fără notare,
comparați întrebările sale de evaluare cu metricile acestei sarcini de clasificare și cu
setul de testare păstrat separat. Nu înlocuiți fluxul de lucru Azure ML SDK v2 și nu implementați
resurse suplimentare pentru această comparație.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->