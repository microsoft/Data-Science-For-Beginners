# Primjeri podatkovne znanosti prilagođeni početnicima

Dobro došli u direktorij s primjerima! Ova zbirka jednostavnih, dobro komentiranih primjera osmišljena je kako bi vam pomogla započeti s podatkovnom znanošću, čak i ako ste potpuni početnik.

## 📚 Što ćete ovdje pronaći

Svaki je primjer samostalan i uključuje:

- **Jasne komentare** koji objašnjavaju svaki korak
- **Jednostavan, čitljiv kod** koji prikazuje jedan koncept odjednom
- **Kontekst iz stvarnog svijeta** koji će vam pomoći razumjeti kada i zašto primijeniti ove tehnike
- **Očekivani izlaz** kako biste znali što očekivati

## 🚀 Prvi koraci

### Preduvjeti

Prije pokretanja ovih primjera provjerite imate li:

- Okruženje iz [Vodiča za instalaciju](../INSTALLATION.md): CPython 3.13.5 preporučena je osnovna verzija za pouzdano izvođenje primjera, a podržani su i Python 3.12 te održavane zakrpne verzije 3.13. Prije odabira starije točne zakrpne verzije pročitajte sigurnosnu napomenu u vodiču.
- Osnovno razumijevanje pokretanja Python skripti

### Instaliranje potrebnih biblioteka

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Pokretanje primjera

Skripte pronalaze priložene skupove podataka u odnosu na vlastite datoteke, pa rade iz korijena repozitorija, kao i iz `examples`. Na primjer:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Primjer 05 pauzira nakon što postavi pitanja. Upotrijebite `--no-pause` za pokretanje bez nadzora. Primjeri 04 i 05 redom izrađuju četiri grafikona s medom i dva grafikona s pticama; bez `--output-dir`, slike se spremaju u trenutačni direktorij. Nemojte predavati generirane grafikone. Na računalu bez grafičkog sučelja postavite `MPLBACKEND=Agg` u ljusci prije pokretanja.

Očekivani kontrolni rezultati: primjer 01 prikazuje prosjek od **87.60** i Dianin najbolji rezultat od **95**; primjer 02 učitava **443 retka i 13 stupaca**; primjer 03 prepoznaje **ND** s **33.120.000 funti** u 2012. godini. Primjer 05 prepoznaje labuda grbca kao najtežu pticu, a ćelavog orla kao pticu s najvećim rasponom krila u priloženim podacima. To su povijesni rezultati skupa podataka, a ne trenutačne procjene populacije ili proizvodnje.

Pokrenite `python -m unittest discover -s scripts -p "test_examples.py"` iz korijena repozitorija kako biste provjerili skripte, radne direktorije, preusmjereni izlaz i generirane PNG datoteke.

## 📖 Pregled primjera

### 1. Pozdrav svijetu – u stilu podatkovne znanosti

**Datoteka:** `01_hello_world_data_science.py`

Vaš prvi program podatkovne znanosti! Naučite kako:

- Učitati jednostavan skup podataka
- Prikazati osnovne informacije o svojim podacima
- Ispisati svoj prvi izlaz podatkovne znanosti

Savršeno za potpune početnike koji žele vidjeti svoj prvi program podatkovne znanosti na djelu.

---

### 2. Učitavanje i istraživanje podataka

**Datoteka:** `02_loading_data.py`

Naučite osnove rada s podacima:

- Čitati podatke iz CSV datoteka
- Pregledati prvih nekoliko redaka skupa podataka
- Dobiti osnovne statističke podatke o svojim podacima
- Razumjeti vrste podataka

To je često prvi korak u svakom projektu podatkovne znanosti!

---

### 3. Jednostavna analiza podataka

**Datoteka:** `03_simple_analysis.py`

Provedite svoju prvu analizu podataka:

- Izračunati osnovne statističke vrijednosti (aritmetička sredina, medijan, mod)
- Pronaći najveće i najmanje vrijednosti
- Prebrojiti pojavljivanja vrijednosti
- Filtrirati podatke prema uvjetima

Pogledajte kako odgovoriti na jednostavna pitanja o svojim podacima.

---

### 4. Osnove vizualizacije podataka

**Datoteka:** `04_basic_visualization.py`

Izradite svoje prve vizualizacije:

- Napraviti jednostavan stupčasti grafikon
- Izraditi linijski grafikon
- Izraditi kružni grafikon
- Spremiti vizualizacije kao slike

Naučite vizualno prenijeti svoje zaključke!

---

### 5. Rad sa stvarnim podacima

**Datoteka:** `05_real_world_example.py`

Objedinite sve u cjelovitom primjeru:

- Učitati stvarne podatke iz repozitorija
- Pregledati nedostajuće podatke i objasniti prikladne načine čišćenja
- Provesti analizu
- Izraditi smislene vizualizacije
- Donijeti zaključke

Ovaj primjer prikazuje cjelovit tijek rada, od početka do kraja.

---

## 🎯 Kako se koristiti ovim primjerima

1. **Počnite od početka**: Primjeri su numerirani prema težini. Počnite s `01_hello_world_data_science.py` i nastavite redom.

2. **Pročitajte komentare**: Svaka datoteka sadrži detaljne komentare koji objašnjavaju što kod radi i zašto. Pažljivo ih pročitajte!

3. **Eksperimentirajte**: Pokušajte izmijeniti kod. Što se dogodi ako promijenite neku vrijednost? Pokvarite stvari pa ih popravite – tako se uči!

4. **Pokrenite kod**: Pokrenite svaki primjer i promotrite izlaz. Usporedite ga s onim što ste očekivali.

5. **Nadogradite primjer**: Kad razumijete neki primjer, pokušajte ga proširiti vlastitim idejama.

## 💡 Savjeti za početnike

- **Nemojte žuriti**: Odvojite vrijeme da razumijete svaki primjer prije nego što prijeđete na sljedeći
- **Sami upišite kod**: Nemojte samo kopirati i lijepiti. Tipkanje vam pomaže da naučite i zapamtite
- **Potražite objašnjenja nepoznatih pojmova**: Ako naiđete na nešto što ne razumijete, potražite objašnjenje na internetu ili u glavnim lekcijama
- **Postavljajte pitanja**: Pridružite se [namjenskom kanalu na Discordu](https://aka.ms/foundry/discord) ako vam treba pomoć
- **Redovito vježbajte**: Pokušajte svaki dan malo programirati umjesto da jednom tjedno radite dugo

## 🔗 Sljedeći koraci

Kad završite ove primjere, spremni ste za:

- Obradu glavnih lekcija kurikuluma
- Rješavanje zadataka u mapi svake lekcije
- Istraživanje Jupyterovih bilježnica za detaljnije učenje
- Izradu vlastitih projekata podatkovne znanosti

## 📚 Dodatni resursi

- [Glavni kurikulum](../README.md) - Cijeli tečaj od 20 lekcija
- [Za nastavnike](../for-teachers.md) - Korištenje ovog kurikuluma u nastavi
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Besplatni mrežni obrazovni resursi
- [Pythonova dokumentacija](https://docs.python.org/3/) - Službena referentna dokumentacija za Python

## 🤝 Doprinos

Pronašli ste pogrešku ili imate ideju za novi primjer? Dobrodošli su vaši doprinosi! Pogledajte naš [Vodič za doprinos](../CONTRIBUTING.md).

---

**Sretno u učenju! 🎉**

Zapamtite: svaki je stručnjak nekoć bio početnik. Napredujte korak po korak i ne bojte se pogrešaka – one su dio procesa učenja.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->