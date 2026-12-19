# Kvizi

Ti kvizi so kvizi pred predavanjem in po njem za učni načrt podatkovne znanosti na https://aka.ms/datascience-beginners

## Dodajanje prevedenega nabora kvizov

Dodajte prevod kviza tako, da ustvarite ustrezne strukture kvizov v `src/assets/translations` mapah. Kanonični kvizi so v `src/assets/translations/en`. Kvizi so razdeljeni v več skupin. Številčenje uskladite z ustreznim sklopom kvizov. V tem učnem načrtu je skupno 40 kvizov, pri čemer se štetje začne z 0.

Po urejanju prevodov uredite datoteko index.js v mapi s prevodi in uvozite vse datoteke po vzoru iz `en`.

Uredite `index.js` datoteko v `src/assets/translations` za uvoz novih prevedenih datotek.

Nato uredite spustni seznam v `App.vue` v tej aplikaciji in dodajte svoj jezik. Lokalizirano kratico uskladite z imenom mape za svoj jezik.

Nazadnje uredite vse povezave do kvizov v prevedenih lekcijah, če obstajajo, tako da kot parameter poizvedbe vključijo to lokalizacijo: `?loc=fr` na primer.



## Nastavitev projekta

Uporabite Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), ali 26+ in npm.
Skupna preverjanja dostave so bila izvedena z Node.js 22.24.0.
Te ukaze zaženite iz `quiz-app`:

```sh
npm ci
```

### Prevede in ponovno naloži ob spremembah za razvoj

```sh
npm run serve
```

Odprite naslov, ki ga izpiše Vite, običajno `http://localhost:5173`.

### Prevede in pomanjša za produkcijo

```sh
npm run build
```

### Preveri datoteke

```sh
npm run lint
```

Za samodejne popravke zaženite `npm run lint -- --fix`.

### Zažene regresijske teste

```sh
npm test
npm audit
```

Preizkusi preverijo vseh 40 angleških ID-jev kviza in ključe odgovorov ter pri vsakem vprašanju preverijo
napačne odgovore,/ponovne poskuse in/vedenje ob dokončanju, obnovitev po neveljavnem ID-ju, izbiro jezika,
Vprašanja napredujejo glede na podatke posameznega kviza, ne pa glede na vnaprej določeno število vprašanj.
Ko je kviz dokončan, so gumbi za odgovore skriti.

### Prilagoditev konfiguracije

Aplikacija uporablja Vue 3, Vue Router 4, vue-i18n 11 in Vite. Oglejte si
[referenco za konfiguracijo Vite](https://vite.dev/config/). Vue CLI in Babel
nista več potrebna. Podatki kvizov so še vedno shranjeni v `src/assets/translations`; prikazani so
kot navadno besedilo in ne kot prevedene predloge sporočil vue-i18n.

Privzeta javna osnovna pot je `/`. Za uvedbo na podpot zaženite
`npm run build -- --base=/quizzes/` (ali `npm run serve -- --base=/quizzes/`
za lokalni razvoj). Zgodovina usmerjevalnika in URL-ji sredstev uporabljajo isto osnovno pot.
Gostitelja nastavite tako, da za `index.html` za zgodovinske poti, kot je `/quiz/0`;
pri uvedbi na podpot omejite to nadomestno stran tudi na podpot.
`public/staticwebapp.config.json` zagotavlja nadomestno stran za zgodovino uvedbe v korenu za Azure Static
Web Apps; sredstva so izključena, zato manjkajoče datoteke vrnejo 404.
Pri uvedbi na podpot spremenite gostiteljsko nadomestno stran v `/quizzes/index.html`.
Zastarela `routes.json` konfiguracija se ne uporablja.
Namestite `dist`, ne izvorne mape. Sledene `dist` datoteke se znova ustvarijo
z `npm run build`; po spremembah odvisnosti ali izvorne kode znova izvedite gradnjo.

`?loc=en`, `?loc=es`in obstoječi delni `?loc=fr` prevodi ostanejo
podprti. Neznani ali ponovljeni parametri jezika se preklopijo na angleščino.
Povezave do domače strani in kvizov ohranijo izbrani jezik.
Pri neveljavnih ID-jih kvizov se namesto prazne kartice kviza prikaže povezava za vrnitev.

Iz korena repozitorija, `npm run test:browser` izdela izolirane produkcijske
kopije za `/` in `/quizzes/`, preizkusi neposredno nalaganje in ponovno nalaganje v Chromiumu, nato
preveri stransko vrstico Docsify in lokalne slike. Odstrani svoje gradbene kopije in
ustavi lokalni strežnik tudi ob napaki; nikoli ne prepiše spremljanih `dist` datotek.
Del Docsify zahteva dostop do pripetih sredstev CDN na `index.html`.

Zahvala: hvala avtorjem izvirne različice te aplikacije za kvize: https://github.com/arpan45/simple-quiz-vue

## Uvajanje v Azure

Uvajanje v Azure ni obvezno; učni načrt in lokalni kvizi ne zahtevajo
plačljivega vira v oblaku. Najprej preglejte izbrani paket, dovoljenja in stroške.

Sledite aktualnemu [vodniku za hiter začetek za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
za povezavo repozitorija, ki ga upravljate. Za to aplikacijo uporabite te nastavitve gradnje:

| Nastavitev | Vrednost |
| --- | --- |
| Lokacija aplikacije | `quiz-app` |
| Lokacija API-ja | Pustite prazno; ta kvizna aplikacija nima API-ja |
| Izhodna lokacija | `dist` |
| Ukaz za gradnjo | `npm run build` |

Preglejte potek dela, ustvarjen za vašo uvedbo, namesto da kopirate staro
predlogo poteka dela. Poverilnice za uvedbo hranite v skrivnostih GitHub Actions, nikoli
v izvornih datotekah ali izhodih zvezkov. Uporabite podprto različico Node.js, opisano
zgoraj, in namestite odvisnosti z `npm ci`.

Gradnja kopira `public/staticwebapp.config.json` v `dist`. Oglejte si aktualno
[referenco konfiguracije](https://learn.microsoft.com/azure/static-web-apps/configuration)
za nadomestno navigacijo in uvedbe v podpoteh. Po uvedbi odprite in
znova naložite neposredni URL kviza, kot je `/quiz/0?loc=en`; preverite, ali URL-ji manjkajočih sredstev
vrnejo 404 namesto vstopne točke HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->