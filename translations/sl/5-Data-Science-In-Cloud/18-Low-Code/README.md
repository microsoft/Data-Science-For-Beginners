# Podatkovna znanost v oblaku: pristop z malo kode/brez kode

## Uvod

Vadili ste zajemanje, analiziranje in sporočanje podatkov. Zdaj uporabite te
iste odločitve v **Azure Machine Learning Studio** za nastavitev klasičnega
tabelaričnega eksperimenta AutoML. AutoML preizkusi algoritme in nastavitve; še vedno
morate presoditi, ali so podatki, cilj in vrednotenje ustrezni.

Lokalno pripravo lahko opravite brez računa Azure. Za učenje in
morebitno uvedbo so potrebni plačljivi viri in izrecno dovoljenje.
Ustvarjanje podatkov, omejeno učenje, pregled rezultatov in registracija modela so bili
preverjeni v polnem brskalniku. Izbirno streženje je prestalo preverjanja SDK-ja in HTTPS,
vendar je podokno Test v brskalniku javilo omrežno napako. Spodnji zapis uvedbe in
preverjanja pojasnjuje to omejitev. Oznake v uporabniškem vmesniku se lahko razlikujejo; uporabite
povezane uradne vodnike in zabeležite razlike, namesto da ugibate pri
plačljivem opravilu.

[Preizkus pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Učni cilji

Opisali boste problem razvrščanja, pregledali različico podatkovnega sredstva,
nastavili majhno iskanje AutoML in razložili rezultate preverjanja. Te
spretnosti lahko uporabite v učni uri 19 pri poteku dela Python SDK v2 na isti platformi.

Naučili se boste tudi ločevati učenje od izbirnega sklepanja in voditi
zapis o čiščenju. Uspešno dejanje vmesnika ni dokaz, da je model
varen ali uporaben za predlagano populacijo.

## Temelji konceptov

Poskus **eksperiment** združuje povezana opravila učenja. Opravilo **opravilo** je posamezen zagon,
njegova **podrejena opravila** pa so preizkusi, ki preverjajo različne modele. Podatkovno **podatkovno
sredstvo** poimenuje nabor podatkov in njegovo različico, da lahko pozneje sledite vhodnim podatkom.

Naš primer uporablja zgodovinski nabor podatkov Heart Failure Clinical Records.
`DEATH_EVENT` pomeni smrt med spremljanjem pri bolnikih, ki so že imeli srčno
popuščanje – ne srčnega infarkta in ne pojava srčnega popuščanja. To je zgolj učna
vaja, ne storitev za medicinsko napovedovanje. Obdobja spremljanja se razlikujejo,
kohorta je majhna, vaja binarnega razvrščanja pa ne nadomešča analize preživetja
ali kliničnega preverjanja.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Razumevanje in priprava podatkov

Najprej premislite, kateri podatki bi bili na voljo ob podaji napovedi. Za to
vajo uporabimo osnovne meritve in izključimo trajanje spremljanja `time`.
Vključitev meritve, ki postane znana šele pozneje, je **uhajanje
podatkov iz prihodnosti**: zaradi katerega je lahko preverjanje videti boljše, ne da bi se izboljšala resnična napoved.

Izvirna datoteka CSV ima teh 13 stolpcev. Binarne številske stolpce ohranite kot 0/1;
in 1; med učenjem in sklepanjem jih ne pretvarjajte samovoljno v nize ali
logične vrednosti JSON.

| Stolpec | Pomen / enote |
| --- | --- |
| `age` | Starost v letih |
| `anaemia` | Zmanjšanje števila rdečih krvničk ali hemoglobina, kodirano z 0/1 |
| `creatinine_phosphokinase` | Raven encima CPK, mcg/L v opisu vira |
| `diabetes` | Kazalnik sladkorne bolezni, 0/1 |
| `ejection_fraction` | Odstotek krvi, ki zapusti srce pri vsakem krčenju |
| `high_blood_pressure` | Kazalnik hipertenzije, 0/1 |
| `platelets` | Trombociti, tisoč trombocitov/mL v opisu vira |
| `serum_creatinine` | Serumski kreatinin, mg/dL |
| `serum_sodium` | Serumski natrij, mEq/L |
| `sex` | Binarno kodiranje spola v viru; ne sklepajte, da gre za celovito opredelitev spola |
| `smoking` | Kazalnik kajenja, 0/1 |
| `time` | Obdobje spremljanja v dnevih; izključite ga iz osnovnih napovednih spremenljivk |
| `DEATH_EVENT` | Smrt med spremljanjem, 0/1; ciljna spremenljivka, nikoli vhodna značilka |

Uporabite [nabor podatkov UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([preneseno datoteko ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Zrcalna kopija na [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
je alternativni vir le, če se datoteka CSV ujema s spodnjo kontrolno vsoto.
Ohranite navedbo avtorstva po licenci [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
in navedite vir: Chicco in Jurman (2020), *Strojno učenje lahko napove
preživetje bolnikov s srčnim popuščanjem samo na podlagi serumskega kreatinina in iztisnega
deleža*. Izvirna klinična kohorta je opisana v povezani
dokumentaciji nabora podatkov. Naslov članka ne pomeni klinične potrditve.

Preverjeni vir vsebuje **299 vrstic, 203 ničle in 96 enic ciljne spremenljivke**. Kontrolna vsota SHA-256 datoteke CSV je:
SHA-256 je:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Uporabite [navodila za lokalno pripravo v učni uri 19](../19-Azure/README.md#acquire-and-prepare-the-data)
za pridobitev natančne razdelitve na 239 vrstic za učenje/in 60 vrstic za preizkus. Zagon tega majhnega lokalnega
pomožnega orodja je neobvezna priprava za to lekcijo z malo kode, ne pa učenje z Azure SDK.
Predavatelj lahko udeležencem, ki želijo povsem uporabiti uporabniški vmesnik,
posreduje pripravljene mape in manifest. Ne zamenjajte nabora podatkov tiho z
nepreverjenim.

Naložite samo `artifacts/train` mapo. Vsebuje `records.csv`, 11
osnovnih napovednih spremenljivk in `DEATH_EVENT`, ter datoteko `MLTable` . `MLTable` je majhna
besedilna datoteka z navodili za branje: določa ime datoteke CSV in njen ločilnik,
kodiranje, glave ter celoštevilski tip `DEATH_EVENT`. Besedilo CSV ne vsebuje
podatkov o tipih stolpcev. Brez izrecne pretvorbe v cela števila lahko Studio sklepa, da so oznake decimalne,
in jih zavrne za razvrščanje, tudi če je vsaka vrednost 0 ali 1.
Potek dela **Table (mltable)** v Studiu zahteva to datoteko poleg podatkov;
nalaganje samo datoteke CSV ne zadostuje.

Preverite, ali ta mapa vsebuje samo ti dve datoteki in ali je bila iz `time` odstranjena
iz datoteke CSV. Ohranite `artifacts/test/records.csv` in `request.json` lokalno
za končno vrednotenje. V testnem naboru je 19 pozitivnih primerov. Ne naložite celotne
mape artifacts, saj bi pomešali učne in testne vrstice.

## 2. Nastavitev majhnega eksperimenta v Studiu

Pred vstopom v Studio se dogovorite za obstoječi delovni prostor, naročnino,/skupino
virov, regijo, dovoljenja, ki jih je odobril skrbnik, kvoto procesorja, denarni proračun
in odgovorno osebo za čiščenje. Ne ustvarjajte delovnega prostora in ne zahtevajte široke vloge Owner
samo zato, da bi obšli napako pri dovoljenjih. Ponudba naročnine ali dobropis ne zagotavlja,
da bo ta eksperiment brezplačen.

Vpišite se v [Azure Machine Learning Studio](https://ml.azure.com) šele po
odobritvi. V [uradnem vodniku za delo brez kode](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
so opisani zasloni za ustvarjanje opravil, vendar uporablja **drug nabor podatkov**. Nekateri primeri uvedbe na
tej strani še vedno opisujejo streženje ACI z/onemogočenim preverjanjem pristnosti;
streženje; **teh nastavitev ne uporabljajte tukaj**. Naša izbirna uvedba namesto tega sledi
aktualnemu vodniku za upravljano končno točko MLflow.

Za interaktivno prijavo uporabite polni brskalnik in tam opravite morebitni poziv Windows Hello,
varnostnega ključa ali večfaktorske avtentikacije. Preverite **Profil** in **Preklopi
imenik** ter poskrbite, da brskalnik uporablja odobreni račun, imenik in naročnino.
Preverjanje pristnosti Azure CLI je ločeno: delujoča seja CLI ne potrjuje,
kateri račun uporablja Studio.

1. Izberite odobreni delovni prostor. Odprite **Avtorstvo → Samodejno strojno učenje → Novo
   opravilo samodejnega strojnega učenja**. V preverjenem čarovniku so nastavitve razvrščene pod **Učenje
   način**, **Osnovne nastavitve**, **Vrsta opravila in podatki**, **Nastavitve opravila**,
   **Računska zmogljivost** in **Pregled**. Če vas sistem pozove k izbiri načina, izberite samodejno učenje.
2. V razdelku **Osnovne nastavitve**, poimenujte eksperiment, na primer `heart-failure-education`
   in opravilu dodelite enolično ime, ki ga zabeležite.
3. V razdelku **Vrsta opravila in podatki**, izberite **Razvrščanje**. Za novo sredstvo
   izberite **Ustvari** in ga poimenujte `heart-failure-baseline-studio`. Če to ime
   že obstaja, pustite čarovnika za opravilo odprtega in odprite seznam **Podatki**
   v delovnem prostoru v drugem zavihku brskalnika. Izberite obstoječe sredstvo in nato
   **Nova različica** namesto ustvarjanja podvojenega imena. V obeh primerih ohranite
   **Table (mltable)** kot njegovo vrsto, nato izberite **Iz lokalnih datotek**.
4. Izberite odobreno shrambo podatkov, nato **Naloži mapo** in izberite samo
   `artifacts/train`. Njena datoteka `MLTable` mora se sklicevati na `./records.csv` z vejico kot
   ločilnikom, kodiranjem UTF-8, glavami v prvi vrstici in pretvorbo v cela števila za
   `DEATH_EVENT`; pomožno orodje za pripravo zapiše te nastavitve. Potrdite, da sta se obe
   datoteki naložili, pri čemer naj bo možnost
   **Prepiši, če že obstaja** izklopljena. Ta potek uporablja `MLTable`
   navodila za branje namesto ločenega zaslona za obliko CSV.
5. Preglejte in ustvarite podatkovno sredstvo. Novo sredstvo se začne z različico `1`; popravek
   ustvari novo različico. Zabeležite njegovo vrsto, ID in različico. Vrnite se v čarovnika za opravilo,
   in **osvežite** seznam podatkov ter znova izrecno izberite sredstvo:
   samo osvežitev lahko ohrani prejšnjo izbiro. Ne prepisujte datotek,
   ki podpirajo prejšnjo različico. Različno ime preprečuje zamenjavo s sredstvom MLTable iz učne ure 19.
   `heart-failure-baseline-train:1` Preverite, ali izvorna datoteka vsebuje 239 vrstic
   in 12 številskih stolpcev, oba razreda ciljne spremenljivke in ne vsebuje `time`, ter preglejte
   stolpce, ki jih Studio prebere, preden začnete učenje.
6. Kot ciljno spremenljivko izberite `DEATH_EVENT` in preverite, ali Studio prikazuje celoštevilski
   tip, ne pa **decimalnega**. Za primarno metriko izberite **AUCWeighted** kot primarno metriko
   (Zapis v SDK-ju: `AUC_weighted`). Izberite **navzkrižno preverjanje k-fold** in nastavite
   **Število navzkrižnih preverjanj** na **3**. Sprememba izbire podatkov lahko
   ponastavi to polje, zato ga pred oddajo znova preverite. Pustite **Testni podatki** nastavljeno na
   **Brez**; in ne uporabljajte zadržane testne datoteke za izbiro modela.
7. Odprite **Prikaži dodatne nastavitve konfiguracije**. Izbriši **Razloži najboljši
   model** in **Omogoči sestavljanje ansambla**. Izklopite **Uporabi vse podprte
   modele**, nato pa pod **LogisticRegression** in **RandomForest** izberite
   **Dovoljeni modeli**. Izbirno polje **Oznaka pozitivnega razreda** pustite
   prazno za samodejno izbiro. To je nastavitev modela, ne polje za prijavo: zaprite
   predloge upravitelja gesel in odstranite vse samodejno izpolnjene podatke računa.
   Shranite te nastavitve. Zabeležite enakovreden seznam izključitev, če vmesnik
   namesto tega ponuja to možnost.
8. Razširite razdelek **Omejitve**. Nastavite **Največje število preizkusov** na **3**, **Največje število vzporednih preizkusov**
   na **1**, **Največje število vozlišč** na **1**, **Časovna omejitev eksperimenta (minut)** na **20**
   in **Časovna omejitev iteracije (minut)** na **15**. Preverjeni vmesnik Studio
   zavrne časovne omejitve iteracij, krajše od 15 minut; v to polje ne vnesite petminutne
   omejitve iz primera SDK. Pred nadaljevanjem preverite, ali so prikazana sporočila o preverjanju
   vnosov.
9. Izberite odobreno gručo **procesorjev**, z najmanj **0**, in največ **1** vozlišč,
   ter **120 sekundami** do samodejnega zmanjšanja gruče v mirovanju. Ne uporabljajte stalno zagnanega
   računskega primerka ali nepreverjenih privzetih nastavitev brezstrežniške storitve. Dejansko vrsto SKU izberite
   šele po preverjanju pomnilnika, cene, razpoložljivosti v regiji in kvote.
10. Preden izberete **Oddaj učno opravilo**. preglejte vse nastavitve. Če trenutni uporabniški vmesnik ne more
    izraziti omejitev, se pred oddajo ustavite in uporabite izrecno konfiguracijo SDK v2
    iz učne ure 19, namesto da sprejmete neomejene privzete nastavitve.

Preverjeni vmesnik Studio ponuja stikalo za zlaganje, ne pa ločenega stikala za glasovanje.
Obe metodi združujeta naučene modele; samo izklop zlaganja še ne
dokazuje, da je glasovanje izklopljeno. Opravilo ansambla z glasovanjem lahko po
iskalnih preizkusih opravi še dodatno delo. Profil SDK iz učne ure 19 izrecno onemogoči obe metodi in
uporablja petminutne časovne omejitve preizkusov. Izberite profil, ki ustreza vašemu odobrenemu
proračunu, in ne obravnavajte teh dveh konfiguracij kot enakih.

Spremljajte opravilo in stroške. Po 30-minutni omejitvi skupnega časa prekličite nedokončan
zagon v Studiu, preverite preklic in nato počistite vire. Časovne omejitve iskanja niso
stroga zgornja meja stroškov: dodeljevanje virov, pojasnila in drugi postopki lahko podaljšajo čas
in povečajo stroške. Majhen proračun lahko upravičeno poteče, ne da bi nastal uspešen model.

## 3. Preglejte rezultat, ne le lestvice najboljših

Ko nadrejeno opravilo doseže stanje **Dokončano**, odprite razdelek **Modeli in podrejena opravila** ter preglejte
metriko izbranega preizkusa v razdelku **Metrike**. Zabeležite ID-je nadrejenega in podrejenega opravila, različico učnih
podatkov, razrešeno različico okolja, metriko in metodo preverjanja.
Poleg AUC preglejte še matriko zamenjav in priklic za posamezne razrede.

»Najboljši« pomeni najboljšega med preizkušenimi modeli glede na to metriko, ne pa najboljšega možnega,
nepristranskega ali klinično veljavnega. Pojasnila značilk opisujejo vedenje prilagojenega modela,
ne pa vzročnih povezav. Ustvarjanje pojasnil je izbirno opravilo z
ločeno določenim proračunom.

V razdelku **Izhodi in dnevniki**, izbranega podrejenega opravila poiščite mapo modela MLflow
ki vsebuje `MLmodel`, njegov podpis, `conda.yaml`, `python_env.yaml`,
`requirements.txt` in shranjeni model. Poleg imen značilk preberite tudi
metapodatke izvajalnega okolja; okolje za učenje je ločeno od vašega lokalnega okolja
Python.

V orodni vrstici podrejenega opravila odprite meni **Več ukazov → Registriraj model**. Izberite imenovani
izhod, ki vsebuje to mapo, potrdite vrsto **MLflow** in vnesite ime ter različico modela. Preden izberete
Registriraj **Registriraj**. sledite povezavi do uspešnega zaključka in preverite
vrsto in različico modela ter povezavo **Opravilo, ki ga je ustvarilo** glede na izbrano podrejeno opravilo.
Če artefakti manjkajo, raziščite opravilo, namesto da izberete
naključni pickle&#46; Primerjajte z
[uradnim vodnikom za registracijo](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; Izbirna uvedba HTTPS in čiščenje

Učno uro lahko dokončate, ne da bi pustili delujočo spletno storitev&#46;
Uvedba je izbirna in zanjo velja ločena kvota/dovoljenj/in proračunski prag&#46;
Upravljani spletni primerki lahko povzročajo stroške tudi, ko ne prejemajo zahtev&#46;

Če želite preizkusiti sklepanje, izberite **Endpoints → Real-time endpoints → Create** in izberite
registrirani model MLflow&#46; Izberite **More options** namesto da takoj
pošljete obrazec za hitro uvedbo&#58; privzeto so bila označena tri primerka&#46;
V razdelku **Endpoint**, izberite enolično ime, **Managed** compute in **Microsoft Entra
token-based (Azure AD)** authentication (`aad_token`)&#46; Preverite, ali ima prijavljena
identiteta dovoljenje za točkovanje&#46; Pred pošiljanjem preglejte nastavitve uvedbe in računskih virov,
vključno s točno enim odobrenim primerkom za streženje&#46;

Uvedba MLflow brez kode lahko iz modela ustvari okolje za točkovanje&#46;
Preden dovolite gradnjo, preglejte odvisnosti in odobrene vire paketov v svoji organizaciji&#46;
Lekcija 19 namesto tega zagotovi razrešeno okolje, ki ga je pripravila Microsoftova ekipa,
z izrecnim adapterjem za točkovanje, ter preveri prenesene artefakte
modela&#46;

Korak **Code + environment** čarovnika za napredno konfiguracijo vsebuje stikalo **Customize environment
in scoring script** &#46; Za to izrecno pot izberite
[adapter za točkovanje iz lekcije 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) in natančno kurirano različico okolja,
zabeleženo za model&#46; Ne izberite najnovejše različice v izbirniku&#46; V preverjenem vmesniku je bila navedena
vendar `ai-ml-automl:65` ; filtriranje za razrešeno različico modela
ni vrnilo nobenih rezultatov&#46; Stran različice v registru in referenca SDK sta `41` bili še vedno na voljo&#46; Če zahtevana
različica ali nastavitve preverjanja pristnosti v čarovniku niso na voljo, se ustavite, preden izberete
Deploy
**,** in z odobritvijo uporabite izrecno konfiguracijo SDK iz lekcije 19; ne
izklopite preverjanja pristnosti in ne gradite nepregledanega nadomestnega okolja&#46;

Zabeležite, ali je bila uvedba ustvarjena prek Studia ali SDK&#45;ja&#46; Nato preverite
dejansko okolje za streženje in podpis modela glede na 11&#45;značilni
zahtevek&#46; Počakajte, da uvedba doseže stanje **Succeeded**; V preverjenem vmesniku
ni bilo prikazano **Test** med ustvarjanjem uvedbe&#46; Odprite **Test**,
, izrecno izberite želeno uvedbo in prilepite pripravljeni `request.json`.
Ta krajši primer prikazuje enako strukturo z eno vrstico&#58;

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Zgornja vrstica je sintetična in prikazuje samo obliko&#46; V zahtevek nikoli ne vključite ciljnega
ali naknadnega trajanja&#46; Ta `input_data` ovojnica ustreza streženju MLflow brez kode
in adapterju iz lekcije 19; drugi skripti po meri lahko zahtevajo
drugačno obliko&#46; Preverite, ali se URI
končne točke začne z **HTTPS**, ; preverjanje TLS mora ostati vklopljeno, poverilnic pa nikoli
ne prilepite v shranjeni zvezek&#46;

Izberite **Test** in preglejte dejanski odgovor&#46; Če se na plošči prikaže
**Network Error**, , tega sporočila ne štejte za napoved in ne spreminjajte
preverjanja pristnosti, TLS&#45;a ali zaščite brskalnika, da bi sporočilo izginilo&#46; Zabeležite
napako brskalnika ločeno od morebitnih odobrenih preverjanj SDK prek/HTTPS&#46; Med
preverjanjem je zahtevek z eno vrstico iz rezerviranega testnega nabora uspel prek
preverjenega HTTPS, toda ista zahteva je v Studiu prikazala
**Failed to test model: Network Error**.

Pričakujte eno oznako razreda za vsako vrstico, ne pa zagotovljenega `[true, false]` zaporedja&#46; Vrednost nič
pomeni, da je prilagojeni model izbral razred »med spremljanjem ni bila zabeležena smrt«;
to pa ne potrjuje, da je oseba varna ali da ne bo doživela srčnega infarkta&#46; Uporabite
dejanske oznake zadržanega nabora za enkratno poročanje o točnosti, priklicu in osnovni vrednosti večinskega
razreda&#46; Zabeležite negotovost, namesto da bi prilagajali model končnemu testnemu naboru&#46;

Po preizkusu ali po neuspešni uvedbi izbrišite **samo končno točko in uvedbe**
te vaje&#46; Prekličite nedokončana opravila, izbrišite namensko gručo za učenje
in ustavite oziroma/izbrišite morebitne ločeno ustvarjene računske primerke&#46; Preverite, da ta
imena niso več prisotna in da ne deluje nobeno vozlišče&#46; Zabeležite potrdilo o čiščenju&#46; Naloženi
podatki, sredstva modela, shramba, slike registra in dnevniki lahko še vedno povzročajo stroške;
arhiviranje sredstev ne izbriše njihovih podatkov&#46; Preden izbrišete celotno skupino virov,
ločeno potrdite, da vsi viri pripadajo tej vaji&#46;
Mehko brisanje v storitvi Azure ML lahko zadrži ime odstranjenega delovnega prostora; za novo
začasno vajo uporabite novo ime, namesto da obnovite ali trajno izbrišete
delovni prostor, katerega lastništva niste preverili&#46;

## Povežimo vse skupaj

Studio in SDK v2 izražata enake odločitve strojnega učenja, čeprav se njuna čarovnika za
podatkovna sredstva razlikujeta&#46; Skupaj hranite izvirni zgoščeni zapis podatkov, manifest pripravljene delitve, natančne
ID&#45;je sredstev/in različice, opravilo,/okolje,/ID&#45;je modelov, vrednotenje in podatke o čiščenju&#46;

11&#46; decembra 2026 je bil v celotnem poteku v brskalniku naložen pripravljeni učni
nabor podatkov, ustvarjena popravljena različica sredstva s celoštevilskim ciljem in poslano eno omejeno
opravilo v Studiu&#46; Končano je bilo v približno 12 minutah&#46; Na lestvici najboljših sta bili dve
preizkusni izvedbi RandomForest in zmagovalna VotingEnsemble, z navzkrižnim preverjanjem
utežen AUC **0.7644**. &#46; Pred registracijo prek Studia so bili pregledani rezultati zmagovalca, datoteke MLflow in metapodatki izvajalnega okolja&#46;
so bili pregledani pred registracijo prek Studia&#46;

Surova matrika zmede je združila tri validacijske pregibe&#46; Vrstice predstavljajo prave
oznake, stolpci pa napovedane oznake&#58;

| Pravi razred | Napovedani 0 | Napovedani 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Za razred 1 je **priklic** delež dejanskih pozitivnih primerov, ki so bili odkriti&#58;
`38 / (39 + 38)`, oziroma **49.35%**. &#46; To je koristen opomin, da modela ne smemo
ocenjevati samo po AUC&#46; Ti števci opisujejo vrstice navzkrižnega preverjanja učnih podatkov,
ne pa 60&#45;vrstičnega zadržanega testnega nabora&#46; Razmerja, izračunana iz združenih števcev, se lahko tudi
razlikujejo od povprečij meritev po posameznih pregibih v Studiu&#46;

Čarovnik za končno točko je bil pregledan ločeno&#58; na voljo sta bila preverjanje pristnosti Entra in skript
za točkovanje po meri, vendar natančno kurirano izvajalno okolje ni bilo navedeno&#46;
Odobrena nadomestna možnost SDK je uvedla model, registriran v Studiu, skupaj z adapterjem
za predmet in natančnim izvajalnim okoljem&#46; Klic SDK in preverjeni HTTPS sta vrnila
enakih 60 napovedi za zadržani nabor&#46; Zahteve z manjkajočimi stolpci in prevelikimi celoštevilskimi vrednostmi
so bile zavrnjene s HTTP 424 in stanjem modela 400 ter niso bile štete kot napovedi&#46;

Na tem nedotaknjenem zadržanem naboru je bila točnost **71.67%**, v primerjavi z **68.33%**
osnovno vrednostjo večinskega razreda&#46; Priklic razreda smrti je bil **26.32%** (5 od 19 primerov);
priklic razreda brez smrti pa **92.68%** (38 od 41)&#46; To so druge vrstice in
meritve od tistih v zgornjih rezultatih navzkrižnega preverjanja&#46; Zbrane so bile samo oznake razredov,
zato AUC za zadržani nabor ni bil izračunan&#46;

Po uvedbi je bil pregledan izvorni zavihek Test&#46; Zahteva, ki jo je sprožil uporabnik,
je prikazala **Failed to test model: Network Error**, , zato sklepanje v brskalniku kljub uspešnim preverjanjem storitve ostaja
nepreverjeno&#46; To ne pomeni, da je bila uvedba izvedena samo prek uporabniškega vmesnika ali da je bila uspešna v celoti prek uporabniškega vmesnika&#46; Za ločene rezultate
modela, naučenega s SDK&#45;jem, glejte lekcijo 19&#46; Še vedno morate preveriti lastno kvoto, dovoljenja, združljivost
okolja, uvedbo, stroške in čiščenje; prejšnje preverjanje ni zagotovilo niti klinično
potrjevanje&#46;
&#46;

## Čas za vajo

Dokončajte [nalogo](assignment.md)&#46; Če dostop do oblaka ni na voljo, oddajte
podatkovno pogodbo in opisan načrt konfiguracije, pri čemer jasno označite blokirane korake v živo;
ne izmišljajte si posnetkov zaslona ali meritev&#46;

Več o klasičnem strojnem učenju najdete v Microsoftovem učnem načrtu
[ML for Beginners za klasifikacijo](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
&#46; Dopolnjuje koncepte vrednotenja, ne spreminja pa platforme te lekcije&#46;

Za ločeno izbirno temo si oglejte Microsoftov tečaj
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
&#46; Njegove lekcije o generativnih aplikacijah umetne inteligence ne nadomeščajo tega klasičnega poskusa v Azure ML
Studiu in nalogi ne dodajajo novih zahtev&#46;

## Prikaz rešitve

Svojo konfiguracijo primerjajte s tabelo in omejenimi nastavitvami opravila v
[lekciji 19](../19-Azure/README.md)&#46; Referenčni primer vključuje preverjanja lokalnih zahtev
in izbirni zaščiteni potek v Azure&#46; Drugačen zmagovalni algoritem ali
napoved sama po sebi ne pomeni napake&#46;

Namesto tega preverite, ali so ciljne/značilke pravilne, testni nabor zadržan,
meritve končne, izvor podatkov zabeležen in čiščenje preverjeno&#46; Manjkajočo kvoto
ali neuspešno učno izvajanje pošteno dokumentirajte&#46;

## Preverjanje znanja

1. Zakaj je treba naknadno meritev izključiti iz osnovne napovedi?
2. Zakaj visok validacijski AUC ne dokazuje klinične uporabnosti?

## Povzetek poglavja

Odločitve o naboru podatkov ste povezali s potekom AutoML v Studiu in se naučili
razlikovati med majhnim izobraževalnim poskusom in operativnim sistemom&#46; V
naslednji lekciji boste iste odločitve izrazili s podprtim SDK v2&#46;

[Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Pregled in samostojno učenje

Viri, pregledani 11&#46; decembra 2026&#58;

- [Konfiguracija AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Upravljane končne točke MLflow in oblika vnosa](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Preverjanje pristnosti spletnih končnih točk](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Nabor podatkov UCI in navedba vira](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Starejši posnetki zaslona v repozitoriju so zgodovinske ilustracije, ne dokaz
trenutnega delovanja uporabniškega vmesnika&#46; Ne pomeni se, da bodo Azure Container Instances ukinjeni;
ta tečaj zdaj uporablja preverjene upravljane končne točke&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->