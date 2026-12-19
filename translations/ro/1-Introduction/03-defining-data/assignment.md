# Clasificarea seturilor de date

## Instrucțiuni

Urmați cerințele din această temă pentru a identifica și clasifica datele folosind câte un exemplu din fiecare dintre următoarele tipuri de date:

**Tipuri de structură**: Structurate, semistructurate sau nestructurate

**Tipuri de valori**: Calitative sau cantitative 

**Tipuri de surse**: Primare sau secundare

Precizați perspectiva din care analizați și câmpurile pe care le clasificați. Justificați fiecare alegere într-o propoziție; sunt binevenite câmpurile mixte și alternativele argumentate. Extensia unui fișier nu determină singură răspunsul.

1. O companie a fost achiziționată și are acum o companie-mamă. Specialiștii în date au primit de la compania-mamă o foaie de calcul cu numerele de telefon ale clienților. 

Tipul de structură:

Tipul de valori: 

Tipul de sursă: 

---

2. Un ceas inteligent a colectat date despre ritmul cardiac al persoanei care îl poartă, iar datele brute sunt în format JSON.

Tipul de structură:

Tipul de valori: 

Tipul de sursă: 

---

3. Un sondaj la locul de muncă privind moralul angajaților, stocat într-un fișier CSV. 

Tipul de structură:

Tipul de valori: 

Tipul de sursă: 

---

4. Astrofizicienii accesează o bază de date cu galaxii, colectată de o sondă spațială. Datele conțin numărul de planete din fiecare galaxie.

Tipul de structură:

Tipul de valori: 

Tipul de sursă: 

---

5. O aplicație de finanțe personale folosește API-uri pentru a se conecta la conturile financiare ale unui utilizator, cu scopul de a-i calcula averea netă. Utilizatorul își poate vedea toate tranzacțiile într-un format cu rânduri și coloane, care arată similar cu o foaie de calcul.

Tipul de structură:

Tipul de valori: 

Tipul de sursă: 

## Grilă de evaluare

Excelent | Satisfăcător | Necesită îmbunătățiri
--- | --- | -- |
Clasifică toate cele cinci situații, explică tipurile de câmpuri și perspectiva analistului și justifică ambiguitățile | Oferă clasificări argumentate și justificări pentru cel puțin trei situații | Oferă etichete fără justificare sau abordează mai puțin de trei situații |

## Argumentare de referință

1. **Numerele de telefon ale clienților**: foaie de calcul structurată; identificatori calitativi; secundare pentru analiștii care le primesc. Operațiile aritmetice cu numerele de telefon nu au sens.
2. **Citirile ceasului**: JSON semistructurat (sau structurat dacă se aplică o schemă fixă); ritm cardiac cantitativ plus marcaje temporale; primare pentru persoana care poartă ceasul și colectează citirile în cadrul acestui studiu, secundare pentru un cercetător care le reutilizează.
3. **Sondajul privind moralul**: CSV structurat; categorii ordinale pentru scalele de evaluare și text liber calitativ. Scorurile necesită o analiză justificată, nu presupunerea că distanțele dintre categorii sunt egale. Primare pentru echipa care desfășoară sondajul; secundare atunci când sunt reutilizate.
4. **Baza de date cu galaxii**: tabel structurat; numărători cantitative plus identificatori categoriali ai galaxiilor; primare pentru studiul misiunii care le-a colectat, secundare pentru alți analiști. Dacă măsurătorile susțin într-adevăr numărul de planete declarat este o chestiune separată, legată de calitatea datelor.
5. **Aplicația financiară**: tabel structurat cu tranzacții, care conține sume cantitative, identificatori calitativi ai conturilor și date temporale. De obicei, secundare pentru analiza aplicației, deoarece banca a colectat tranzacțiile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->