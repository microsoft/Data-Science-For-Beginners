# Overenie anglického kurzu

Kurz obsahuje spustiteľné referenčné príklady, zámerne neúplné študentské
cvičenia a aktivity vyžadujúce prehliadač, tabuľkový procesor, R alebo konto Azure.
Vyžadujú rôzne kontroly. Úspešný import Pythonu alebo zostavenie JavaScriptu
nedokazuje, že každá lekcia funguje.

Najprv postupujte podľa [INSTALLATION.md](INSTALLATION.md) . Používajte izolované prostredie Pythonu
a uzamknutý profil závislostí. Lokálny profil je oddelený od profilu SDK
[Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Cloudová časť naďalej pokrýva klasické strojové učenie na tabuľkových dátach v Azure ML Studio
a SDK v2, nejde o migráciu na inú platformu umelej inteligencie.

## Rozsah iba v angličtine

`scripts/english-manifest.json` identifikuje anglickú lekciu a jej zdrojové
materiály. `scripts/python-assets.json` klasifikuje notebooky podľa úlohy a požiadaviek na
spustenie. Zahrňte autorský anglický katalóg kvízov pod
`quiz-app/src/assets/translations/en`; vylúčte všetky neanglické katalógy,
koreňový/vnorený prekladový strom a adresáre `translated_images`.
Vygenerované `artifacts` adresáre sú vylúčené, aby sa výstupy lokálnej validácie
nepočítali ako zdrojové materiály kurzu.

Nevypĺňajte študentské úlohy TODO len preto, aby test prešiel. Neopravujte
zámerne chybný formulár HTML v prípravnej úlohe, akoby išlo o
referenčné riešenie. Neupravujte vygenerované prekladové časti v koreňových súboroch.
Pri pridávaní anglického materiálu aktualizujte jeho inventár a akceptačné kontroly.

## Lokálne ukážky v Pythone

Z koreňového adresára repozitára:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Testy príkladov spúšťajú skripty z koreňového adresára repozitára, z vlastného adresára
aj z nesúvisiaceho adresára; overujú zmysluplné výsledky a šesť skutočných súborov PNG.
Pokryté je aj presmerovanie výstupu v systéme Windows a pracovný postup pre vtáky v
interaktívnom/aj neinteraktívnom režime. Vygenerované súbory zostávajú v dočasnom adresári.

Uzamknutý profil bol vyriešený v systéme Windows/s Pythonom 3.13; závislosti určené iba pre Windows
sú takto označené. CI ho inštaluje do čerstvých prostredí Linux a Windows
pre presnú výučbovú základňu CPython 3.13.5 a aktuálne vydania údržby/3.13
. Staršia základná verzia nie je odporúčaním na bezpečnostné aktualizácie; pozrite si
[INSTALLATION.md](INSTALLATION.md). Zaznamenajte skutočnú verziu interpretera a
výsledok každej úlohy namiesto odhadovania kompatibility na základe iného lokálneho spustenia.
`requirements.in` uvádza priame rozsahy závislostí; správcovia by mali zmeny zámerne vyriešiť
a otestovať, namiesto odomknutia celého prostredia kvôli oprave
jedného balíka. Tento výučbový profil uzamyká pandas 2.3. Samostatná úloha kompatibility pre Linux/CPython 3.13.5
aktualizuje iba pandas na aktuálne vydanie 3.x a spúšťa rovnaké kontroly
bez zmeny výučbového uzamykacieho súboru. Verziu pandas a výsledok tejto úlohy
uvádzajte samostatne.

## Notebooky v čistom jadre

Najprv overte štruktúru a uveďte úlohu každého materiálu:

```console
python scripts/validate_notebooks.py
```

Spustite skontrolované lokálne referenčné notebooky v Pythone:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Použite `--only <path-fragment>` na cielené opätovné spustenie. Spúšťač používa jadro
tohto interpretera, nie ľubovoľné používateľom nainštalované jadro Jupyter. Skopíruje podporné
materiály do dočasného adresára, spúšťa ich z umiestnenia deklarovaného v každom notebooku,
obmedzuje čas vykonávania buniek a zapisuje spustené notebooky spolu s `notebook-results.json`
mimo pracovnej kópie repozitára. Výstupy spustenia nikdy nezapisuje do zdrojových súborov lekcií.

Neočakávané chyby spôsobia zlyhanie spustenia. Zámerná výučbová výnimka v lekcii prípravy
údajov je určená podľa bunky a typu výnimky; nejde o povolenie
ignorovať všetky chyby. Bunky shellu na inštaláciu/sú v ceste lokálneho spúšťania odmietnuté. Pred analýzou nainštalujte závislosti.
prostredie. Pred spustením analýzy nainštalujte závislosti.

Výsledok uveďte ako **úspešné**, **neúspešné**, **blokované**, **zámerné cvičenie**, alebo
**úspešná štrukturálna kontrola** presne. Úspešná štrukturálna kontrola nie je dôkazom vykonania.
Položky cloudových a R notebookov zostávajú v spúšťači Pythonu blokované, kým sa nevykonajú
samostatné kontroly. `--require-all` vracia neúspech, ak je referenčná položka
stále blokovaná; bežný lokálny príkaz zámerne testuje iba
deklarovaný lokálny rozsah.

## Grafy, R, databázy a úlohy

Po spustení notebooku na vykresľovanie skontrolujte grafy, ako aj stav ukončenia:
jednotky, označenia, agregácia, legendy, upozornenia na riedke skupiny a závery musia
zodpovedať údajom. Samotný neprázdny obrázok nedokazuje, že je graf správny.

Postupujte podľa [anglického sprievodcu pre R](3-Data-Visualization/R/README.md) v skutočnom prostredí
R. Výsledky Pythonu a historické obrázky neoverujú kód R. Spustite
príklady bez inštalácie pomocou `Rscript --vanilla`a potom skontrolujte vygenerované grafy.

Overte príklady SQL na nových lokálnych testovacích údajoch a dodanej letiskovej
databáze vrátane očakávaných počtov riadkov pri spájaní. Úlohy v tabuľkovom procesore vyžadujú skutočnú
tabuľkovú aplikáciu alebo kompatibilný výpočtový nástroj; integrita ZIP
nedokazuje správnosť vzorcov ani grafov. Na kontrolu lekcie o vzorcoch
nepovoľujte makrá zošitov. Pri otvorených analytických úlohách sa riaďte rubrikou
jednotlivých úloh, namiesto vyžadovania totožných záverov od študentov.

### Prepočítanie a vykreslenie tabuliek

Opakovateľná kontrola tabuliek vyžaduje nainštalovaný LibreOffice Calc a
nástroje Poppler (`pdftotext` a `pdftoppm`). Používa dočasné kópie
finančného zošita z lekcie 6 a komunikačného zošita z lekcie 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Spúšťač odstráni uložené výsledky vzorcov, požiada Calc o prepočet a skontroluje
výpočty hrubého zisku a priemeru. V samostatných kópiách zmení vstupné
hodnoty, aby overil aktualizáciu vzorcov a radov grafov. Vykreslí tiež
komunikačné grafy do PDF a PNG a skontroluje očakávané označenia grafov.
Výkazy a dočasné zošity sa ukladajú do
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; kontrolné súčty zdrojových zošitov
musia zostať nezmenené.

Chýbajúci výpočtový nástroj vráti návratový kód 2 a označí kontrolu ako **blokovanú**, , nie úspešnú. Úspešné spustenie Calcu bez grafického rozhrania
potvrdzuje kompatibilný výpočet a vykreslenie, nie správanie používateľského rozhrania Microsoft
Excelu. Samostatne zaznamenajte postup v Exceli pri zadávaní vzorcov,
zmene údajov grafu a sledovaní výsledných hodnôt a označení.

### Cosmos DB for NoSQL

Voliteľný profil Cosmos je oddelený od lokálneho prostredia Pythonu:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Tieto jednotkové testy overujú testovacie údaje, obmedzenia koncových bodov, zodpovednosť za upratanie a
spracovanie chýb bez pripojenia k službe. Nedokazujú funkčnosť
emulátora ani konta Azure.

Pre existujúci lokálny emulátor nastavte `COSMOS_KEY` súkromne a v prípade potreby dôverujte jeho
certifikátu prostredníctvom `COSMOS_CA_BUNDLE` . Nevypínajte overovanie TLS
. Predvolený koncový bod je `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Testovanie v živom Azure navyše vyžaduje výslovne schválené vyhradené
`dsbeg-validate-*` konto, `dsbeg-validation-*` databázu a `Persons` a
`Tweets` kontajnery s kľúčom oddielu `/id`. Zriaďte ich prostredníctvom rozhraní API na správu,
používajte minimálne oprávnenia pre rozsah dátovej roviny a nastavte `COSMOS_ENDPOINT`
súkromne na koncový bod HTTPS daného konta. Nižšie uvedené zástupné hodnoty nahraďte
overeným predplatným a databázou používanými na testovanie:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Spúšťač kontroluje šesť osôb, štyri osoby mladšie ako 40 rokov, desať tweetov a šesť
zhôd s Microsoftom citlivých na veľkosť písmen. Pri duplicitnej položke vyžaduje HTTP 409
a pri chybnom dotaze HTTP 400 a overuje, že súbory testovacích údajov
sa nezmenili. Výkazy neobsahujú poverenia ani nespracovaný text chýb poskytovateľa.

Cloudový pomocný nástroj nezriaďuje ani neodstraňuje pripravené konto/a databázu:
oprávnený vlastník skupiny prostriedkov musí tieto testovacie prostriedky odstrániť a overiť
upratanie aj po zlyhaní. Lokálna cesta emulátora odstraňuje iba vlastnú
dočasnú databázu. Chýbajúce závislosti alebo príznaky výslovného povolenia znamenajú **blokované**, , nie
úspešné. Dôkazy zo živého NoSQL SDK nie sú dôkazmi z používateľského rozhrania emulátora.

## Anglické kvízy, web a PDF

Nainštalujte závislosti koreňového projektu a kvízov z príslušných uzamykacích súborov:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Použite anglické validačné príkazy uvedené v koreňovom súbore `package.json` pre
kontrolu katalógu, lokálnych odkazov a prehliadača. Spustite lint a zostavenie lekcie 13/a kontroly správania grafu
v jej adresároch so štartovacím kódom/a riešeniami. Zámerne štartovací projekt pred dokončením cvičenia nemá hrany;
nie je však zámerné, keď referenčné riešenie priradí hranu nesprávnemu znaku.
znaku.

Pri zmenách Markdownu spustite:

```console
npm run test:markdown
npm run validate:markdown
```

Kontrola kvality používa anglický inventár a zahŕňa aj koreňový súbor
`AGENTS.md`. Kontroluje štruktúru nadpisov, označené a uzavreté bloky kódu,
stĺpce tabuliek, medzery potrebné na čitateľné bloky, prázdne odkazy a lokálne
ciele/a kotvy. Vygenerované prekladové bloky sú vylúčené bez posúvania
nahlásených čísel riadkov zdrojového súboru. Stále je potrebná ľudská kontrola
významu vysvetlenia, prístupného opisu grafu alebo vedeckého
tvrdenia; nástroj na lint nedokáže overiť vecnú správnosť.

Úvodná testovacia súprava pre Python spúšťa aj tri skontrolované príklady
v `study_guide.md` samostatne a kontroluje ich výpočty a správanie pri prázdnom vstupe
. Nespúšťa ľubovoľné príkazy shellu skopírované z Markdownu.

Akceptačné testy v prehliadači zahŕňajú prvý a posledný anglický kvíz, neplatné ID,
bodovanie/, dokončenie, priame opätovné načítanie a zdokumentovanú základnú cestu nasadenia. Kontroly webu
zahŕňajú navigáciu a reprezentatívne lokálne obrázky. Zachovajte správanie
neanglických častí bez úpravy ich vygenerovaného obsahu.

Akceptačné testy PDF musia overiť všetkých 20 kapitol, reprezentatívny text a
obrázky aj ciele odkazov, nielen `%PDF-` podpis. Odkazy v distribuovanom
PDF nesmú odhaľovať lokálnu cestu k pracovnej kópii vývojára. Vygenerované PDF a izolované
testovacie zostavenia nie sú zmenami zdrojových súborov; nezaraďujte ich do potvrdení. Existujúci sledovaný
`quiz-app/dist` súbor je zámernou výnimkou: vygenerujte ho znova z finálneho zdrojového kódu
pomocou `npm --prefix quiz-app run build`, nikdy nekopírujte zostavený balík z inej vetvy.

## Kontrola živého Azure Machine Learning

Pred vyžiadaním cloudovej úlohy spustite [offline testy lekcie 19](5-Data-Science-In-Cloud/19-Azure/README.md)
. Vytvárajú skutočné entity SDK bez prístupu k sieti
a overujú schému zdroja, deterministické rozdelenie a obsah požiadavky na skórovanie.
Nedokazujú **však** oprávnenia Azure, trénovanie, registráciu modelu ani inferenciu.

Pri živom akceptačnom teste výslovne vyberte predplatné, pracovný priestor,/skupinu
prostriedkov a oblasť, potom overte oprávnenia, kvótu, dostupnosť SKU a rozpočet.
Použite jedinečný označený testovací beh; minimum tréningových uzlov nula, maximum jeden; obmedzený
počet pokusov AutoML a čas behu; voliteľne krátkodobú autentifikovanú inferenciu cez HTTPS.
Nikdy nepoužívajte koncový bod niekoho iného ani neoslabujte pravidlá organizácie, aby test prešiel.
aby test prešiel.

Zaznamenajte kontrolné súčty zdrojových a odvodených súborov, údaje,/modelu,/verzie prostredia, ID nadradenej/a podradenej
úlohy, konečné metriky vyhodnotenia, tvar odpovede pri skórovaní a očakávané správanie pri chybnom
vstupe. Predikcie nie sú zaručené označenia ani klinické odporúčania. Otestujte
aktuálny postup v Studio samostatne od orchestrácie cez SDK.

Adaptér skórovania lekcie beží v skontrolovanom verzovanom vzdialenom prostredí,
nie v lokálnom prostredí SDK. Overte platné predikcie aj chybnú
požiadavku voči skutočne nasadenému adaptéru. Očakávané odmietnutie je HTTP 400/422,
alebo HTTP 424 s hlavičkou chyby modelu označujúcou 400/alebo 422. Chyba autentifikácie,
výnimka pri parsovaní SDK ani HTTP 404 po odstránení nasadenia nedokazujú, že
vstupný kontrakt funguje. Pred uprataním zachyťte odpoveď a zaznamenajte
presný kontrolný súčet zdrojového kódu skórovania, aby neskoršia lokálna oprava nebola považovaná za úspešný živý test.

Zrušte nedokončené úlohy, odstráňte iba schválené testovacie prostriedky
a overte upratanie. Úložisko, obrazy a protokoly môžu byť naďalej spoplatnené aj po zastavení výpočtových prostriedkov.
Celú skupinu prostriedkov odstráňte iba vtedy, ak bola výslovne vyhradená na tento
beh a jej odstránenie bolo schválené. Cieľ výdavkov nie je vynútený limit fakturácie Azure.
fakturácie Azure.

## Automatizácia pri žiadostiach o začlenenie zmien

Pracovný postup kurikula v angličtine sa spúšťa pri zmenách anglických lekcií, podporných
údajov, príkladov, doručovacieho kódu a vlastných kontrol. Cesty obsahujúce iba preklady sú
vylúčené; autorský anglický katalóg kvízov je výslovne zahrnutý.

Pracovný postup kontroluje Markdown a lokálne odkazy, kvízy, správanie v prehliadači, interakcie
s grafmi, doručovanie PDF, ukážky Pythonu a notebooky v čistom jadre. Samostatné
úlohy testujú R a offline kontrakty Azure SDK. Úloha SDK inštaluje a
kontroluje samostatné profily ML a Cosmos a spúšťa testovacie údaje Cosmos a
testy izolácie bez autentifikácie. Jedna uzamknutá úloha Linux/s Pythonom 3.13
inštaluje skutočný tabuľkový výpočtový nástroj a uchováva dôkazy o prepočítaní a
vykreslení vrátane výkazov z neúspešných behov.

Testy kontraktov pracovného postupu a kontrolný súčet actionlintu overujú samotnú automatizáciu.
Akcie používajú nemenné revízie, checkout neukladá poverenia
a oprávnenia PR sú iba na čítanie. Bežné behy PR nedostávajú poverenia Azure
ani nevytvárajú platené cloudové prostriedky. Živé Azure a autentifikované
postupy v portáli zostávajú samostatne schvaľovanými akceptačnými kontrolami.

## Dôkazy o dokončení

Zaznamenajte verzie interpretera,/Node,/R,/prehliadača a/SDK, presné príkazy, výsledky, zmysluplné
overenia a zostávajúce prekážky v žiadosti o začlenenie zmien alebo validačnom výkaze.
Nezaraďujte poverenia, súkromné adresy URL balíkov, nastavenia špecifické pre predplatné,
šum z vykonaných notebookov ani vygenerované množiny údajov/a modely do potvrdení.

Všetkých 20 lekcií musí mať skontrolovaný výsledok precvičenia a výslovný stav
validácie. Nedostupné kontroly R, tabuľkového procesora, Studio alebo živého cloudu zostávajú viditeľnými
prekážkami pre tvrdenie, že „všetko funguje“, aj keď lokálne CI prejde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->