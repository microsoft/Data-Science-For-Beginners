# Afișarea datelor despre aeroporturi

Vi s-a furnizat o [bază de date](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) construită pe [SQLite](https://sqlite.org/index.html) care conține informații despre aeroporturi. Schema este afișată mai jos. Veți folosi extensia [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) în [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) pentru a afișa informații despre aeroporturile din diferite orașe.

## Instrucțiuni

Pentru a începe tema, va trebui să parcurgeți câțiva pași. Va trebui să instalați câteva instrumente și să descărcați baza de date de exemplu.

### Configurați-vă sistemul

Puteți folosi Visual Studio Code și extensia SQLite pentru a interacționa cu baza de date.

1. Accesați [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) și urmați instrucțiunile pentru a instala Visual Studio Code
1. Instalați extensia [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) urmând instrucțiunile de pe pagina Marketplace

### Descărcați și deschideți baza de date

Apoi, veți descărca și deschide baza de date.

1. Descărcați [fișierul bazei de date de pe GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) și salvați-l într-un director
1. Deschideți Visual Studio Code
1. Deschideți baza de date în extensia SQLite selectând **Ctl-Shift-P** (sau **Cmd-Shift-P** pe un Mac) și tastând `SQLite: Open database`
1. Selectați **Alegeți baza de date dintr-un fișier** și deschideți fișierul **airports.db** pe care l-ați descărcat anterior
1. După ce deschideți baza de date (nu veți vedea nicio modificare pe ecran), creați o fereastră nouă de interogare selectând **Ctl-Shift-P** (sau **Cmd-Shift-P** pe un Mac) și tastând `SQLite: New query`

După ce se deschide, noua fereastră de interogare poate fi folosită pentru a executa instrucțiuni SQL asupra bazei de date. Puteți folosi comanda **Ctl-Shift-Q** (sau **Cmd-Shift-Q** pe un Mac) pentru a executa interogări asupra bazei de date.

> [!NOTE] 
> Pentru mai multe informații despre extensia SQLite, consultați [documentația](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schema bazei de date

Schema unei baze de date reprezintă proiectarea și structura tabelelor sale. Baza de date **airports** are două tabele, `cities`, care conține lista orașelor din Regatul Unit și Irlanda, și `airports`, care conține lista tuturor aeroporturilor. Deoarece unele orașe pot avea mai multe aeroporturi, au fost create două tabele pentru a stoca informațiile. În acest exercițiu, veți folosi îmbinări pentru a afișa informații despre diferite orașe.

| Cities           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK către id din **Cities**) |

## Temă

Creați interogări care să returneze următoarele informații:

1. toate numele orașelor din tabelul `Cities` tabel
1. toate orașele din Irlanda din tabelul `Cities` tabel
1. toate numele aeroporturilor, împreună cu orașul și țara acestora
1. toate aeroporturile din Londra, Regatul Unit

## Criterii de evaluare

| Excelent | Satisfăcător | Necesită îmbunătățiri |
| --------- | -------- | ----------------- |
| Patru interogări executabile, doar pentru citire, returnează coloanele solicitate și rândurile corecte; explică aeroporturile fără potrivire | Cel puțin trei interogări funcționează, dar îmbinările sau interpretarea necesită clarificări | Mai puțin de trei interogări corecte sau o îmbinare fără o cheie corespunzătoare |

## Interogări de referință și verificări

Depozitul include deja `airports.db`; nu este necesară nicio descărcare după clonare. Un editor compatibil cu SQLite sau biblioteca standard Python `sqlite3` poate interoga baza de date local. Nu modificați baza de date pentru a face ca numărătorile să corespundă.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Pentru versiunea inclusă, așteptați-vă la **170**, **16**, **180** și **6** rânduri, respectiv. Există 181 de aeroporturi, dar unul nu are un oraș corespunzător; o îmbinare internă îl exclude. Găsiți-l cu o interogare `LEFT JOIN` și `WHERE cities.id IS NULL`. O îmbinare poate, de asemenea, să mărească numărul de rânduri atunci când cheile nu sunt unice, așa că verificați întotdeauna cheile în loc să presupuneți că tabelele au aceeași dimensiune.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->