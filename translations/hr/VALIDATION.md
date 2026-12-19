# Provjera engleskog kolegija

Kolegij obuhvaća izvršive referentne primjere, namjerno nedovršene studentske
vježbe i aktivnosti za koje su potrebni preglednik, proračunska tablica, R ili Azure račun.
Za njih su potrebne različite provjere. Uspješan uvoz modula Python ili izrada projekta JavaScript ne
dokazuje da svaka lekcija funkcionira.

Najprije slijedite [INSTALLATION.md](INSTALLATION.md) . Upotrijebite izolirano okruženje Python
i profil ovisnosti pohranjen u repozitoriju. Lokalni profil odvojen je od profila
[SDK-a za Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Putanja u oblaku i dalje obuhvaća klasično strojno učenje na tabličnim podacima u Azure ML Studio
i SDK-u v2, a ne migraciju na drugu platformu umjetne inteligencije.

## Opseg samo na engleskom

`scripts/english-manifest.json` označava englesku lekciju i njezine
izvorne datoteke. `scripts/python-assets.json` razvrstava bilježnice prema ulozi i zahtjevima za
izvršavanje. Uključite autorski engleski katalog kvizova ispod
`quiz-app/src/assets/translations/en`; isključite sve neengleske kataloge,
korijensko/ugniježđeno stablo prijevoda i direktorije `translated_images`.
Generirani `artifacts` direktoriji isključeni su kako se lokalni izlaz provjere ne bi
računao kao izvorni sadržaj kurikuluma.

Nemojte popunjavati TODO zadatke za studente samo da biste dobili uspješan rezultat. Nemojte popravljati
namjerno neispravan HTML obrazac u pripremnom zadatku kao da je riječ o
referentnom rješenju. Nemojte mijenjati generirane odjeljke prijevoda u korijenskim datotekama.
Pri dodavanju engleskog resursa ažurirajte njegov inventar i provjere prihvaćanja.

## Lokalni primjeri u Pythonu

Iz korijena repozitorija:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Testovi primjera pokreću skripte iz korijena repozitorija, njihova vlastitog direktorija
i nepovezanog direktorija; provjeravaju smislene rezultate i šest stvarnih PNG
datoteka. Obuhvaćaju i preusmjereni izlaz sustava Windows te tijek rada za ptice u
interaktivnom/i neinteraktivnom načinu rada. Generirane datoteke ostaju u privremenom direktoriju.

Zaključani profil razriješen je u sustavu Windows/s verzijom Python 3.13; ovisnosti specifične za Windows
označene su u skladu s tim. CI ga instalira u nova okruženja Linux i Windows
za točnu nastavnu osnovu CPythona 3.13.5 i trenutačna izdanja održavanja/verzija 3.13
. Starija osnovna verzija nije preporuka za sigurnosna ažuriranja; pogledajte
[INSTALLATION.md](INSTALLATION.md). Zabilježite stvarnu verziju interpretera i
rezultat svakog posla umjesto da kompatibilnost zaključujete na temelju drukčijeg lokalnog izvođenja.
`requirements.in` dokumentira izravne raspone ovisnosti; održavatelji trebaju pažljivo razriješiti
i testirati promjene, umjesto da uklone zaključavanje cijelog okruženja kako bi riješili problem s
jednim paketom. Ovaj nastavni profil zaključava pandas na verziju 2.3. Zaseban posao za Linux/s CPythonom 3.13.5
nadograđuje samo pandas na trenutačno izdanje 3.x i pokreće iste
provjere bez promjene nastavne zaključane datoteke. Zasebno navedite stvarnu
verziju pandas i rezultat tog posla.

## Bilježnice u novom kernelu

Najprije provjerite strukturu i navedite ulogu svakog resursa:

```console
python scripts/validate_notebooks.py
```

Izvršite pregledane referentne lokalne bilježnice Python:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Upotrijebite `--only <path-fragment>` za ciljano ponovno pokretanje. Pokretač upotrebljava kernel ovog interpretera,
a ne proizvoljni Jupyter kernel koji je instalirao korisnik. Kopira popratne
resurse u privremeni direktorij, pokreće ih s lokacije navedene u svakoj bilježnici,
ograničava trajanje ćelija te zapisuje izvršene bilježnice i `notebook-results.json`
izvan radnog stabla. Nikad ne zapisuje izlaze izvršavanja u izvore lekcija.

Neočekivane pogreške uzrokuju neuspjeh izvođenja. Namjerno odstupanje u lekciji o pripremi
podataka određeno je ćelijom i vrstom iznimke; to nije dopuštenje
za zanemarivanje svih pogrešaka. Ćelije ljuske za instalaciju/odbacuju se u putanji lokalnog izvršavanja. Prije pokretanja analize instalirajte
ovisnosti.

Točno navedite **prošlo**, **nije prošlo**, **blokirano**, **namjernu vježbu**, ili
**strukturnu provjeru** . Prolaz strukturne provjere nije dokaz izvršavanja.
Unosi za bilježnice u oblaku i R-u ostaju blokirani u pokretaču Python dok se ne
provedu zasebne provjere. `--require-all` vraća neuspjeh ako je referentni unos i dalje blokiran; uobičajena lokalna naredba namjerno provjerava samo
svoj deklarirani lokalni opseg.
Grafikoni, R, baze podataka i zadaci

## Nakon pokretanja bilježnice za crtanje grafikona pregledajte grafikone, kao i izlazni status:

jedinice, oznake, agregacija, legende, upozorenja o rijetkim skupinama i zaključci
moraju odgovarati podacima. Sama netrivijalna slika ne dokazuje da je grafikon ispravan.
Slijedite

engleski vodič za R [u stvarnom okruženju R. Rezultati Python i povijesne slike ne provjeravaju kod R-a.](3-Data-Visualization/R/README.md) Primjere koji se instaliraju bez dodatnih paketa pokrenite pomoću
, a zatim pregledajte generirane grafikone.
Provjerite primjere SQL-a prema novim lokalnim skupovima testnih podataka i priloženoj `Rscript --vanilla`bazi podataka zračnih luka, uključujući očekivani broj spajanja. Za vježbe u proračunskim tablicama potrebna je stvarna

aplikacija za proračunske tablice ili kompatibilan mehanizam za izračun; ispravnost ZIP arhive ne
dokazuje da su formule ili grafikoni točni. Nemojte omogućavati makronaredbe radne knjige samo
da biste pregledali lekciju o formulama. Za otvorenu analizu
slijedite rubriku svakog zadatka umjesto da zahtijevate jednake zaključke polaznika.
Ponovni izračun i prikaz proračunskih tablica
Za ponovljivu provjeru proračunskih tablica potrebni su instalirani LibreOffice Calc i

### alati Poppler

i
. Upotrebljavaju se privremene kopije (`pdftotext` financijske radne knjige iz lekcije 6 i komunikacijske radne knjige iz lekcije 16: `pdftoppm`)Pokretač uklanja predmemorirane odgovore formula, traži od Calc-a da ponovno izračuna vrijednosti te provjerava
bruto dobit i prosječne vrijednosti. Mijenja ulazne vrijednosti u zasebnim

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

kopijama da bi provjerio ažuriraju li se formule i nizovi podataka grafikona. Također prikazuje
komunikacijske grafikone u PDF-u i PNG-u te provjerava očekivane oznake grafikona.
Izvješća i privremene radne knjige spremaju se u
; sažeci
kontrolnih zbrojeva izvornih radnih knjiga moraju ostati nepromijenjeni.
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`Ako mehanizam nedostaje, vraća se izlazni kod 2 i status
blokirano

umjesto prolaza. Uspješan rad Calc-a bez grafičkog sučelja potvrđuje kompatibilnost izračuna i prikaza, a ne ponašanje korisničkog sučelja Microsoft **Excela. Zabilježite zasebnu provjeru u Excelu za unos formula,**, promjenu podataka grafikona te promatranje rezultirajućih vrijednosti i oznaka.
Cosmos DB za NoSQL
Neobavezni profil Cosmos odvojen je od lokalnog okruženja Python:
Ti jedinični testovi provjeravaju testne podatke, ograničenja krajnje točke, vlasništvo nad čišćenjem i

### obradu pogrešaka bez povezivanja s uslugom. Ne dokazuju da emulator ili račun Azure funkcionira.

Za postojeći lokalni emulator postavite

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

privatno i po potrebi vjerujte njegovu
certifikatu putem
. Nemojte onemogućiti provjeru

TLS-a. Zadana krajnja točka je `COSMOS_KEY` Testiranje aktivne usluge Azure dodatno zahtijeva izričito ovlašten
namjenski račun, `COSMOS_CA_BUNDLE` bazu podataka i
te `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

spremnike s ključem particije
`dsbeg-validate-*` . Stvorite ih putem API-ja za upravljanje, `dsbeg-validation-*` upotrijebite minimalne dozvole za podatkovnu ravninu i postavite `Persons` privatno na HTTPS krajnju točku tog računa. Zamijenite rezervirana mjesta u nastavku
`Tweets` provjerenim pretplatničkim računom za testiranje i bazom podataka: `/id`Pokretač provjerava šest osoba, četiri osobe mlađe od 40 godina, deset tvitova i šest podudaranja s Microsoftom uz razlikovanje velikih i malih slova.
Za dupliciranu stavku zahtijeva HTTP 409, a za neispravan upit HTTP 400 te provjerava `COSMOS_ENDPOINT`
da se datoteke testnih podataka nisu promijenile. Izvješća ne sadrže vjerodajnice ni neobrađeni tekst pogreške davatelja usluge.
Pomoćni alat za oblak ne stvara niti briše pripremljeni račun

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

ni bazu podataka:
ovlašteni vlasnik grupe resursa mora ukloniti te testne resurse i potvrditi
njihovo čišćenje, čak i nakon neuspjeha. Lokalna putanja emulatora uklanja samo vlastitu
privremenu bazu podataka. Nedostajuće ovisnosti ili zastavice za uključivanje su

blokirani/a ne
uspješni. Dokazi za aktivni SDK NoSQL-a nisu dokaz o korisničkom sučelju emulatora.
Engleski kvizovi, web-mjesto i PDF
Instalirajte ovisnosti za korijen i kvizove iz njihovih odgovarajućih zaključanih datoteka: **Upotrijebite engleske naredbe za provjeru navedene u korijenskom**, za provjeru kataloga, lokalnih poveznica i preglednika. Pokrenite provjere lint
izrade i ponašanja grafova za lekciju 13 u njezinim početnim

## i rješenim direktorijima. Namjerno je da početni primjer nema bridove

prije dovršetka vježbe; nije namjerno da referentno rješenje dodijeli

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

brid pogrešnom znaku. `package.json` Za promjene Markdowna pokrenite:
Provjera kvalitete koristi engleski inventar i uključuje i korijenski/. Provjerava strukturu naslova, označene i zatvorene blokove koda,
stupce tablica, razmake potrebne za čitljive blokove, prazne poveznice i lokalna/odredišta
i sidra. Generirani blokovi prijevoda izuzeti su bez pomicanja
prijavljenih brojeva redaka izvora. I dalje je potreban ljudski pregled

značenja objašnjenja, pristupačnog opisa grafikona ili znanstvene

```console
npm run test:markdown
npm run validate:markdown
```

tvrdnje; alat za lint ne može utvrditi činjeničnu točnost.
`AGENTS.md`Uvodni skup testova Python također izvršava tri pregledana primjera
neovisno u
i provjerava njihove izračune te ponašanje pri praznom unosu. Ne izvršava proizvoljne/naredbe ljuske kopirane iz Markdowna.
Pri prihvaćanju preglednika provjeravaju se prvi i posljednji engleski kviz, nevaljani ID-jevi,
bodovanje
dovršetak, izravno ponovno učitavanje i dokumentirana osnovna putanja za implementaciju. Provjere web-mjesta

obuhvaćaju navigaciju i reprezentativne lokalne slike. Sačuvajte ponašanje neengleskih sadržaja
bez uređivanja njihova generiranog sadržaja. `study_guide.md` Pri prihvaćanju PDF-a treba provjeriti svih 20 poglavlja, reprezentativni tekst i
slike te odredišta poveznica, a ne samo

potpis. Poveznice u distribuiranom
PDF-u ne smiju otkrivati lokalnu putanju programerova radnog stabla. Generirani PDF-ovi i izolirane/probne gradnje nisu promjene izvornog koda; nemojte ih predavati. Postojeća praćena
datoteka namjerno je iznimka: ponovno je generirajte iz konačnog izvora
pomoću

, nikad nemojte kopirati paket iz druge grane.
Provjera aktivne usluge Azure Machine Learning `%PDF-` Pokrenite
izvanmrežne testove lekcije 19
prije nego što zatražite posao u oblaku. Oni izrađuju stvarne entitete SDK-a bez mrežnog
`quiz-app/dist` pristupa te provjeravaju shemu izvora, determinističku podjelu i sadržaj zahtjeva za bodovanje.
Oni `npm --prefix quiz-app run build`ne

## dokazuju dozvole Azurea, treniranje, registraciju modela ni zaključivanje.

Za provjeru aktivne usluge izričito odaberite pretplatu, radni prostor, [grupu](5-Data-Science-In-Cloud/19-Azure/README.md)
resursa i regiju, a zatim provjerite dozvole, kvotu, dostupnost SKU-a i proračun.
Upotrijebite jedinstveno označeno testno izvođenje; najmanje nula, a najviše jedan čvor za treniranje; ograničite
broj proba i trajanje izvođenja AutoML-a; po želji upotrijebite kratkotrajno, autentificirano HTTPS zaključivanje. **Nikad nemojte ponovno upotrijebiti tuđu krajnju točku ni oslabiti pravila organizacije kako biste omogućili prolaz** testa.

Zabilježite sažetke izvora i izvedenih datoteka, verzije podataka,/modela
i okruženja, ID-jeve nadređenih
i podređenih
poslova, konačne metrike procjene, oblik odgovora za bodovanje i očekivano ponašanje za neispravan
ulaz. Predviđanja nisu zajamčene oznake ni klinički savjet. Zasebno testirajte
trenutačni tijek rada u Studiju i orkestraciju SDK-a.

Adapter za bodovanje u lekciji izvršava se u pregledanom, verzioniranom udaljenom okruženju,/a ne u lokalnom okruženju SDK-a. Provjerite i valjana predviđanja i neispravan/zahtjev prema stvarno implementiranom adapteru. Očekivano odbijanje je HTTP 400/ili HTTP 424, uz zaglavlje pogreške modela koje navodi 400
422. Pogreška autentifikacije, iznimka pri raščlanjivanju SDK-a ili HTTP 404 nakon uklanjanja resursa nisu dokaz da
ugovor ulaznih podataka funkcionira. Zabilježite odgovor prije čišćenja i navedite
točan sažetak kontrolnog zbroja izvora za bodovanje kako se kasniji lokalni popravak ne bi zamijenio za prolaz provjere aktivne usluge.

Otkažite nedovršene poslove, uklonite samo odobrene testne resurse
i provjerite jesu li uklonjeni. Pohrana, slike i zapisnici mogu se i dalje naplaćivati nakon
zaustavljanja računalnih resursa. Izbrišite cijelu grupu resursa samo ako je bila izričito namijenjena ovom/422,
izvođenju i ako je njezino brisanje odobreno. Ciljani iznos potrošnje nije obvezujuće ograničenje/troškova Azurea.
Automatizacija zahtjeva za povlačenje
Tijek rada engleskog kurikuluma pokreće se pri promjenama engleskih lekcija, popratnih
podataka, primjera, koda za isporuku i vlastitih provjera. Putanje koje sadrže samo prijevode

isključene su, a autorski engleski katalog kvizova izričito je uključen.
Tijek rada provjerava Markdown i lokalne poveznice, kvizove, ponašanje preglednika, interakcije
s grafovima, isporuku PDF-a, primjere Python i bilježnice u novom kernelu. Zasebni
poslovi provjeravaju R i izvanmrežne ugovore SDK-a za Azure. Posao SDK-a instalira i
provjerava zasebne profile ML-a i Cosmosa te pokreće testove testnih podataka za Cosmos i

## izolacije bez autentifikacije. Jedan zaključani posao za Linux

i Python 3.13
instalira stvarni mehanizam za proračunske tablice i čuva dokaze o ponovnom izračunu i
prikazu, uključujući izvješća o neuspjelim izvođenjima.

Testovi ugovora tijeka rada i actionlint s provjerom kontrolnih zbrojeva provjeravaju samu automatizaciju.
Radnje upotrebljavaju nepromjenjive revizije, checkout ne pohranjuje vjerodajnice,
a dozvole za PR samo su za čitanje. Uobičajena izvođenja PR-a ne dobivaju vjerodajnice za Azure
niti stvaraju naplatne resurse u oblaku. Aktivna usluga Azure i autentificirane
provjere portala ostaju zasebne, odobrene provjere prihvaćanja./Dokazi o dovršetku
Zabilježite verzije interpretera,
Nodea,

R-a,
preglednika
i SDK-a, točne naredbe, rezultate, smislene
provjere i preostale prepreke u zahtjevu za povlačenje ili izvješću o provjeri.
Nemojte predavati vjerodajnice, privatne URL-ove paketa, postavke specifične za pretplatu,

## šum iz izvršenih bilježnica ni generirane skupove podataka

ni modele./Svih 20 lekcija mora imati pregledan ishod vježbe i izričit status provjere./Nedostupne provjere za R, proračunske tablice, Studio ili aktivni oblak ostaju vidljive/prepreke tvrdnji da „sveobuhvatno funkcionira” cijeli kolegij, čak i kad lokalni CI prolazi./Dokazi o dovršetku
Zabilježite verzije interpretera,
Nodea,
R-a,/preglednika

i SDK-a, točne naredbe, rezultate, smislene provjere i preostale prepreke u zahtjevu za povlačenje ili izvješću o provjeri.
Nemojte predavati vjerodajnice, privatne URL-ove paketa, postavke specifične za pretplatu, šum iz izvršenih bilježnica ni generirane skupove podataka
ni modele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->