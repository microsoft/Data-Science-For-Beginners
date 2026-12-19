# Primeri podatkovne znanosti za začetnike

Dobrodošli v imeniku s primeri! Ta zbirka preprostih, dobro komentiranih primerov vam bo pomagala začeti s podatkovno znanostjo, tudi če ste popolni začetnik.

## 📚 Kaj boste našli tukaj

Vsak primer je samostojen in vključuje:

- **Jasne komentarje** ki pojasnjujejo vsak korak
- **Preprosto, berljivo kodo** ki naenkrat predstavi en koncept
- **Povezavo z resničnim svetom** da boste razumeli, kdaj in zakaj uporabiti te tehnike
- **Pričakovani izhod** da boste vedeli, kaj pričakovati

## 🚀 Začetek

### Predpogoji

Preden zaženete te primere, se prepričajte, da imate:

- okolje iz [Vodnika za namestitev](../INSTALLATION.md): CPython 3.13.5 je ponovljiva osnovna različica za učenje, podprti pa sta tudi Python 3.12 in vzdrževane popravne izdaje 3.13. Preden izberete starejšo točno določeno popravljeno izdajo, preberite varnostno opozorilo v vodniku.
- Osnovno znanje o zagonu skriptov Python

### Namestitev zahtevanih knjižnic

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Zaženite primere

Skripti poiščejo priložene nabore podatkov glede na lastno lokacijo, zato delujejo tako iz korenske mape repozitorija kot tudi iz `examples`. Na primer:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Primer 05 se po predstavitvi vprašanj ustavi. Za zagon brez nadzora uporabite `--no-pause` . Primera 04 in 05 ustvarita štiri grafikone o medu oziroma dva grafikona o pticah; če ne uporabite `--output-dir`, se slike shranijo v trenutno mapo. Ustvarjenih grafikonov ne vključujte v objavo. Na računalniku brez grafičnega vmesnika v lupini pred zagonom nastavite `MPLBACKEND=Agg` .

Pričakovani kontrolni rezultati: primer 01 izpiše povprečje **87.60** in Dianin najvišji rezultat **95**; primer 02 naloži **443 vrstic in 13 stolpcev**; primer 03 prepozna **ND** s **33.120.000 funti** leta 2012. Primer 05 v priloženih podatkih prepozna laboda grbca kot najtežjo ptico, beloglavega orla pa kot ptico z največjim razponom kril. To so zgodovinski rezultati nabora podatkov, ne trenutne ocene populacije ali proizvodnje.

Zaženite `python -m unittest discover -s scripts -p "test_examples.py"` iz korenske mape repozitorija, da preverite skripte, delovne mape, preusmerjeni izhod in ustvarjene datoteke PNG.

## 📖 Pregled primerov

### 1. Pozdravljen, svet – v slogu podatkovne znanosti

**Datoteka:** `01_hello_world_data_science.py`

Vaš prvi program za podatkovno znanost! Naučite se:

- naložiti preprost nabor podatkov
- prikazati osnovne informacije o svojih podatkih
- izpisati svoj prvi rezultat podatkovne znanosti

Kot nalašč za popolne začetnike, ki želijo videti svoj prvi program za podatkovno znanost v praksi.

---

### 2. Nalaganje in raziskovanje podatkov

**Datoteka:** `02_loading_data.py`

Naučite se osnov dela s podatki:

- brati podatke iz datotek CSV
- prikazati prvih nekaj vrstic nabora podatkov
- pridobiti osnovne statistične podatke o svojih podatkih
- razumeti podatkovne tipe

To je pogosto prvi korak pri vsakem projektu podatkovne znanosti!

---

### 3. Preprosta analiza podatkov

**Datoteka:** `03_simple_analysis.py`

Opravite svojo prvo analizo podatkov:

- izračunajte osnovne statistične podatke (povprečje, mediano, modus)
- poiščite največje in najmanjše vrednosti
- preštejte pojavitve vrednosti
- filtrirajte podatke glede na pogoje

Oglejte si, kako odgovoriti na preprosta vprašanja o svojih podatkih.

---

### 4. Osnove vizualizacije podatkov

**Datoteka:** `04_basic_visualization.py`

Ustvarite svoje prve vizualizacije:

- izdelajte preprost stolpčni grafikon
- ustvarite črtni grafikon
- ustvarite tortni grafikon
- shranite svoje vizualizacije kot slike

Naučite se vizualno predstaviti svoje ugotovitve!

---

### 5. Delo z resničnimi podatki

**Datoteka:** `05_real_world_example.py`

Združite vse v popoln primer:

- naložite resnične podatke iz repozitorija
- preglejte manjkajoče podatke in pojasnite ustrezne možnosti čiščenja
- opravite analizo
- ustvarite smiselne vizualizacije
- oblikujte sklepe

Ta primer prikazuje celoten potek dela od začetka do konca.

---

## 🎯 Kako uporabljati te primere

1. **Začnite na začetku**: Primeri so oštevilčeni po naraščajoči težavnosti. Začnite z `01_hello_world_data_science.py` in nadaljujte po vrsti.

2. **Preberite komentarje**: Vsaka datoteka vsebuje podrobne komentarje, ki pojasnjujejo, kaj koda počne in zakaj. Natančno jih preberite!

3. **Eksperimentirajte**: Poskusite spremeniti kodo. Kaj se zgodi, če spremenite vrednost? Povzročite napake in jih odpravite – tako se učite!

4. **Zaženite kodo**: Izvedite vsak primer in opazujte izhod. Primerjajte ga s pričakovanim.

5. **Nadgradite primer**: Ko primer razumete, ga poskusite razširiti z lastnimi zamislimi.

## 💡 Nasveti za začetnike

- **Ne hitite**: Vzemite si čas in razumite vsak primer, preden nadaljujete z naslednjim
- **Kodo natipkajte sami**: Ne kopirajte je zgolj z ukazoma kopiraj in prilepi. S tipkanjem se boste učili in si stvari zapomnili
- **Poiščite razlago neznanih konceptov**: Če naletite na nekaj, česar ne razumete, to poiščite na spletu ali v glavnih učnih gradivih
- **Postavljajte vprašanja**: Pridružite se [namenskemu kanalu Discord](https://aka.ms/foundry/discord) če potrebujete pomoč
- **Redno vadite**: Poskusite vsak dan malo programirati, namesto da bi enkrat na teden delali dolgo

## 🔗 Naslednji koraki

Ko končate te primere, ste pripravljeni na:

- predelavo glavnih učnih lekcij
- reševanje nalog v posameznih mapah z lekcijami
- raziskovanje zvezkov Jupyter za poglobljeno učenje
- ustvarjanje lastnih projektov podatkovne znanosti

## 📚 Dodatni viri

- [Glavni učni načrt](../README.md) - Celoten tečaj z 20 lekcijami
- [Za učitelje](../for-teachers.md) - Uporaba tega učnega načrta v učilnici
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Brezplačni spletni učni viri
- [Dokumentacija za Python](https://docs.python.org/3/) - Uradna referenca za Python

## 🤝 Sodelovanje

Ste našli napako ali imate zamisel za nov primer? Veseli bomo vaših prispevkov! Oglejte si naš [Vodnik za prispevanje](../CONTRIBUTING.md).

---

**Želimo vam uspešno učenje! 🎉**

Ne pozabite: vsak strokovnjak je bil nekoč začetnik. Napredujte korak za korakom in ne bojte se napak – so del učnega procesa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->