# Explorarea răspunsurilor

Aceasta este o continuare a [temei](../14-Introduction/assignment.md), în care am aruncat o scurtă privire asupra setului de date. Acum vom analiza datele mai în profunzime.

Din nou, întrebarea la care clientul vrea să afle răspunsul este: **Pasagerii taxiurilor galbene din New York lasă șoferilor bacșișuri mai mari iarna sau vara?**

Echipa ta se află în etapa de [Analiză](README.md) a ciclului de viață al științei datelor, în care ești responsabil(ă) de analiza exploratorie a setului de date. Ți-au fost furnizate un notebook și un set de date care conține 200 de curse cu taxiul din ianuarie și iulie 2019.

## Instrucțiuni

În acest director se află un [notebook](assignment.ipynb) și date de la [Comisia pentru Taxiuri și Limuzine](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Consultă [dicționarul setului de date](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) și [ghidul utilizatorului](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) pentru mai multe informații despre date.


Folosește câteva dintre tehnicile din această lecție pentru a-ți realiza propria analiză exploratorie a datelor în notebook (poți adăuga celule, dacă dorești) și răspunde la următoarele întrebări:

- Ce alți factori din date ar putea influența valoarea bacșișului?
- Ce coloane probabil nu vor fi necesare pentru a răspunde la întrebările clientului?
- Pe baza informațiilor furnizate până acum, par datele să ofere dovezi privind un comportament sezonier în acordarea bacșișurilor?


## Grilă de evaluare

| Criteriu | Excelent | Satisfăcător | Necesită îmbunătățiri |
| --- | --- | --- | --- |
| Analiză reproductibilă | Notebook-ul rulează din acest director; verifică cele 200 de rânduri, datele, valorile lipsă și unitățile și documentează toate filtrele aplicate. | Codul rulează și include rezumate de bază. | Rezultatele nu pot fi reproduse sau filtrele nu sunt explicate. |
| Comparații | Compară ianuarie și iulie folosind rezumate și un grafic etichetat; face distincția între valoarea bacșișului și procentul bacșișului și tratează explicit tarifele zero. | Realizează o comparație etichetată, cu un rezumat adecvat. | Compară valori incompatibile sau nu precizează clar unitățile. |
| Erori sistematice și factori de confuzie | Discută tipul de plată (bacșișurile în numerar nu sunt înregistrate), tarifele/duratele curselor și eșantionul mic, nereprezentativ. | Explică cel puțin un factor de confuzie relevant sau o limitare a eșantionării. | Interpretează corelația ca dovadă că sezonul determină acordarea bacșișurilor. |
| Răspuns | Răspunde la toate cele trei întrebări, prezentând dovezi și incertitudini; este acceptabil să concluzioneze că „dovezile sunt insuficiente”. | Răspunde la întrebări cu câteva dovezi. | Susține fără dovezi o concluzie în favoarea iernii/sau a verii. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->