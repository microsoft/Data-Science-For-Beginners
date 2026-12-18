# Exemple de știința datelor pentru începători

Bun venit în directorul de exemple! Această colecție de exemple simple, cu comentarii clare, este concepută pentru a te ajuta să începi să înveți știința datelor, chiar dacă ești începător complet.

## 📚 Ce vei găsi aici

Fiecare exemplu este autonom și include:

- **Comentarii clare** care explică fiecare pas
- **Cod simplu și ușor de citit** care demonstrează câte un concept pe rând
- **Context din lumea reală** care te ajută să înțelegi când și de ce să folosești aceste tehnici
- **Rezultatul așteptat** ca să știi ce să urmărești

## 🚀 Cum să începi

### Cerințe preliminare

Înainte de a rula aceste exemple, asigură-te că ai:

- Mediul din [Ghidul de instalare](../INSTALLATION.md): CPython 3.13.5 este versiunea de referință reproductibilă pentru predare; sunt acceptate și Python 3.12, precum și versiunile de întreținere 3.13. Citește avertismentul de securitate din ghid înainte de a alege versiunea mai veche exactă.
- O înțelegere de bază a modului de rulare a scripturilor Python

### Instalarea bibliotecilor necesare

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Rulează exemplele

Scripturile localizează seturile de date incluse în raport cu propriile fișiere, așa că funcționează atât din rădăcina depozitului, cât și din `examples`. De exemplu:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Exemplul 05 se oprește după prezentarea întrebărilor. Folosește `--no-pause` pentru o rulare nesupravegheată. Exemplele 04 și 05 scriu patru diagrame cu miere și, respectiv, două diagrame cu păsări; dacă nu folosești `--output-dir`, imaginile vor fi salvate în directorul curent. Nu include în commit diagramele generate. Pe o mașină fără interfață grafică, setează `MPLBACKEND=Agg` în shell înainte de a rula.

Puncte de verificare așteptate: exemplul 01 raportează o medie de **87.60** și cel mai mare scor al Dianei, de **95**; exemplul 02 încarcă **443 de rânduri și 13 coloane**; exemplul 03 identifică **ND** cu **33.120.000 de livre** în 2012. Exemplul 05 identifică lebăda mută drept cea mai grea pasăre și vulturul pleșuv drept pasărea cu cea mai mare anvergură a aripilor din setul de date inclus. Acestea sunt rezultate istorice ale setului de date, nu estimări actuale ale populației sau producției.

Rulează `python -m unittest discover -s scripts -p "test_examples.py"` din rădăcina depozitului pentru a verifica scripturile, directoarele de lucru, ieșirea redirecționată și fișierele PNG generate.

## 📖 Prezentarea exemplelor

### 1. Salut, lume – în stilul științei datelor

**Fișier:** `01_hello_world_data_science.py`

Primul tău program de știința datelor! Învață cum să:

- Încarci un set de date simplu
- Afișezi informații de bază despre datele tale
- Afișezi primul tău rezultat de știința datelor

Perfect pentru începătorii absoluți care vor să vadă în acțiune primul lor program de știința datelor.

---

### 2. Încărcarea și explorarea datelor

**Fișier:** `02_loading_data.py`

Învață noțiunile fundamentale ale lucrului cu date:

- Citește date din fișiere CSV
- Vezi primele câteva rânduri ale setului tău de date
- Obține statistici de bază despre datele tale
- Înțelege tipurile de date

Acesta este adesea primul pas în orice proiect de știința datelor!

---

### 3. Analiză simplă a datelor

**Fișier:** `03_simple_analysis.py`

Efectuează prima ta analiză de date:

- Calculează statistici de bază (media, mediana, modul)
- Găsește valorile maxime și minime
- Numără aparițiile valorilor
- Filtrează datele în funcție de condiții

Vezi cum să răspunzi la întrebări simple despre datele tale.

---

### 4. Noțiuni de bază despre vizualizarea datelor

**Fișier:** `04_basic_visualization.py`

Creează primele tale vizualizări:

- Realizează o diagramă cu bare simplă
- Creează un grafic liniar
- Generează o diagramă circulară
- Salvează vizualizările ca imagini

Învață să comunici vizual rezultatele!

---

### 5. Lucrul cu date reale

**Fișier:** `05_real_world_example.py`

Pune totul cap la cap într-un exemplu complet:

- Încarcă date reale din depozit
- Inspectează datele lipsă și explică alegerile potrivite pentru curățarea datelor
- Efectuează o analiză
- Creează vizualizări relevante
- Trage concluzii

Acest exemplu îți prezintă un flux de lucru complet, de la început până la sfârșit.

---

## 🎯 Cum să folosești aceste exemple

1. **Începe de la început**: Exemplele sunt numerotate în ordinea dificultății. Începe cu `01_hello_world_data_science.py` și continuă în ordine.

2. **Citește comentariile**: Fiecare fișier conține comentarii detaliate care explică ce face codul și de ce. Citește-le cu atenție!

3. **Experimentează**: Încearcă să modifici codul. Ce se întâmplă dacă schimbi o valoare? Strică lucrurile și repară-le – așa înveți!

4. **Rulează codul**: Execută fiecare exemplu și observă rezultatul. Compară-l cu ceea ce te așteptai să obții.

5. **Dezvoltă exemplul**: După ce înțelegi un exemplu, încearcă să-l extinzi cu propriile idei.

## 💡 Sfaturi pentru începători

- **Nu te grăbi**: Acordă-ți timp să înțelegi fiecare exemplu înainte de a trece la următorul
- **Tastează singur codul**: Nu te limita la copiere și lipire. Tastarea te ajută să înveți și să reții
- **Caută conceptele pe care nu le cunoști**: Dacă întâlnești ceva ce nu înțelegi, caută informații online sau în lecțiile principale
- **Pune întrebări**: Alătură-te [canalului dedicat de Discord](https://aka.ms/foundry/discord) dacă ai nevoie de ajutor
- **Exersează regulat**: Încearcă să scrii puțin cod în fiecare zi, în loc să lucrezi sesiuni lungi o dată pe săptămână

## 🔗 Pașii următori

După ce parcurgi aceste exemple, vei fi pregătit să:

- Parcurgi lecțiile din programa principală
- Încerci temele din fiecare dosar de lecții
- Explorezi notebookurile Jupyter pentru a învăța mai în profunzime
- Creezi propriile proiecte de știința datelor

## 📚 Resurse suplimentare

- [Programa principală](../README.md) - Cursul complet, cu 20 de lecții
- [Pentru profesori](../for-teachers.md) - Cum să folosești această programă la clasă
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Resurse gratuite de învățare online
- [Documentația Python](https://docs.python.org/3/) - Referința oficială Python

## 🤝 Contribuții

Ai găsit o eroare sau ai o idee pentru un exemplu nou? Contribuțiile sunt binevenite! Consultă [Ghidul de contribuții](../CONTRIBUTING.md).

---

**Spor la învățat! 🎉**

Nu uita: fiecare expert a fost cândva începător. Avansează pas cu pas și nu te teme să greșești – greșelile fac parte din procesul de învățare!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->