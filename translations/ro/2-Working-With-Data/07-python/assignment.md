# Temă pentru prelucrarea datelor în Python

În această temă, vă vom cere să dezvoltați codul pe care am început să-l elaborăm în provocările noastre. Tema constă din două părți:

## Modelarea răspândirii COVID-19

 - [ ] Reprezentați grafic raportul de creștere pe patru zile al cazurilor raportate, pentru 5-6 țări și pe intervale de date corespunzătoare; etichetați-l drept indicator aproximativ, nu estimare Rₜ validată
 - [ ] Observați cum se corelează numărul de decese și de vindecări cu numărul cazurilor de infectare.
 - [ ] Comparați curbele decalate ale cazurilor raportate/și deceselor și discutați întârzierile și anomaliile raportării. Explicați de ce curbele agregate nu pot determina durata bolii unei persoane.
 - [ ] Calculați un raport descriptiv între decesele raportate/și cazurile raportate, cu tratarea explicită a valorilor zero/și lipsă. Explicați de ce acesta nu reprezintă rata de fatalitate a infecției și cum îi afectează detectarea incompletă a cazurilor și urmărirea incompletă.

## Analiza articolelor despre COVID-19

- [ ] Construiți o matrice de co-ocurență pentru diferite medicamente și vedeți care medicamente apar frecvent împreună (adică sunt menționate în același rezumat). Puteți modifica codul pentru construirea matricei de co-ocurență a medicamentelor și diagnosticelor.
- [ ] Vizualizați această matrice folosind o hartă termică.
- [ ] Ca obiectiv suplimentar, vizualizați co-ocurența medicamentelor folosind o [diagramă cu corzi](https://en.wikipedia.org/wiki/Chord_diagram). [Această bibliotecă](https://pypi.org/project/chord/) vă poate ajuta să desenați o diagramă cu corzi.
- [ ] Ca un alt obiectiv suplimentar, extrageți dozele diferitelor medicamente (cum ar fi **400 mg** din *luați zilnic 400 mg de clorochină*) folosind expresii regulate și construiți un dataframe care să prezinte diferite doze pentru diferite medicamente. **Notă**: luați în considerare valorile numerice aflate în apropierea textuală a numelui medicamentului.

## Criterii de evaluare

Remarcabil | Satisfăcător | Necesită îmbunătățiri
--- | --- | -- |
Îndeplinește cele patru sarcini privind seriile temporale și analiza co-ocurenței medicamentelor/cu hartă termică, precizează proveniența datelor de intrare și limitările și verifică invariante relevante | Îndeplinește cel puțin patru sarcini de bază, cu grafice lizibile și menționarea unor limitări | Mai puțin de patru sarcini de bază sau concluzii medicale/cauzale care nu sunt susținute de aceste date |

Obiectivele suplimentare sunt opționale și nu sunt necesare pentru nota maximă. Folosiți rezumatele sintetice implicite sau o versiune reală CORD-19 identificată explicit; nu prezentați niciodată rezultate sintetice drept constatări biomedicale.

## Verificări de referință

Pentru medicamente/co-ocurența medicamentelor, formați o matrice binară de prezență `present = df[medications].gt(0).to_numpy(dtype=int)` și calculați `present.T @ present`. Rezultatul este de 11 × 11, simetric, nenegativ, iar diagonala sa este egală cu numărul de rezumate în care este menționat fiecare medicament. Menționările repetate într-un rezumat se numără o singură dată.

Pentru COVID, fiecare agregat la nivel de țară/dată trebuie să fie egal cu suma rândurilor aferente provinciilor sale. Lăsați necompletate ferestrele cu valori lipsă ale raportului de creștere atunci când numitorii sunt zero sau corecțiile raportărilor sunt negative. Precizați datele efective ale instantaneului și distingeți între numărătorile istorice raportate și situația actuală. O explicație clară a incertitudinii este mai importantă decât o curbă care pare netezită vizual.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->