# Kvizovi

Ovi su kvizovi kvizovi prije i nakon predavanja za nastavni plan i program iz znanosti o podacima na https://aka.ms/datascience-beginners

## Dodavanje prevedenog skupa kvizova

Dodajte prijevod kviza izradom odgovarajućih struktura kviza u `src/assets/translations` mapama. Kanonski kvizovi nalaze se u `src/assets/translations/en`. Kvizovi su podijeljeni u nekoliko skupina. Obavezno uskladite numeraciju s odgovarajućim odjeljkom kviza. U ovom kurikulumu ukupno je 40 kvizova, a brojanje počinje od 0.

Nakon uređivanja prijevoda uredite datoteku index.js u mapi prijevoda kako biste uvezli sve datoteke prema konvencijama u `en`.

Uredite `index.js` datoteku u `src/assets/translations` da biste uvezli nove prevedene datoteke.

Zatim uredite padajući izbornik u `App.vue` u ovoj aplikaciji kako biste dodali svoj jezik. Lokaliziranu kraticu uskladite s nazivom mape za svoj jezik.

Naposljetku uredite sve poveznice na kvizove u prevedenim lekcijama, ako postoje, tako da kao parametar upita uključuju ovu lokalizaciju, primjerice: `?loc=fr`.



## Postavljanje projekta

Upotrijebite Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), ili 26+ i npm.
Zajedničke provjere isporuke izvršene su s Node.js 22.24.0.
Pokrenite ove naredbe iz `quiz-app`:

```sh
npm ci
```

### Kompiliranje i vruće ponovno učitavanje za razvoj

```sh
npm run serve
```

Otvorite adresu koju je ispisao Vite, obično `http://localhost:5173`.

### Kompiliranje i minimiziranje za produkciju

```sh
npm run build
```

### Provjera datoteka

```sh
npm run lint
```

Za automatske popravke pokrenite `npm run lint -- --fix`.

### Pokretanje regresijskih testova

```sh
npm test
npm audit
```

Testovi provjeravaju svih 40 ID-jeva engleskih kvizova i ključeva odgovora, ponašanje svakog pitanja pri
pogrešnom odgovoru/ponovnom pokušaju/dovršetku, oporavak od nevažećih ID-jeva, odabir jezika,
Pitanja se nastavljaju prema podacima svakog kviza, a ne prema unaprijed zadanom broju pitanja.
Po dovršetku se gumbi za odgovore skrivaju.

### Prilagodba konfiguracije

Aplikacija koristi Vue 3, Vue Router 4, vue-i18n 11 i Vite. Pogledajte
[referencu za konfiguraciju Vitea](https://vite.dev/config/). Vue CLI i Babel više
nisu potrebni. Podaci kvizova i dalje se nalaze u `src/assets/translations`; prikazuju se
kao običan tekst, a ne kompiliraju se kao predlošci poruka vue-i18n.

Javni osnovni URL prema zadanim postavkama je `/`. Za implementaciju u podputanju pokrenite
`npm run build -- --base=/quizzes/` (ili `npm run serve -- --base=/quizzes/`
za lokalni razvoj). Povijest usmjeravanja i URL-ovi resursa koriste tu istu osnovnu putanju.
Konfigurirajte poslužitelj tako da poslužuje `index.html` za rute usmjerivača kao što je `/quiz/0`;
za implementaciju u podputanju, ograničite i to rezervno pravilo na podputanju.
`public/staticwebapp.config.json` definira rezervno pravilo za povijesno usmjeravanje korijenske implementacije usluge Azure Static
Web Apps; resursi su izuzeti pa nedostajuće datoteke vraćaju 404.
Za implementaciju u podputanju promijenite rezervno pravilo poslužitelja na `/quizzes/index.html`.
Zastarjela `routes.json` konfiguracija se ne upotrebljava.
Objavite `dist`, a ne izvornu mapu. Datoteke evidentirane u sustavu za nadzor verzija `dist` ponovno se generiraju
pomoću `npm run build`; ponovno ih izgradite nakon promjena ovisnosti ili izvornog koda.

`?loc=en`, `?loc=es`, a postojeći djelomični `?loc=fr` prijevodi ostaju
podržani. Nepoznati ili ponovljeni parametri jezika vraćaju se na engleski.
Poveznice na početnu stranicu i kviz čuvaju odabrani jezik.
Nevažeći ID-jevi kvizova prikazuju poveznicu za oporavak umjesto prazne kartice kviza.

Iz korijena repozitorija, `npm run test:browser` izrađuje izolirane produkcijske
kopije za `/` i `/quizzes/`, testira izravna učitavanja i ponovna učitavanja u Chromiumu, a zatim
provjerava bočnu traku Docsifyja i lokalne slike. Uklanja svoje međuverzije i
zaustavlja lokalni poslužitelj čak i u slučaju neuspjeha; nikad ne zamjenjuje praćene `dist` datoteke.
Dio za Docsify zahtijeva pristup CDN resursima fiksne verzije u `index.html`.

Zahvale: Hvala autorima izvorne verzije ove aplikacije za kvizove: https://github.com/arpan45/simple-quiz-vue

## Implementacija na Azureu

Implementacija na Azureu nije obavezna; kurikulum i lokalni kvizovi ne zahtijevaju
plaćeni resurs u oblaku. Najprije pregledajte odabrani plan, dopuštenja i troškove.

Slijedite trenutačni [vodič za brzi početak za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
kako biste povezali repozitorij kojim upravljate. Za ovu aplikaciju upotrijebite sljedeće postavke izrade:

| Postavka | Vrijednost |
| --- | --- |
| Lokacija aplikacije | `quiz-app` |
| Lokacija API-ja | Ostavite prazno; ova kviz-aplikacija nema API |
| Lokacija izlaza | `dist` |
| Naredba za izgradnju | `npm run build` |

Pregledajte tijek rada generiran za svoju implementaciju, umjesto kopiranja starog
predloška tijeka rada. Čuvajte vjerodajnice za implementaciju u tajnama GitHub Actionsa, nikad
u izvornim datotekama ili izlazima bilježnica. Upotrijebite podržanu verziju Node.js-a koja je opisana
gore i instalirajte ovisnosti pomoću `npm ci`.

Proces izgradnje kopira `public/staticwebapp.config.json` u `dist`. Pogledajte aktualnu
[referencu konfiguracije](https://learn.microsoft.com/azure/static-web-apps/configuration)
za rezervni način navigacije i implementacije na podputanjama. Nakon implementacije otvorite i
ponovno učitajte izravni URL kviza, primjerice `/quiz/0?loc=en`; potvrdite da URL-ovi nedostajućih resursa
vraćaju 404, a ne HTML ulaznu stranicu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->