# Dátová veda v cloude: spôsob s minimom kódu/a bez kódu

## Úvod

Precvičili ste si zaznamenávanie, analýzu a prezentovanie údajov. Teraz použite tieto
isté rozhodnutia v **Azure Machine Learning Studio** a nakonfigurujte klasický
tabuľkový experiment AutoML. AutoML skúša algoritmy a nastavenia; vy stále
rozhodujete, či sú údaje, cieľová premenná a vyhodnotenie vhodné.

Lokálnu prípravu možno dokončiť bez účtu Azure. Tréning a
voliteľné nasadenie využívajú spoplatnené prostriedky a vyžadujú výslovné povolenie.
Vytvorenie údajov, časovo obmedzený tréning, kontrola výsledkov a registrácia modelu boli
overené v úplnom prehliadači. Voliteľné poskytovanie prešlo kontrolami SDK a HTTPS,
no panel Test v prehliadači nahlásil chybu siete. Záznam o nasadení a
overení nižšie vysvetľuje toto obmedzenie. Označenia v používateľskom rozhraní sa môžu líšiť; použite
prepojené oficiálne príručky a zaznamenajte rozdiely namiesto odhadovania pri
spoplatnenej operácii.

[Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Ciele vzdelávania

Opíšete problém klasifikácie, skontrolujete verzionovaný dátový prostriedok,
nakonfigurujete malé vyhľadávanie AutoML a interpretujete jeho výsledky validácie. Tieto
zručnosti možno využiť aj v pracovnom postupe Python SDK v2 na rovnakej platforme v lekcii 19.

Naučíte sa tiež oddeliť tréning od voliteľnej inferencie a viesť záznam o
čistení. Úspešná akcia v rozhraní nedokazuje, že je model
bezpečný alebo užitočný pre navrhovanú populáciu.

## Základy konceptov

Experiment **experiment** zoskupuje súvisiace tréningové úlohy. Úloha **úloha** je konkrétny beh
a jej **podriadené úlohy** sú skúšobné behy, ktoré testujú rôzne modely. Dátový **údajový
prostriedok** označuje množinu údajov a jej verziu, aby ste mohli neskôr sledovať vstupy.

V našom príklade používame historickú množinu údajov Heart Failure Clinical Records.
`DEATH_EVENT` je úmrtie počas sledovania u pacientov, ktorí už mali srdcové
zlyhanie – nie infarkt ani vznik srdcového zlyhania. Ide iba o vzdelávacie
cvičenie, nie o službu na lekárske predpovede. Dĺžka sledovania sa líši,
kohorta je malá a cvičenie binárnej klasifikácie nenahrádza analýzu prežívania
ani klinickú validáciu.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Pochopenie a príprava údajov

Najprv sa rozhodnite, ktoré údaje by boli dostupné v čase vytvorenia predpovede. V tomto
cvičení používame základné merania a vylučujeme dĺžku sledovania `time`.
Zahrnutie merania, ktoré je známe až neskôr, predstavuje **únik informácií
z budúcnosti**: môže zlepšiť výsledky validácie bez toho, aby pomohlo skutočnej predikcii.

Pôvodný súbor CSV má týchto 13 stĺpcov. Binárne číselné stĺpce ponechajte ako 0/1;
svojvoľne ich nekonvertujte na reťazce ani booleovské hodnoty JSON medzi
tréningom a inferenciou.

| Stĺpec | Význam / jednotky |
| --- | --- |
| `age` | Vek v rokoch |
| `anaemia` | Pokles počtu červených krviniek alebo hemoglobínu, kódovaný ako 0/1 |
| `creatinine_phosphokinase` | Hladina enzýmu CPK, mcg/L podľa opisu zdroja |
| `diabetes` | Ukazovateľ cukrovky, 0/1 |
| `ejection_fraction` | Percentuálny podiel krvi vypudenej zo srdca pri každom stiahnutí |
| `high_blood_pressure` | Ukazovateľ hypertenzie, 0/1 |
| `platelets` | Krvné doštičky, tisíce na/ml podľa opisu zdroja |
| `serum_creatinine` | Sérový kreatinín, mg/dl |
| `serum_sodium` | Sérový sodík, mEq/l |
| `sex` | Binárne kódovanie pohlavia použité v zdroji; nevyvodzujte z neho komplexnú definíciu rodu |
| `smoking` | Ukazovateľ fajčenia, 0/1 |
| `time` | Obdobie sledovania v dňoch; vylúčte z prediktorov pri základnom meraní |
| `DEATH_EVENT` | Úmrtie počas sledovania, 0/1; cieľová premenná, nikdy nie vstupná vlastnosť |

Použite [množinu údajov UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([stiahnutý súbor ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Zrkadlo [na Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
je alternatívnym zdrojom iba v prípade, že sa súbor CSV zhoduje s kontrolným súčtom uvedeným nižšie.
Zachovajte uvedenie autora podľa [licencie CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
a citujte zdroj: Chicco a Jurman (2020), *Strojové učenie dokáže predpovedať
prežívanie pacientov so srdcovým zlyhaním iba zo sérového kreatinínu a ejekčnej
frakcie*. Pôvodná klinická kohorta je opísaná v prepojenej
dokumentácii množiny údajov. Názov článku neznamená klinické odporúčanie.

Overený zdroj obsahuje **299 riadkov, 203 nulových hodnôt a 96 jednotiek cieľovej premennej**. Kontrolný súčet SHA-256 súboru CSV je:
SHA-256 je:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Použite [pokyny na lokálnu prípravu v lekcii 19](../19-Azure/README.md#acquire-and-prepare-the-data)
na získanie presného tréningového rozdelenia s 239 riadkami/a testovacieho rozdelenia so 60 riadkami. Spustenie tohto malého lokálneho
pomocného skriptu je voliteľnou prípravou na túto lekciu s minimom kódu, nie tréningom pomocou Azure SDK.
Lektor môže poskytnúť pripravené priečinky a manifest študentom, ktorí
uprednostňujú výlučne používateľské rozhranie. Potichu nenahrádzajte údaje neoverenou
množinou údajov.

Nahrajte iba priečinok `artifacts/train` priečinok. Obsahuje `records.csv`, s 11
základnými prediktormi a `DEATH_EVENT`a súbor `MLTable` . `MLTable` je malý
textový súbor s pokynmi na čítanie: uvádza názov súboru CSV a určuje jeho oddeľovač,
kódovanie, hlavičky a celočíselný typ `DEATH_EVENT`. Text CSV neobsahuje informácie o typoch
stĺpcov. Bez výslovnej konverzie na celé čísla môže Studio odvodiť desatinné
štítky a odmietnuť ich pri klasifikácii, aj keď všetky hodnoty sú 0 alebo 1.
Pracovný postup **Table (mltable)** v Studio vyžaduje tento súbor spolu s údajmi;
samotné nahratie súboru CSV nestačí.

Skontrolujte, či tento priečinok obsahuje iba tieto dva súbory a či bol `time` odstránený zo súboru CSV.
Ponechajte `artifacts/test/records.csv` a `request.json` lokálne
na konečné vyhodnotenie. V testovacej množine je 19 kladných prípadov. Nenahrávajte celý priečinok
artefaktov, v ktorom by sa zmiešali tréningové a testovacie riadky.

## 2. Konfigurácia malého experimentu v Studio

Pred vstupom do Studio si dohodnite existujúci pracovný priestor, predplatné,/skupinu prostriedkov,
oblasť, povolenia schválené správcom, kvótu CPU, peňažný rozpočet
a osobu zodpovednú za vyčistenie. Nevytvárajte pracovný priestor ani nežiadajte rozsiahlu rolu Owner
len na obídenie chyby povolení. Ponuka predplatného ani kredit
nezaručujú, že tento experiment bude bezplatný.

Prihláste sa do [Azure Machine Learning Studio](https://ml.azure.com) až po
schválení. V [oficiálnom návode bez kódu](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
sú zdokumentované obrazovky na vytvorenie úlohy, ale používa sa v ňom **iná množina údajov**. Niektoré z
príkladov nasadenia na tejto stránke stále opisujú poskytovanie cez ACI/s vypnutým overovaním
toto **nastavenie tu nepoužívajte**. Naše voliteľné nasadenie sa namiesto toho riadi
aktuálnou príručkou pre spravovaný koncový bod MLflow.

Na interaktívne prihlásenie použite plnohodnotný prehliadač a dokončite v ňom prípadnú výzvu Windows Hello,
bezpečnostného kľúča alebo viacfaktorového overenia. Skontrolujte **Profil** a **Prepnúť
adresár** aby prehliadač používal schválený účet, adresár a predplatné.
Overovanie v Azure CLI je samostatné: funkčná relácia CLI nepotvrdzuje,
ktorý účet používa Studio.

1. Vyberte schválený pracovný priestor. Prejdite na **Tvorba → Automatizované strojové učenie → Nová
   úloha automatizovaného strojového učenia**. V overenom sprievodcovi sú nastavenia zoskupené v častiach **Metóda
   tréningu**, **Základné nastavenia**, **Typ úlohy a údaje**, **Nastavenia úlohy**,
   **Výpočtové prostriedky** a **Kontrola**. Ak sa zobrazí výzva na výber metódy, zvoľte automatizovaný tréning.
2. V časti **Základné nastavenia**, pomenujte experiment, napríklad `heart-failure-education`
   a úlohe priraďte jedinečný názov, ktorý si zaznamenáte.
3. V časti **Typ úlohy a údaje**, vyberte **Klasifikácia**. Pri vytváraní nového prostriedku
   vyberte **Vytvoriť** a pomenujte ho `heart-failure-baseline-studio`. Ak tento názov
   už existuje, nechajte sprievodcu úlohou otvoreného a v inej karte prehliadača otvorte zoznam **Údaje**
   pracovného priestoru. Vyberte existujúci prostriedok a namiesto toho zvoľte
   **Nová verzia** . V oboch prípadoch ponechajte typ
   **Table (mltable)** a potom vyberte **Z lokálnych súborov**.
4. Vyberte schválené úložisko a potom **Nahrať priečinok** a vyberte iba
   `artifacts/train`. Jeho súbor `MLTable` musí odkazovať na `./records.csv` s oddeľovačom čiarka,
   kódovaním UTF-8, hlavičkami v prvom riadku a konverziou na celé číslo pre
   `DEATH_EVENT`; tieto nastavenia vytvorí pomocný skript na prípravu. Potvrďte, že sa oba
   súbory úspešne nahrali, a nechajte možnosť
   **Prepísať, ak už existuje** vypnutú. Tento postup používa `MLTable`
   pokyny na čítanie namiesto samostatnej obrazovky formátu CSV.
5. Skontrolujte a vytvorte dátový prostriedok. Nový prostriedok začína verziou `1`; oprava
   vytvorí novú verziu. Zaznamenajte jeho typ, ID a verziu. Vráťte sa do sprievodcu úlohou,
   kliknite na **Obnoviť** v zozname údajov a výslovne znova vyberte prostriedok:
   samotné obnovenie môže ponechať predchádzajúci výber. Neprepisujte súbory
   podkladov staršej verzie. Odlišný názov zabráni zámene s MLTable z lekcie 19.
   `heart-failure-baseline-train:1` Skontrolujte, či zdrojový súbor obsahuje 239 riadkov
   a 12 číselných stĺpcov, obe triedy cieľovej premennej a neobsahuje `time`, a pred tréningom skontrolujte
   stĺpce, ktoré Studio načítalo.
6. Vyberte `DEATH_EVENT` ako cieľovú premennú a skontrolujte, či Studio uvádza celočíselný
   typ, nie **Desatinné číslo**. Ako primárnu metriku vyberte **AUCWeighted** ako primárnu metriku
   (Zápis v SDK: `AUC_weighted`). Vyberte **krížovú validáciu k-fold** a nastavte
   **Počet krížových validácií** na **3**. Zmena výberu údajov môže
   vynulovať toto pole, preto ho pred odoslaním znova skontrolujte. Ponechajte **Testovacie údaje** ako
   **Žiadne**; nepoužívajte odložený testovací súbor na výber modelu.
7. Otvorte **Zobraziť ďalšie nastavenia konfigurácie**. Zrušte začiarknutie možnosti **Vysvetliť najlepší
   model** a možnosti **Povoliť skladanie súboru modelov**. Vypnite možnosť **Použiť všetky podporované
   modely**, a potom v časti **Povolené modely** vyberte **LogisticRegression** a
   **RandomForest**. Voliteľnú položku **Označenie kladnej triedy** ponechajte prázdnu, aby sa hodnota vybrala
   automaticky. Ide o nastavenie modelu, nie prihlasovacie pole: zatvorte
   návrhy správcu hesiel a odstráňte všetky automaticky vyplnené údaje účtu.
   Uložte tieto nastavenia. Zaznamenajte ekvivalentný zoznam blokovaných modelov, ak
   vaše rozhranie ponúka túto možnosť.
8. Rozbaľte **Limity**. Nastavte **Maximálny počet skúšok** na **3**, **Maximálny počet súbežných skúšok**
   na **1**, **Maximálny počet uzlov** na **1**, **Časový limit experimentu (minút)** na **20**
   a **Časový limit iterácie (minút)** na **15**. Overené rozhranie Studio
   odmieta časové limity iterácie kratšie ako 15 minút; do tohto poľa nekopírujte
   päťminútový limit z príkladu SDK. Pred pokračovaním skontrolujte, či sa nezobrazujú inline validačné hlásenia.
   Pred pokračovaním skontrolujte validačné hlásenia.
9. Vyberte schválený procesorový **výpočtový klaster**, s minimálne **0**, a maximálne **1** jedným uzlom,
   a nastavte **120 sekúnd** pred automatickým zmenšením pri nečinnosti. Nepoužívajte trvalo spustenú
   výpočtovú inštanciu ani neschválené predvolené nastavenia bezserverového výpočtu. Konkrétnu SKU vyberte
   až po kontrole pamäte, ceny, kapacity v oblasti a kvóty.
10. Pred **odoslaním tréningovej úlohy**. skontrolujte všetky nastavenia. Ak aktuálne používateľské rozhranie nedokáže
    vyjadriť limity, pred odoslaním sa zastavte a použite výslovnú
    konfiguráciu SDK v2 z lekcie 19 namiesto prijatia neobmedzených predvolených nastavení.

Overené rozhranie Studio ponúka prepínač skladania, ale nie samostatný prepínač hlasovania.
Obe metódy kombinujú natrénované modely; samotné vypnutie skladania neznamená,
že je vypnuté hlasovanie. Úloha s hlasovacím súborom modelov môže po
skúšobných behoch vyhľadávania pridať ďalšiu prácu. Profil SDK z lekcie 19 výslovne vypína obe metódy a
používa päťminútové časové limity skúšobných behov. Vyberte profil, ktorý zodpovedá vášmu schválenému
rozpočtu, a nepovažujte tieto dve konfigurácie za totožné.

Monitorujte úlohu a náklady. Ak po 30 minútach beh ešte nie je dokončený,
zrušte ho v Studio, overte zrušenie a potom vykonajte vyčistenie. Časové limity vyhľadávania nie sú
pevnou hornou hranicou výdavkov: príprava prostriedkov, vysvetlenia a ďalšie operácie môžu zvýšiť čas
aj náklady. Pri malom rozpočte sa môže stať, že sa úloha skončí bez úspešného modelu.

## 3. Skontrolujte výsledok, nielen poradie v rebríčku

Keď nadradená úloha dosiahne stav **Dokončené**, otvorte **Modely a podriadené úlohy** a skontrolujte
metriky **vybratej skúšobnej úlohy**. Zaznamenajte ID nadradenej a podriadenej úlohy, verziu tréningových
údajov, vyriešenú verziu prostredia, metriku a metódu validácie.
Okrem AUC skontrolujte maticu zámen a mieru úplnosti pre jednotlivé triedy.

„Najlepší“ znamená najlepší spomedzi vyskúšaných modelov podľa tejto metriky – nie najlepší možný,
nestranný ani klinicky platný. Vysvetlenia vlastností opisujú správanie natrénovaného modelu,
nie príčinné vzťahy. Vytváranie vysvetlení je voliteľná
úloha s osobitne vyčleneným rozpočtom.

V časti **Výstupy a denníky**, vybranej podriadenej úlohy nájdite priečinok modelu MLflow
obsahujúci `MLmodel`, jeho signatúru, `conda.yaml`, `python_env.yaml`,
`requirements.txt` a uložený model. Okrem názvov vlastností si prečítajte aj metadáta prostredia
na spustenie; tréningové prostredie je oddelené od vášho lokálneho prostredia Pythonu.
prostredia Pythonu.

Na paneli nástrojov podriadenej úlohy otvorte **Ďalšie príkazy → Registrovať model**. Vyberte pomenovaný
výstup obsahujúci daný priečinok, potvrďte **MLflow** typ a zadajte názov a verziu
modelu. Pred **registráciou**. skontrolujte odkaz na úspešné dokončenie a overte
typ a verziu modelu aj odkaz **Úloha, ktorou bol vytvorený** voči vybratej podriadenej úlohe.
Ak artefakty chýbajú, preskúmajte úlohu namiesto výberu
náhodný pickle. Porovnajte ho s
[oficiálnou príručkou na registráciu](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Voliteľné nasadenie cez HTTPS a vyčistenie

Tréningovú lekciu môžete dokončiť bez toho, aby ste nechali spustenú webovú službu.
Nasadenie je voliteľné a má samostatné kvóty/oprávnenia/a rozpočtovú bránu.
Spravované online inštancie môžu účtovať poplatky, aj keď neprichádzajú žiadne požiadavky.

Ak chcete vyskúšať inferenciu, použite **Koncové body → Koncové body v reálnom čase → Vytvoriť** a vyberte
registrovaný model MLflow. Vyberte **Ďalšie možnosti** namiesto okamžitého
odoslania panela rýchleho nasadenia: jeho predvolené začiarknuté nastavenie predstavovalo tri inštancie.
V časti **Koncový bod**, vyberte jedinečný názov, **Spravované** výpočtové prostriedky a **Microsoft Entra
na základe tokenu (Azure AD)** overovanie (`aad_token`). Overte, či má prihlásená
identita oprávnenie na vyhodnocovanie. Pred odoslaním skontrolujte nastavenia nasadenia a výpočtových prostriedkov,
vrátane presne jednej schválenej obslužnej inštancie.

Nasadenie bez kódu v MLflow dokáže vytvoriť prostredie na vyhodnocovanie z modelu.
Skontrolujte jeho závislosti a schválené zdroje balíkov vašej organizácie predtým, než
povolíte zostavenie. Lekcia 19 namiesto toho poskytuje vyriešené prostredie spravované spoločnosťou Microsoft
s explicitným adaptérom na vyhodnocovanie a overuje stiahnuté artefakty
modelu.

Krok **Kód + prostredie** sprievodcu pre pokročilých má možnosť **Prispôsobiť prostredie
a skript na vyhodnocovanie** prepnutia. Pri tejto explicitnej ceste vyberte
[adaptér na vyhodnocovanie z lekcie 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) a presnú spravovanú verziu prostredia
zaznamenanú pre model. Nenahrádzajte ju najnovšou verziou z výberu. V kontrolovanom rozhraní bola uvedená
možnosť `ai-ml-automl:65` ; filtrovanie podľa vyriešenej verzie modelu
však nevrátilo žiadne výsledky. Stránka verziovaného registra a referencia k súprave SDK zostali dostupné. Ak požadovaná `41` verzia alebo nastavenia overovania nie sú v sprievodcovi k dispozícii, pred
nasadením
zastavte a so schválením použite explicitnú konfiguráciu SDK z lekcie 19;
**nenasadzujte** bez overovania ani nevytvárajte neskontrolované náhradné prostredie.
Zaznamenajte, či bolo nasadenie vytvorené cez Studio alebo SDK. Potom skontrolujte

skutočné obslužné prostredie a podpis modelu vzhľadom na 11-príznakovú
požiadavku. Počkajte, kým nasadenie dosiahne stav
Úspešné **; v kontrolovanom rozhraní sa**; nezobrazila možnosť
Testovať **kým sa nasadenie ešte vytváralo. Otvorte** Testovať **, explicitne vyberte zamýšľané nasadenie a vložte pripravenú**,
Tento kratší príklad ukazuje rovnakú štruktúru s jedným riadkom: `request.json`.
Riadok vyššie je syntetický a slúži iba na ukážku tvaru. Do požiadavky nikdy nezahŕňajte cieľovú hodnotu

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

ani trvanie následného sledovania. Tento
formát obálky zodpovedá obsluhe MLflow bez kódu `input_data` a adaptéru z lekcie 19; iné vlastné skripty môžu vyžadovať
odlišný formát. Overte, či sa adresa URI
koncového bodu začína na
HTTPS **, ponechajte overovanie TLS zapnuté a nikdy**, nevkladajte prihlasovacie údaje do uloženého poznámkového bloku.
Vyberte

Testovať **a skontrolujte skutočnú odpoveď. Ak panel hlási** Chyba siete
**, nepovažujte túto správu za predikciu ani nemeňte**, overovanie, TLS či ochrany prehliadača, aby zmizla. Zaznamenajte zlyhanie
prehliadača oddelene od prípadných autorizovaných kontrol SDK cez
HTTPS. Počas/overovania sa požiadavka s jedným riadkom z vyhradenej testovacej množiny úspešne spracovala cez
overené HTTPS, ale to isté Studio zobrazilo
Testovanie modelu zlyhalo: Chyba siete
**Pre každý riadok očakávajte jeden štítok triedy, nie zaručenú**.

postupnosť. Nula `[true, false]` znamená, že natrénovaný model vybral triedu „bez zaznamenaného úmrtia počas následného sledovania“;
nepotvrdzuje, že je osoba v bezpečí alebo že nedostane infarkt. Skutočné
štítky z vyhradenej testovacej množiny použite raz na vykázanie presnosti, úplnosti a základnej hodnoty väčšinovej triedy. Zaznamenajte neistotu namiesto ladenia podľa konečnej testovacej množiny.
Po testovaní — alebo po neúspešnom nasadení — odstráňte
iba koncový bod a nasadenia tohto cvičenia.

Zrušte nedokončené úlohy, odstráňte vyhradený tréningový **klaster a zastavte**
odstráňte všetky samostatne vytvorené výpočtové inštancie. Overte, že tieto
názvy už neexistujú a že nie sú spustené žiadne uzly. Zaznamenajte potvrdenie o vyčistení. Nahraté/údaje, prostriedky modelov, úložisko, obrazy registra a denníky môžu byť naďalej spoplatnené;
archivácia prostriedkov neznamená odstránenie ich bajtov. Odstránenie celej skupiny prostriedkov
vyžaduje samostatné potvrdenie, že všetky prostriedky patria k tomuto cvičeniu.
Obdobie uchovávania po mäkkom odstránení v Azure ML môže rezervovať názov odstráneného pracovného priestoru; pre nové jednorazové cvičenie použite
nový názov namiesto obnovovania alebo trvalého odstraňovania pracovného priestoru, ktorého vlastníctvo ste neoverili.
Všetko spolu
Studio a SDK v2 vyjadrujú rovnaké rozhodnutia týkajúce sa ML, aj keď sa ich sprievodcovia dátovými prostriedkami líšia. Spolu uchovávajte pôvodný hash údajov, manifest pripraveného rozdelenia a presné
identifikátory prostriedkov

## verzie, úlohy,

prostredia,
identifikátory modelov, vyhodnotenie a informácie o vyčistení.
11. decembra 2026 nahral postup v plnom prehliadači pripravené tréningové/údaje, vytvoril opravenú verziu prostriedku s celočíselným cieľovým atribútom a odoslal jednu ohraničenú/úlohu Studio. Dokončila sa približne za 12 minút. Rebríček obsahoval dve skúšky/RandomForest a jednu víťaznú VotingEnsemble s krížovou validáciou, pričom

vážená AUC
Víťazove metriky, súbory MLflow a metadáta prostredia
sa skontrolovali pred jeho registráciou cez Studio.
Surová matica zámen združila tri validačné záhyby. Riadky predstavujú skutočné
štítky a stĺpce predikované štítky: **0.7644**. Skutočná trieda
Predikovaná 0

Predikovaná 1
Pre triedu 1 je

| úplnosť | podiel skutočných pozitívnych prípadov, ktoré sa našli: | , čiže |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

To je užitočné upozornenie, aby sme **model neposudzovali iba podľa AUC. Tieto počty opisujú riadky krížovej validácie tréningovej množiny,** nie 60-riadkovú testovaciu množinu vyhradenú na testovanie. Pomer vypočítaný zo súhrnných počtov sa môže
`38 / (39 + 38)`líšiť aj od priemerov metrík jednotlivých záhybov v Studio. **49.35%**. Sprievodca koncovým bodom sa skontroloval samostatne: overovanie Entra a vlastný
skript na vyhodnocovanie boli dostupné, ale presné spravované prostredie nebolo uvedené.
Schválená záložná možnosť cez SDK nasadila model zaregistrovaný v Studio s adaptérom kurzu
a presným prostredím. Volanie cez SDK aj overené HTTPS vrátili rovnakých 60 predikcií z vyhradenej testovacej množiny. Požiadavky s chýbajúcimi stĺpcami a nadmerne veľkými celými číslami

boli odmietnuté so stavovým kódom HTTP 424 a stavom modelu 400, nezapočítali sa ako predikcie.
Na tejto nedotknutej testovacej množine bola presnosť
v porovnaní so
základnou hodnotou väčšinovej triedy. Úplnosť pre triedu úmrtia bola
5 z 19 prípadov
a úplnosť pre triedu bez úmrtia bola

38 zo 41 **71.67%**, . Ide o iné riadky a **68.33%**
metriky než výsledky krížovej validácie uvedené vyššie. Zhromaždili sa iba štítky tried, **26.32%** (preto sa AUC na vyhradenej testovacej množine nevypočítala.);
Po nasadení sa skontrolovala natívna karta Testovať. Požiadavka vyvolaná používateľom **92.68%** (zobrazila)Testovanie modelu zlyhalo: Chyba siete
, takže inferencia v prehliadači zostáva
neoverená napriek úspešným kontrolám služby. Nejde o tvrdenie, že nasadenie prebehlo iba cez používateľské rozhranie, ani o úspešné fungovanie od začiatku do konca v používateľskom rozhraní. Odlišné výsledky modelu natrénovaného cez

SDK nájdete v lekcii 19. Stále treba overiť vlastnú kvótu, oprávnenia, kompatibilitu
prostredia, nasadenie, náklady a vyčistenie; predchádzajúca kontrola nie je zárukou ani klinickým overením. **Čas na precvičenie**, Dokončite
zadanie
. Ak nemáte prístup ku cloudu, odovzdajte
dátovú zmluvu a komentovaný plán konfigurácie a jasne označte nevykonané živé kroky ako zablokované; nevymýšľajte snímky obrazovky ani metriky.
Ďalšie informácie o klasickom strojovom učení nájdete v učebných materiáloch spoločnosti Microsoft
Učebné osnovy klasifikácie v kurze ML for Beginners

## . Dopĺňajú koncepty vyhodnocovania bez zmeny platformy tejto lekcie.

Ako samostatnú voliteľnú tému si pozrite materiály spoločnosti Microsoft [Generatívna umelá inteligencia pre začiatočníkov](assignment.md). Lekcie o aplikáciách generatívnej AI nenahrádzajú tento klasický experiment Azure ML Studio
ani nepridávajú požiadavky k zadaniu.
Ukážka riešenia

Porovnajte svoju konfiguráciu s tabuľkou a ohraničenými nastaveniami úlohy v
[lekcii 19](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Referenčný materiál obsahuje kontroly miestnych požiadaviek

a voliteľný zabezpečený pracovný postup Azure. Iný víťazný algoritmus alebo
[predikcia sama osebe neznamená chybu.](https://github.com/microsoft/generative-ai-for-beginners).
Skontrolujte, či sú cieľový atribút a
príznaky správne, testovacia množina bola vyhradená na testovanie,

## metriky sú konečné, pôvod je zaznamenaný a vyčistenie overené. Chýbajúca kvóta

alebo neúspešné spustenie tréningu sa má poctivo zdokumentovať.
[Kontrola vedomostí](../19-Azure/README.md)Prečo sa má meranie z následného sledovania vylúčiť zo základnej predikcie?
Prečo vysoká AUC pri validácii nedokazuje klinickú užitočnosť?
Zhrnutie kapitoly

Prepojili ste rozhodnutia o množine údajov s pracovným postupom AutoML v Studio a naučili ste sa/rozlišovať malé vzdelávacie experimenty od prevádzkových systémov. V
nasledujúcej lekcii vyjadríte tie isté rozhodnutia pomocou podporovanej súpravy SDK v2.
Záverečný kvíz

## Opakovanie a samoštúdium

1. Preskúmané zdroje k 11. decembru 2026:
2. Konfigurácia AutoML

## Koncové body MLflow spravované službou a formát vstupu

Overovanie online koncových bodov
Súbor údajov UCI a uvedenie zdroja
Staršie snímky obrazovky v úložisku sú historické ilustrácie, nie dôkaz aktuálneho správania používateľského rozhrania. Neznamená to, že Azure Container Instances prestávajú byť podporované;

[tento kurz teraz používa overené spravované koncové body.](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## náhodný pickle. Porovnajte ho s

oficiálnou príručkou na registráciu

- [4. Voliteľné nasadenie cez HTTPS a vyčistenie](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Tréningovú lekciu môžete dokončiť bez toho, aby ste nechali spustenú webovú službu.](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Nasadenie je voliteľné a má samostatné kvóty](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [oprávnenia](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

a rozpočtovú bránu.
Spravované online inštancie môžu účtovať poplatky, aj keď neprichádzajú žiadne požiadavky.
tento kurz teraz používa overené spravované koncové body.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->