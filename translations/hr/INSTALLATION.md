# Vodič za instalaciju

Ovaj vodič pomoći će vam da postavite svoje okruženje za rad s kurikulumom Data Science for Beginners.

## Sadržaj

- [Preduvjeti](#prerequisites)
- [Mogućnosti brzog početka](#quick-start-options)
- [Lokalna instalacija](#local-installation)
- [Provjera instalacije](#verify-your-installation)

## Preduvjeti

Prije početka trebate imati:

- Osnovno poznavanje naredbenog retka/terminala
- GitHub račun (besplatan)
- Stabilnu internetsku vezu za početno postavljanje

## Mogućnosti brzog početka

### 1. mogućnost: GitHub Codespaces

GitHub Codespaces pruža razvojno računalo u vašem pregledniku. Ovo spremište ne sadrži prilagođenu konfiguraciju Dev Containera, pa otvaranje Codespacea **ne** instalira ovisnosti kolegija.

1. Otvorite [spremište](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknite padajući izbornik **Code** (Kod)
3. Odaberite karticu **Codespaces** (Spaces za kod)
4. Kliknite **Create codespace on main**
5. Pričekajte da se okruženje pokrene, a zatim u njegovu terminalu slijedite korake 3–5 u nastavku.

Provjerite dopuštenu kvotu za Codespaces na svom računu i zaustavite Codespace kad završite. Razvoj u pregledniku praktičan je, no korištenje resursa iznad dopuštene kvote može se naplaćivati.

### 2. mogućnost: lokalni razvoj

Ako želite raditi na vlastitom računalu, slijedite detaljne upute u nastavku.

## Lokalna instalacija

### 1. korak: instalirajte Git

Git je potreban za kloniranje spremišta i praćenje vaših promjena.

**Windows:**

- Preuzmite s web-mjesta [git-scm.com](https://git-scm.com/download/win)
- Pokrenite instalacijski program sa zadanim postavkama

**macOS:**

- Instalirajte putem Homebrewa: `brew install git`
- Ili preuzmite s web-mjesta [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### 2. korak: klonirajte spremište

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3. korak: instalirajte Python i Jupyter

Osnovno okruženje za nastavu koje je moguće reproducirati temelji se na verziji **CPythona 3.13.5**. Profil ovisnosti kolegija
podržava i Python 3.12 te aktualna izdanja održavanja Pythona 3.13;
CI ih provjerava uz točno navedenu osnovnu verziju na Linuxu i Windowsu.

**Sigurnosna napomena:** Verzija 3.13.5 starije je izdanje zakrpe, a ne najnovije sigurnosno
izdanje. Nemojte vraćati postojeće održavano okruženje na stariju verziju samo da biste pratili
lekcije. Za novi svakodnevni rad prednost dajte aktualnoj podržanoj verziji zakrpe za 3.13; upotrijebite
izolirano okruženje 3.13.5 ako želite reproducirati točno ovo osnovno nastavno okruženje.
Na stranici izdanja [3.13.5](https://www.python.org/downloads/release/python-3135/)
dostupni su službeni instalacijski programi.

Nemojte kombinirati ovisnosti kolegija sa starim globalnim okruženjem Pythona.
Lekcije o Azure Machine Learningu imaju zasebno okruženje i kontrolni popis dopuštenja
u [lekciji 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Preuzmite podržani instalacijski program za Python 3.13 s web-mjesta [python.org](https://www.python.org/downloads/), ili upotrijebite gore povezano izdanje osnovne verzije.
2. Tijekom instalacije označite „Add Python to PATH”
3. Provjerite instalaciju:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Ako nije unutar podržanog raspona od 3.12/do 3.13, instalirajte podržani interpreter
prema uputama svoje distribucije ili pomoću odobrenog upravitelja verzija.
Nemojte zamijeniti Python koji dolazi s operacijskim sustavom. Na sustavima macOS/i Linux upotrijebite naredbu
provjerenog interpretera (primjerice `python3.13`) umjesto naredbe `python`
za stvaranje virtualnog okruženja u nastavku.

### 4. korak: postavite Python okruženje

Preporučujemo upotrebu virtualnog okruženja kako bi ovisnosti ostale izolirane.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Naredbeni redak:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Ako vaša organizacija ograničava aktivaciju u PowerShellu, nemojte mijenjati njegova pravila: u naredbama u nastavku upotrijebite `.\venv\Scripts\python.exe` umjesto `python` ove naredbe.

### 5. korak: instalirajte Python pakete

Instalirajte provjereni profil ovisnosti u svoje virtualno okruženje:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` navodi izravne ovisnosti; `requirements.txt` bilježi razriješene verzije. Konfiguraciju paketa svoje organizacije držite izvan ovog spremišta. Nemojte kopirati tokene ni adrese privatnih registara u projektne datoteke. Za R lekcije potrebna je zasebna instalacija R-a i paketi navedeni u njihovu [vodiču za postavljanje](3-Data-Visualization/R/README.md); instalacijom Python paketa ne instalira se R.

### 6. korak: instalirajte Node.js i npm (za aplikaciju kvizova)

Upotrijebite **Node.js 22.24 ili noviju podržanu verziju LTS koja ispunjava zahtjeve svake aplikacije `engines` zahtjev**, te npm. Node je potreban za kviz, web-projekt vizualizacije i izvoz u PDF, ali ne i za uvodne skripte za Python.

**Windows/macOS:**

- Preuzmite s web-mjesta [nodejs.org](https://nodejs.org/) (Preporučuje se verzija LTS)
- Pokrenite instalacijski program

**Linux:**
Slijedite [službene upute za instalaciju Node.jsa](https://nodejs.org/en/download)
za svoju distribuciju ili upotrijebite odobreni upravitelj verzija. Provjerite ispunjava li odabrana
verzija zahtjev projekta; zadani paket distribucije `engines` možda je stariji. Nemojte prosljeđivati neprovjereno preuzimanje privilegiranoj ljusci.
Nemojte cijevno prosljeđivati neprovjereno preuzimanje privilegiranoj ljusci.

```bash
# Verify installation
node --version
npm --version
```

### 7. korak: instalirajte ovisnosti aplikacije kvizova

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8. korak: instalirajte Docsify (neobavezno)

Za lokalno posluživanje dokumentacije:

```bash
npm install -g docsify-cli
```

Lokalno posluživanje nije isto što i rad izvan mreže: resursi CDN-a za Docsify, videozapisi, vanjske poveznice i usluge u oblaku i dalje zahtijevaju pristup mreži.

## Provjera instalacije

### Provjerite Python i Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

U pregledniku bi se trebalo otvoriti sučelje Jupytera. Otvorite datoteku neke lekcije `.ipynb` i odaberite jezgru Pythona iz virtualnog okruženja. Ponovno pokrenite jezgru prije nego što kliknete **Run All**. Slijedite upute lekcije o radnom direktoriju: mnoge bilježnice učitavaju podatke relativno prema vlastitom direktoriju.

U korijenu spremišta provjerite uvodne primjere:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Pogledajte dokument [VALIDATION.md](VALIDATION.md) za granice provjere engleske bilježnice, R-a, weba i oblaka. Uspješna lokalna provjera ne potvrđuje plaćene operacije Azurea.

### Testirajte aplikaciju kvizova

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Otvorite adresu koju je ispisao Vite, obično `http://localhost:5173`. Ako se taj priključak već koristi, Vite može odabrati drugi.

### Testirajte poslužitelj dokumentacije

```bash
# From the root directory of the repository
docsify serve
```

Dokumentacija bi trebala biti dostupna na adresi `http://localhost:3000`.

## Upotreba VS Codea

Instalirajte proširenja Python i Jupyter za VS Code, otvorite spremište i odaberite interpreter unutar `venv`. Možete upotrijebiti iste naredbe kao i za lokalnu instalaciju iznad.

U spremištu nema uključene konfiguracije `.devcontainer` . Ako je odlučite izraditi, instalirajte isti profil ovisnosti i provjerite ga prije nego što ga podijelite s razredom; sama opcija „Reopen in Container” ne predstavlja potpuno postavljanje kolegija.

## Sljedeći koraci

- Istražite [README.md](README.md) za pregled kurikuluma
- Pročitajte [USAGE.md](USAGE.md) za uobičajene tijekove rada i primjere
- Pogledajte [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ako naiđete na probleme
- Pregledajte [CONTRIBUTING.md](CONTRIBUTING.md) ako želite pridonijeti

## Potražite pomoć

Ako naiđete na probleme:

1. Pogledajte vodič [TROUBLESHOOTING.md](TROUBLESHOOTING.md) za rješavanje problema
2. Pretražite postojeće [probleme na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Pridružite se našoj [zajednici na Discordu](https://aka.ms/ds4beginners/discord)
4. Otvorite novi problem s detaljnim opisom poteškoće

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->