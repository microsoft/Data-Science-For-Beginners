# Begyndervenlige eksempler på datavidenskab

Velkommen til eksempelmappen! Denne samling af enkle, veldokumenterede eksempler er lavet for at hjælpe dig i gang med datavidenskab, også hvis du er helt nybegynder.

## 📚 Det finder du her

Hvert eksempel kan køres for sig selv og indeholder:

- **Tydelige kommentarer** der forklarer hvert trin
- **Enkel, læsevenlig kode** der demonstrerer ét begreb ad gangen
- **Eksempler fra den virkelige verden** der hjælper dig med at forstå, hvornår og hvorfor du skal bruge disse teknikker
- **Forventet output** så du ved, hvad du skal holde øje med

## 🚀 Kom godt i gang

### Forudsætninger

Før du kører disse eksempler, skal du sørge for at have:

- Miljøet fra [installationsvejledningen](../INSTALLATION.md): CPython 3.13.5 er den reproducerbare version, der bruges som undervisningsgrundlag, og Python 3.12 samt vedligeholdte 3.13-patchversioner understøttes også. Læs vejledningens sikkerhedsforbehold, før du vælger den ældre, præcise patchversion.
- Grundlæggende forståelse af, hvordan man kører Python-scripts

### Installation af de nødvendige biblioteker

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Kør eksemplerne

Scriptsene finder de medfølgende datasæt i forhold til deres egne filer, så de fungerer både fra roden af repositoryet og fra `examples`. For eksempel:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Eksempel 05 holder pause efter at have introduceret sine spørgsmål. Brug `--no-pause` til at køre uden brugerinput. Eksempel 04 og 05 skriver henholdsvis fire honningdiagrammer og to fuglediagrammer; uden `--output-dir`gemmes billederne i den aktuelle mappe. Indsend ikke genererede diagrammer. På en maskine uden skærm skal du angive `MPLBACKEND=Agg` i din shell, før du kører eksemplet.

Forventede kontrolresultater: eksempel 01 viser et gennemsnit på **87.60** og Dianas højeste score på **95**; eksempel 02 indlæser **443 rækker og 13 kolonner**; eksempel 03 identificerer **ND** med **33.120.000 pund** i 2012. Eksempel 05 identificerer knopsvanen som den tungeste fugl og havørnen som fuglen med det største vingefang i de medfølgende data. Dette er historiske resultater fra datasættet, ikke aktuelle estimater af bestande eller produktion.

Kør `python -m unittest discover -s scripts -p "test_examples.py"` fra roden af repositoryet for at kontrollere scriptsene, arbejdsmapperne, omdirigeret output og genererede PNG-filer.

## 📖 Oversigt over eksemplerne

### 1. Hej, verden – datavidenskabsversionen

**Fil:** `01_hello_world_data_science.py`

Dit første datavidenskabsprogram! Lær, hvordan du:

- Indlæser et enkelt datasæt
- Viser grundlæggende oplysninger om dine data
- Udskriver dit første datavidenskabsresultat

Perfekt til helt nye begyndere, der gerne vil se deres første datavidenskabsprogram i brug.

---

### 2. Indlæsning og udforskning af data

**Fil:** `02_loading_data.py`

Lær det grundlæggende om at arbejde med data:

- Læs data fra CSV-filer
- Se de første rækker i dit datasæt
- Få grundlæggende statistik om dine data
- Forstå datatyper

Dette er ofte det første trin i ethvert datavidenskabsprojekt!

---

### 3. Enkel dataanalyse

**Fil:** `03_simple_analysis.py`

Udfør din første dataanalyse:

- Beregn grundlæggende statistik (gennemsnit, median, typetal)
- Find de største og mindste værdier
- Tæl forekomster af værdier
- Filtrér data ud fra betingelser

Se, hvordan du besvarer enkle spørgsmål om dine data.

---

### 4. Grundlæggende datavisualisering

**Fil:** `04_basic_visualization.py`

Lav dine første visualiseringer:

- Lav et enkelt søjlediagram
- Lav et linjediagram
- Lav et cirkeldiagram
- Gem dine visualiseringer som billeder

Lær at formidle dine resultater visuelt!

---

### 5. Arbejde med virkelige data

**Fil:** `05_real_world_example.py`

Sæt det hele sammen i et komplet eksempel:

- Indlæs virkelige data fra repositoryet
- Undersøg manglende data, og forklar passende valg af datarensning
- Udfør analyse
- Lav meningsfulde visualiseringer
- Drag konklusioner

Dette eksempel viser dig et komplet arbejdsforløb fra start til slut.

---

## 🎯 Sådan bruger du eksemplerne

1. **Begynd fra starten**: Eksemplerne er nummereret efter sværhedsgrad. Begynd med `01_hello_world_data_science.py` og arbejd dig frem gennem dem.

2. **Læs kommentarerne**: Hver fil har detaljerede kommentarer, der forklarer, hvad koden gør, og hvorfor. Læs dem grundigt!

3. **Eksperimentér**: Prøv at ændre koden. Hvad sker der, hvis du ændrer en værdi? Ødelæg ting, og ret dem igen – sådan lærer du!

4. **Kør koden**: Kør hvert eksempel, og se på outputtet. Sammenlign det med det, du forventede.

5. **Byg videre på det**: Når du har forstået et eksempel, kan du prøve at udvide det med dine egne idéer.

## 💡 Tips til begyndere

- **Tag det roligt**: Tag dig tid til at forstå hvert eksempel, før du går videre til det næste
- **Skriv selv koden**: Du skal ikke bare kopiere og indsætte. Når du skriver koden, lærer og husker du bedre
- **Slå ukendte begreber op**: Hvis du støder på noget, du ikke forstår, kan du søge efter det på nettet eller i hovedlektionerne
- **Stil spørgsmål**: Deltag i [den dedikerede Discord-kanal](https://aka.ms/foundry/discord) hvis du har brug for hjælp
- **Øv dig regelmæssigt**: Prøv at kode lidt hver dag i stedet for at have lange sessioner én gang om ugen

## 🔗 Næste skridt

Når du har gennemført disse eksempler, er du klar til at:

- Gennemgå hovedforløbets lektioner
- Prøve opgaverne i hver lektionsmappe
- Udforske Jupyter-notesbøgerne for at lære mere i dybden
- Oprette dine egne datavidenskabsprojekter

## 📚 Yderligere ressourcer

- [Hovedforløbet](../README.md) - Det komplette kursus på 20 lektioner
- [Til undervisere](../for-teachers.md) - Sådan bruger du dette undervisningsforløb i dit klasseværelse
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Gratis læringsressourcer på nettet
- [Python-dokumentation](https://docs.python.org/3/) - Officiel Python-reference

## 🤝 Bidrag

Har du fundet en fejl eller en idé til et nyt eksempel? Vi tager gerne imod bidrag! Se venligst vores [vejledning til bidrag](../CONTRIBUTING.md).

---

**God fornøjelse med læringen! 🎉**

Husk: Alle eksperter har engang været begyndere. Tag ét skridt ad gangen, og vær ikke bange for at begå fejl – de er en del af læringsprocessen!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->