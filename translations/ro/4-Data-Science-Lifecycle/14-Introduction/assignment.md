# Evaluarea unui set de date

Un client a solicitat ajutorul echipei tale pentru a investiga obiceiurile sezoniere de cheltuire ale clienților taxiurilor din New York City.

Vor să afle: **Pasagerii taxiurilor galbene din New York City lasă șoferilor bacșișuri mai mari iarna sau vara?**

Echipa ta se află în etapa de [Colectare](README.md#capturing) a ciclului de viață al științei datelor și ești responsabil(ă) de gestionarea setului de date. Ți-au fost furnizate un notebook și [date](../../../../data/taxi.csv) de explorat.

În acest director se află un [notebook](notebook.ipynb) care folosește Python pentru a încărca date despre cursele taxiurilor galbene de la [Comisia pentru Taxiuri și Limuzine din NYC](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Poți deschide și fișierul cu datele despre taxiuri într-un editor de text sau într-un program de calcul tabelar, precum Excel.

## Instrucțiuni

- Evaluează dacă datele din acest set de date pot ajuta la răspunsul la întrebare.
- Explorează catalogul [NYC Open Data](https://data.cityofnewyork.us/browse). Identifică un set de date suplimentar care ar putea ajuta la răspunsul la întrebarea clientului.
- Scrie trei întrebări pe care i le-ai adresa clientului pentru a clarifica problema.

Consultă [dicționarul de date](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) și [ghidul utilizatorului](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) pentru mai multe informații.

## Grilă de evaluare

| Criteriu | Exemplar | Satisfăcător | Necesită îmbunătățiri |
| --- | --- | --- | --- |
| Potrivirea datelor | Verifică datele, unitățile, valorile lipsă și eșantionul de 200 de rânduri; diferențiază acest eșantion de toate cursele din NYC. Explică faptul că bacșișurile înregistrate nu includ bacșișurile plătite în numerar. | Verifică datele și coloanele relevante; identifică cel puțin o limitare. | Presupune, fără să verifice, că eșantionul reprezintă toate cursele. |
| Dovezi suplimentare | Citează un set de date suplimentar și explică cheile de asociere, aria de acoperire și modul în care acesta ar ajuta la răspunsul la întrebare. | Identifică un set de date relevant și scopul acestuia. | Nu oferă nicio sursă sau nicio legătură cu întrebarea. |
| Întrebări pentru părțile interesate | Pune trei întrebări distincte despre sensul expresiei „mai mult” (sumă sau procent), populație/, perioadă de timp și decizia urmărită. | Pune trei întrebări relevante, cu unele suprapuneri. | Pune mai puțin de trei întrebări relevante. |
| Concluzie | Argumentează dacă sunt necesare mai multe dovezi, fără a afirma existența unui efect sezonier cauzal. | Formulează o concluzie și menționează o limitare. | Afirmă fără dovezi că un anotimp este câștigător. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->