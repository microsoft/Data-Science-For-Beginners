# Ověření anglického kurzu

Kurz obsahuje spustitelné referenční příklady, záměrně neúplná studentská
cvičení a aktivity vyžadující prohlížeč, tabulkový procesor, R nebo účet Azure.
Každé z nich vyžaduje jiné ověření. Úspěšný import Pythonu nebo sestavení JavaScriptu
neprokazují, že všechny lekce fungují.

Nejprve postupujte podle [INSTALLATION.md](INSTALLATION.md) . Použijte izolované prostředí Pythonu
a ověřený profil závislostí. Místní profil je oddělený od profilu
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Cloudová část zůstává klasickým strojovým učením nad tabulkovými daty v Azure ML Studio
a SDK v2, nejde o přechod na jinou platformu umělé inteligence.

## Pouze anglický obsah

`scripts/english-manifest.json` označuje anglické lekce a zdroje pro jejich distribuci
. `scripts/python-assets.json` rozděluje zápisníky podle účelu a požadavků
na spuštění. Zahrňte autorský anglický katalog kvízů pod
`quiz-app/src/assets/translations/en`; vylučte všechny neanglické katalogy,
kořenový adresář/vnořený překladový strom a adresáře `translated_images`.
Generované `artifacts` adresáře jsou vyloučeny, aby se výstup místního ověřování
nezapočítával jako zdroj kurikula.

Nevyplňujte studentské úkoly TODO jen proto, abyste dosáhli úspěšného běhu. Neopravujte
záměrně chybový formulář HTML v přípravném zadání, jako by šlo o
referenční řešení. Neupravujte generované překladové části v kořenových souborech.
Při přidání anglického materiálu aktualizujte jeho inventář a akceptační kontroly.

## Místní ukázky Pythonu

Z kořenového adresáře repozitáře:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Testy příkladů spouštějí skripty z kořenového adresáře repozitáře, vlastního adresáře
i nesouvisejícího adresáře; ověřují smysluplné výsledky a šest skutečných souborů PNG.
Pokrývají také přesměrovaný výstup Windows a pracovní postup s ptáky v
interaktivním/i neinteraktivním režimu. Generované soubory zůstávají v dočasném adresáři.

Připnutý profil byl vyřešen v prostředí Windows/a Pythonu 3.13; závislosti specifické pro Windows
jsou takto označené. CI jej instaluje do nových prostředí Linux a Windows
pro přesnou výukovou základní verzi CPythonu 3.13.5 a aktuální vydání/údržbových verzí 3.12 a 3.13
. Starší základní verze není doporučením pro bezpečnostní aktualizace; viz
[INSTALLATION.md](INSTALLATION.md). Zaznamenejte skutečnou verzi interpretu a
výsledek každé úlohy, místo abyste kompatibilitu odvozovali z jiného místního běhu.
`requirements.in` dokumentuje rozsahy přímých závislostí; správci by měli změny promyšleně vyřešit
a otestovat, nikoli zrušit připnutí celého prostředí kvůli opravě
jediného balíčku. Tento výukový profil připíná pandas 2.3. Samostatná úloha kompatibility pro Linux/a CPython 3.13.5
aktualizuje pouze pandas na aktuální vydání řady 3.x a spouští stejné kontroly
beze změny výukového souboru zámku. Skutečnou verzi pandas a výsledek této úlohy
uvádějte samostatně.

## Zápisníky v čistém jádře

Nejprve ověřte strukturu a u každého materiálu uveďte jeho účel:

```console
python scripts/validate_notebooks.py
```

Spusťte prověřené místní referenční zápisníky Pythonu:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Použijte `--only <path-fragment>` pro cílené opakované spuštění. Spouštěč používá jádro tohoto interpretu,
nikoli libovolné jádro Jupyter nainstalované uživatelem. Zkopíruje podpůrné
materiály do dočasného adresáře, spouští z umístění určeného v každém zápisníku,
omezuje dobu běhu buněk a zapisuje spuštěné zápisníky i `notebook-results.json`
mimo pracovní kopii repozitáře. Výstupy spuštění nikdy nezapisuje do zdrojů lekcí.

Neočekávané chyby způsobí neúspěch běhu. Záměrná výuková výjimka v lekci přípravy
dat je určena číslem buňky a typem výjimky; nejde o povolení
všech chyb. Instalační/buňky shellu jsou při místním spouštění
zakázány. Před spuštěním analýzy nainstalujte závislosti.

Přesně uvádějte **úspěšné**, **neúspěšné**, **blokované**, **záměrné cvičení**, nebo
**úspěšné strukturální ověření** . Úspěšné strukturální ověření není důkazem spuštění.
Položky cloudových a R zápisníků zůstávají ve spouštěči Pythonu blokované, dokud neproběhnou
samostatné kontrolní brány. `--require-all` vrací neúspěch, pokud je některá referenční
položka stále blokovaná; obvyklý místní příkaz záměrně testuje pouze svůj
deklarovaný místní rozsah.

## Grafy, R, databáze a zadání

Po spuštění zápisníku pro tvorbu grafů zkontrolujte grafy i stav jeho ukončení:
jednotky, popisky, agregace, legendy, upozornění na řídké skupiny i závěry musí
odpovídat datům. Samotný neprázdný obrázek správnost grafu nepotvrzuje.

Řiďte se [anglickou příručkou k R](3-Data-Visualization/R/README.md) ve skutečném prostředí R
. Výsledky Pythonu a historické obrázky kód R neověřují. Spusťte
příklady bez instalace pomocí `Rscript --vanilla`, poté zkontrolujte vytvořené grafy.

Ověřte příklady SQL s novými místními testovacími daty a dodanou letištní
databází, včetně očekávaných počtů spojených řádků. Cvičení v tabulkovém procesoru vyžadují skutečnou
tabulkovou aplikaci nebo kompatibilní výpočetní modul; integrita ZIP
nepotvrzuje správnost vzorců ani grafů. Kvůli prohlédnutí lekce o vzorcích
nepovolujte makra sešitu. U otevřených analýz se řiďte hodnoticími kritérii
každého zadání, místo abyste vyžadovali totožné závěry studentů.

### Přepočet a vykreslení tabulek

Opakovatelná kontrolní brána tabulek vyžaduje nainstalovaný LibreOffice Calc a
nástroje Poppler (`pdftotext` a `pdftoppm`). Používá dočasné kopie
finančního sešitu z lekce 6 a komunikačního sešitu z lekce 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Spouštěč odstraní uložené výsledky vzorců, požádá Calc o přepočet a zkontroluje
výpočty hrubého zisku a průměru. V samostatných kopiích změní vstupní
hodnoty, aby ověřil aktualizaci vzorců a datových řad grafů. Vykreslí také
komunikační grafy do PDF a PNG a zkontroluje očekávané popisky grafů.
Protokoly a dočasné sešity se ukládají do
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; kontrolní součty zdrojových sešitů
se nesmí změnit.

Chybějící modul vrací ukončovací kód 2 a je **blokovaný,**, nikoli úspěšný. Úspěšné spuštění bez grafického rozhraní v
Calcu potvrzuje kompatibilní výpočty a vykreslení, nikoli chování uživatelského rozhraní Microsoft
Excelu. Samostatně zaznamenejte průchod v Excelu: zadávání vzorců,
změnu dat grafu a pozorování výsledných hodnot a popisků.

### Cosmos DB for NoSQL

Volitelný profil Cosmos je oddělený od místního prostředí Pythonu:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Tyto jednotkové testy kontrolují testovací data, omezení koncových bodů, vlastnictví úklidu a
zpracování chyb bez připojení ke službě. Nepotvrzují, že funguje
emulátor nebo účet Azure.

U existujícího místního emulátoru nastavte `COSMOS_KEY` soukromě a v případě potřeby důvěřujte jeho
certifikátu prostřednictvím `COSMOS_CA_BUNDLE` . Nevypínejte ověřování TLS.
Výchozí koncový bod je `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Testování v ostrém Azure navíc vyžaduje výslovně schválený vyhrazený
`dsbeg-validate-*` účet, `dsbeg-validation-*` databázi a `Persons` a
`Tweets` kontejnery s klíčem oddílu `/id`. Zřiďte je prostřednictvím rozhraní
API pro správu, použijte minimální oprávnění datové roviny s omezeným rozsahem a nastavte `COSMOS_ENDPOINT`
soukromě na koncový bod HTTPS daného účtu. Níže uvedené zástupné hodnoty nahraďte
ověřeným předplatným a databází pro testování:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Spouštěč ověřuje šest osob, čtyři osoby mladší 40 let, deset tweetů a šest
výskytů řetězce Microsoft s rozlišením velikosti písmen. U duplicitní položky
vyžaduje HTTP 409 a u chybného dotazu HTTP 400 a ověřuje, že se soubory
testovacích dat nezměnily. Protokoly neobsahují přihlašovací údaje ani nezpracovaný text chyb poskytovatele.

Pomocný cloudový nástroj nezřizuje ani nemaže připravený účet/ani databázi:
vlastník autorizované skupiny prostředků musí tyto testovací prostředky odstranit a ověřit
úklid, a to i po selhání. Místní cesta emulátoru odstraňuje pouze svou vlastní
dočasnou databázi. Chybějící závislosti nebo příznaky výslovného povolení jsou **blokované,**, nikoli
úspěšné. Důkazy z ostrého NoSQL SDK nejsou důkazy z uživatelského rozhraní emulátoru.

## Anglické kvízy, web a PDF

Nainstalujte závislosti kořenového projektu a kvízů podle příslušných souborů zámku:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Použijte příkazy pro anglické ověření uvedené v kořenovém souboru `package.json` pro
kontroly katalogu, místních odkazů a prohlížeče. Spusťte kontrolu lintování lekce 13,/sestavení a kontroly chování grafu
v jejích adresářích pro úvodní kód/a řešení. Je záměrné, že úvodní kód nemá před dokončením cvičení žádné hrany;
řešení, které přiřadí hranu nesprávné postavě, záměrné není.
cvičení.

U změn Markdownu spusťte:

```console
npm run test:markdown
npm run validate:markdown
```

Kontrola kvality používá anglický inventář a zahrnuje také kořenový soubor
`AGENTS.md`. Kontroluje strukturu nadpisů, označené a uzavřené bloky kódu,
sloupce tabulek, mezery potřebné pro čitelné bloky, prázdné odkazy a místní
cíle/a kotvy. Generované překladové bloky jsou vyloučeny, aniž by se posouvala
nahlášená čísla řádků zdroje. Význam vysvětlení, přístupný popis grafu nebo
vědecké tvrzení je stále nutné posoudit lidsky;
kontrola lintování nemůže potvrdit věcnou správnost.

Úvodní sada testů Pythonu také samostatně spouští tři prověřené příklady
v `study_guide.md` a ověřuje jejich výpočty i chování při prázdném vstupu.
Nespouští libovolné příkazy shellu zkopírované z Markdownu.

Akceptační testy v prohlížeči zahrnují první a poslední anglický kvíz, neplatná ID,
vyhodnocení/dokončení, přímé opětovné načtení a zdokumentovanou základní cestu nasazení. Kontroly webu
zahrnují navigaci a reprezentativní místní obrázky. Zachovejte neanglické
chování, aniž byste upravovali jeho generovaný obsah.

Akceptace PDF musí zkontrolovat všech 20 kapitol, reprezentativní text a
obrázky i cíle odkazů, nikoli pouze `%PDF-` podpis. Odkazy v distribuovaném
PDF nesmějí odhalovat místní cestu vývojářovy pracovní kopie. Vygenerované PDF a izolovaná
testovací sestavení nejsou změnami zdrojového kódu; neodesílejte je do repozitáře. Existující sledovaný
`quiz-app/dist` soubor je záměrnou výjimkou: znovu jej vytvořte z finálního zdroje
pomocí `npm --prefix quiz-app run build`, nikdy nekopírujte balíček z jiné větve.

## Kontrolní brána pro ostré Azure Machine Learning

Před vyžádáním cloudové úlohy spusťte [offline testy lekce 19](5-Data-Science-In-Cloud/19-Azure/README.md)
. Vytvářejí skutečné entity SDK bez přístupu k síti a ověřují schéma zdroje,
deterministické rozdělení a datovou část pro vyhodnocení.
Neprokazují **však** oprávnění Azure, trénování, registraci modelu ani odvozování.

Pro akceptaci v ostrém prostředí výslovně vyberte předplatné, pracovní prostor,/skupinu prostředků
a oblast; poté ověřte oprávnění, kvótu, dostupnost SKU a rozpočet.
Použijte jedinečný označený testovací běh; minimálně nula a maximálně jeden trénovací uzel; omezený počet
pokusů AutoML a dobu běhu; případně krátkodobé ověřené odvozování přes HTTPS.
Nikdy nepoužívejte koncový bod někoho jiného ani neoslabujte zásady organizace, abyste dosáhli
úspěšného testu.

Zaznamenejte kontrolní součty zdrojových a odvozených dat,/modelu,/verze prostředí, nadřazená ID/podřízených
úloh, konečné metriky vyhodnocení, tvar odpovědi při vyhodnocování a očekávané chování při chybném
vstupu. Predikce nejsou zaručené štítky ani klinické doporučení. Otestujte
aktuální postup ve Studiu odděleně od orchestrace SDK.

Adaptér pro vyhodnocování lekce běží v prověřeném, verzovaném vzdáleném prostředí,
nikoli v místním prostředí SDK. Ověřte platné predikce i chybný
požadavek vůči skutečně nasazenému adaptéru. Očekávaným odmítnutím je HTTP 400/422,
nebo HTTP 424 s hlavičkou chyby modelu označující kód 400/nebo 422. Chyba ověřování
ani výjimka při zpracování SDK nebo HTTP 404 po odstranění prostředku nedokazuje, že
vstupní smlouva funguje. Před úklidem zachyťte odpověď a zaznamenejte
přesný kontrolní součet zdroje pro vyhodnocování, aby pozdější místní oprava nebyla mylně považována za úspěch ostrého testu.

Zrušte nedokončené úlohy, odstraňte pouze schválené testovací prostředky
a ověřte jejich odstranění. Úložiště, obrazy a protokoly mohou být zpoplatněny i po zastavení
výpočetních prostředků. Celou skupinu prostředků odstraňte pouze tehdy, pokud byla výslovně vyhrazena pro tento
běh a její odstranění bylo schváleno. Cílová útrata není vynuceným limitem fakturace Azure.
Limit fakturace Azure.

## Automatizace při žádostech o začlenění

Pracovní postup kurikula v angličtině se spouští při změnách anglických lekcí, podpůrných
dat, příkladů, distribučního kódu i vlastních kontrol. Cesty obsahující pouze překlady jsou
vyloučeny, výslovně je však zahrnut autorský anglický katalog kvízů.

Pracovní postup kontroluje Markdown a místní odkazy, kvízy, chování prohlížeče, interakce
s grafy, distribuci PDF, ukázky Pythonu a zápisníky v čistém jádře. Samostatné
úlohy testují R a offline smlouvy Azure SDK. Úloha SDK instaluje a
kontroluje oddělené profily ML a Cosmos a spouští testy testovacích dat Cosmos
a izolace bez ověřování. Jedna uzamčená úloha pro Linux a/Python 3.13
instaluje skutečný tabulkový procesor a uchovává důkazy o přepočtu
a vykreslení, včetně protokolů neúspěšných běhů.

Testy smluv pracovního postupu a actionlint ověřený kontrolním součtem kontrolují samotnou automatizaci.
Akce používají neměnné revize, checkout neuchovává přihlašovací údaje
a oprávnění při žádostech o začlenění jsou pouze pro čtení. Běžné běhy těchto žádostí nezískávají přihlašovací údaje Azure
ani nevytvářejí placené cloudové prostředky. Testy v ostrém Azure a ověřené
průchody portálem zůstávají samostatnými schvalovanými akceptačními branami.

## Důkazy o dokončení

Zaznamenejte verze interpretu,/Node,/R,/prohlížeče a/SDK, přesné příkazy, výsledky, smysluplná
ověření a zbývající překážky v žádosti o začlenění nebo validační zprávě.
Neukládejte přihlašovací údaje, soukromé adresy balíčků, nastavení specifická pro předplatné,
zbytečný výstup spuštěných zápisníků ani generované datové sady/či modely.

Všech 20 lekcí musí mít prověřený výsledek procvičení a výslovně uvedený stav
ověření. Nedostupné kontroly R, tabulek, Studia nebo ostrého cloudu zůstávají zjevnými
překážkami pro tvrzení, že „vše funguje“, i když místní CI projde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->