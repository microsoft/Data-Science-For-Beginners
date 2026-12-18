# Dátová veda v cloude: Azure Machine Learning SDK v2

## Úvod

V lekcii 18 ste pomocou Azure Machine Learning Studio opísali trénovací
experiment. Tu opíšete tú istú klasickú úlohu klasifikácie tabuľkových údajov v
jazyku Python. Platformou je stále **Azure Machine Learning**, nie iná služba
AI.

Začnite lokálne: údaje môžete overiť a objekty SDK vytvoriť bez prihlásenia
alebo platenia. Trénovanie a voliteľné nasadenie sú samostatné, výslovne
schválené kroky. **Offline kontroly nedokazujú, že cloudová úloha alebo koncový bod
funguje.**

[Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Vzdelávacie ciele

Prepojíte fázy zberu, analýzy a údržby životného cyklu s
verzionovanými prostriedkami Azure ML. Verzia je pomenovaná snímka, ktorá umožňuje
určiť, ktoré vstupy vytvorili daný výsledok.

Na konci budete vedieť pripraviť rozdelenie zohľadňujúce únik údajov, opísať ohraničenú
úlohu AutoML, sledovať pôvod údajov/úlohy/prostredia/modelu a vysvetliť, ako otestovať a
odstrániť voliteľný spravovaný koncový bod s overovaním.

## Základné pojmy

Cieľová premenná `DEATH_EVENT` znamená **úmrtie počas sledovania u pacientov so srdcovým
zlyhávaním**. Neznamená infarkt ani začiatok srdcového zlyhávania. Tento
malý historický súbor údajov slúži na vzdelávanie, nie na diagnostiku, triedenie pacientov ani liečbu.
Rôzne dĺžky sledovania a vybraná populácia obmedzujú možnosť zovšeobecnenia.

Z prediktorov vynechávame `time` (dĺžku sledovania) pretože v navrhovanom počiatočnom čase predikcie nie je
známa. Jej odstránením sa toto cvičenie nemení
na overený klinický model. Významy príznakov, uvedenie zdroja a [príslušné nastavenia Studio nájdete v lekcii 18](../18-Low-Code/README.md) a
jej sprievodných materiáloch.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Pripravte lokálne prostredie

Pre notebooky použite prostredie Python z kurzu. Dodatočný
[cloudový profil](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) nainštalujte do izolovaného prostredia, nie do
prostredia, v ktorom beží produkčná aplikácia. Python 3.10–3.13 spĺňa tieto
požiadavky klientskych balíkov; vzdialene spravované trénovacie prostredie AutoML
je iné prostredie.

Stabilné verejné vydania overené **11. decembra 2026** sú
`azure-ai-ml==1.35.2` a `azure-identity==1.27.1`. „SDK v2“ označuje generáciu API;
verzia `1.x` balíka z neho **nerobí** SDK v1. Vyradená cesta
`azureml.core`/`azureml-sdk` sa nepoužíva. Nekopírujte jej príklady `AutoMLConfig`,
`AciWebservice` ani `Model.deploy` do tohto notebooku.

Z `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Tieto testy vytvárajú a serializujú skutočné entity SDK s blokovaným sieťovým prístupom.
Odmietajú aj nesprávne vytvorené vstupy na skórovanie. Nevykonávajú autentifikáciu, neodosielajú
úlohy ani neoverujú oprávnenia služby.

### Získajte a pripravte údaje

Stiahnite [ZIP UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
a rozbaľte `heart_failure_clinical_records_dataset.csv` do `artifacts/source`.
Rovnaké bajty môžete získať aj z [kurzového zrkadla na Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Nenahrávajte osobné údaje pacientov. Zdrojové bajty boli overené voči tomuto SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skript [na prípravu](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) kontroluje tento kontrolný súčet, 13 zdrojových
stĺpcov, konečné číselné hodnoty, 299 riadkov a počty cieľových hodnôt (203 núl, 96 jednotiek).
Odlišný stiahnutý súbor treba preskúmať, nie ho bez upozornenia prijať ako verziu 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Zapíše 239 trénovacích a 60 vyhradených testovacích riadkov, súbor `MLTable` vedľa každého CSV,
`request.json` a `data-manifest.json`. MLTable opisuje spôsob čítania tabuľky.
Každý súbor výslovne prevádza `DEATH_EVENT` na celé číslo: text CSV
nedeklaruje typy stĺpcov a Studio pri klasifikácii odmieta cieľové hodnoty
odvodené ako desatinné čísla. Tento pokyn na čítanie neprepisuje hodnoty CSV.
SDK nahrá priečinok iba vtedy, keď údaje výslovne zaregistrujete.

Rozdelenie používa v každej cieľovej triede počiatočnú hodnotu 42 a obsahuje 19 pozitívnych testovacích prípadov.
Túto testovaciu množinu nepoužívajte pri výbere modelu. Pripravené súbory CSV obsahujú 11 počiatočných
prediktorov a cieľovú premennú; ani jeden neobsahuje `time`.

### Otvorte notebooky

Spustite [notebook so sprievodcom](notebook.ipynb) z adresára tejto lekcie. Začína
syntetickým vstupom výlučne na otestovanie formátu požiadavky, nie na simuláciu klinických
dôkazov. Spustite [referenčný notebook](solution/notebook.ipynb) z `solution`;
ten explicitne vyhľadá nadradený pomocný modul a artefakty.

Všetky referenčné prepínače cloudových operácií majú predvolenú hodnotu `False`. Nechajte ich vypnuté, kým nie je splnená
nasledujúca podmienka. Po zapnutí cloudových operácií nepoužívajte „Spustiť všetko“.

## 2. Schváľte malé trénovanie

Použite existujúci, výslovne schválený pracovný priestor Azure ML. Pred prihlásením sa dohodnite na jeho predplatnom,
skupine prostriedkov, oblasti, oprávneniach schválených správcom, kvóte CPU a
finančnom rozpočte. Notebook nikdy nevytvára pracovný priestor ani
nepriraďuje roly. Správcu požiadajte iba o potrebné operácie s údajmi/úlohami,
výpočtovými prostriedkami a (ak treba) koncovými bodmi pracovného priestoru, nie o prístup Owner k celému predplatnému.

Po schválení sa na svojom počítači autentifikujte pomocou Azure CLI a vyberte
schválené predplatné. Referenčný postup používa `AzureCliCredential` aby
využil toto zámerné prihlásenie namiesto skúšania nesúvisiacich prihlasovacích údajov. Nastavte
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` a
`AZUREML_TRAINING_SKU` vo svojom lokálnom prostredí príkazového riadka. Tieto identifikátory sú konfigurácia,
nie tajné údaje; tokeny ani prihlasovacie údaje nikdy nevkladajte do notebooku.

SKU vyberte zámerne po overení dostupnosti v oblasti, pamäte,
ceny a kvóty. Veľkosť CPU ako `Standard_DS3_v2` je príklad, nie
prísľub kapacity ani pevnej ceny.

| Nastavenie | Predvolená hodnota kurzu | Dôvod |
| --- | --- | --- |
| Trénovacie uzly | Minimum 0, maximum 1 | Zníženie počtu nečinných trénovacích výpočtových prostriedkov. |
| Zníženie počtu pri nečinnosti | 120 sekúnd | Zabránenie trvalo zapnutému minimálnemu uzlu. |
| Súbežnosť pokusov | 1 | Obmedzenie súbežného trénovania. |
| Časový limit AutoML / časový limit pokusu | 20 / 5 minút | Obmedzenie hľadania; užitočný model nie je zaručený. |
| Pokusy / validačné podmnožiny | 3 / 3 | Malé vyhľadávanie s krížovou validáciou iba na trénovacích údajoch. |
| Ensemble / úlohy vysvetliteľnosti | Spočiatku vypnuté | Zabránenie dodatočnej práci mimo hlavného časového limitu. |
| Výpočtová inštancia notebooku | Nevyžaduje sa | Orchestrácia lokálne namiesto prenájmu ďalšieho virtuálneho počítača. |
| Online nasadenie | Vypnuté | Zriadená inferencia môže byť spoplatnená aj počas nečinnosti. |

Časové limity nie sú finančným stropom: čakanie vo fronte/zriaďovanie, úložisko a čistenie môžu
predĺžiť celkový čas. Referenčný postup navyše zruší nedokončenú trénovaciu
úlohu po 30-minútovom lokálnom monitorovaní. Sledujte Cost Management a
úlohu v Studio; odpojením notebooku sa vzdialená práca **nezruší** automaticky.

## 3. Vytvorte, preskúmajte a sledujte úlohu

Pomocný modul vytvorí úlohu bez jej odoslania do Azure. Začnite malým objektom:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referenčný postup zaregistruje pripravený priečinok ako explicitne verzionovanú MLTable,
potom tejto funkcii odovzdá vrátené ID prostriedku. Používa klasifikáciu,
`AUC_weighted` a trojnásobnú krížovú validáciu. AUC meria poradie naprieč
prahovými hodnotami; nie je to kalibrovaná individuálna pravdepodobnosť ani klinické schválenie.
Preskúmajte aj citlivosť jednotlivých tried, maticu zámen a obmedzenia populácie.

Po skončení nadradenej úlohy so stavom **Completed** použite v Studio položku **Models + child jobs** na preskúmanie
vybraného pokusu. Zaznamenajte presný názov jeho podradenej úlohy a konečnú hodnotu hlavnej metriky
medzi 0 a 1. Nevyberajte podľa výsledkov vyhradenej testovacej množiny.
Referenčný postup vás zámerne žiada preskúmať túto podradenú úlohu namiesto zavedenia
druhého lokálneho behového prostredia AutoML/MLflow.

V časti **Outputs + logs**, overte, že priečinok `outputs/mlflow-model` obsahuje
`MLmodel`, signatúru modelu a jeho `conda.yaml`. Notebook zaregistruje
tento priečinok, nie odhadnutý súbor pickle, s explicitným názvom a verziou modelu.
Potom stiahne zaregistrovaný model cez API modelového prostriedku a skontroluje
signatúru príznakov, umiestnenie súboru závislostí a hashe súborov bez
deserializácie modelu zo súboru pickle. Tým sa tiež vyhne `jobs.download()`, ktoré pri niektorých behoch AutoML interne volá
nepodporované načítanie podradenej úlohy.
Kontroluje, či je vybraná úloha dokončenou podradenou úlohou uvedenou pod touto nadradenou úlohou.
Niektoré podradené úlohy AutoML možno vypísať cez SDK, ale nemožno ich načítať pomocou
`jobs.get(child_name)`. Referenčný postup používa výpis, nie toto nepodporované
načítanie. Ak výpis neobsahuje prostredie, skopírujte vyriešený
verzionovaný odkaz na **Environment** vybranej úlohy zo Studio do `REVIEWED_ENVIRONMENT_ID`.
Nenahrádzajte ho odhadnutou verziou ani označením `latest` .

Referenčný postup vyhľadá presne túto verziu prostredia v jeho registri alebo
aktuálnom pracovnom priestore; správne vytvorené, ale neexistujúce ID nestačí.
Zaznamená vyriešené ID prostredia a jeho pôvod spolu s ID údajov,
nadradenej úlohy, podradenej úlohy a modelu do `lineage.json`. Definíciu prostredia,
vygenerovaný trénovací kód a súbory závislostí modelu uchovajte spolu s
podkladmi o behu. Netvrdí sa, že manuálne skontrolovaný odkaz na prostredie bol
automaticky odvodený zo SDK.

Referenčný postup odmieta prepísať existujúci `lineage.json`. Pred spustením
ďalšieho behu dokončite a overte čistenie a potom uchovajte tento záznam pod jeho
ID behu v adresári s podkladmi. Nikdy neodstraňujte nedokončený záznam len preto, aby ste obišli
túto kontrolu; pomáha vám nájsť prostriedky po zlyhaní relácie notebooku.

AutoML vyberá svoje spravované trénovacie prostredie; lokálne pevne určená verzia SDK
nefixuje toto vzdialené behové prostredie. Neprepisujte ho vymysleným obrazom „latest“.
Na zabezpečenie presnej reprodukovateľnosti opätovného trénovania preskúmajte exportovaný trénovací kód a
vyriešené prostredie pred vytvorením samostatnej príkazovej úlohy.

## 4. Voliteľná spravovaná inferencia HTTPS a čistenie

Referenčný postup spája zaregistrovaný model MLflow `python_function` s
[explicitným skórovacím adaptérom](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) a vyriešeným trénovacím
prostredím. V tomto príklade AutoML použite zodpovedajúce prostredie spravované spoločnosťou Microsoft
a overte, či podporuje exportovaný model a inferenčný
server. Nevymýšľajte označenie obrazu ani neinštalujte balíky do nepreskúmaného
zostavenia kontajnera.

Ide o zdokumentovaný postup s vlastným skórovaním, nie o automatické generovanie
prostredia bez kódu. Adaptér raz načíta overený model, prečíta názvy jeho príznakov
zo signatúry modelu, overuje požiadavky a vracia číselné označenia tried.
Neinštaluje balíky. Samotné zadanie trénovacieho prostredia
nedokazuje, že sa automaticky vygenerovaný inferenčný kontajner spustí.

Skontrolujte [rezerváciu kvóty spravovaného koncového bodu](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
nielen počet jadier jedného virtuálneho počítača. Pri SKU podliehajúcich 20 % rezerve inštancií
vyžaduje jedna inštancia po zaokrúhlení nahor kvótu pre dve. Štvorjadrový DS3_v2
DS3_v2 preto pri overovaní potreboval osem dostupných jadier danej rodiny, nie šesť. Vyberte
schválené SKU, ktoré spĺňa pamäťové nároky behového prostredia aj skutočnú kvótu;
neobchádzajte túto kontrolu ani nepredpokladajte, že menšia inštancia bude vždy fungovať.

Pomocný modul pred nasadením znovu kontroluje hashe stiahnutých artefaktov. Pred odoslaním
pripraveného JSON `input_data` skontrolujte signatúru modelu. Obal
vygenerovaného skórovacieho skriptu `Inputs` predstavuje **odlišnú** špecifikáciu.

Po samostatnom schválení kvóty na poskytovanie služby/rozpočtu nastavte `AZUREML_SERVING_SKU` a
zapnite nasadenie. Spravovaný koncový bod používa overovanie Microsoft Entra
(`aad_token`), jednu inštanciu a HTTPS. Volajúca identita potrebuje aj
príslušné oprávnenie na skórovanie cez koncový bod. Nevypínajte overovanie TLS ani
nevypisujte prístupové tokeny. Notebook overí skórovaciu URI HTTPS, zavolá
konkrétne nasadenie a skontroluje jeden výsledok 0/1 pre každý vstup. Nikdy nesľubuje
konkrétne označenia. Požiadavky s chýbajúcimi stĺpcami musia pri validácii zlyhať; Azure môže
vrátiť priamo HTTP 400/422 alebo HTTP 424 s hlavičkou chyby modelu označujúcou
400/422. Zlyhania autentifikácie nie sú úspešnými testami nesprávnych vstupov.
Keď nasadenie zlyhá, pomocný modul sa pred čistením pokúsi lokálne uložiť
diagnostické denníky. Uchovávajte ich v súkromí. Zlyhanie spustenia kontajnera vyžaduje diagnostiku
behového prostredia, nie slabšie overovanie ani predpoklad, že príčinou je kvóta.

Vyhradené testovacie označenia použite raz na uvedenie presnosti a citlivosti jednotlivých tried,
vrátane východiskového výsledku väčšinovej triedy a malej veľkosti testovacej množiny. Opakované
ladenie podľa tejto testovacej množiny by z nej urobilo ďalšiu validačnú množinu. Voliteľné
vysvetlenia modelu vyžadujú dodatočnú prácu a vysvetľujú natrénovaný model, nie príčinnosť.

Spustite výslovne potvrdené čistenie referenčného postupu aj po zlyhaniach. Odstraňuje
iba koncový bod a trénovací klaster s jedinečnými názvami a značkami vlastníctva
tohto behu. Odstránením koncového bodu sa odstránia aj jeho nasadenia. Potvrďte odstránenie
a v Studio skontrolujte spustené úlohy, uzly a samostatne vytvorené výpočtové
inštancie. Modelové/dátové prostriedky, nahrané bloby, obrazy v registri a denníky môžu
zostať a spôsobovať poplatky. Archivácia prostriedku nie je odstránením jeho uložených
bajtov. Celú skupinu prostriedkov odstráňte iba samostatne schváleným
postupom čistenia vyhradených prostriedkov, nie týmto notebookom.

Funkcia Azure ML [mäkkého odstránenia pracovného priestoru](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
môže uchovať metadáta a rezervovať názov odstráneného pracovného priestoru na 14 dní. Odstránenie
skupiny prostriedkov neznamená okamžitú možnosť opätovného použitia názvu. Pri samostatne
schválenom dočasnom pracovnom priestore preskúmajte trvalé odstránenie **pred** odstránením
jeho skupiny prostriedkov; nikdy trvalo nemažte existujúci/zdieľaný pracovný priestor s cieľom obísť konflikt
názvov.

## Zhrnutie

kontroly lokálnej schémy/a rozhrania API
až po autorizovanom spustení, výsledky živej služby&#46; Zaznamenajte ich oddelene&#46;
zdrojový hash, odvodené hashe rozdelených množín, presný asset/prostredie/ID úloh,
metrika, signatúra modelu, tvar odpovede a potvrdenie o vyčistení prostredia&#46;

11&#46; decembra 2026 sa v izolovanom prostredí Azure ML Classic dokončili registrácia údajov,
všetky tri ohraničené skúšky AutoML, registrácia modelu a overenie piatich
stiahnutých súborov modelu&#46; Explicitný adaptér na bodovanie sa nasadil v inštancii DS2_v2
s vyriešeným prostredím spravovaným spoločnosťou Microsoft a vrátil 60
číselných predikcií cez autentifikovaný koncový bod HTTPS&#46;

Presnosť na odloženej množine bola **70%**, v porovnaní so **68.3%** základnou mierou väčšinovej triedy
ako referenčnou hodnotou&#46; Citlivosť pre triedu úmrtí bola iba **36.8%**; citlivosť pre triedu bez úmrtia bola
**85.4%**. AUC krížovej validácie pri trénovaní s hodnotou **0.7738** je iná metrika
vypočítaná na iných riadkoch&#46; Tieto výsledky z malej kohorty nepredstavujú klinickú validáciu&#46;

Pri prvej kontrole nesprávneho formátu požiadavky sa odhalilo zlyhanie pri spracovaní chýb v SDK, pretože
adaptér namiesto objektu s kódom a správou vrátil chybový reťazec&#46;
Po tejto oprave následné ohraničené živé overenie potvrdilo vyvolanie SDK aj priame autentifikované HTTPS&#46; Obe metódy vrátili
pri platnom vstupe rovnakých 60 predikcií&#46; Požiadavky s chýbajúcim stĺpcom a nadmerne veľkým celým číslom vrátili
každá stav HTTP 424, stav modelu 400 a štruktúrovanú
chybu&#46; V tomto prípade `InvalidRequest` stav 424 znamená, že model odmietol vstup; ide o očakávané kontroly odmietnutia,
nie o úspešné predikcie ani zlyhania autentifikácie&#46;
Následné overenie použilo overený model a presné vopred zostavené prostredie bez

opätovného trénovania a hash zdrojového kódu bodovania sa zhodoval so zverejneným adaptérom&#46; Koncový bod a vyhradený pracovný priestor sa odstránili a neprítomnosť skupiny prostriedkov sa
nezávisle overila&#46; Predchádzajúce zlyhania spustenia kontajnera a kvóty na obsluhu
zostávajú skutočnými historickými zlyhaniami, nie očakávanými negatívnymi testami&#46;
V samostatnom úplnom postupe v prehliadači sa následne vytvoril verzovaný tréningový asset, dokončila sa ohraničená úloha odoslaná cez Studio a skontrolovali sa jej metriky, matica zámen, päť súborov MLflow a metadáta behu&#46; Víťazný model
VotingEnsemble sa zaregistroval cez Studio&#46; Jeho AUC krížovej validácie bola 0,7644; nezamieňajte si tento beh s modelom trénovaným pomocou SDK, ktorý sa vyhodnotil vyššie&#46;

rozhranie sprievodcu pokročilým koncovým bodom zobrazilo možnosti autentifikácie Entra a vlastného bodovania,
ale v zozname prostredí spravovaných spoločnosťou Microsoft nebola uvedená vyriešená verzia modelu&#46;
Stránka verzovaného registra zostala dostupná&#46; Schválená záložná možnosť cez SDK
nasadila presne toto prostredie a nezmenený adaptér spolu s modelom zaregistrovaným cez Studio&#46;
**0.7644**; Vyvolanie cez SDK aj autentifikované HTTPS opäť vrátili 60 zhodných predikcií a oba prípady nesprávneho vstupu vrátili stav HTTP 424 so stavom modelu 400 a
Pre [postup v lekcii 18](../18-Low-Code/README.md#putting-it-together)
s konfiguráciou rozhrania a vysvetlením&#46;

Pre tento model trénovaný cez Studio bola presnosť na odloženej množine
71,67 % oproti
rovnakej
referenčnej hodnote&#46; Citlivosť pre triedu úmrtí bola
26,32 % a citlivosť pre triedu bez úmrtia bola
92,68 %&#46; Vyššia presnosť neznamenala lepšie rozpoznávanie triedy úmrtí&#46; Tieto výsledky patria samostatnému behu VotingEnsemble,
nie skoršiemu modelu RandomForest trénovanému pomocou SDK&#46; AUC na odloženej množine sa z nazbieraných označení tried nevypočítala&#46; `InvalidRequest`.

Karta natívneho prostredia Studio **71.67%** Test
sa zobrazila po dokončení nasadenia&#46; Jej **68.33%** požiadavka na jeden riadok, ktorú spustil používateľ, zobrazila **26.32%** Nepodarilo sa otestovať model&#58; Chyba siete
hoci tá istá požiadavka uspela cez autentifikované HTTPS&#46; Odvodzovanie v prehliadači preto nie je overené; úspech služby neodstraňuje zlyhanie rozhrania&#46; Neprepínajte potichu prostredia, nevypínajte autentifikáciu ani neoslabujte ochrany prehliadača&#46; Uchovajte potvrdenia o riadenom vyčistení po každom behu; konečné účtovanie cloudu ešte nie je overené&#46; **92.68%**. Čas na precvičenie
Vypracujte
zadanie
&#46; Ak nemáte prístup k Azure, odovzdajte lokálne kontroly a skontrolovanú špecifikáciu úlohy a výslovne označte živé kroky ako blokované&#46;

To je užitočný dôkaz, nie tvrdenie o nasadenom modeli&#46; **Porovnajte svoje vysvetlenie klasifikácie a vyhodnocovania s lekciami Microsoftu** o klasifikácii v kurze ML for Beginners
Tento doplnkový materiál o klasickom strojovom učení nenahrádza platformu Azure ML&#46; **Ak budete neskôr chcieť vytvárať aplikácie s generatívnou AI, kurz Microsoftu**,
Generative AI for Beginners
je voliteľná a samostatná vzdelávacia cesta&#46; Jeho modely a pracovné postupy tvorby aplikácií
nie sú náhradou za experiment s klasickým Azure ML SDK v2 v tejto lekcii&#46;
Riešenie – postup
Referenčný

## poznámkový blok

oddeľuje prípravu, trénovanie, výber [modelu, registráciu, nasadenie a vyčistenie prostredia&#46; Pred povolením každej fázy si prečítajte vysvetľujúcu bunku&#46; Pomocný kód sa zdieľa s riadeným poznámkovým blokom, takže](assignment.md)ich schéma údajov a bezpečné nastavenia úloh sa nemôžu nezávisle rozísť&#46;
Očakávané lokálne výsledky sú 239 tréningových a
60 testovacích riadkov, žiadne stĺpce cieľa ani následnej fázy

v požiadavkách a úspešné offline testy&#46; Víťazné modely, metriky a označenia predikcií zo živého behu závisia od jeho výsledkov; zlyhania a nedostupnú kvótu treba oznámiť&#46;
[Overenie vedomostí](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Prečo vylúčenie

znižuje únik informácií pri predikcii, ale nedokazuje klinickú validitu?
[Ktoré náklady môžu pretrvávať po tom, čo sa tréningový klaster s minimálnou veľkosťou nula prestane používať?](https://github.com/microsoft/generative-ai-for-beginners)
Zhrnutie kapitoly
Prepojili ste dátovú zmluvu s ohraničeným pracovným postupom AutoML s verziovaním a zistili ste,

## kde sa končia lokálne dôkazy&#46; V nasledujúcej lekcii 20 preskúmate, ako klásť otázky o dôkazoch

v aplikáciách z reálneho sveta&#46; [Záverečný kvíz](solution/notebook.ipynb) Zdroje a kontrola verzií
Skontrolované 11&#46; decembra 2026&#58;/história vydaní Azure ML
a
história vydaní Azure Identity

&#58; vyššie sú uvedené aktuálne stabilné verzie klientov; nevydané verzie nie sú určené na inštaláciu&#46;/Vydania PyYAML/&#58; pripnutý analyzátor číta metadáta exportovaného modelu pomocou/; profil nie je úplným zámkom tranzitívnych závislostí&#46;
Konfigurácia AutoML pomocou SDK v2
&#58; MLTable, klasifikácia a limity&#46;

## Oficiálny príklad tabuľkového AutoML

1. &#58; podradené úlohy a generované artefakty; jeho množina údajov sa líši od našej&#46; `time` Príručka k spravovanému koncovému bodu MLflow
2. &#58; registrované modely, bodovanie bez kódu a explicitné vlastné bodovanie a

## Autentifikácia koncového bodu

a
povolenia pracovného priestoru
Oznámenie o podpore SDK v1

[&#58; podpora sa skončila 30&#46; júna 2026; to neznamená, že sa prestala spúšťať každá existujúca úloha v1&#46;](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Zhrnutie

kontroly lokálnej schémy

- [a rozhrania API](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) až po autorizovanom spustení, výsledky živej služby&#46; Zaznamenajte ich oddelene&#46; [zdrojový hash, odvodené hashe rozdelených množín, presný asset](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)prostredie
- [ID úloh,](https://github.com/yaml/pyyaml/releases)metrika, signatúra modelu, tvar odpovede a potvrdenie o vyčistení prostredia&#46; `safe_load`11&#46; decembra 2026 sa v izolovanom prostredí Azure ML Classic dokončili registrácia údajov,
- [všetky tri ohraničené skúšky AutoML, registrácia modelu a overenie piatich](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)stiahnutých súborov modelu&#46; Explicitný adaptér na bodovanie sa nasadil v inštancii
- [s vyriešeným prostredím spravovaným spoločnosťou Microsoft a vrátil 60](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)číselných predikcií cez autentifikovaný koncový bod HTTPS&#46;
- [Presnosť na odloženej množine bola](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)v porovnaní so `input_data`.
- [základnou mierou väčšinovej triedy](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) ako referenčnou hodnotou&#46; Citlivosť pre triedu úmrtí bola iba [citlivosť pre triedu bez úmrtia bola](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [AUC krížovej validácie pri trénovaní s hodnotou](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)je iná metrika

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->