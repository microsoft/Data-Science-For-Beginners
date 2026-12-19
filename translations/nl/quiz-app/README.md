# Quizzen

Deze quizzen zijn de quizzen vóór en na de colleges voor het curriculum data science van https://aka.ms/datascience-beginners

## Een vertaalde quizset toevoegen

Voeg een quizvertaling toe door overeenkomende quizstructuren aan te maken in de `src/assets/translations` mappen. De canonieke quizzen staan in `src/assets/translations/en`. De quizzen zijn onderverdeeld in verschillende groepen. Zorg ervoor dat de nummering overeenkomt met de juiste quizsectie. Er zijn in totaal 40 quizzen in dit curriculum, waarbij de telling begint bij 0.

Bewerk na het aanpassen van de vertalingen het bestand index.js in de vertaalmap om alle bestanden te importeren volgens de conventies in `en`.

Bewerk het `index.js` bestand in `src/assets/translations` om de nieuw vertaalde bestanden te importeren.

Bewerk vervolgens de vervolgkeuzelijst in `App.vue` in deze app om je taal toe te voegen. Laat de gelokaliseerde afkorting overeenkomen met de mapnaam voor je taal.

Bewerk ten slotte alle quizlinks in de vertaalde lessen, als die er zijn, zodat deze lokalisatie als queryparameter is opgenomen: `?loc=fr` bijvoorbeeld.



## Project instellen

Gebruik Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), of 26+ en npm.
De gedeelde leveringscontroles zijn uitgevoerd met Node.js 22.24.0.
Voer deze opdrachten uit vanuit `quiz-app`:

```sh
npm ci
```

### Compileert en voert hot-reload uit voor ontwikkeling

```sh
npm run serve
```

Open het adres dat door Vite wordt weergegeven, meestal `http://localhost:5173`.

### Compileert en verkleint voor productie

```sh
npm run build
```

### Controleert bestanden op lintfouten

```sh
npm run lint
```

Voer voor automatische oplossingen uit `npm run lint -- --fix`.

### Voert regressietests uit

```sh
npm test
npm audit
```

Tests controleren alle 40 Engelse quiz-ID's en antwoordsleutels, en het gedrag van elke vraag bij
foute antwoorden/opnieuw proberen/en voltooiing, herstel van ongeldige ID's, taalkeuze,
hergebruik van routes en basispaden voor implementatie. Vragen gaan verder op basis van de
gegevens van elke quiz, niet van een hardgecodeerd aantal vragen. Na voltooiing worden de antwoordknoppen verborgen.

### Configuratie aanpassen

De app gebruikt Vue 3, Vue Router 4, vue-i18n 11 en Vite. Zie de
[Vite-configuratiereferentie](https://vite.dev/config/). Vue CLI en Babel zijn
niet langer vereist. Quizgegevens blijven in `src/assets/translations`; deze worden weergegeven
als platte tekst en niet gecompileerd als vue-i18n-berichttemplates.

De standaard openbare basis is `/`. Voer voor een implementatie op een subpad
`npm run build -- --base=/quizzes/` (of `npm run serve -- --base=/quizzes/`
uit voor lokale ontwikkeling). De routergeschiedenis en asset-URL's gebruiken dezelfde basis.
Configureer de host om `index.html` te serveren voor geschiedenisroutes zoals `/quiz/0`;
scope die fallback bij een implementatie op een subpad ook tot dat subpad af.
`public/staticwebapp.config.json` levert de Azure Static van de rootimplementatie
Web Apps-geschiedenisfallback; assets zijn uitgesloten, zodat ontbrekende bestanden een 404 retourneren.
Wijzig bij een implementatie op een subpad de hostfallback in `/quizzes/index.html`.
De verouderde `routes.json` configuratie wordt niet gebruikt.
Implementeer `dist`, niet de bronmap. De bijgehouden `dist` bestanden worden opnieuw gegenereerd
met `npm run build`; bouw opnieuw na wijzigingen in afhankelijkheden of bronbestanden.

`?loc=en`, `?loc=es`, en de bestaande gedeeltelijke `?loc=fr` vertaling blijft
ondersteund. Onbekende of herhaalde localeparameters vallen terug op Engels.
Startpagina- en quizlinks behouden de geselecteerde locale.
Ongeldige quiz-ID's tonen een herstellink in plaats van een lege quizkaart.

Vanuit de hoofdmap van de repository, `npm run test:browser` bouwt geïsoleerde productie
kopieën voor `/` en `/quizzes/`, test directe laadacties en herlaadacties in Chromium en
controleert de Docsify-zijbalk en lokale afbeeldingen. Het verwijdert zijn bouwkopieën en
stopt zijn lokale server zelfs bij fouten; het vervangt nooit bijgehouden `dist` bestanden.
Voor het Docsify-gedeelte is toegang nodig tot de vastgezette CDN-assets in `index.html`.

Credits: Dank aan de oorspronkelijke versie van deze quizapp: https://github.com/arpan45/simple-quiz-vue

## Implementeren op Azure

Azure-implementatie is optioneel; voor het curriculum en lokale quizzen is geen
betaalde cloudresource nodig. Bekijk eerst het geselecteerde plan, de machtigingen en kosten.

Volg de huidige [snelstartgids voor Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
om een repository te koppelen die je beheert. Gebruik deze buildinstellingen voor deze app:

| Instelling | Waarde |
| --- | --- |
| App-locatie | `quiz-app` |
| API-locatie | Laat leeg; deze quiz-app heeft geen API |
| Uitvoerlocatie | `dist` |
| Buildopdracht | `npm run build` |

Controleer de workflow die voor je implementatie is gegenereerd in plaats van een oude
workflowsjabloon te kopiëren. Bewaar implementatiegegevens in GitHub Actions-secrets, nooit
in bronbestanden of notebookuitvoer. Gebruik de hierboven beschreven ondersteunde Node.js-versie
en installeer afhankelijkheden met `npm ci`.

De build kopieert `public/staticwebapp.config.json` naar `dist`. Raadpleeg de huidige
[configuratiereferentie](https://learn.microsoft.com/azure/static-web-apps/configuration)
voor de terugvaloptie voor navigatie en implementaties onder een subpad. Open na de implementatie en
herlaad een directe quiz-URL zoals `/quiz/0?loc=en`; controleer of ontbrekende asset-URL's
een 404 retourneren in plaats van het HTML-entrypoint.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->