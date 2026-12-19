# Planiranje i evaluacija eksperimenta klasifikacije s malo koda

## Upute

Upotrijebite skup podataka iz lekcije ili predložite licencirani tablični skup podataka koji ne sadrži privatne podatke.
Opišite ciljnu varijablu, trenutak predviđanja, izvor/licencu, vrste stupaca i curenje
podataka. Pripremite zasebne skupove za treniranje i završno testiranje te obrazložite evaluacijsku
metriku i jednostavnu početnu referentnu vrijednost.

Konfigurirajte (ili, ako nemate pristup, dokumentirajte) ograničeni posao AutoML-a u usluzi Azure ML Studio:
verzionirani podaci, minimalno nula/i maksimalno jedan čvor za treniranje, jedno istodobno ispitivanje te
izričita ograničenja/vremena i broja ispitivanja. Za stvarno pokretanje potrebni su odobreni radni prostor, uloge,
kvota i proračun. Zabilježite stvarne ID-ove podataka,/modela,/okruženja,/posla i metrike samo
ako ste ga pokrenuli; u suprotnom označite te korake kao **blokirane**.

Implementacija putem upravljane HTTPS krajnje točke nije obavezna i zahtijeva zaseban proračun. Ako je provedete,
provjerite oblik odgovora na autentificirani zahtjev/i rukovanje neispravno oblikovanim ulaznim podacima, evaluirajte
završni izdvojeni skup bez ponovnog podešavanja te provjerite je li čišćenje ograničeno na predviđeni opseg. Objasnite zašto
model nije klinički alat. Nemojte tvrditi da je određeni algoritam ili oznaka
zajamčena.

## Rubrika

| Kriterij | Izvrsno | Zadovoljavajuće | Potrebno poboljšati |
| --- | --- | --- | --- |
| Ugovor o podacima | Navodi licencu/i izvor, provjerava shemu i verzije, objašnjava trenutak predviđanja i isključeno curenje podataka. | Definira ciljnu varijablu i provjerava većinu stupaca. | Nedostaje porijeklo podataka ili je uključeno curenje podataka iz budućnosti/u ciljnu varijablu. |
| Eksperiment | Ponovljive i ograničene postavke, obrazložena validacija,/izdvojeni skup za testiranje i početna referentna vrijednost; bilježi dokaze iz stvarnog izvođenja ili izričite zapreke. | Opisuje ključne postavke, ali propušta neka ograničenja ili dokaze. | Upotrebljava nekontrolirane zadane postavke ili izmišlja uspješno izvođenje. |
| Tumačenje | Objašnjava metriku, neuravnoteženost, nesigurnost i neuzročne interpretacije. | Navodi rezultate uz jedno ograničenje. | Smatra da je pobjednik na ljestvici dokaz sigurnosti u stvarnim uvjetima. |
| Operacije | Posluživanje modela nije obavezno i za njega je dobiveno odobrenje; bilježi se čišćenje ograničeno na predviđeni opseg i preostali troškovi ili se iskreno navodi da je planirano, ali nije provedeno. | Uključuje čišćenje, ali zanemaruje neke resurse. | Ostavlja pokrenute resurse bez evidencije ili predlaže široko brisanje. |

## Dodatno učenje (nije obavezno)

Pročitajte Microsoftov materijal [Generativna umjetna inteligencija za početnike](https://github.com/microsoft/generative-ai-for-beginners)
kako biste usporedili generiranje sadržaja s predviđanjem ciljne varijable u tabličnoj klasifikaciji.
Ova zasebna tema ne ocjenjuje se i ne zahtijeva dodatnu implementaciju;
ovaj zadatak usredotočite na klasični Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->