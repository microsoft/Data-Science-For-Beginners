# Preverjanje angleškega tečaja

Tečaj vključuje izvedljive referenčne primere, namerno nepopolne študentske
vaje in dejavnosti, za katere so potrebni brskalnik, preglednica, R ali račun Azure.
Pri teh je treba opraviti različna preverjanja. Uspešen uvoz Pythona ali gradnja JavaScripta še
ne dokazujeta, da vse lekcije delujejo.

Najprej upoštevajte [INSTALLATION.md](INSTALLATION.md) . Uporabite izolirano okolje Pythona
in preverjeni profil odvisnosti. Lokalni profil je ločen od profila
[SDK-ja Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Oblačni sklop še vedno obravnava klasično strojno učenje s tabelarnimi podatki v Azure ML Studio
in SDK v2, ne pa selitve na drugo platformo umetne inteligence.

## Samo angleška vsebina

`scripts/english-manifest.json` določa angleške lekcije in njihove izvorne
datoteke za dostavo. `scripts/python-assets.json` razvršča zvezke glede na vlogo in zahteve
za izvajanje. Pod katalogom angleških kvizov dodajte avtorsko pripravljeni
`quiz-app/src/assets/translations/en`; izključite vse neangleške kataloge,
korensko/ugnezdeno drevo prevodov in imenike `translated_images`.
Ustvarjeni `artifacts` imeniki so izključeni, zato lokalni validacijski izhod
ne šteje kot učna vsebina.

Ne izpolnjujte študentskih TODO-jev zgolj zato, da bi dosegli uspešen zagon. Namerno
pomanjkljivega obrazca HTML iz pripravljalne naloge ne popravljajte, kot da bi šlo za
referenčno rešitev. Ne spreminjajte ustvarjenih razdelkov s prevodi v korenskih datotekah.
Ob dodajanju angleškega gradiva posodobite njegov popis in preverjanja sprejemljivosti.

## Lokalni primeri Pythona

Iz korenske mape repozitorija:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Testi primerov zaženejo skripte iz korenske mape repozitorija, njihove lastne mape
in nepovezane mape; preverijo smiselne rezultate in šest dejanskih datotek PNG.
Preverijo tudi preusmerjeni izhod v sistemu Windows in delovni tok za ptice v
interaktivnem/in neinteraktivnem načinu. Ustvarjene datoteke ostanejo v začasni mapi.

Zaklenjeni profil je bil razrešen v sistemu Windows/s Pythonom 3.13; odvisnosti, ki so na voljo samo v sistemu Windows,
so ustrezno označene. CI ga namesti v povsem sveža okolja Linux in Windows
za natančno učno osnovo CPython 3.13.5 in trenutne vzdrževalne izdaje/3.13
. Starejša osnovna različica ni priporočilo za varnostne posodobitve; glejte
[INSTALLATION.md](INSTALLATION.md). Zabeležite dejansko različico tolmača in
rezultat vsakega opravila, namesto da bi združljivost sklepali na podlagi drugega lokalnega zagona.
`requirements.in` dokumentira obsege neposrednih odvisnosti; vzdrževalci naj spremembe premišljeno razrešijo
in preizkusijo, namesto da bi za odpravo težave z enim paketom odstranili vse omejitve
različic. Ta učni profil določa pandas 2.3. Ločeno opravilo združljivosti za Linux/s CPython 3.13.5
nadgradi samo pandas na trenutno izdajo 3.x in izvede enaka preverjanja, ne da bi spremenilo
zaklenjene učne odvisnosti. Različico pandas in rezultat tega opravila
poročajte ločeno.

## Zvezki v svežem jedru

Najprej preverite strukturo in poročajte o vlogi vsakega gradiva:

```console
python scripts/validate_notebooks.py
```

Izvedite pregledane lokalne referenčne zvezke Pythona:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Uporabite `--only <path-fragment>` za osredotočen ponovni zagon. Zaganjalnik uporablja jedro
tega tolmača, ne poljubnega uporabniško nameščenega jedra Jupyter. Podporna
gradiva kopira v začasno mapo, zažene zvezke z njihovih navedenih lokacij,
omeji čas izvajanja celic ter zvezke z rezultati in poročila zapiše `notebook-results.json`
zunaj delovnega drevesa. Izhodov izvajanja nikoli ne zapisuje v izvorne datoteke lekcij.

Nepričakovane napake povzročijo neuspeh zagona. Namenska učna izjema v lekciji o
pripravi podatkov je določena glede na celico in vrsto izjeme; to ni dovoljenje,
da se dovolijo vse napake. Ukazne celice/za namestitev v lokalni poti izvajanja niso dovoljene. Odvisnosti namestite
pred izvajanjem analize.

Natančno poročajte o **uspešnih**, **neuspešnih**, **blokiranih**, **namernih vajah**, ali
**strukturnem preverjanju** . Uspešno strukturno preverjanje ni dokaz o izvedbi.
Vnosi za oblačne in R-zvezke ostanejo v izvajalniku Pythona blokirani, dokler niso opravljena
ločena preverjanja. `--require-all` vrne neuspeh, če je referenčni
vnos še vedno blokiran; običajni lokalni ukaz namerno preverja samo svoj
opredeljeni lokalni obseg.

## Grafikoni, R, zbirke podatkov in naloge

Po zagonu zvezka za izris grafikonov preverite tudi grafikone, ne le stanje izhoda:
enote, oznake, združevanje, legende, opozorila o redkih skupinah in sklepi se morajo
ujemati s podatki. Že sama slika z vsebino še ne dokazuje, da je grafikon pravilen.

Upoštevajte [angleška navodila za R](3-Data-Visualization/R/README.md) v pravem okolju R
. Rezultati Pythona in starejše slike ne potrjujejo pravilnosti kode R. Za primere brez namestitve zaženite
z `Rscript --vanilla`, nato pa preglejte ustvarjene grafikone.

Primere SQL preverite z novimi lokalnimi testnimi podatki in priloženo
zbirko podatkov o letališčih, vključno s pričakovanimi števili združenih zapisov. Vaje v preglednicah zahtevajo pravi
program za preglednice ali združljiv računski pogon; veljavnost datoteke ZIP še ne dokazuje pravilnosti formul ali grafikonov.
Za pregled lekcije o formulah ne omogočajte makrov delovnega zvezka zgolj zaradi pregleda.
Pri odprti analizi upoštevajte merila ocenjevanja za posamezno nalogo, namesto da bi zahtevali enake
sklepe vseh udeležencev.

### Ponovno izračunavanje in upodabljanje preglednic

Za ponovljivo preverjanje preglednic morata biti nameščena LibreOffice Calc in orodja
Poppler (`pdftotext` in `pdftoppm`). Uporablja začasne kopije
finančnega delovnega zvezka iz 6. lekcije in komunikacijskega delovnega zvezka iz 16. lekcije:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Zaganjalnik odstrani predpomnjene rezultate formul, zahteva, da jih Calc znova izračuna, in preveri
izračuna bruto dobička in povprečja. V ločenih kopijah spremeni vhodne vrednosti,
da preveri, ali se formule in nizi podatkov grafikonov posodobijo. Grafikone za
komunikacijo tudi upodobi v PDF in PNG ter preveri pričakovane oznake grafikonov.
Poročila in začasni delovni zvezki se shranijo v
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; zgoščene vrednosti izvornih delovnih zvezkov
morajo ostati nespremenjene.

Če računski pogon manjka, se vrne izhodna koda 2, stanje pa je **blokirano**, in ne uspešno. Uspešno preverjanje v načinu brez grafičnega vmesnika v
Calcu potrjuje združljiv izračun in upodabljanje, ne pa delovanja uporabniškega vmesnika Microsoft
Excel. Ločeno zabeležite preizkus v Excelu, ki zajema vnos formul,
spreminjanje podatkov grafikonov ter opazovanje nastalih vrednosti in oznak.

### Cosmos DB za NoSQL

Neobvezni profil Cosmos je ločen od lokalnega okolja Pythona:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Ti enotski testi preverjajo testne podatke, omejitve končnih točk, lastništvo nad čiščenjem in
obravnavo napak, ne da bi se povezali s storitvijo. Ne dokazujejo, da delujejo
emulator ali račun Azure.

Za obstoječi lokalni emulator nastavite `COSMOS_KEY` zasebno in zaupajte njegovemu
potrdilu prek `COSMOS_CA_BUNDLE` , kadar je to potrebno. Ne onemogočite preverjanja TLS
. Privzeta končna točka je `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Testiranje v Azure v živo poleg tega zahteva izrecno pooblaščen namenski
`dsbeg-validate-*` račun, `dsbeg-validation-*` bazo podatkov in `Persons` ter
`Tweets` vsebnike s particijskim ključem `/id`. Te zagotovite prek upravljavskih
API-jev, uporabite najmanjša potrebna dovoljenja za podatkovno ravnino in zasebno nastavite `COSMOS_ENDPOINT`
na končno točko HTTPS tega računa. Spodnje nadomestne vrednosti
zamenjajte s preverjeno naročnino za testiranje in zbirko podatkov:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Zaganjalnik preveri šest oseb, štiri osebe, mlajše od 40 let, deset tvitov in šest
ujemanj z Microsoftom, pri katerih se razlikujejo velike in male črke. Za podvojeni element zahteva HTTP 409,
za nepravilno poizvedbo pa HTTP 400 ter preveri, da se datoteke testnih podatkov
niso spremenile. Poročila ne vsebujejo poverilnic ali neobdelanega besedila napak ponudnika.

Pomožni oblačni program ne ustvari ali izbriše pripravljene baze podatkov/v oblaku:
pooblaščeni lastnik skupine virov mora odstraniti te testne vire in preveriti
njihovo čiščenje, tudi ob napaki. Pot lokalnega emulatorja odstrani samo svojo
začasno bazo podatkov. Če manjkajo odvisnosti ali zastavice za izrecno omogočanje, je stanje **blokirano**, in ne
uspešno. Dokazi o delovanju SDK-ja NoSQL v živo niso dokazi o delovanju uporabniškega vmesnika emulatorja.

## Angleški kvizi, spletno mesto in PDF

Namestite odvisnosti korenskega projekta in kvizov iz ustreznih zaklenjenih datotek:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Uporabite angleške ukaze za preverjanje, navedene v korenskem `package.json` imeniku,
za katalog, lokalne povezave in preverjanje v brskalniku. Zaženite preverjanje sloga, gradnjo/in preverjanje obnašanja grafov iz 13. lekcije
v začetnem in rešitevskem/imeniku. Začetni projekt brez povezav pred dokončanjem vaje je
nameren; rešitev, ki vozlišče poveže z napačnim znakom, pa ni.
Za spremembe Markdowna zaženite:

Preverjanje kakovosti uporablja angleški popis in vključuje tudi korenski

```console
npm run test:markdown
npm run validate:markdown
```

imenik
`AGENTS.md`. Preverja strukturo naslovov, označene in zaprte ograje kode,
stolpce tabel, presledke, potrebne za berljive bloke, prazne povezave in lokalne
cilje/in sidra. Ustvarjeni bloki prevodov so izključeni, ne da bi se premaknile
prijavljene številke izvornih vrstic. Človeški pregled je še vedno potreben za
pomen razlage, dostopen opis grafikona ali znanstveno
trditev; preverjevalnik sloga ne more potrditi stvarne točnosti.

Testni nabor uvodnega gradiva za Python izvede tudi tri pregledane primere
v `study_guide.md` ločeno ter preveri njihove izračune in obnašanje pri praznem vhodu.
Ne izvaja poljubnih ukazov lupine, kopiranih iz Markdowna.

Preverjanje v brskalniku zajema prvi in zadnji angleški kviz, neveljavne ID-je,
točkovanje,/dokončanje, neposredno ponovno nalaganje in dokumentirano osnovno pot uvedbe. Preverjanja spletnega mesta
zajemajo navigacijo in značilne lokalne slike. Neangleško obnašanje ohranite
nespremenjeno in ne urejajte njegove ustvarjene vsebine.

Pri preverjanju PDF-ja preglejte vseh 20 poglavij, reprezentativno besedilo in
slike ter cilje povezav, ne le `%PDF-` podpisa. Povezave v distribuiranem
PDF-ju ne smejo razkrivati lokalne poti razvijalčeve delovne kopije. Ustvarjeni PDF-ji in izolirane
testne gradnje niso spremembe izvorne kode; ne vključite jih v potrditve. Obstoječa sledena
`quiz-app/dist` datoteka je namerna izjema: ustvarite jo znova iz končne izvorne kode
z ukazom `npm --prefix quiz-app run build`, nikoli pa ne kopirajte paketa iz druge veje.

## Preverjanje Azure Machine Learning v živo

Preden zaprosite za oblačno opravilo, zaženite [teste brez povezave za 19. lekcijo](5-Data-Science-In-Cloud/19-Azure/README.md)
. Ustvarijo dejanske entitete SDK-ja brez omrežnega dostopa in preverijo izvorno shemo, deterministično razdelitev ter podatke za točkovanje.
payload.
Ti testi **ne** dokazujejo dovoljenj za Azure, učenja, registracije modela ali sklepanja.

Za preverjanje v živo izrecno izberite naročnino, delovni prostor,/skupino
virov in regijo, nato pa preverite dovoljenja, kvoto, razpoložljivost SKU-ja in proračun.
Uporabite enoličen, označen testni zagon; najmanj nič in največ eno učno vozlišče; omejite
preizkuse AutoML in čas izvajanja; po želji uporabite kratkotrajno, overjeno sklepanje prek HTTPS.
Nikoli ne uporabite končne točke nekoga drugega ali oslabite pravilnikov organizacije, da bi
test uspel.

Zabeležite zgoščene vrednosti izvornih in izpeljanih podatkov,/modela,/različice okolja, ID-je nadrejenih/in podrejenih
opravil, končne merilne kazalnike, obliko odgovora za točkovanje in pričakovano obnašanje pri neveljavnem
vhodu. Napovedi niso zagotovljene oznake ali zdravstveni nasveti. Trenutni potek dela v Studiu preverite ločeno od orkestracije SDK-ja.
ločeno.

Vmesnik za točkovanje te lekcije se izvaja v pregledanem, različicno določenem oddaljenem okolju,
ne pa v lokalnem okolju SDK-ja. Preverite tako veljavne napovedi kot nepravilno
zahtevo proti dejansko uvedenemu vmesniku. Pričakovana zavrnitev je HTTP 400/422,
ali HTTP 424 z glavo napake modela, ki označuje 400/ali 422. Napaka pri preverjanju pristnosti, izjema pri razčlenjevanju SDK-ja ali HTTP 404 po odstranitvi
virov niso dokaz, da pogodba za vhod deluje. Pred čiščenjem zajemite odgovor in zabeležite
točno zgoščeno vrednost izvorne kode za točkovanje, da poznejši lokalni popravek ne bo zamenjan za uspešno preverjanje v živo.
zabeležite.

Prekličite nedokončana opravila, odstranite samo odobrene testne vire
in preverite njihovo čiščenje. Shranjevanje, slike in dnevniki se lahko še naprej zaračunavajo tudi po
ustavitvi računalniških virov. Celotno skupino virov izbrišite le, če je bila izrecno namenjena temu
zagonu in je bilo njeno brisanje odobreno. Ciljni znesek porabe ni uveljavljena zgornja meja
stroškov Azure.

## Avtomatizacija zahtevkov za združitev

Potek dela za angleški učni načrt se zažene ob spremembah angleških lekcij, podpornih
podatkov, primerov, kode za dostavo in lastnih preverjanj. Poti, ki vsebujejo samo prevode, so
izključene, izrecno pa je vključen avtorski katalog angleških kvizov.

Potek dela preveri Markdown in lokalne povezave, kvize, obnašanje v brskalniku, interakcije
z grafi, dostavo PDF-jev, vzorce Pythona in zvezke v svežem jedru. Ločena
opravila preverjajo pogodbe za R in Azure SDK brez povezave. Opravilo SDK namesti in
preveri ločena profila ML in Cosmos ter izvede teste testnih podatkov Cosmos in
izolacije brez preverjanja pristnosti. Eno zaklenjeno opravilo za Linux/s Pythonom 3.13
namesti pravi računski pogon za preglednice ter ohrani dokaze o ponovnem izračunu in
upodabljanju, vključno s poročili neuspešnih zagonov.

Testi pogodb za poteke dela in preverjanje actionlint s kontrolnimi vsotami preverjajo samo avtomatizacijo.
Dejanja uporabljajo nespremenljive revizije, checkout ne ohrani poverilnic,
dovoljenja zahtevkov za združitev pa so samo za branje. Običajni zagoni zahtevkov ne prejmejo poverilnic za Azure
in ne ustvarjajo plačljivih oblačnih virov. Preverjanja Azure v živo in overjeni
preizkusi portala ostajajo ločeni, izrecno odobreni postopki preverjanja sprejemljivosti.

## Dokazi o dokončanju

Zabeležite različice tolmača,/Node,/R,/brskalnika in/SDK-ja, natančne ukaze, rezultate, smiselne
trditve in preostale ovire v zahtevku za združitev ali poročilu o preverjanju.
Ne vključujte poverilnic, zasebnih URL-jev paketov, nastavitev za določeno naročnino,
nepotrebnega izhoda izvedenih zvezkov ali ustvarjenih naborov podatkov/in modelov.

Za vseh 20 lekcij morata biti zabeležena pregledan izid vaje in izrecno stanje preverjanja.
Nedostopna preverjanja za R, preglednice, Studio ali oblak v živo ostanejo vidne
ovire pri trditvi, da »vse deluje«, tudi če lokalni CI uspe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->