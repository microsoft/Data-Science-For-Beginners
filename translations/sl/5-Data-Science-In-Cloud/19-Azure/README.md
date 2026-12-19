# Podatkovna znanost v oblaku: Azure Machine Learning SDK v2

## Uvod

V lekciji 18 ste z orodjem Azure Machine Learning Studio opisali učni
poskus. Tukaj isto klasično nalogo razvrščanja tabelaričnih podatkov opišete v
Pythonu. Platforma je še vedno **Azure Machine Learning**, in ne drugačna storitev umetne inteligence
storitev.

Začnite lokalno: podatke lahko preverite in sestavite objekte SDK, ne da bi se
prijavili ali porabili denar. Učenje in neobvezna uvedba sta ločena, izrecno
odobrena koraka. **Preverjanja brez povezave ne dokazujejo, da opravilo v oblaku ali končna točka
deluje.**

[Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Učni cilji

Faze zajemanja, analize in vzdrževanja v življenjskem ciklu boste povezali z
različicami sredstev Azure ML. Različica je poimenovan posnetek, s katerim lahko
ugotovite, kateri vhodi so ustvarili rezultat.

Ob koncu boste znali pripraviti razdelitev, ki preprečuje uhajanje podatkov, opisati omejeno opravilo AutoML,
slediti izvoru podatkovnega/opravila,/okolja/in modela ter pojasniti, kako preizkusiti in
odstraniti neobvezno upravljano končno točko, ki zahteva preverjanje pristnosti.

## Temelji

Ciljna spremenljivka `DEATH_EVENT` pomeni **smrt med spremljanjem bolnikov s srčnim
popuščanjem**. Ne pomeni srčnega infarkta ali pojava srčnega popuščanja. Ta
majhen zgodovinski nabor podatkov je namenjen učenju, ne diagnozi, triaži ali zdravljenju.
Različna obdobja spremljanja in izbrana populacija omejujejo posploševanje.

Iz napovednih spremenljivk izpustimo `time` (trajanje spremljanja) ker ob predlaganem času osnovne napovedi ni znano.
Zaradi njegove odstranitve ta vaja ne postane
potrjen klinični model. Glejte [lekcijo 18](../18-Low-Code/README.md) za
pomen značilk, navedbo vira in ustrezne nastavitve v orodju Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Pripravite lokalno okolje

Za zvezke uporabite tečajno okolje Python. Dodaten profil za
[oblak](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) namestite v izolirano okolje, ne pa v
okolje, v katerem deluje produkcijska aplikacija. Tem zahtevam za odjemalski
paket ustrezajo različice Python 3.10–3.13; okolje za oddaljeno upravljano učenje AutoML
je drugo okolje.

Stabilne javne izdaje, preverjene **11. decembra 2026,** so
`azure-ai-ml==1.35.2` in `azure-identity==1.27.1`. »SDK v2« označuje generacijo API-ja;
različica paketa `1.x` ne pomeni, **da** gre za SDK v1. Zastarele
`azureml.core`/`azureml-sdk` poti ne uporabljamo. Primerov `AutoMLConfig`,
`AciWebservice` ali `Model.deploy` ne kopirajte v ta zvezek.

Vnesite `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Ti preizkusi ustvarijo in serializirajo dejanske entitete SDK, pri čemer je omrežje blokirano.
Zavrnejo tudi nepravilno oblikovane vhodne podatke za točkovanje. Ne preverjajo pristnosti, ne oddajo
opravil in ne preverjajo dovoljenj storitve.

### Pridobite in pripravite podatke

Prenesite datoteko ZIP [UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
in jo razširite v `heart_failure_clinical_records_dataset.csv` mapo `artifacts/source`.
Lahko pridobite enake bajte tudi iz [zrcalne kopije tečaja na Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Ne nalagajte osebnih podatkov pacientov. Izvorni bajti so bili preverjeni glede na ta kontrolni vsotni zapis SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skript za [pripravo](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) preveri to kontrolno vsoto, 13 izvornih
stolpcev, končne številske vrednosti, 299 vrstic in število ciljnih vrednosti (203 ničle, 96 enic).
Drugačen prenos je treba raziskati, ne pa ga tiho sprejeti kot različico 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Ustvari 239 učnih vrstic in 60 zadržanih vrstic ter ob vsako datoteko CSV zapiše `MLTable` datoteko
`request.json` in `data-manifest.json`. MLTable opisuje način branja tabele.
Vsaka datoteka izrecno pretvori `DEATH_EVENT` v celo število: besedilo CSV ne
določa vrst stolpcev, Studio pa pri razvrščanju zavrne ciljne vrednosti z ugotovljenimi decimalnimi tipi.
To navodilo za branje ne spremeni vrednosti v datoteki CSV.
SDK naloži mapo šele, ko izrecno registrirate podatke.

Razdelitev uporablja seme 42 znotraj vsakega ciljnega razreda; v testnem naboru je 19 pozitivnih primerov.
Ta testni nabor naj ne sodeluje pri izbiri modela. Pripravljene datoteke CSV vsebujejo 11 osnovnih
napovednih spremenljivk in ciljno spremenljivko; nobena ne vključuje `time`.

### Odprite zvezke

Zaženite [vodeni zvezek](notebook.ipynb) iz mape te lekcije. Začne se
s sintetičnimi podatki samo za preizkus oblike zahteve, ne pa za simulacijo kliničnih
dokazov. Zaženite [referenčni zvezek](solution/notebook.ipynb) iz mape `solution`;
; nadrejeno pomožno datoteko in artefakte poišče izrecno.

Vsi referenčni preklopniki za oblak so privzeto nastavljeni na `False`. Pustite jih izklopljene, dokler ni izpolnjen
naslednji pogoj. Ko omogočite operacije v oblaku, ne uporabite možnosti »Zaženi vse«.

## 2. Odobrite majhno učno opravilo

Uporabite obstoječi, izrecno odobreni delovni prostor Azure ML. Pred prijavo se dogovorite o naročnini,
skupini virov, regiji, dovoljenjih, ki jih je odobril skrbnik, kvoti procesorjev in
denarnem proračunu. Zvezek ne ustvari delovnega prostora in
ne dodeljuje vlog. Skrbnika prosite samo za zahtevane operacije nad podatki delovnega prostora,/opravili,
računsko zmogljivostjo in (po potrebi) končnimi točkami, ne pa za dostop Owner za celotno naročnino.

Po odobritvi se v računalniku preverite z Azure CLI in izberite
odobreno naročnino. Referenca uporablja `AzureCliCredential` tako,
da uporabi to namerno izvedeno prijavo, namesto da bi poskušala uporabiti nepovezane poverilnice. Nastavite
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` in
`AZUREML_TRAINING_SKU` v lokalni lupini. Ti identifikatorji so konfiguracija,
ne skrivnosti; žetonov ali poverilnic nikoli ne vnašajte v zvezek.

Velikost SKU izberite premišljeno po preverjanju razpoložljivosti v regiji, pomnilnika,
cene in kvote. Velikost procesorja, kot je `Standard_DS3_v2` , je primer, ne
zagotovilo glede zmogljivosti ali fiksne cene.

| Nastavitev | Privzeta vrednost za tečaj | Razlog |
| --- | --- | --- |
| Učna vozlišča | Najmanj 0, največ 1 | Učna računska zmogljivost se v prostem teku zmanjša na nič. |
| Zmanjšanje v prostem teku | 120 sekund | Izognite se najmanj enemu vedno vklopljenemu vozlišču. |
| Sočasno preizkušanje | 1 | Omejite sočasno učenje. |
| Časovna omejitev AutoML / časovna omejitev preizkusa | 20 / 5 minut | Omejite iskanje; dober model ni zagotovljen. |
| Preizkusi / validacijski pregibi | 3 / 3 | Majhno iskanje z navzkrižnim preverjanjem samo na učnih podatkih. |
| Združevanje modelov / opravila razložljivosti | Sprva onemogočeno | Izognite se dodatni obdelavi zunaj glavne časovne omejitve. |
| Računska instanca zvezka | Ni potrebna | Orkestrirajte lokalno, namesto da najamete dodaten navidezni računalnik. |
| Spletna uvedba | Izklopljeno | Računska zmogljivost za sklepanje lahko povzroča stroške tudi v prostem teku. |

Časovne omejitve niso denarna omejitev: čakanje v čakalni vrsti,/dodeljevanje računske zmogljivosti, shranjevanje in čiščenje lahko
podaljšajo pretečeni čas. Referenčni zvezek poleg tega po 30-minutnem lokalnem obdobju spremljanja prekliče nedokončano učno
opravilo. Spremljajte Cost Management in
opravilo v orodju Studio; prekinitev povezave z zvezkom ne **prekliče** oddaljenega opravila.

## 3. Zgradite, preglejte in sledite izvoru opravila

Pomožna funkcija zgradi opravilo, ne da bi ga poslala v Azure. Začnite z majhnim objektom:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referenca registrira pripravljeno mapo kot izrecno različico sredstva MLTable,
nato tej funkciji posreduje vrnjeni ID sredstva. Uporabi razvrščanje
`AUC_weighted` in navzkrižno preverjanje s tremi pregibi. AUC meri razvrščanje glede na
pragove; ne gre za kalibrirano individualno verjetnost ali klinično odobritev.
Preglejte tudi priklic za posamezne razrede, matriko zmede in omejitve glede populacije.

Ko je nadrejeno opravilo **dokončano,** v orodju Studio odprite razdelek **Models + child jobs** in preglejte
izbrani preizkus. Zabeležite natančno ime podrejenega opravila in končno primarno metriko
med 0 in 1. Pri izbiri ne pregledujte rezultatov na zadržanem testnem naboru. Referenca
namerno zahteva pregled tega podrejenega opravila, namesto da bi uvedla drugo lokalno izvajalno okolje
AutoML za/MLflow.

V razdelku **Izhodi + dnevniki**, preverite, ali mapa `outputs/mlflow-model` vsebuje
`MLmodel`, podpis modela in njegovo datoteko `conda.yaml`. Zvezek registrira
to mapo, ne pa domnevne datoteke pickle, z izrecnim imenom in različico modela.
Nato prek API-ja sredstva modela prenese registrirani model in preveri
podpis značilk, lokacijo datoteke odvisnosti in zgoščene vrednosti datotek, ne da bi
deserializiral model s funkcijo unpickling. S tem se izogne tudi `jobs.download()`, ki interno kliče
pridobivanje podrejenega opravila, ki pri nekaterih opravilih AutoML ni podprto.
Preveri, ali je izbrano opravilo dokončan podrejeni opravek, naveden pri tem nadrejenem opravilu.
Nekatera podrejena opravila AutoML so navedena prek SDK-ja, vendar jih ni mogoče pridobiti z
`jobs.get(child_name)`. Referenca uporabi seznam, ne pa tega nepodprtega
pridobivanja. Če okolje ni navedeno, v orodju Studio kopirajte razrešeno različico
poimenovane **reference okolja** izbranega opravila v `REVIEWED_ENVIRONMENT_ID`.
. Ne zamenjajte je z ugibano različico ali `latest` oznako.

Referenca poišče natančno različico okolja v registru ali
trenutnem delovnem prostoru; pravilno oblikovan, a neobstoječ ID ne zadostuje.
Razrešeni ID okolja in njegov izvor zabeleži skupaj z ID-ji podatkov,
nadrejenega opravila, podrejenega opravila in modela v `lineage.json`. Definicijo okolja
ter ustvarjeno učno kodo in datoteke odvisnosti modela shranite kot dokazila o izvajanju.
Ne trdimo, da je bila ročno pregledana referenca okolja
samodejno izpeljana iz SDK-ja.

Referenca noče prepisati obstoječega `lineage.json`. Pred začetkom
novega izvajanja dokončajte in preverite čiščenje, nato potrdilo shranite v mapo z dokazili pod ID-jem tega izvajanja.
Nedokončanega potrdila nikoli ne odstranite samo zato, da bi zaobšli to preverjanje; z njim lahko poiščete vire po neuspešni seji zvezka.
Tako boste poiskali vire po neuspešni seji zvezka.

AutoML izbere upravljano okolje za učenje; lokalno zaklenjena različica SDK-ja ne
zaklene oddaljenega izvajalnega okolja. Ne prepisujte ga z izmišljeno sliko »latest«.
Za strogo ponovljivo ponovno učenje preglejte izvoženo učno kodo in
razrešeno okolje, preden zgradite ločeno ukazno opravilo.

## 4. Neobvezno upravljano sklepanje HTTPS in čiščenje

Referenca poveže registrirani model MLflow `python_function` z
[izrecnim adapterjem za točkovanje](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) in razrešenim učnim
okoljem. Za ta primer AutoML uporabite ustrezno okolje, ki ga vzdržuje Microsoft, in preverite,
ali podpira izvoženi model in strežnik za sklepanje.
Ne izmišljajte si oznake slike in ne nameščajte paketov v nepreverjen
zabojnik.

To je dokumentirana pot z lastnim točkovanjem, ne samodejno ustvarjanje okolja brez kode.
Adapter enkrat naloži preverjeni model, imena značilk prebere iz podpisa modela,
preveri zahteve in vrne številske oznake razredov.
Ne namešča paketov. Samo navedba učnega okolja ne
dokazuje, da se bo samodejno ustvarjen vsebnik za sklepanje zagnal.

Preverite [rezervacijo kvote za upravljano končno točko](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
in ne le števila jeder enega navideznega računalnika. Za SKU-je, za katere velja 20-odstotna rezerva instanc,
ena instanca po zaokroževanju navzgor zahteva kvoto za dve. Za DS3_v2
so bila pri preverjanju potrebna razpoložljiva jedra družine SKU v številu osem, ne šest. Izberite
odobren SKU, ki ustreza potrebam po pomnilniku med izvajanjem in dejanski kvoti;
tega preverjanja ne zaobidite in ne predpostavljajte, da bo manjša instanca vedno delovala.

Pomožna funkcija pred uvedbo znova preveri zgoščene vrednosti prenesenih artefaktov. Pred pošiljanjem preverite
podpis modela in pripravite `input_data` JSON. Ustvarjen
ovoj `Inputs` skripta za točkovanje je **drugačna** pogodba.

Ko imate ločeno odobreno kvoto za streženje in/proračun, nastavite `AZUREML_SERVING_SKU` in
omogočite uvedbo. Upravljana končna točka uporablja preverjanje pristnosti Microsoft Entra
(`aad_token`), eno instanco in HTTPS. Identiteta, ki kliče storitev, potrebuje tudi
ustrezno dovoljenje za točkovanje prek končne točke. Ne izklapljajte preverjanja TLS in
ne izpisujte žetonov nosilca. Zvezek preveri URI za točkovanje HTTPS, pokliče
določeno uvedbo in preveri en rezultat med 0 in 1/za vsak vhod. Ne zagotavlja
določenih oznak. Zahteve z manjkajočimi stolpci morajo biti zavrnjene; Azure lahko
vrne HTTP 400 ali/422 neposredno ali HTTP 424 z glavo napake modela, ki označuje
400/422. Napake pri preverjanju pristnosti niso uspešni preizkusi nepravilno oblikovanih vhodov.
Če uvedba ne uspe, pomožna funkcija pred čiščenjem poskusi lokalno shraniti diagnostične
dnevnike. Ti naj ostanejo zasebni. Napaka ob zagonu vsebnika zahteva diagnostiko izvajalnega okolja,
ne pa šibkejšega preverjanja pristnosti ali domneve, da je vzrok kvota.

Oznake zadržanih podatkov uporabite enkrat za poročanje o točnosti in priklicu po razredih,
vključno z izhodiščnim rezultatom večinskega razreda in majhnostjo testnega nabora. Ponavljajoče
prilagajanje temu testnemu naboru bi ga spremenilo v dodaten validacijski nabor. Neobvezne razlage modela
zahtevajo dodatno obdelavo in pojasnjujejo prilegajoči se model, ne pa vzročnosti.

Tudi po neuspehu izvedite izrecno potrjeno čiščenje iz reference. S tem
se izbrišeta samo končna točka in učni gruči z enoličnimi imeni
in oznakami lastništva tega izvajanja. Izbris končne točke odstrani njene uvedbe. Potrdite izbris
in v orodju Studio preverite, ali so še zagnana opravila, vozlišča ali ločeno ustvarjene računske instance.
Sredstva modela in/podatkov, naloženi objekti, slike v registru in dnevniki lahko
ostanejo in povzročajo stroške. Arhiviranje sredstva ne izbriše shranjenih bajtov.
Celotno skupino virov izbrišite le v okviru ločeno odobrenega postopka
čiščenja namenskih virov, ne pa s tem zvezkom.

Mehko brisanje delovnega prostora [Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
lahko ohrani metapodatke in za 14 dni rezervira ime izbrisanega delovnega prostora. Odstranitev
skupine virov ne pomeni, da bo ime takoj spet na voljo. Za ločeno
odobren začasni delovni prostor preverite trajni izbris, **preden** odstranite
njegovo skupino virov; obstoječega/skupnega delovnega prostora nikoli ne izbrišite, da bi zaobšli spor glede
imena.

## Sestavimo vse skupaj

Zdaj imate dve različni vrsti dokazov&#58; lokalne preverbe sheme/API&#45;ja in,
šele po odobrenem izvajanju, rezultate delujoče storitve&#46; Zabeležite jih ločeno&#46;
Skupaj hranite zgoščeno vrednost vira, zgoščene vrednosti izpeljanih razdelitev, natančne ID&#45;je sredstev/okolja/in opravil,
metriko, podpis modela, obliko odgovora in potrdilo o čiščenju&#46;

11&#46; decembra 2026 so se zaključila izolirana preverjanja klasičnega Azure ML&#58; registracija podatkov,
vsi trije omejeni preizkusi AutoML, registracija modela in preverjanje petih
prenesenih datotek modela&#46; Izrecni adapter za točkovanje je bil uveden v DS2_v2
instanco z razrešenim okoljem, ki ga je pripravil Microsoft, in vrnil 60
številskih napovedi prek preverjene končne točke HTTPS&#46;

Točnost na zadržanem naboru je bila **70%**, v primerjavi z **68.3%** večinskim razredom
izhodiščne vrednosti&#46; Priklic razreda smrti je bil le **36.8%**; priklic razreda brez smrti pa
**85.4%**. Učna navzkrižno validirana AUC v višini **0.7738** je drugačna metrika
na drugih vrsticah&#46; Ti rezultati na majhni kohorti niso klinična validacija&#46;

Prvo preverjanje napačno oblikovane zahteve je razkrilo napako pri razčlenjevanju napak SDK, ker
je adapter vrnil besedilo napake namesto objekta s kodo in
sporočilom&#46; Po popravku je omejeno nadaljnje preverjanje potrdilo tako priklic prek SDK
kot neposredni preverjeni HTTPS&#46; Oba sta za veljaven vhod vrnila enakih 60 napovedi&#46;
Zahtevi z manjkajočim stolpcem in prevelikim celim številom sta vsaka vrnili
HTTP 424, status modela 400 in strukturirano `InvalidRequest` napako&#46; V tem primeru
424 pomeni, da je model zavrnil vhod; to so pričakovana preverjanja zavrnitve,
ne pa uspešne napovedi ali napake pri preverjanju pristnosti&#46;

Nadaljnje preverjanje je znova uporabilo preverjeni model in natančno vnaprej pripravljeno okolje brez
ponovnega učenja, zgoščena vrednost izvorne kode za točkovanje pa se je ujemala z objavljenim adapterjem&#46; Končna točka in
namenski delovni prostor sta bila odstranjena, odsotnost skupine virov pa
je bila neodvisno preverjena&#46; Prejšnje napake pri zagonu vsebnika in omejitve kvot za streženje
ostajajo resnične zgodovinske napake, ne pa pričakovani negativni preizkusi&#46;

V ločenem celovitem pregledu prek brskalnika je bilo nato ustvarjeno različeno učno
sredstvo, zaključeno omejeno opravilo, poslano iz Studia, in pregledane njegove metrike,
matrika zamenjav, pet datotek MLflow in metapodatki izvajalnega okolja&#46; Zmagovalni
VotingEnsemble je bil registriran prek Studia&#46; Njegova navzkrižno validirana AUC je bila
**0.7644**; tega izvajanja ne zamenjujte z zgoraj ovrednotenim modelom RandomForest, naučenim prek SDK&#46;
Glejte [prikaz lekcije 18](../18-Low-Code/README.md#putting-it-together)
za konfiguracijo in razlago uporabniškega vmesnika&#46;

Napredni čarovnik za končne točke je prikazal preverjanje pristnosti Entra in točkovanje po meri,
vendar izbirnik izbranega okolja ni navajal razrešene različice modela&#46;
Različena stran registra je ostala dostopna&#46; Odobrena nadomestna možnost SDK
je uvedla točno to okolje in nespremenjeni adapter z modelom, registriranim prek
Studia&#46; Priklic prek SDK in preverjeni HTTPS sta znova vrnila
60 ujemajočih se napovedi, oba primera napačnega vhoda pa sta vrnila HTTP 424 s
statusom modela 400 in `InvalidRequest`.

Pri tem modelu, naučenem v Studiu, je bila točnost na zadržanem naboru **71.67%** v primerjavi z
enako **68.33%** izhodiščno vrednostjo&#46; Priklic razreda smrti je bil **26.32%** priklic razreda brez smrti pa
je znašal **92.68%**. Višja točnost ni pomenila boljšega prepoznavanja
razreda smrti&#46; Ti rezultati pripadajo ločenemu izvajanju VotingEnsemble,
ne pa prejšnjemu modelu RandomForest, naučenemu prek SDK&#46; Na podlagi
zbranih oznak razredov ni bila izračunana AUC za zadržani nabor&#46;

Izvorni zavihek **Test** Studia se je prikazal, ko je bila uvedba končana&#46; Njegova
zahteva za eno vrstico, ki jo je sprožil uporabnik, je prikazala **Preizkušanje modela ni uspelo&#58; omrežna napaka**,
čeprav je ista zahteva uspela prek preverjenega HTTPS&#46; Sklepanje v brskalniku
zato ni preverjeno; uspeh storitve ne izniči napake uporabniškega vmesnika&#46;
Ne preklapljajte poti izvajanja potiho, ne izklapljajte preverjanja pristnosti in ne oslabite
zaščite brskalnika&#46; Za vsak zagon shranite potrdila o omejenem čiščenju; končni
stroški v oblaku še niso preverjeni&#46;

## Čas za vajo

Opravite [nalogo](assignment.md)&#46; Če nimate dostopa do Azure, oddajte lokalne
preverbe in pregledano specifikacijo opravila ter izrecno označite, da so koraki v živo blokirani&#46;
To je koristen dokaz, ne trditev o uvedenem modelu&#46;

Svojo razlago klasifikacije in vrednotenja primerjajte z Microsoftovimi lekcijami
[klasifikacije v okviru ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
To dodatno gradivo o klasičnem strojnem učenju ne nadomešča platforme Azure ML&#46;

Če boste pozneje želeli graditi aplikacije z generativno UI, je Microsoftov tečaj
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
neobvezna, ločena učna pot&#46; Njegovi modeli in delovni tokovi za aplikacije
ne nadomeščajo klasičnega poskusa Azure ML SDK v2 iz te lekcije&#46;

## Pregled rešitve

Referenčni [zvezek](solution/notebook.ipynb) ločuje pripravo, učenje,
izbiro,/registracijo, uvedbo in čiščenje&#46; Preden omogočite posamezno stopnjo, preberite razlagalno celico&#46;
Pomožna funkcija je v skupni rabi z vodenim zvezkom, zato
se shema vsebine in varne nastavitve opravil med njima ne morejo neodvisno razhajati&#46;

Pričakovani lokalni rezultati so 239/učnih in 60/testnih vrstic, brez ciljnih/stolpcev za nadaljnje preverjanje
v zahtevah ter uspešno opravljeni testi brez povezave&#46; Zmagovalni modeli, metrike in oznake napovedi v živem okolju
so odvisni od izvajanja; poročati je treba o napakah in nedostopnih kvotah&#46;

## Preverjanje znanja

1. Zakaj izključitev `time` zmanjša uhajanje podatkov ob napovedovanju, ne da bi dokazala klinično veljavnost?
2. Kateri stroški lahko ostanejo, ko gruča za učenje z minimalnim številom vozlišč miruje?

## Povzetek poglavja

Podatkovno pogodbo ste povezali z omejenim potekom dela AutoML z različicami in se naučili,
kje se končajo lokalni dokazi&#46; Naslednja, 20&#46; lekcija obravnava kritično presojo dokazov
v aplikacijah iz resničnega sveta&#46;

[Preizkus po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Viri in pregled različic

Pregledano 11&#46; decembra 2026&#58;

- [zgodovina izdaj Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) in [zgodovina izdaj Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)&#58; zgoraj so navedene trenutno stabilne različice odjemalcev; še neobjavljene različice niso namenjene namestitvi&#46;
- [Izdaje PyYAML](https://github.com/yaml/pyyaml/releases)&#58; razčlenjevalnik z določeno različico bere izvožene metapodatke modela z `safe_load`; profil ni popolna datoteka za zaklepanje prehodnih odvisnosti&#46;
- [Konfiguracija AutoML s SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)&#58; MLTable, klasifikacija in omejitve&#46;
- [Uradni primer tabelaričnega AutoML](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)&#58; podrejena opravila in ustvarjeni artefakti; njegov nabor podatkov se razlikuje od našega&#46;
- [Vodnik za končne točke, ki jih upravlja MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)&#58; registrirani modeli, točkovanje brez kode in izrecno točkovanje po meri ter `input_data`.
- [Preverjanje pristnosti končnih točk](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) in [dovoljenja delovnega prostora](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Obvestilo o podpori za SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)&#58; podpora se je končala 30&#46; junija 2026; to ne pomeni, da so se prenehala izvajati vsa obstoječa opravila v1&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->