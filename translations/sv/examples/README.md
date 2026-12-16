# Exempel på datavetenskap för nybörjare

Välkommen till exempelkatalogen! Den här samlingen med enkla, välkommenterade exempel är utformad för att hjälpa dig komma igång med datavetenskap, även om du är helt nybörjare.

## 📚 Det här hittar du här

Varje exempel är fristående och innehåller:

- **Tydliga kommentarer** som förklarar varje steg
- **Enkel och lättläst kod** som visar ett koncept i taget
- **Verklighetsnära sammanhang** som hjälper dig förstå när och varför du ska använda dessa tekniker
- **Förväntat resultat** så att du vet vad du kan förvänta dig

## 🚀 Kom igång

### Förkunskaper

Se till att du har följande innan du kör exemplen:

- Miljön från [installationsguiden](../INSTALLATION.md): CPython 3.13.5 är den reproducerbara versionen som används i undervisningen, och Python 3.12 samt underhållna 3.13-versioner stöds också. Läs säkerhetsförbehållet i guiden innan du väljer den äldre, exakta versionen.
- Grundläggande förståelse för hur man kör Python-skript

### Installera nödvändiga bibliotek

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Kör exemplen

Skripten hittar medföljande datauppsättningar i förhållande till sina egna filer, så de fungerar både från arkivets rotkatalog och från `examples`. Till exempel:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Exempel 05 pausar efter att ha presenterat sina frågor. Använd `--no-pause` för att köra utan tillsyn. Exempel 04 och 05 skriver ut fyra honungsdiagram respektive två fågeldiagram; utan `--output-dir`, sparas bilderna i den aktuella katalogen. Lägg inte in genererade diagram i versionshanteringen. På en dator utan grafiskt gränssnitt anger du `MPLBACKEND=Agg` i ditt skal innan du kör skriptet.

Förväntade kontrollpunkter: exempel 01 visar ett genomsnitt på **87.60** och Dianas högsta poäng på **95**; exempel 02 läser in **443 rader och 13 kolumner**; exempel 03 identifierar **ND** med **33 120 000 pund** år 2012. Exempel 05 identifierar knölsvanen som den tyngsta fågeln och vithövdad havsörn som fågeln med störst vingspann i den medföljande datauppsättningen. Det här är historiska resultat från datauppsättningen, inte aktuella uppskattningar av bestånd eller produktion.

Kör `python -m unittest discover -s scripts -p "test_examples.py"` från arkivets rotkatalog för att kontrollera skripten, arbetskatalogerna, omdirigerad utdata och de genererade PNG-filerna.

## 📖 Översikt över exemplen

### 1. Hej världen – datavetenskaplig stil

**Fil:** `01_hello_world_data_science.py`

Ditt första datavetenskapliga program! Lär dig att:

- Läsa in en enkel datauppsättning
- Visa grundläggande information om dina data
- Skriva ut ditt första datavetenskapliga resultat

Perfekt för dig som är helt nybörjare och vill se sitt första datavetenskapliga program i praktiken.

---

### 2. Läsa in och utforska data

**Fil:** `02_loading_data.py`

Lär dig grunderna i att arbeta med data:

- Läsa data från CSV-filer
- Visa de första raderna i din datauppsättning
- Hämta grundläggande statistik om dina data
- Förstå datatyper

Det här är ofta det första steget i ett datavetenskapligt projekt!

---

### 3. Enkel dataanalys

**Fil:** `03_simple_analysis.py`

Gör din första dataanalys:

- Beräkna grundläggande statistik (medelvärde, median, typvärde)
- Hitta största och minsta värden
- Räkna förekomster av värden
- Filtrera data utifrån villkor

Se hur du besvarar enkla frågor om dina data.

---

### 4. Grunderna i datavisualisering

**Fil:** `04_basic_visualization.py`

Skapa dina första visualiseringar:

- Skapa ett enkelt stapeldiagram
- Skapa ett linjediagram
- Skapa ett cirkeldiagram
- Spara dina visualiseringar som bilder

Lär dig att förmedla dina resultat visuellt!

---

### 5. Arbeta med verkliga data

**Fil:** `05_real_world_example.py`

Knyt ihop allt i ett komplett exempel:

- Läs in verkliga data från arkivet
- Granska saknade data och förklara lämpliga val för datarensning
- Genomför en analys
- Skapa meningsfulla visualiseringar
- Dra slutsatser

Det här exemplet visar ett komplett arbetsflöde från början till slut.

---

## 🎯 Så här använder du exemplen

1. **Börja från början**: Exemplen är numrerade i svårighetsordning. Börja med `01_hello_world_data_science.py` och arbeta dig vidare genom dem.

2. **Läs kommentarerna**: Varje fil har detaljerade kommentarer som förklarar vad koden gör och varför. Läs dem noggrant!

3. **Experimentera**: Prova att ändra koden. Vad händer om du ändrar ett värde? Förstör saker och laga dem – det är så du lär dig!

4. **Kör koden**: Kör varje exempel och observera resultatet. Jämför det med vad du förväntade dig.

5. **Bygg vidare**: När du förstår ett exempel kan du prova att bygga ut det med egna idéer.

## 💡 Tips för nybörjare

- **Ta det lugnt**: Ta dig tid att förstå varje exempel innan du går vidare till nästa
- **Skriv koden själv**: Kopiera och klistra inte bara in. När du skriver själv lär du dig och minns bättre
- **Slå upp begrepp du inte känner till**: Om du stöter på något du inte förstår kan du söka efter det på nätet eller i huvudlektionerna
- **Ställ frågor**: Gå med i [den särskilda Discord-kanalen](https://aka.ms/foundry/discord) om du behöver hjälp
- **Öva regelbundet**: Försök att programmera lite varje dag i stället för att ha långa pass en gång i veckan

## 🔗 Nästa steg

När du har gått igenom de här exemplen är du redo att:

- Arbeta dig igenom huvudkursens lektioner
- Prova uppgifterna i varje lektionsmapp
- Utforska Jupyter-anteckningsböckerna för att lära dig mer på djupet
- Skapa egna datavetenskapliga projekt

## 📚 Ytterligare resurser

- [Huvudkursen](../README.md) – Den kompletta kursen med 20 lektioner
- [För lärare](../for-teachers.md) – Använd den här kursplanen i ditt klassrum
- [Microsoft Learn](https://docs.microsoft.com/learn/) – Kostnadsfria resurser för lärande online
- [Python-dokumentation](https://docs.python.org/3/) – Officiell Python-referens

## 🤝 Bidra

Har du hittat ett fel eller en idé till ett nytt exempel? Vi välkomnar bidrag! Se gärna vår [bidragsguide](../CONTRIBUTING.md).

---

**Lycka till med lärandet! 🎉**

Kom ihåg: Alla experter har en gång varit nybörjare. Ta ett steg i taget och var inte rädd för att göra misstag – de är en del av lärandet!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->