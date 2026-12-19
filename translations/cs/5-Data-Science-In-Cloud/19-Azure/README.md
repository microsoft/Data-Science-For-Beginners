# Datová věda v cloudu: Azure Machine Learning SDK v2

## Úvod

V lekci 18 jste pomocí Azure Machine Learning Studio popsali trénovací
experiment. Zde stejnou klasifikační úlohu s klasickými tabulkovými daty popíšete v
Pythonu. Platformou je stále **Azure Machine Learning**, nikoli jinou službou AI
.

Začněte lokálně: data můžete ověřit a sestavit objekty SDK, aniž byste se přihlašovali
nebo cokoli platili. Trénování a případné nasazení jsou samostatné, výslovně
autorizované **Když kontroly provedete offline, nedokazuje to, že cloudová úloha nebo koncový bod
funguje.**

[Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Cíle výuky

Propojíte fáze zachycení, analýzy a údržby v životním cyklu s
verzovanými prostředky Azure ML. Verze je pojmenovaný snímek, díky kterému lze
určit, které vstupy vedly k výsledku.

Na konci budete umět připravit rozdělení dat bez úniku informací, popsat omezenou úlohu AutoML,
sledovat původ dat,/úlohy,/prostředí,/modelu a vysvětlit, jak otestovat a
odebrat případný ověřovaný spravovaný koncový bod.

## Základní pojmy

Cílová proměnná `DEATH_EVENT` znamená **úmrtí během sledování u pacientů se srdečním
selháním**. Neznamená srdeční infarkt ani vznik srdečního selhání. Tato
malá historická datová sada slouží ke vzdělávání, nikoli k diagnóze, třídění pacientů ani léčbě.
Různá období sledování a vybraná populace omezují zobecnitelnost výsledků.

Vynecháváme `time` (délku sledování) z prediktorů, protože v době
navrhované výchozí predikce není známa. Jejím odstraněním se toto cvičení
nestává ověřeným klinickým modelem. Viz [lekci 18](../18-Low-Code/README.md) kde najdete
významy příznaků, uvedení zdroje a odpovídající nastavení ve Studiu.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Příprava místního prostředí

Pro notebooky použijte prostředí Pythonu z kurzu. Nainstalujte další
[cloudový profil](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) do izolovaného prostředí, nikoli do
prostředí, ve kterém běží produkční aplikace. Požadavky tohoto klientského
balíčku splňují verze Pythonu 3.10–3.13; vzdálené spravované prostředí pro trénování AutoML je
jiné prostředí.

Stabilní veřejná vydání ověřená dne **11. prosince 2026** jsou
`azure-ai-ml==1.35.2` a `azure-identity==1.27.1`. „SDK v2“ označuje generaci rozhraní API;
verze balíčku `1.x` sama o sobě **z něj** nedělá SDK v1. Vyřazená
`azureml.core`/`azureml-sdk` cesta se nepoužívá. Nekopírujte její `AutoMLConfig`,
`AciWebservice` ani `Model.deploy` příklady do tohoto notebooku.

Spusťte `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Tyto testy vytvářejí a serializují skutečné entity SDK při zablokovaném přístupu k síti.
Odmítají také nesprávně formátované vstupy pro skórování. Neověřují přihlášení, odesílání
úloh ani oprávnění ke službě.

### Získání a příprava dat

Stáhněte soubor [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
a rozbalte jej `heart_failure_clinical_records_dataset.csv` do `artifacts/source`.
Případně získejte stejná data z [zrcadla kurzu na Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Neodesílejte osobní údaje pacientů. Zdrojová data byla ověřena podle tohoto kontrolního součtu SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skript pro [přípravu dat](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) ověřuje tento kontrolní součet, 13 zdrojových
sloupců, konečné číselné hodnoty, 299 řádků a počty cílových hodnot (203 nul, 96 jedniček).
Jiné stažené soubory je třeba prověřit, nikoli bez ověření přijmout jako verzi 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Vytvoří 239 řádků pro trénování a 60 odložených řádků, soubor `MLTable` vedle každého CSV
`request.json` a `data-manifest.json`. MLTable popisuje, jak tabulku načíst.
Každý soubor výslovně převádí `DEATH_EVENT` na celé číslo: text CSV
nedefinuje typy sloupců a Studio u klasifikace odmítá odvozené desetinné cílové hodnoty.
Tento pokyn k načtení hodnoty v CSV nepřepisuje.
SDK nahraje složku pouze tehdy, když výslovně zaregistrujete data.

Rozdělení používá seed 42 v rámci každé cílové třídy a obsahuje 19 kladných testovacích případů.
Vyloučte tuto testovací množinu z výběru modelu. Připravené soubory CSV obsahují 11 výchozích
prediktorů a cílovou proměnnou; ani jeden neobsahuje `time`.

### Otevření notebooků

Spusťte [návodný notebook](notebook.ipynb) z adresáře této lekce. Začíná
syntetickými vstupy výhradně kvůli ověření formátu požadavku, nikoli jako simulace klinických
důkazů. Spusťte [referenční notebook](solution/notebook.ipynb) z adresáře `solution`;
výslovně vyhledá nadřazený pomocný soubor a artefakty.

Všechny přepínače cloudu v referenčním notebooku jsou ve výchozím nastavení `False`vypnuté. Nechte je vypnuté, dokud
nesplníte následující podmínku. Po zapnutí cloudových operací nepoužívejte „Run all“.

## 2. Autorizace malého trénovacího běhu

Použijte existující, výslovně schválený pracovní prostor Azure ML. Před přihlášením si dohodněte jeho předplatné,
skupinu prostředků, oblast, oprávnění schválená správcem, kvótu CPU a
peněžní rozpočet. Notebook nikdy nevytváří pracovní prostor ani
nepřiřazuje role. Požádejte správce pouze o potřebná oprávnění pro data pracovního prostoru,/úlohy,
výpočetní prostředky a (v případě potřeby) operace s koncovými body, nikoli o roli Owner pro celé předplatné.

Po schválení se přihlaste na svém počítači pomocí Azure CLI a vyberte
schválené předplatné. Referenční notebook používá `AzureCliCredential` a díky tomu
využije toto záměrné přihlášení namísto zkoušení nesouvisejících přihlašovacích údajů. Nastavte
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` a
`AZUREML_TRAINING_SKU` v místním shellu. Tyto identifikátory jsou konfigurační údaje,
nikoli tajné údaje; do notebooku nikdy nevkládejte tokeny ani přihlašovací údaje.

SKU zvolte záměrně po ověření dostupnosti v oblasti, paměti,
ceny a kvóty. Velikost CPU, například `Standard_DS3_v2` , je pouze příkladem, nikoli
příslibem dostupné kapacity nebo pevné ceny.

| Nastavení | Výchozí hodnota kurzu | Důvod |
| --- | --- | --- |
| Uzly pro trénování | Minimum 0, maximum 1 | Nečinné výpočetní prostředky pro trénování se vypnou. |
| Vypnutí při nečinnosti | 120 sekund | Vyhnete se uzlu s minimálním počtem, který by běžel nepřetržitě. |
| Souběžnost zkušebních běhů | 1 | Omezíte počet souběžných trénování. |
| Časový limit AutoML / časový limit zkušebního běhu | 20 / 5 minut | Omezíte hledání; užitečný model není zaručen. |
| Zkušební běhy / validační záhyby | 3 / 3 | Malé hledání s křížovou validací pouze na trénovacích datech. |
| Ensemble / úlohy vysvětlitelnosti | Zpočátku vypnuto | Vyhnete se další práci mimo hlavní časový limit. |
| Výpočetní instance notebooku | Není nutná | Orchestrace probíhá lokálně, místo abyste si pronajali další virtuální počítač. |
| Online nasazení | Vypnuto | Zřízené prostředky pro inferenci mohou být zpoplatněny, i když jsou nečinné. |

Časové limity nejsou peněžním stropem: zařazení do fronty,/zřizování, úložiště a úklid mohou
prodloužit celkovou dobu. Referenční notebook navíc po 30minutovém místním okně sledování
zruší nedokončenou trénovací úlohu. Sledujte Cost Management i úlohu ve Studiu; odpojením notebooku
nedojde **ke** zrušení vzdálené práce.

## 3. Vytvoření, kontrola a sledování původu úlohy

Pomocná funkce sestaví úlohu, aniž by cokoli odeslala do Azure. Začněte malým objektem:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referenční notebook zaregistruje připravenou složku jako výslovně verzovanou MLTable
a poté předá vrácené ID prostředku této funkci. Používá klasifikaci,
`AUC_weighted` a křížovou validaci se třemi záhyby. AUC měří pořadí napříč
prahy; nejde o kalibrovanou individuální pravděpodobnost ani klinické schválení.
Prověřte také úplnost pro jednotlivé třídy, matici záměn a omezení populace.

Po dokončení nadřazené **úlohy** zkontrolujte ve Studiu část **Modely + podřízené úlohy** a prohlédněte si
vybraný zkušební běh. Zaznamenejte přesný název jeho podřízené úlohy a konečnou primární metriku
v rozsahu 0 až 1. Nevybírejte model podle výsledků odložené testovací množiny.
Referenční notebook záměrně žádá, abyste zkontrolovali tuto podřízenou úlohu, místo aby zavedl
druhé místní běhové prostředí AutoML/MLflow.

V části **Výstupy + protokoly**, ověřte, že složka `outputs/mlflow-model` obsahuje
`MLmodel`, podpis modelu a jeho soubor `conda.yaml`. Notebook zaregistruje
tuto složku, nikoli odhadnutý soubor pickle, s výslovně zadaným názvem a verzí modelu.
Poté stáhne registrovaný model prostřednictvím rozhraní API prostředku modelu a ověří
podpis příznaků, umístění souboru závislostí a kontrolní součty souborů, aniž by
model deserializoval. Zároveň se tím vyhne volání `jobs.download()`, které interně používá
nepodporované načtení podřízené úlohy u některých běhů AutoML.
Ověří, že vybraná úloha je dokončenou podřízenou úlohou uvedenou pod touto nadřazenou úlohou.
Některé podřízené úlohy AutoML lze vypsat pomocí SDK, ale nelze je načíst pomocí
`jobs.get(child_name)`. Referenční notebook používá výpis, nikoli toto nepodporované
načtení. Pokud výpis neobsahuje prostředí, zkopírujte zvolený úlohou vyřešený
verzovaný **odkaz na prostředí** ze Studia do `REVIEWED_ENVIRONMENT_ID`.
. Nenahrazujte jej odhadovanou verzí ani `latest` popiskem.

Referenční notebook vyhledá přesnou verzi prostředí v jeho registru nebo
v aktuálním pracovním prostoru; správně formátované, ale neexistující ID nestačí.
Zaznamená vyřešené ID prostředí a jeho původ spolu s ID dat,
nadřazené úlohy, podřízené úlohy a modelu v souboru `lineage.json`. Uchovejte definici prostředí,
vygenerovaný trénovací kód a soubory závislostí modelu jako důkazy o běhu.
Netvrdíme, že odkaz na prostředí ručně zkontrolovaný
byl automaticky odvozen z SDK.

Referenční notebook odmítne přepsat existující `lineage.json`. Než spustíte
další běh, dokončete a ověřte úklid a potom potvrzení uložte do adresáře důkazů pod ID daného běhu.
Nikdy neodstraňujte potvrzení nedokončeného běhu jen proto, abyste tuto kontrolu obešli; právě díky němu najdete prostředky po selhání relace notebooku.
Po selhání relace notebooku tak můžete prostředky najít.

AutoML vybírá spravované prostředí pro trénování; místně připnutá verze SDK
nepřipíná vzdálené běhové prostředí. Nepřepisujte je vymyšleným obrazem „latest“.
Chcete-li zajistit reprodukovatelnost opakovaného trénování, před sestavením samostatné příkazové úlohy
zkontrolujte exportovaný trénovací kód a vyřešené prostředí.

## 4. Volitelná spravovaná inference přes HTTPS a úklid

Referenční notebook propojuje registrovaný model MLflow `python_function` s
[výslovným adaptérem pro skórování](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) a vyřešeným trénovacím
prostředím. Pro tento příklad AutoML použijte odpovídající prostředí spravované společností Microsoft
a ověřte, že podporuje exportovaný model a inferenční
server. Nevymýšlejte značku obrazu ani neinstalujte balíčky do neprověřeného
sestavení kontejneru.

Jde o zdokumentovaný postup s vlastním skórováním, nikoli o automatické generování prostředí bez kódu.
Adaptér načte ověřený model jednou, získá názvy jeho příznaků z podpisu modelu,
ověří požadavky a vrátí číselné štítky tříd.
Neinstaluje žádné balíčky. Samotné zadání trénovacího prostředí
nedokazuje, že se automaticky vygenerovaný inferenční kontejner spustí.

Ověřte [rezervaci kvóty pro spravovaný koncový bod](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
a ne pouze počet jader jednoho virtuálního počítače. U SKU, pro něž platí 20% rezerva instancí,
vyžaduje jedna instance po zaokrouhlení nahoru kvótu pro dvě instance. Čtyřjádrový DS3_v2
počítač proto při ověřování potřeboval osm dostupných jader dané rodiny, nikoli šest. Zvolte
schválené SKU, které splňuje nároky na paměť za běhu i skutečnou kvótu;
tuto kontrolu neobcházejte a nepředpokládejte, že vždy bude fungovat menší instance.

Pomocná funkce před nasazením znovu ověří kontrolní součty stažených artefaktů. Před odesláním
připraveného `input_data` JSON zkontrolujte podpis modelu. Vygenerovaný
skript pro skórování používá `Inputs` obal, který představuje **odlišný** kontrakt.

Po samostatném schválení kvóty pro obsluhu/rozpočtu nastavte `AZUREML_SERVING_SKU` a
povolte nasazení. Spravovaný koncový bod používá ověřování Microsoft Entra,
(`aad_token`)jednu instanci a HTTPS. Volající identita také potřebuje
příslušné oprávnění ke skórování koncového bodu. Nevypínejte ověřování TLS ani
nevypisujte nosné tokeny. Notebook ověří URI pro skórování přes HTTPS, zavolá
konkrétní nasazení a zkontroluje jeden výsledek 0/nebo 1 pro každý vstup. Neslibuje
konkrétní štítky. Požadavky s chybějícími sloupci musí selhat při ověřování; Azure může
vrátit přímo HTTP 400/nebo 422, případně HTTP 424 s hlavičkou chyby modelu, která uvádí
400/422. Chyby ověřování nejsou úspěšnými testy nesprávně formátovaných vstupů.
Pokud nasazení selže, pomocná funkce se před úklidem pokusí místně uložit diagnostické protokoly.
Uchovávejte je v soukromí. Selhání při spuštění kontejneru vyžaduje diagnostiku běhového prostředí,
nikoli slabší ověřování ani předpoklad, že příčinou je kvóta.

Jednou použijte odložené štítky k uvedení přesnosti a úplnosti pro jednotlivé třídy,
včetně základního výsledku většinové třídy a malé velikosti testovací množiny. Opakované
ladění podle této testovací množiny by z ní udělalo další validační množinu. Volitelná vysvětlení modelu
vyžadují další práci a vysvětlují přizpůsobený model, nikoli příčinné vztahy.

Spusťte výslovně potvrzený úklid z referenčního notebooku, a to i po selhání. Odstraní
pouze koncový bod a trénovací cluster s jedinečnými názvy a značkami vlastnictví tohoto běhu.
Odstraněním koncového bodu se odstraní i jeho nasazení. Potvrďte odstranění
a ve Studiu zkontrolujte běžící úlohy, uzly a případné samostatně vytvořené výpočetní
instance. Modely,/datové prostředky, nahrané objekty blob, obrazy registru a protokoly mohou
zůstat zachovány a být zpoplatněny. Archivace prostředku neodstraní uložené
bajty. Celou skupinu prostředků odstraňte pouze v rámci samostatně schváleného
postupu úklidu vyhrazených prostředků, nikoli z tohoto notebooku.

Měkké odstranění pracovního prostoru [Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
může zachovat metadata a na 14 dní rezervovat název odstraněného pracovního prostoru. Odstranění
skupiny prostředků neznamená, že lze název okamžitě znovu použít. U samostatně
autorizovaného jednorázového pracovního prostoru předem ověřte trvalé odstranění **ještě** před odebráním
jeho skupiny prostředků; nikdy neprovádějte trvalé odstranění existujícího/sdíleného pracovního prostoru, abyste obešli
konflikt názvů.

## Dát vše dohromady

Nyní máte dva odlišné druhy důkazů: místní kontroly schématu/API a,
teprve po autorizovaném spuštění, výsledky živé služby. Zaznamenejte je odděleně.
Uchovávejte společně hash zdroje, hashe odvozených rozdělení, přesné assety,/prostředí/a ID úloh,
metriky, signaturu modelu, tvar odpovědi a potvrzení o vyčištění.

Dne 11. prosince 2026 byly v izolovaném klasickém Azure ML dokončeny registrace dat,
všechny tři omezené zkušební běhy AutoML, registrace modelu a ověření pěti
stažených souborů modelu. Explicitní adaptér pro skórování byl nasazen v DS2_v2
instanci s vyřešeným prostředím spravovaným Microsoftem a vrátil 60
číselných predikcí prostřednictvím ověřeného koncového bodu HTTPS.

Přesnost na odložené testovací množině byla **70%**, ve srovnání s **68.3%** většinovou
základní mírou. Úplnost záchytu třídy úmrtí činila pouze **36.8%**; úplnost záchytu třídy bez úmrtí byla
**85.4%**. AUC křížové validace při trénování ve výši **0.7738** je jiná metrika
vypočtená z jiných řádků. Výsledky z takto malé kohorty nejsou klinickou validací.

První kontrola chybného požadavku odhalila selhání SDK při parsování chyby, protože
adaptér místo objektu s kódem a
zprávou vrátil řetězec chyby. Po této opravě omezené následné ověření potvrdilo volání
SDK i přímý ověřený požadavek HTTPS. Oba způsoby vrátily stejných 60 predikcí
pro platný vstup. Požadavky s chybějícím sloupcem a příliš velkým celým číslem vrátily
HTTP 424 a stav modelu 400 se strukturovanou `InvalidRequest` chybou. Zde
kód 424 znamená, že model vstup odmítl; jde o očekávané kontroly odmítnutí,
nikoli o úspěšné predikce nebo selhání ověřování.

Následné ověření znovu použilo ověřený model a přesné předem sestavené prostředí bez
opakovaného trénování a hash zdrojového kódu pro skórování odpovídal zveřejněnému adaptéru. Koncový bod a vyhrazený pracovní prostor byly odstraněny a neexistenci skupiny prostředků
bylo nezávisle ověřeno. Dřívější selhání při spouštění kontejneru a nedostupnost kvóty pro obsluhu
zůstávají skutečnými historickými selháními, nikoli očekávanými negativními testy.
Samostatný úplný průchod v prohlížeči následně vytvořil verzovaný trénovací

asset, dokončil omezenou úlohu odeslanou ze Studia a zkontroloval její metriky,
matici záměn, pět souborů MLflow a metadata běhového prostředí. Vítězný model
VotingEnsemble byl zaregistrován prostřednictvím Studia. Jeho AUC křížové validace byla
0.7644; tento běh
**0.7644**; si nepleťte s výše vyhodnoceným modelem natrénovaným pomocí SDK.
Viz [průvodce lekcí 18](../18-Low-Code/README.md#putting-it-together)
s konfigurací uživatelského rozhraní a vysvětlením.

Průvodce pokročilým nasazením odhalil ověřování Entra a vlastní skórování,
ale jeho výběr spravovaného prostředí neobsahoval vyřešenou verzi modelu.
Verzovaná stránka registru zůstala přístupná. Schválené náhradní řešení využívající SDK
nasadilo přesně toto prostředí a nezměněný adaptér se Studio-registrovaným
modelem. Volání SDK i ověřený požadavek HTTPS znovu vrátily
60 shodných predikcí a oba případy chybného vstupu vrátily HTTP 424 se
stavem modelu 400 a `InvalidRequest`.

U tohoto modelu natrénovaného ve Studiu byla přesnost na odložené testovací množině **71.67%** oproti
stejné **68.33%** základní míře. Úplnost záchytu třídy úmrtí činila **26.32%** a úplnost záchytu třídy bez úmrtí
činila **92.68%**. Vyšší přesnost neznamenala lepší rozpoznávání
třídy úmrtí. Tyto výsledky patří samostatnému běhu modelu VotingEnsemble,
nikoli dřívějšímu modelu RandomForest natrénovanému pomocí SDK. AUC na odložené testovací množině nebyla vypočtena z
zaznamenaných štítků tříd.

Nativní karta **Test** ve Studiu se zobrazila po dokončení nasazení. Její
požadavek na jeden řádek spuštěný uživatelem zobrazil hlášení **Failed to test model: Network Error**,
ačkoli tentýž požadavek prostřednictvím ověřeného HTTPS uspěl. Odvozování v prohlížeči
proto není ověřeno; úspěch služby nemaže selhání uživatelského rozhraní.
Nepřepínejte potichu běhová prostředí, nevypínejte ověřování ani neoslabujte
ochranu prohlížeče. Uchovávejte potvrzení o omezeném vyčištění pro každý běh; závěrečnou
fakturaci za cloud zatím nemáme ověřenou.

## Čas na procvičení

Vypracujte [zadání](assignment.md). Bez přístupu k Azure odevzdejte místní
kontroly a zkontrolovanou specifikaci úlohy a výslovně označte živé kroky jako blokované.
To jsou užitečné důkazy, nikoli tvrzení o nasazeném modelu.

Porovnejte své vysvětlení klasifikace a vyhodnocování s klasifikačními lekcemi Microsoftu
[ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Tento doplňkový materiál o klasickém strojovém učení nenahrazuje platformu Azure ML.

Pokud budete později chtít vytvářet aplikace s generativní AI, kurz Microsoftu
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
představuje volitelnou samostatnou vzdělávací cestu. Jeho modely a postupy vývoje aplikací
nejsou náhradou za experiment s klasickým Azure ML SDK v2 v této lekci.

## Průvodce řešením

Referenční [notebook](solution/notebook.ipynb) odděluje přípravu, trénování,
výběr,/registraci, nasazení a vyčištění. Před povolením každé fáze si přečtěte vysvětlující buňku.
Pomocná funkce je sdílena s vedeným notebookem, takže
jejich schéma datové části a bezpečná nastavení úlohy se nemohou nezávisle rozcházet.

Očekávané místní výsledky jsou 239/trénovacích a 60/testovacích řádků, žádné sloupce pro následné/kroky v požadavcích
a úspěšné offline testy. Vítězné modely, metriky a štítky predikcí v živém běhu závisejí na běhu; selhání a nedostupnou kvótu je nutné uvést.
Výsledky živého běhu závisejí na jeho průběhu; selhání a nedostupnou kvótu je nutné uvést.

## Ověření znalostí

1. Proč vyloučení `time` omezuje únik informací při predikci, aniž by prokazovalo klinickou validitu?
2. Jaké náklady mohou přetrvávat poté, co se trénovací cluster s nulovým minimem uvede do nečinnosti?

## Shrnutí kapitoly

Propojili jste datovou smlouvu s omezeným verzovaným pracovním postupem AutoML a zjistili,
kde končí místní důkazy. V další lekci, lekci 20, se naučíte kriticky zkoumat důkazy
v aplikacích z reálného světa.

[Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Zdroje a kontrola verzí

Kontrola provedena 11. prosince 2026:

- [Historie vydání Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) a [Historie vydání Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): výše jsou uvedeny aktuální stabilní verze klientských knihoven; nevydané položky nejsou určeny k instalaci.
- [Vydání PyYAML](https://github.com/yaml/pyyaml/releases): připnutý parser čte exportovaná metadata modelu pomocí `safe_load`; profil není úplným zámkem tranzitivních závislostí.
- [Konfigurace AutoML pomocí SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, klasifikace a limity.
- [Oficiální příklad tabulkového AutoML](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): podřízené úlohy a generované artefakty; jeho datová sada se liší od naší.
- [Průvodce spravovaným koncovým bodem MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): registrované modely, bezkódové a explicitní vlastní skórování a `input_data`.
- [Ověřování koncových bodů](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) a [oprávnění pracovního prostoru](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Oznámení o podpoře SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): podpora skončila 30. června 2026; to neznamená, že přestala běžet každá existující úloha v1.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->