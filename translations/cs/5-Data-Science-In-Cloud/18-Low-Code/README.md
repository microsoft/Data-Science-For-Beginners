# Datová věda v cloudu: nízkokódový/způsob bez kódu

## Úvod

Procvičili jste si zachycování, analýzu a sdělování poznatků z dat. Nyní použijte tato
stejná rozhodnutí v **Azure Machine Learning Studio** a nakonfigurujte klasický
experiment AutoML s tabulkovými daty. AutoML zkouší algoritmy a nastavení; vy stále
rozhodujete, zda jsou data, cílová proměnná a vyhodnocení vhodné.

Místní přípravu lze dokončit bez účtu Azure. Trénování a
volitelné nasazení využívají zpoplatněné prostředky a vyžadují výslovné schválení.
Vytvoření dat, omezené trénování, kontrola výsledků a registrace modelu byly
ověřeny v plnohodnotném prohlížeči. Volitelné poskytování modelu prošlo kontrolami SDK a HTTPS,
ale panel Test v prohlížeči ohlásil chybu sítě. Záznam o nasazení a
ověření níže vysvětluje toto omezení. Popisky uživatelského rozhraní se mohou lišit; řiďte se
odkazy na oficiální příručky a zaznamenejte rozdíly, místo abyste odhadovali postup při
placené operaci.

[Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Cíle výuky

Popíšete problém klasifikace, zkontrolujete verzovaný datový prostředek,
nakonfigurujete malé hledání AutoML a vyhodnotíte jeho výsledky validace. Tyto
dovednosti lze využít i v pracovním postupu s Python SDK v2 na stejné platformě v lekci 19.

Naučíte se také oddělovat trénování od volitelného odvozování a vést záznam o
úklidu. Úspěšná akce v rozhraní neznamená, že je model
bezpečný nebo užitečný pro navrhovanou populaci.

## Základy pojmů

„ **experiment** “ sdružuje související trénovací úlohy. „ **úloha** “ je konkrétní běh
a její **podřízené úlohy** jsou pokusy, které testují různé modely. „ **Datový
prostředek** označuje datovou sadu a verzi, abyste později mohli dohledat vstupy.

Náš příklad používá historickou datovou sadu Heart Failure Clinical Records.
`DEATH_EVENT` znamená úmrtí během následného sledování u pacientů, kteří již měli srdeční
selhání — nejde o infarkt ani o vznik srdečního selhání. Jde pouze o výukové
cvičení, nikoli o službu pro lékařské predikce. Doby sledování se liší,
kohorta je malá a cvičení binární klasifikace nenahrazuje analýzu přežití
ani klinickou validaci.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Porozumění datům a jejich příprava

Nejprve rozhodněte, jaké údaje by byly k dispozici v okamžiku predikce. V tomto
cvičení používáme výchozí měření a vylučujeme délku následného sledování `time`.
Zahrnutí měření, které je známo až později, představuje **únik
informací**: a může zlepšit výsledky validace, aniž by pomohlo skutečné predikci.

Původní soubor CSV má těchto 13 sloupců. Binární číselné sloupce ponechte jako 0/1;
a 1; mezi trénováním a odvozováním je svévolně nepřevádějte na řetězce
ani booleovské hodnoty JSON.

| Sloupec | Význam / jednotky |
| --- | --- |
| `age` | Věk v letech |
| `anaemia` | Pokles počtu červených krvinek nebo hemoglobinu, kódovaný jako 0/1 |
| `creatinine_phosphokinase` | Hladina enzymu CPK, mcg/L podle popisu ve zdroji |
| `diabetes` | Ukazatel diabetu, 0/1 |
| `ejection_fraction` | Procento krve vypuzené ze srdce při každé kontrakci |
| `high_blood_pressure` | Ukazatel hypertenze, 0/1 |
| `platelets` | Krevní destičky, kilodestičky/mL podle popisu ve zdroji |
| `serum_creatinine` | Sérový kreatinin, mg/dL |
| `serum_sodium` | Sérový sodík, mEq/L |
| `sex` | Binární kódování pohlaví ve zdroji; nevyvozujte z něj úplnou definici genderu |
| `smoking` | Ukazatel kouření, 0/1 |
| `time` | Doba následného sledování ve dnech; vylučte z prediktorů dostupných na začátku |
| `DEATH_EVENT` | Úmrtí během následného sledování, 0/1; cílová proměnná, nikdy vstupní příznak |

Použijte [datovou sadu UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([stažený soubor ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Zrcadlo na [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
je alternativním zdrojem pouze tehdy, pokud soubor CSV odpovídá níže uvedenému kontrolnímu součtu.
Uveďte [atribuci licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
a citujte zdroj: Chicco a Jurman (2020), *Strojové učení dokáže předpovídat
přežití pacientů se srdečním selháním pouze na základě sérového kreatininu a ejekční
frakce*. Původní klinická kohorta je popsána v odkazované
dokumentaci datové sady. Název článku nepředstavuje klinické doporučení.

Ověřený zdroj obsahuje **299 řádků, z toho 203 nul a 96 jedniček cílové proměnné**. Kontrolní součet SHA-256 souboru CSV
je:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Podle [pokynů pro místní přípravu v lekci 19](../19-Azure/README.md#acquire-and-prepare-the-data)
získejte přesné rozdělení na 239 řádků trénovacích/dat a 60 řádků testovacích dat. Spuštění tohoto malého místního
pomocného skriptu je volitelnou přípravou pro tuto lekci bez kódu, nikoli trénováním pomocí Azure SDK.
Vyučující může účastníkům, kteří
upřednostňují výhradně práci v uživatelském rozhraní, poskytnout připravené složky a manifest. Nezaměňujte potichu za neověřenou
datovou sadu.

Nahrajte pouze `artifacts/train` složku. Obsahuje `records.csv`, s 11
výchozími prediktory a `DEATH_EVENT`a soubor `MLTable` . `MLTable` je malý
textový soubor s pokyny ke čtení: uvádí název souboru CSV a určuje oddělovač,
kódování, záhlaví a celočíselný typ `DEATH_EVENT`. Text CSV neobsahuje
typy sloupců. Bez výslovné celočíselné konverze může Studio odvodit desetinné
štítky a odmítnout je pro klasifikaci, přestože je každá hodnota 0 nebo 1.
Pracovní postup **Table (mltable)** ve Studiu vyžaduje tento soubor vedle dat;
nahrání samotného souboru CSV nestačí.

Zkontrolujte, že tato složka obsahuje pouze tyto dva soubory a že byl soubor `time` odstraněn
ze souboru CSV. Ponechte `artifacts/test/records.csv` a `request.json` místní
pro závěrečné vyhodnocení. V testovací sadě je 19 kladných případů. Nenahrávejte celou složku
artifacts, která by smíchala trénovací a testovací řádky.

## 2. Konfigurace malého experimentu ve Studiu

Než otevřete Studio, dohodněte se na existujícím pracovním prostoru, předplatném,/skupině
prostředků, oblasti, oprávněních schválených správcem, kvótě CPU, peněžním rozpočtu
a osobě odpovědné za úklid. Nevytvářejte pracovní prostor ani nežádejte o rozsáhlou roli Vlastník
jen proto, abyste obešli chybu oprávnění. Nabídka předplatného ani kredit
nezaručují, že tento experiment bude zdarma.

Přihlaste se do [Azure Machine Learning Studio](https://ml.azure.com) až po získání
schválení. Oficiální [kurz bez kódu](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
popisuje obrazovky vytváření úloh, ale používá **jinou datovou sadu**. Některé z
příkladů nasazení na této stránce stále popisují poskytování pomocí ACI s/vypnutým ověřováním
; **tato nastavení zde nepoužívejte**. Naše volitelné nasazení se místo toho řídí
aktuální příručkou ke spravovaným koncovým bodům MLflow.

K interaktivnímu přihlášení použijte plnohodnotný prohlížeč a dokončete v něm případné výzvy Windows Hello,
bezpečnostního klíče nebo vícefaktorového ověření. Zkontrolujte **Profil** a **Přepnout
adresář** a ověřte, že prohlížeč používá schválený účet, adresář a předplatné.
Ověření Azure CLI je samostatné: funkční relace CLI nepotvrzuje,
který účet používá Studio.

1. Vyberte schválený pracovní prostor. Přejděte do nabídky **Tvorba → Automatizované ML → Nová
   úloha automatizovaného ML**. V ověřeném průvodci jsou nastavení seskupena pod položkami **Metoda
   trénování**, **Základní nastavení**, **Typ úlohy a data**, **Nastavení úlohy**,
   **Výpočetní prostředky** a **Kontrola**. Pokud budete vyzváni k výběru metody, zvolte automatizované trénování.
2. V části **Základní nastavení**, pojmenujte experiment například `heart-failure-education`
   a úloze přiřaďte jedinečný název, který si zaznamenáte.
3. V části **Typ úlohy a data**, vyberte **Klasifikace**. Chcete-li vytvořit nový prostředek,
   vyberte **Vytvořit** a pojmenujte jej `heart-failure-baseline-studio`. Pokud tento název
   již existuje, ponechte průvodce úlohou otevřený a v jiné kartě prohlížeče otevřete seznam **Dat**
   pracovního prostoru. Vyberte existující prostředek a místo vytvoření duplicitního názvu zvolte
   **Nová verze** . V obou případech ponechte
   **Table (mltable)** jako jeho typ a pak zvolte **Z místních souborů**.
4. Vyberte schválené úložiště dat, potom **Nahrát složku** a vyberte pouze
   `artifacts/train`. Jeho soubor `MLTable` musí odkazovat na `./records.csv` s čárkou jako
   oddělovačem, kódováním UTF-8, záhlavím v prvním řádku a celočíselnou konverzí pro
   `DEATH_EVENT`; tato nastavení zapisuje pomocný skript pro přípravu. Potvrďte, že se oba
   soubory úspěšně nahrály a že je možnost
   **Přepsat, pokud již existuje** vypnutá. Tento postup používá `MLTable`
   pokyny ke čtení, nikoli samostatnou obrazovku formátu CSV.
5. Zkontrolujte a vytvořte datový prostředek. Nový prostředek začíná verzí `1`; oprava
   vytvoří novou verzi. Zaznamenejte jeho typ, ID a verzi. Vraťte se do průvodce úlohou,
   klikněte na **Obnovit** v seznamu dat a znovu výslovně vyberte daný prostředek:
   samotné obnovení může ponechat dřívější výběr. Nepřepisujte soubory
   použité v předchozí verzi. Jedinečný název zabrání záměně s MLTable z lekce 19.
   `heart-failure-baseline-train:1` Zkontrolujte, že zdrojový soubor obsahuje 239 řádků
   a 12 číselných sloupců, obě třídy cílové proměnné a žádné `time`, a zkontrolujte
   sloupce, které Studio načetlo, ještě před trénováním.
6. Vyberte `DEATH_EVENT` jako cílovou proměnnou a zkontrolujte, že Studio uvádí celočíselný
   typ, nikoli **desetinné číslo**. Jako primární metriku zvolte **AUCWeighted** .
   (Pravopis v SDK: `AUC_weighted`). Zvolte **Křížovou validaci k** početně k
   **Nastavit počet křížových validací** na **3**. Změna výběru dat může
   toto pole resetovat, proto ho před odesláním znovu zkontrolujte. Ponechte **Testovací data** nastavená na
   **Žádná**; ; zadržený testovací soubor nepoužívejte k výběru modelu.
7. Otevřete **Zobrazit další nastavení konfigurace**. Zrušte zaškrtnutí u položek **Vysvětlit nejlepší
   model** a **Povolit skládání ansámblu**. Vypněte **Použít všechny podporované
   modely**, a pak v části **Povolené modely** vyberte **LogisticRegression** a
   **RandomForest**. Volitelnou položku **Kladné označení třídy** ponechte prázdnou kvůli
   automatickému výběru. Jde o nastavení modelu, nikoli o pole pro přihlášení: zavřete
   návrhy správce hesel a odstraňte veškeré automaticky vyplněné údaje účtu.
   Tato nastavení uložte. Zaznamenejte ekvivalentní seznam zakázaných modelů, pokud
   vaše rozhraní nabízí tuto možnost.
8. Rozbalte **Omezení**. Nastavte **Maximální počet pokusů** na **3**, **Maximální počet souběžných pokusů**
   na **1**, **Maximální počet uzlů** na **1**, **Časový limit experimentu (v minutách)** na **20**
   a **Časový limit iterace (v minutách)** na **15**. Ověřené rozhraní Studia
   odmítá časové limity iterací kratší než 15 minut; do tohoto pole nekopírujte
   pětiminutový limit z příkladu SDK. Než budete pokračovat, zkontrolujte případná
   chybová hlášení u polí.
9. Vyberte schválený výpočetní cluster **CPU**, s minimálně **0**, a maximálně **1** jedním uzlem,
   a nastavte **120 sekund** do automatického vypnutí při nečinnosti. Nepoužívejte trvale spuštěnou
   výpočetní instanci ani nezkontrolované výchozí nastavení bezserverových prostředků. Konkrétní SKU zvolte
   až po kontrole paměti, ceny, kapacity oblasti a kvóty.
10. Před odesláním **trénovací úlohy**. zkontrolujte všechna nastavení. Pokud aktuální uživatelské rozhraní nedokáže
    vyjádřit tato omezení, před odesláním se zastavte a použijte výslovnou
    konfiguraci SDK v2 z lekce 19 místo přijetí neomezených výchozích hodnot.

Ověřené rozhraní Studia nabízí přepínač skládání, nikoli však samostatný přepínač hlasování.
Obě metody kombinují natrénované modely; vypnutí samotného skládání nedokazuje,
že je hlasování vypnuté. Úloha s hlasovacím ansámblem může přidat práci po
vyhledávacích pokusech. Profil SDK z lekce 19 výslovně vypíná obě metody a
používá pětiminutové časové limity pokusů. Zvolte profil odpovídající vašemu schválenému
rozpočtu; nepovažujte tyto dvě konfigurace za totožné.

Sledujte úlohu a náklady. Pokud běh po 30 minutách uplynulého času stále není dokončen,
zrušte jej ve Studiu, ověřte zrušení a poté proveďte úklid. Časové limity vyhledávání nejsou
pevnou horní hranicí útraty: zřizování prostředků, vysvětlení a další operace mohou přidat čas
i náklady. Malý rozpočet může oprávněně skončit bez úspěšného modelu.

## 3. Kontrola výsledku, nejen žebříčku

Jakmile nadřazená úloha dosáhne stavu **Dokončeno**, otevřete **Modely + podřízené úlohy** a zkontrolujte
metriky vybraného pokusu **Metriky**. Zaznamenejte ID nadřazené i podřízené úlohy, verzi trénovacích
dat, vyřešenou verzi prostředí, metriku a metodu validace.
Kromě AUC zkontrolujte matici záměn a úplnost klasifikace pro jednotlivé třídy.

„Nejlepší“ znamená nejlepší z vyzkoušených pokusů podle této metriky — nikoli nejlepší možný,
nestranný nebo klinicky platný model. Vysvětlení příznaků popisují chování přizpůsobeného modelu,
nikoli příčinné vztahy. Generování vysvětlení je volitelná
úloha s odděleným rozpočtem.

V části **Výstupy + protokoly**, vybraného podřízeného úkolu najděte složku modelu MLflow
obsahující `MLmodel`, jeho signaturu, `conda.yaml`, `python_env.yaml`,
`requirements.txt` a uložený model. Prohlédněte si metadata běhového prostředí i
názvy příznaků; běhové prostředí trénování se liší od vašeho místního prostředí
Pythonu.

Na panelu nástrojů podřízené úlohy otevřete **Další příkazy → Registrovat model**. Vyberte pojmenovaný
výstup obsahující danou složku, potvrďte **typ MLflow** a zadejte název a verzi
modelu. Před **registrací**. zkontrolujte. Otevřete odkaz na úspěšné dokončení a ověřte
typ, verzi a odkaz „ **Vytvořeno úlohou** “ modelu oproti vybrané podřízené úloze.
Pokud artefakty chybí, prošetřete úlohu místo výběru
náhodně vybraný pickle. Porovnejte s
[oficiálním průvodcem registrací](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Volitelné nasazení přes HTTPS a úklid

Výukovou lekci můžete dokončit, aniž byste nechali spuštěnou webovou službu.
Nasazení je volitelné a má samostatnou kvótu/oprávnění/a rozpočtovou bránu.
Spravované online instance mohou účtovat poplatky, i když nepřicházejí žádné požadavky.

Chcete-li vyzkoušet inferenci, použijte **Endpoints → Real-time endpoints → Create** a vyberte
registrovaný model MLflow. Zvolte **More options** místo toho, abyste hned
odeslali panel rychlého nasazení: ve výchozím nastavení byly zaškrtnuty tři instance.
V části **Endpoint**, zvolte jedinečný název, **Managed** výpočetní prostředky a **Microsoft Entra
ověřování pomocí tokenu (Azure AD)** ověřování (`aad_token`). Ověřte, že přihlášená
identita má oprávnění ke skórování. Před odesláním zkontrolujte nastavení nasazení a výpočetních prostředků,
včetně přesně jedné schválené obslužné instance.

Nasazení MLflow bez kódu může vytvořit prostředí pro skórování z modelu.
Než povolíte sestavení, zkontrolujte jeho závislosti a schválené zdroje balíčků vaší organizace.
Lekce 19 místo toho poskytuje vyřešené prostředí spravované Microsoftem
s výslovně určeným adaptérem pro skórování a ověřuje stažené artefakty
modelu.

Krok průvodce pro pokročilé uživatele **Code + environment** obsahuje přepínač **Customize environment
a scoring script** switch. V této výslovné cestě vyberte
[adaptér pro skórování z lekce 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) a přesnou spravovanou verzi prostředí
zaznamenanou pro model. Nenahrazujte ji nejnovější verzí z výběru. V ověřeném rozhraní
byla uvedena možnost `ai-ml-automl:65` , ale
vyhledání vyřešené verze modelu `41` nevrátilo žádné výsledky. Stránka registru s verzemi
a reference k sadě SDK byly stále dostupné. Pokud průvodce nenabízí požadovanou
verzi nebo nastavení ověřování, zastavte se před krokem
**Deploy** a se schválením použijte výslovnou konfiguraci sady SDK z lekce 19;
nevypínejte ověřování ani nevytvářejte nezkontrolované náhradní prostředí.

Zaznamenejte, zda bylo nasazení vytvořeno pomocí Studia, nebo sady SDK. Poté zkontrolujte
skutečné obslužné prostředí a signaturu modelu oproti požadavku s 11 příznaky.
Počkejte, až nasazení dosáhne stavu **Succeeded**; V ověřeném rozhraní
se nezobrazila možnost **Test** dokud se nasazení stále vytvářelo. Otevřete **Test**,
výslovně vyberte zamýšlené nasazení a vložte připravený `request.json`.
Tento kratší příklad ukazuje stejnou strukturu s jedním řádkem:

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

Výše uvedený řádek je syntetický a slouží pouze k ukázce struktury. Do požadavku nikdy nezahrnujte cílovou hodnotu
ani délku následného sledování. Tato `input_data` obálka odpovídá obsluze bez kódu v MLflow
a adaptéru z lekce 19; jiné vlastní skripty mohou vyžadovat
jiný formát. Ověřte, že
URI koncového bodu začíná na **HTTPS**, ponechte ověřování TLS zapnuté a nikdy
nevkládejte přihlašovací údaje do uloženého poznámkového bloku.

Vyberte **Test** a zkontrolujte skutečnou odpověď. Pokud panel hlásí
**Network Error**, nepovažujte tuto zprávu za predikci a neměňte
nastavení ověřování, TLS ani ochranu prohlížeče, abyste ji odstranili. Selhání
prohlížeče zaznamenejte samostatně od všech autorizovaných kontrol/HTTPS pomocí sady SDK. Během
ověřování uspěl požadavek s jedním řádkem z vyhrazené testovací sady přes
ověřené HTTPS, ale stejný požadavek ve Studiu zobrazil zprávu
**Failed to test model: Network Error**.

Očekávejte jeden štítek třídy pro každý řádek, nikoli zaručenou `[true, false]` sekvenci. Nula
znamená, že natrénovaný model vybral třídu „během následného sledování nebylo zaznamenáno úmrtí“;
nepotvrzuje, že je člověk v bezpečí nebo že nedostane infarkt. Použijte
skutečné zadržené štítky jednou k vykázání přesnosti, úplnosti a základní hodnoty pro většinovou třídu.
Nejistotu zdokumentujte, místo abyste ladili model podle závěrečné testovací sady.

Po testování — nebo po neúspěšném nasazení — odstraňte **pouze koncový bod a nasazení vytvořené pro toto cvičení.**
Zrušte nedokončené úlohy, odstraňte vyhrazený trénovací cluster
a zastavte/nebo odstraňte všechny samostatně vytvořené výpočetní instance. Ověřte, že tyto názvy
již nejsou přítomné a že neběží žádné uzly. Zaznamenejte potvrzení o úklidu. Nahraná
data, prostředky modelu, úložiště, obrazy registru a protokoly mohou být nadále zpoplatněny;
archivace prostředků neznamená odstranění jejich dat. Odstranění celé skupiny prostředků
vyžaduje samostatné potvrzení, že všechny prostředky patří k tomuto cvičení.
Doba uchovávání při měkkém odstranění ve službě Azure ML může blokovat název odstraněného pracovního prostoru; pro
nové jednorázové cvičení použijte nový název, místo abyste obnovovali nebo trvale odstraňovali
pracovní prostor, jehož vlastnictví jste neověřili.

## Spojení jednotlivých částí

Studio a sada SDK v2 vyjadřují stejná rozhodnutí o strojovém učení, i když se jejich průvodci
datovými prostředky liší. Uchovávejte společně původní hash dat, manifest připraveného rozdělení, přesná
ID prostředků/verze, prostředí úlohy,/prostředí/ID modelů, vyhodnocení a informace o úklidu.

Dne 11. prosince 2026 nahrál průchod v plném prohlížeči připravená trénovací
data, vytvořil opravenou verzi prostředku s celočíselným cílem a odeslal jednu omezenou
úlohu Studia. Dokončila se přibližně za 12 minut. Výsledková tabulka obsahovala dvě
varianty RandomForest a vítěznou VotingEnsemble s křížovou validací, jejíž
vážená AUC činila **0.7644**. . Před registrací vítězovy metriky, soubory MLflow a metadata běhového prostředí
byly zkontrolovány ve Studiu.

Surová matice záměn sloučila tři validační části. Řádky představují skutečné
štítky a sloupce predikované štítky:

| Skutečná třída | Predikovaná 0 | Predikovaná 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Pro třídu 1 je **úplnost** podílem skutečně pozitivních případů, které byly nalezeny:
`38 / (39 + 38)`, tedy **49.35%**. . To je užitečné varování, abyste model
neposuzovali pouze podle AUC. Tyto počty popisují řádky křížové validace při trénování,
nikoli 60řádkovou zadrženou testovací sadu. Poměry vypočtené ze sloučených počtů se také mohou
lišit od průměrů metrik jednotlivých částí ve Studiu.

Průvodce koncovým bodem byl prozkoumán samostatně: ověřování Entra a vlastní
skript pro skórování byly k dispozici, ale přesné spravované běhové prostředí nebylo uvedeno.
Schválená náhradní možnost pomocí sady SDK nasadila model registrovaný ve Studiu s adaptérem kurzu
a přesným běhovým prostředím. Volání pomocí sady SDK i ověřené HTTPS vrátily
stejných 60 predikcí pro zadrženou sadu. Požadavky s chybějícím sloupcem a příliš velkým celým číslem
byly odmítnuty s HTTP 424 a stavem modelu 400; nebyly započítány jako predikce.

Na nedotčené zadržené sadě činila přesnost **71.67%**, oproti **68.33%**
základní hodnotě většinové třídy. Úplnost pro třídu úmrtí byla **26.32%** (5 z 19 případů);
a úplnost pro třídu bez úmrtí byla **92.68%** (38 ze 41 případů). Jde o jiné řádky a
metriky než ve výše uvedených výsledcích křížové validace. Byly shromážděny pouze štítky tříd,
takže AUC pro zadrženou sadu nebyla vypočtena.

Po nasazení byla prozkoumána nativní karta Test. Požadavek vyvolaný uživatelem
zobrazil zprávu **Failed to test model: Network Error**, , takže inference v prohlížeči zůstává
neověřená navzdory úspěšným kontrolám služby. Nejde o tvrzení, že nasazení proběhlo pouze přes
uživatelské rozhraní nebo že v něm úspěšně fungovalo vše od začátku do konce. Výsledky samostatně
natrénovaného modelu sady SDK najdete v lekci 19. Vaši vlastní kvótu, oprávnění, kompatibilitu
prostředí, nasazení, náklady a úklid je stále třeba ověřit; dřívější kontrola
není zárukou ani klinickým ověřením.

## Čas na procvičení

Dokončete [úkol](assignment.md). Pokud nemáte přístup ke cloudu, odevzdejte
datovou smlouvu a okomentovaný plán konfigurace s jasně označenými živými kroky, které jsou blokované;
nevymýšlejte si snímky obrazovky ani metriky.

Další informace o klasickém strojovém učení najdete v kurikulu Microsoftu
[ML for Beginners pro klasifikaci](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Doplňuje koncepty vyhodnocování, aniž by měnilo platformu této lekce.

Jako samostatné volitelné téma prozkoumejte kurz Microsoftu
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
. Jeho lekce o aplikacích generativní AI nenahrazují tento experiment s klasickým Azure ML
Studio ani nepřidávají požadavky k úkolu.

## Průvodce řešením

Porovnejte svou konfiguraci s tabulkou a omezeným nastavením úlohy v
[lekci 19](../19-Azure/README.md). Její referenční materiál zahrnuje místní kontroly požadavků
a volitelný chráněný pracovní postup Azure. Jiný vítězný algoritmus nebo
predikce samy o sobě nepředstavují chybu.

Místo toho ověřte, že cílová/hodnota a příznaky jsou správné, testovací sada zůstala stranou,
metriky jsou konečné, původ dat je zaznamenán a úklid je ověřen. Chybějící kvótu
nebo neúspěšný trénovací běh poctivě zdokumentujte.

## Ověření znalostí

1. Proč by se měření z následného sledování mělo vyloučit z predikce základního modelu?
2. Proč vysoká AUC při validaci nedokazuje klinickou užitečnost?

## Shrnutí kapitoly

Propojili jste rozhodnutí o datové sadě s pracovním postupem AutoML ve Studiu a naučili jste se
rozlišovat malý vzdělávací experiment od provozního systému. V
následující lekci vyjádříte stejná rozhodnutí pomocí podporované sady SDK v2.

[Test po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Opakování a samostudium

Zdroje ověřené 11. prosince 2026:

- [Konfigurace AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Koncové body Managed MLflow a formát vstupu](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Ověřování online koncových bodů](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Datová sada UCI a uvedení zdroje](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Starší snímky obrazovky v úložišti jsou historické ilustrace, nikoli důkaz
současného chování uživatelského rozhraní. Netvrdíme, že se Azure Container Instances vyřazuje z provozu;
tento kurz nyní volí ověřené spravované koncové body.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->