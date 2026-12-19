# Nybegynnervennlige eksempler på datavitenskap

Velkommen til eksempelkatalogen! Denne samlingen med enkle, godt kommenterte eksempler er laget for å hjelpe deg i gang med datavitenskap, selv om du er helt nybegynner.

## 📚 Dette finner du her

Hvert eksempel er selvstendig og inneholder:

- **Tydelige kommentarer** som forklarer hvert trinn
- **Enkel, lettlest kode** som viser ett konsept om gangen
- **Eksempler fra virkeligheten** som hjelper deg å forstå når og hvorfor du bør bruke disse teknikkene
- **Forventet resultat** så du vet hva du skal se etter

## 🚀 Kom i gang

### Forutsetninger

Før du kjører disse eksemplene, må du sørge for at du har:

- Miljøet fra [installasjonsveiledningen](../INSTALLATION.md): CPython 3.13.5 er den reproduserbare versjonen som brukes i undervisningen. Python 3.12 og vedlikeholdte 3.13-oppdateringer støttes også. Les sikkerhetsforbeholdet i veiledningen før du velger den eldre, spesifikke oppdateringsversjonen.
- Grunnleggende forståelse av hvordan du kjører Python-skript

### Installere nødvendige biblioteker

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Kjør eksemplene

Skriptene finner de medfølgende datasettene i forhold til sine egne filer, slik at de fungerer både fra rotkatalogen i repositoriet og fra `examples`. For eksempel:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Eksempel 05 settes på pause etter at spørsmålene er introdusert. Bruk `--no-pause` for å kjøre uten tilsyn. Eksempel 04 og 05 skriver henholdsvis fire honningdiagrammer og to fuglediagrammer; uten `--output-dir`lagres bildene i gjeldende katalog. Ikke legg til genererte diagrammer i repositoriet. På en maskin uten grafisk grensesnitt setter du `MPLBACKEND=Agg` i skallet før du kjører eksemplet.

Forventede kontrollpunkter: eksempel 01 viser et gjennomsnitt på **87.60** og Dianas høyeste poengsum på **95**; eksempel 02 laster inn **443 rader og 13 kolonner**; eksempel 03 finner **ND** med **33 120 000 pund** i 2012. Eksempel 05 identifiserer knoppsvane som den tyngste fuglen og havørn som fuglen med størst vingespenn i de medfølgende dataene. Dette er historiske resultater fra datasettet, ikke nåværende anslag over bestander eller produksjon.

Kjør `python -m unittest discover -s scripts -p "test_examples.py"` fra rotkatalogen i repositoriet for å kontrollere skriptene, arbeidskatalogene, omdirigert utdata og genererte PNG-filer.

## 📖 Oversikt over eksemplene

### 1. Hello World – datavitenskapelig stil

**Fil:** `01_hello_world_data_science.py`

Ditt første datavitenskapelige program! Lær hvordan du:

- Laster inn et enkelt datasett
- Viser grunnleggende informasjon om dataene dine
- Skriver ut ditt første datavitenskapelige resultat

Perfekt for nybegynnere som vil se sitt første datavitenskapelige program i bruk.

---

### 2. Laste inn og utforske data

**Fil:** `02_loading_data.py`

Lær det grunnleggende om å arbeide med data:

- Lese data fra CSV-filer
- Vise de første radene i datasettet ditt
- Hente grunnleggende statistikk om dataene dine
- Forstå datatyper

Dette er ofte det første trinnet i ethvert datavitenskapelig prosjekt!

---

### 3. Enkel dataanalyse

**Fil:** `03_simple_analysis.py`

Utfør din første dataanalyse:

- Beregn grunnleggende statistikk (gjennomsnitt, median, typetall)
- Finn maksimums- og minimumsverdier
- Tell forekomster av verdier
- Filtrer data basert på betingelser

Se hvordan du kan finne svar på enkle spørsmål om dataene dine.

---

### 4. Grunnleggende datavisualisering

**Fil:** `04_basic_visualization.py`

Lag dine første visualiseringer:

- Lag et enkelt stolpediagram
- Lag et linjediagram
- Lag et sektordiagram
- Lagre visualiseringene dine som bilder

Lær å formidle funnene dine visuelt!

---

### 5. Arbeide med virkelige data

**Fil:** `05_real_world_example.py`

Sett alt sammen i et komplett eksempel:

- Last inn virkelige data fra repositoriet
- Undersøk manglende data og forklar passende valg for datarensing
- Utfør analyser
- Lag meningsfulle visualiseringer
- Trekk konklusjoner

Dette eksemplet viser deg en komplett arbeidsflyt fra start til slutt.

---

## 🎯 Slik bruker du disse eksemplene

1. **Begynn fra starten**: Eksemplene er nummerert etter vanskelighetsgrad. Begynn med `01_hello_world_data_science.py` og jobb deg videre gjennom dem.

2. **Les kommentarene**: Hver fil har detaljerte kommentarer som forklarer hva koden gjør, og hvorfor. Les dem nøye!

3. **Eksperimenter**: Prøv å endre koden. Hva skjer hvis du endrer en verdi? Ødelegg ting og fiks dem – det er slik du lærer!

4. **Kjør koden**: Kjør hvert eksempel og se på resultatet. Sammenlign det med det du forventet.

5. **Bygg videre**: Når du forstår et eksempel, kan du prøve å utvide det med dine egne ideer.

## 💡 Tips til nybegynnere

- **Ikke forhast deg**: Ta deg tid til å forstå hvert eksempel før du går videre til det neste
- **Skriv koden selv**: Ikke bare kopier og lim inn. Når du skriver koden selv, lærer og husker du bedre
- **Slå opp begreper du ikke kjenner**: Hvis du ser noe du ikke forstår, kan du søke etter det på nettet eller i hovedleksjonene
- **Still spørsmål**: Bli med i [den dedikerte Discord-kanalen](https://aka.ms/foundry/discord) hvis du trenger hjelp
- **Øv regelmessig**: Prøv å programmere litt hver dag i stedet for å ha lange økter én gang i uken

## 🔗 Neste steg

Når du har fullført disse eksemplene, er du klar til å:

- Gå gjennom leksjonene i hovedpensumet
- Prøve oppgavene i hver leksjonsmappe
- Utforske Jupyter-notatbøkene for å lære mer i dybden
- Lage dine egne datavitenskapelige prosjekter

## 📚 Flere ressurser

- [Hovedpensum](../README.md) – Det komplette kurset med 20 leksjoner
- [For lærere](../for-teachers.md) – Slik bruker du dette pensumet i klasserommet
- [Microsoft Learn](https://docs.microsoft.com/learn/) – Gratis læringsressurser på nettet
- [Python-dokumentasjon](https://docs.python.org/3/) – Den offisielle Python-referansen

## 🤝 Bidra

Har du funnet en feil eller en idé til et nytt eksempel? Vi tar gjerne imot bidrag! Se [bidragsveiledningen](../CONTRIBUTING.md).

---

**Lykke til med læringen! 🎉**

Husk: Alle eksperter har en gang vært nybegynnere. Ta ett skritt om gangen, og ikke vær redd for å gjøre feil – de er en del av læringsprosessen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->