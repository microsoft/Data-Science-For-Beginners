# Profiturile Soda

## Instrucțiuni

Foaia de calcul [Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) nu conține unele calcule. Mai întâi, deschide o copie separată în Excel sau LibreOffice Calc. Scăderea de bază și `AVERAGE` sunt acceptate în ambele programe, deși formatarea poate diferi. Lasă macrocomenzile dezactivate; acest exercițiu nu necesită niciuna.

Sarcina ta este să:

1. Calculezi profiturile brute pentru anii fiscali 2015, 2016, 2017 și 2018
    - Profitul brut = Venituri nete din exploatare - Costul bunurilor vândute
1. Calculezi media tuturor profiturilor brute. Încearcă să faci acest lucru folosind o funcție.
    - Media = Suma profiturilor brute împărțită la numărul de ani fiscali (10)
    - Documentația pentru funcția [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Sursa datelor: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Criterii de evaluare

Excelent | Adecvat | Necesită îmbunătățiri
--- | --- | -- |
Toate cele patru profituri lipsă sunt calculate cu formule, media pe zece ani folosește zece valori numerice ale profiturilor, iar un rezultat este verificat independent | Profiturile și media sunt corecte, dar lipsesc formulele sau o verificare independentă | Lipsesc ani, scăderea este incorectă sau media este calculată pentru intervalul greșit |

## Metoda de referință

Pentru fiecare coloană corespunzătoare unui an fiscal, introdu `=<revenue cell>-<cost cell>` în rândul Profit brut, apoi completează formula pentru cei patru ani lipsă. Folosește `=AVERAGE(<ten gross-profit cells>)` pentru rezumat și verifică dacă intervalul conține zece valori numerice, nu etichete sau celule goale. Selectează o celulă completată pentru a verifica dacă referințele indică **același an**. `SUM` pentru aceste zece profituri, împărțită la 10, ar trebui să coincidă cu `AVERAGE`.

În registrul de calcul inclus, introdu `=I4-I5` în `I6` și completează până la `L6`. Profiturile așteptate (milioane USD) sunt **26,812**, **25,398**, **22,155**, și **20,086**. În `C8`, `=AVERAGE(C6:L6)` dă **25.061,2 milioane USD**. Verifică `=SUM(C6:L6)/10` independent. Aceste valori descriu anii fiscali 2009–2018, nu situația financiară actuală a companiei.

Salvează un registru de calcul completat separat și trimite cele patru profituri, media pe zece ani, referințele formulelor și o captură de ecran sau un export text accesibil. Deschiderea cu succes a containerului ZIP nu validează formulele recalculate.

Pentru verificări repetabile de către responsabilii cu mentenanța, rulează `python 2-Working-With-Data/tests/validate_spreadsheets.py` din directorul rădăcină al depozitului, cu LibreOffice Calc și Poppler (`pdftotext` și `pdftoppm`) instalate. Procesul finalizează și recalculează copii temporare, modifică o valoare a veniturilor pentru a verifica dacă rezultatele dependente se actualizează și verifică separat exemplul de diagramă din lecția 16. Rapoartele și artefactele randate sunt salvate în `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Această verificare Calc fără interfață grafică nu garantează compatibilitatea cu interfața Excel și nu completează registrul de calcul original al cursantului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->