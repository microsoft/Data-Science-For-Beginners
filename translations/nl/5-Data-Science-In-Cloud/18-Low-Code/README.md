# Datawetenschap in de cloud: de low-code/no-code-manier

## Inleiding

Je hebt geoefend met het vastleggen, analyseren en communiceren van gegevens. Gebruik nu die
zelfde beslissingen in **Azure Machine Learning Studio** om een klassieke
AutoML-experiment met tabelgegevens te configureren. AutoML probeert algoritmen en instellingen uit; jij
bepaalt nog steeds of de gegevens, het doel en de evaluatie geschikt zijn.

De lokale voorbereiding kan worden uitgevoerd zonder een Azure-account. Voor training en
optionele implementatie zijn betaalde resources nodig en is expliciete toestemming vereist.
Het maken van gegevens, begrensde training, inspectie van resultaten en modelregistratie zijn
in een volledige browser gecontroleerd. Optioneel aanbieden doorstond SDK- en HTTPS-controles,
maar het Test-paneel van de browser meldde een netwerkfout. De implementatie- en
validatieregistratie hieronder licht die beperking toe. UI-labels kunnen verschillen; volg de
gekoppelde officiële handleidingen en noteer verschillen in plaats van te gokken bij een
betaalde bewerking.

[Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Leerdoelen

Je beschrijft een classificatieprobleem, inspecteert een versiegebonden gegevensasset,
configureert een kleine AutoML-zoekopdracht en interpreteert de validatieresultaten. Deze
vaardigheden zijn overdraagbaar naar de Python SDK v2-workflow op hetzelfde platform in les 19.

Je leert ook training te scheiden van optionele inferentie en een
opruimregistratie bij te houden. Een geslaagde interfacebewerking is geen bewijs dat een model
veilig of nuttig is voor de beoogde populatie.

## Conceptuele basis

Een **experiment** groepeert verwante trainingstaken. Een **taak** is een specifieke uitvoering,
en de **onderliggende taken** zijn de proeven waarmee verschillende modellen worden getest. Een **gegevens
asset** benoemt een dataset en versie, zodat je de invoer later kunt traceren.

In ons voorbeeld gebruiken we de historische dataset Heart Failure Clinical Records.
`DEATH_EVENT` is overlijden tijdens de follow-up bij patiënten die al hartfalen hadden
—geen hartaanval en ook niet het ontstaan van hartfalen. Dit is uitsluitend een
leeroefening, geen medische voorspellingsdienst. De follow-upperioden verschillen, het
cohort is klein en een oefening in binaire classificatie vervangt geen overlevingsanalyse
of klinische validatie.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. De gegevens begrijpen en voorbereiden

Begin met de vraag welke gegevens beschikbaar zouden zijn wanneer een voorspelling wordt gedaan. Voor deze
oefening gebruiken we metingen bij aanvang en sluiten we de follow-upduur uit `time`.
Als je een meting opneemt die pas later bekend wordt, is er sprake van **lekkage van informatie
uit de toekomst**: Hierdoor kunnen validatieresultaten beter lijken zonder dat een echte voorspelling er baat bij heeft.

De oorspronkelijke CSV bevat deze 13 kolommen. Behoud numerieke binaire kolommen als 0/1;
en 1; converteer ze niet willekeurig naar tekenreeksen of Booleaanse JSON-waarden tussen
training en inferentie.

| Kolom | Betekenis / eenheden |
| --- | --- |
| `age` | Leeftijd in jaren |
| `anaemia` | Afname van rode bloedcellen of hemoglobine, gecodeerd als 0/1 |
| `creatinine_phosphokinase` | CPK-enzymniveau, mcg/L volgens de beschrijving van de bron |
| `diabetes` | Diabetesindicator, 0/1 |
| `ejection_fraction` | Percentage bloed dat bij elke samentrekking het hart verlaat |
| `high_blood_pressure` | Hypertensie-indicator, 0/1 |
| `platelets` | Bloedplaatjes, kilobloedplaatjes/mL volgens de beschrijving van de bron |
| `serum_creatinine` | Serumcreatinine, mg/dL |
| `serum_sodium` | Serumnatrium, mEq/L |
| `sex` | Binaire geslachtscodering van de bron; leid hieruit geen uitgebreide genderdefinitie af |
| `smoking` | Rookindicator, 0/1 |
| `time` | Follow-upperiode in dagen; uitsluiten van voorspellers bij aanvang |
| `DEATH_EVENT` | Overlijden tijdens follow-up, 0/1; doelvariabele, nooit een invoerkenmerk |

Gebruik de [UCI-dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([downloadbare ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
De [Kaggle-spiegel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
is alleen een alternatieve bron als de CSV overeenkomt met de onderstaande controlesom.
Vermeld de [CC BY 4.0-naamsvermelding](https://creativecommons.org/licenses/by/4.0/)
en citeer de bron: Chicco en Jurman (2020), *Machine learning kan
de overleving van patiënten met hartfalen voorspellen aan de hand van alleen serumcreatinine en de ejectiefractie
van het hart*. Het oorspronkelijke klinische cohort wordt beschreven in de gekoppelde
documentatie van de dataset. De titel van het artikel is geen klinische aanbeveling.

De gecontroleerde bron bevat **299 rijen, 203 doelwaarden nul en 96 enen**. De SHA-256-controlesom van de CSV
is:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Gebruik [de lokale voorbereidingsinstructies van les 19](../19-Azure/README.md#acquire-and-prepare-the-data)
om de exacte trainingsset van 239 rijen en de/testset van 60 rijen te verkrijgen. Het uitvoeren van deze kleine lokale
helper is optionele voorbereiding voor deze low-code-les, geen Azure SDK-training.
Een docent kan de voorbereide mappen en het manifest beschikbaar stellen aan cursisten die
de voorkeur geven aan een volledig op de UI gebaseerde aanpak. Vervang de dataset niet ongemerkt door een niet-gecontroleerde
dataset.

Upload alleen de `artifacts/train` map. Deze bevat `records.csv`, met 11
voorspellers bij aanvang en `DEATH_EVENT`, en een `MLTable` bestand. `MLTable` is een klein
tekstbestand met leesinstructies: het vermeldt de CSV en geeft het scheidingsteken, de
codering, de kopteksten en het integer-type van `DEATH_EVENT`op. CSV-tekst bevat geen
kolomtypen. Zonder expliciete conversie naar integers kan Studio decimale
doellabels afleiden en deze voor classificatie afwijzen, zelfs wanneer elke waarde 0 of 1 is.
De **Table (mltable)** -workflow van Studio vereist dit bestand naast de gegevens;
alleen de CSV uploaden is niet voldoende.

Controleer of deze map alleen die twee bestanden bevat en of `time` uit de CSV is
verwijderd. Bewaar `artifacts/test/records.csv` en `request.json` lokaal
voor de uiteindelijke evaluatie. Er zijn 19 positieve testgevallen. Upload niet de volledige map
artifacts, want daarmee zouden trainings- en testgegevens door elkaar raken.

## 2. Een klein Studio-experiment configureren

Spreek voordat je Studio opent een bestaande werkruimte, een abonnement en een/resource
groep, regio, door de beheerder goedgekeurde machtigingen, CPU-quotum, geldbudget
en verantwoordelijke voor opruimen af. Maak geen werkruimte aan en vraag geen brede rol van eigenaar aan
alleen om een machtigingsfout te omzeilen. Een abonnementsaanbod of tegoed
garandeert niet dat dit experiment gratis is.

Meld je aan bij [Azure Machine Learning Studio](https://ml.azure.com) pas nadat je
toestemming hebt gekregen. De [officiële no-code-handleiding](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
beschrijft de schermen voor het maken van taken, maar gebruikt een **andere dataset**. Sommige
implementatievoorbeelden op die pagina beschrijven nog steeds ACI/met uitgeschakelde verificatie
voor het aanbieden van modellen; **gebruik die instellingen hier niet**. Onze optionele implementatie volgt in plaats daarvan de
actuele handleiding voor beheerde MLflow-eindpunten.

Gebruik een volledige browser voor interactieve aanmelding en voltooi daar eventuele Windows Hello-,
beveiligingssleutel- of multifactorprompt. Controleer **Profiel** en **Directory
wisselen** zodat de browser het goedgekeurde account, de directory en het abonnement gebruikt.
Verificatie via Azure CLI staat hier los van: een werkende CLI-sessie bevestigt niet
welk account Studio gebruikt.

1. Selecteer de goedgekeurde werkruimte. Ga naar **Maken → Automated ML → Nieuwe
   Automated ML-taak**. In de gecontroleerde wizard zijn de instellingen gegroepeerd onder **Trainings
   methode**, **Basisinstellingen**, **Taaktype en gegevens**, **Taakinstellingen**,
   **Compute** en **Controleren**. Kies geautomatiseerde training als je om een methode wordt gevraagd.
2. Geef bij **Basisinstellingen**, het experiment een naam, bijvoorbeeld `heart-failure-education`
   en geef de taak een unieke naam die je noteert.
3. Kies onder **Taaktype en gegevens**, de optie **Classificatie**. Kies voor een nieuwe asset
   de optie **Maken** en noem deze `heart-failure-baseline-studio`. Als die naam
   al bestaat, laat je de taakwizard open en open je de **Gegevens**
   -lijst van de werkruimte in een ander browsertabblad. Selecteer de bestaande asset en kies
   **Nieuwe versie** in plaats van een dubbele naam aan te maken. Behoud in beide gevallen
   **Table (mltable)** als type en kies vervolgens **Uit lokale bestanden**.
4. Selecteer de goedgekeurde datastore en kies vervolgens **Map uploaden** en selecteer alleen
   `artifacts/train`. Het bestand `MLTable` moet verwijzen naar `./records.csv` met een komma als
   scheidingsteken, UTF-8-codering, kopteksten op de eerste rij en conversie naar integer voor
   `DEATH_EVENT`; de voorbereidingshelper schrijft deze instellingen. Controleer of beide
   bestanden zijn geüpload en laat
   **Overschrijven als dit al bestaat** uitgeschakeld. Deze workflow gebruikt de `MLTable`
   leesinstructies in plaats van een apart scherm voor de CSV-indeling.
5. Controleer de asset en maak deze aan. Een nieuwe asset begint bij versie `1`; een correctie
   maakt een nieuwe versie. Noteer het type, de ID en de versie. Ga terug naar de taak
   wizard, **vernieuw** de gegevenslijst en selecteer de asset opnieuw:
   alleen vernieuwen kan de eerdere selectie behouden. Overschrijf geen bestanden
   die bij een eerdere versie horen. De afwijkende naam voorkomt verwarring met de MLTable van les 19.
   `heart-failure-baseline-train:1` Controleer of het bronbestand 239 rijen en
   12 numerieke kolommen bevat, met beide doelklassen en zonder `time`, en inspecteer
   welke kolommen Studio leest voordat de training begint.
6. Selecteer `DEATH_EVENT` als doelvariabele en controleer of Studio het type integer
   weergeeft, niet **Decimal**. Kies **AUCWeighted** als primaire maatstaf
   (Spelling in de SDK: `AUC_weighted`). Selecteer **k-voudige kruisvalidatie** en stel
   **Aantal kruisvalidaties** in op **3**. Als je de gegevensselectie wijzigt, kan dit veld
   worden teruggezet; controleer het daarom opnieuw voordat je de taak indient. Laat **Testgegevens** op
   **Geen**; staan; gebruik het achtergehouden testbestand niet voor modelselectie.
7. Open **Aanvullende configuratie-instellingen weergeven**. Schakel **Beste model verklaren
   en** uit **Ensemblestapeling inschakelen**. Schakel **Alle ondersteunde
   modellen gebruiken**, uit en selecteer vervolgens **LogisticRegression** en **RandomForest** onder
   **Toegestane modellen**. Laat het optionele veld **Label van de positieve klasse** leeg voor
   automatische selectie. Dit is een modelinstelling, geen aanmeldingsveld: sluit
   suggesties van wachtwoordbeheerders en verwijder automatisch ingevulde accountgegevens.
   Sla deze instellingen op. Noteer een gelijkwaardige blokkeerlijst als je interface
   die optie biedt.
8. Vouw **Limieten**. uit. Stel **Maximaal aantal proeven** in op **3**, **Maximaal aantal gelijktijdige proeven**
   in op **1**, **Maximaal aantal knooppunten** in op **1**, **Time-out van experiment (minuten)** in op **20**
   en **Time-out van iteratie (minuten)** in op **15**. De gecontroleerde Studio-interface
   accepteert geen time-outs voor iteraties korter dan 15 minuten; neem de limiet van vijf minuten uit het SDK-voorbeeld
   dus niet over in dit veld. Controleer op inline validatiemeldingen
   voordat je verdergaat.
9. Selecteer een goedgekeurd CPU- **computecluster**, met een minimum van **0**, en een maximum van **1** knooppunt,
   met **120 seconden** voordat omlaag schalen bij inactiviteit. Gebruik geen permanent actieve
   compute-instantie of niet-gecontroleerde serverloze standaardinstellingen. Kies de daadwerkelijke SKU
   pas nadat je het geheugen, de prijs, regionale capaciteit en het quotum hebt gecontroleerd.
10. Controleer alle instellingen voordat je **de trainingstaak indient**. Als de huidige UI de
    limieten niet kan instellen, stop dan voordat je de taak indient en gebruik de expliciete SDK v2-
    configuratie uit les 19 in plaats van onbeperkte standaardinstellingen te accepteren.

De gecontroleerde Studio-interface bevat een schakelaar voor stacking, maar geen aparte schakelaar voor voting.
Beide methoden combineren getrainde modellen; het uitschakelen van alleen stacking
bewijst niet dat voting is uitgeschakeld. Een taak met een voting-ensemble kan na de
zoekproeven extra werk uitvoeren. Het SDK-profiel van les 19 schakelt beide methoden expliciet uit en
gebruikt time-outs van vijf minuten voor proeven. Kies het profiel dat past bij je goedgekeurde
budget, in plaats van de twee configuraties als identiek te beschouwen.

Houd de taak en de kosten in de gaten. Annuleer een onvoltooide uitvoering in Studio
bij een tijdslimiet van 30 minuten, controleer de annulering en ruim vervolgens op. Time-outs voor zoekopdrachten zijn geen
harde uitgavenlimiet: inrichting, verklaringen en andere bewerkingen kunnen extra tijd
en kosten met zich meebrengen. Een klein budget kan terecht eindigen zonder geslaagd model.

## 3. Inspecteer het resultaat, niet alleen het klassement

Wanneer de bovenliggende taak de status **Voltooid**, heeft, open je **Modellen en onderliggende taken** en inspecteer je
de geselecteerde proef onder **Metrieken**. Noteer de ID's van de bovenliggende en onderliggende taak, de trainingsgegevensversie,
de vastgestelde omgevingsversie, de metriek en de validatiemethode.
Controleer naast AUC ook de verwarringsmatrix en de recall per klasse.

‘Beste’ betekent de beste van de uitgeprobeerde taken volgens deze metriek—niet de best mogelijke,
onbevooroordeelde of klinisch geldige. Kenmerkverklaringen beschrijven het gedrag van het aangepaste model,
geen causale verbanden. Het genereren van verklaringen is een optionele,
afzonderlijk begrote taak.

Ga naar het geselecteerde onderliggende taakonderdeel en open **Uitvoer en logboeken**, Zoek de MLflow-modellenmap
met `MLmodel`, de handtekening `conda.yaml`, `python_env.yaml`,
`requirements.txt` en het opgeslagen model. Lees ook de runtime-metadata, naast
de kenmerknamen; de trainingsruntime staat los van je lokale Python-
omgeving.

Open in de werkbalk van de onderliggende taak **Meer opdrachten → Model registreren**. Selecteer de benoemde
uitvoer die deze map bevat, bevestig het **MLflow** type en voer een modelnaam en
versie in. Controleer alles voordat je op **Registreren**. klikt. Volg de succeslink en controleer
het type en de versie van het model en de **link naar de taak die het heeft gemaakt** ten opzichte van de geselecteerde onderliggende taak.
Als de artefacten ontbreken, onderzoek dan de taak in plaats van er een te selecteren
willekeurige pickle. Vergelijk dit met
[de officiële registratiehandleiding](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Optionele HTTPS-implementatie en opschoning

Je kunt de trainingsles afronden zonder een webservice actief te laten.
Implementatie is optioneel en heeft een afzonderlijk quotum/machtigingen/en budgetcontrole.
Beheerde online exemplaren kunnen kosten in rekening brengen wanneer er geen aanvragen binnenkomen.

Gebruik om inferentie uit te proberen **Eindpunten → Realtime-eindpunten → Maken** en selecteer
het geregistreerde MLflow-model. Kies **Meer opties** in plaats van meteen
het paneel voor snelle implementatie in te dienen: standaard waren er drie exemplaren aangevinkt.
Kies bij **Eindpunt**, een unieke naam, **Beheerd** rekenvermogen en **Microsoft Entra
tokengebaseerde (Azure AD)** verificatie (`aad_token`). Controleer of de aangemelde
identiteit over scoringsmachtiging beschikt. Controleer de implementatie- en rekeninstellingen,
waaronder precies één goedgekeurd serve-exemplaar, voordat je iets indient.

Bij een no-code-implementatie met MLflow kan een scoringsomgeving worden gegenereerd op basis van het model.
Controleer de afhankelijkheden en de goedgekeurde pakketbronnen van je organisatie voordat je
een build toestaat. Les 19 levert in plaats daarvan een opgeloste, door Microsoft samengestelde
omgeving met een expliciete scoringadapter en controleert de gedownloade model
artefacten.

De stap **Code + omgeving** van de geavanceerde wizard bevat een schakelaar voor **Omgeving aanpassen
en scoringsscript** . Selecteer voor die expliciete werkwijze
[de scoringadapter van les 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) en de exacte samengestelde omgevingsversie die voor het model is vastgelegd. Vervang die niet door de
nieuwste versie in de keuzelijst. In de gecontroleerde interface
werd `ai-ml-automl:65` weergegeven, maar
filteren op de opgeloste versie van het model `41` leverde geen resultaten op. De
versiebeheerde registerpagina en SDK-referentie waren nog wel beschikbaar. Als de vereiste
versie- of verificatie-instellingen niet beschikbaar zijn in de wizard, stop dan voordat je
**Implementeren** kiest en gebruik met toestemming de expliciete SDK-configuratie uit les 19; schakel
verificatie niet uit en bouw geen niet-gecontroleerde vervangende omgeving.

Leg vast of de implementatie is gemaakt via Studio of de SDK. Controleer vervolgens
de daadwerkelijke serve-omgeving en de modelhandtekening aan de hand van de aanvraag met 11 kenmerken. Wacht tot de implementatie de status
Heeft de status **Geslaagd**; gekregen; in de gecontroleerde interface
werd **Testen** niet weergegeven terwijl de implementatie nog werd gemaakt. Open **Testen**,
, selecteer expliciet de bedoelde implementatie en plak de voorbereide `request.json`.
Dit kortere voorbeeld toont dezelfde structuur met één rij:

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

De bovenstaande rij is synthetisch en dient alleen om de vorm te demonstreren. Neem het doel
of de duur van de follow-up nooit op in de aanvraag. Deze `input_data` envelop komt overeen met MLflow
no-code-serving en de adapter van les 19; voor andere aangepaste scripts kan een
andere indeling nodig zijn. Controleer of
de URI van het eindpunt begint met **HTTPS**, TLS-verificatie ingeschakeld blijft en er nooit
referenties in een opgeslagen notebook worden geplakt.

Selecteer **Testen** en controleer het daadwerkelijke antwoord. Als het paneel
**Netwerkfout**, meldt, beschouw die melding dan niet als een voorspelling en wijzig
de verificatie, TLS of browserbeveiliging niet om de melding te laten verdwijnen. Noteer de
browserfout apart van eventuele geautoriseerde SDK-/HTTPS-controles. Tijdens de
validatie slaagde een aanvraag met één rij uit de gereserveerde testset via
geverifieerde HTTPS, maar dezelfde aanvraag in Studio toonde
**Model testen mislukt: netwerkfout**.

Verwacht één klasselabel per rij, geen gegarandeerde `[true, false]` volgorde. Een nul
betekent dat het getrainde model de klasse 'geen geregistreerd overlijden tijdens de follow-up' heeft gekozen;
het bevestigt niet dat iemand veilig is of geen hartaanval zal krijgen. Gebruik
de daadwerkelijk achtergehouden labels één keer om nauwkeurigheid, recall en een baseline voor de meerderheidsklasse
te rapporteren. Documenteer onzekerheid in plaats van af te stemmen op de uiteindelijke testset.

Verwijder na het testen, of na een mislukte implementatie, **alleen het eindpunt en de implementaties van deze oefening. Annuleer onafgemaakte taken, verwijder het speciale trainingscluster**
en stop
verwijder eventuele afzonderlijk aangemaakte rekeninstanties. Controleer dat die/namen ontbreken en er geen knooppunten actief zijn. Leg een bewijs van opschoning vast. Geüploade
gegevens, modelassets, opslag, registerafbeeldingen en logboeken kunnen kosten blijven veroorzaken;
assets archiveren betekent niet dat de bytes ervan zijn verwijderd. Verwijdering van de volledige resourcegroep
vereist een afzonderlijke bevestiging dat alle resources bij deze oefening horen.
De soft-delete-bewaartermijn van Azure ML kan een verwijderde werkruimtenaam reserveren; gebruik een
nieuwe naam voor een nieuwe tijdelijke oefening in plaats van een werkruimte te herstellen of definitief te verwijderen
waarvan je het eigendom niet hebt gecontroleerd.
De eigenaar van een werkruimte waarvan je het eigendom niet hebt gecontroleerd.

## Alles samenbrengen

Studio en SDK v2 verwoorden dezelfde ML-beslissingen, ook wanneer hun wizards voor gegevensassets
verschillen. Bewaar de oorspronkelijke gegevenshash, het manifest van de voorbereide splitsing, de exacte
asset-ID's,/versies, taak-/omgeving,/model-ID's, evaluatie en opschoning bij elkaar.

Op 11 december 2026 uploadde de walkthrough in de volledige browser de voorbereide trainingsgegevens,
maakte een gecorrigeerde assetversie met een geheel-getal als doel aan en diende één begrensde
Studio-taak in. Deze werd in ongeveer 12 minuten voltooid. Het klassement bevatte twee
RandomForest-proeven en één winnend VotingEnsemble, met cross-validatie en
een gewogen AUC van **0.7644**. 0.7644. De metrieken van de winnaar, de MLflow-bestanden en de runtime-metadata
werden gecontroleerd voordat het model via Studio werd geregistreerd.

De ruwe verwarringsmatrix bevatte de samengevoegde gegevens van de drie validatiefolds. Rijen zijn de werkelijke
labels en kolommen de voorspelde labels:

| Werkelijke klasse | Voorspeld 0 | Voorspeld 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Voor klasse 1 is de **recall** het aandeel gevonden daadwerkelijke positieven:
`38 / (39 + 38)`, oftewel **49.35%**. Dat is een nuttige waarschuwing om het
model niet alleen op AUC te beoordelen. Deze aantallen beschrijven de trainingsrijen uit de cross-validatie,
niet de achtergehouden testset van 60 rijen. Verhoudingen berekend op basis van samengevoegde aantallen kunnen ook
afwijken van Studio's gemiddelden van metrieken per fold.

De wizard voor het eindpunt werd afzonderlijk bekeken: Entra-verificatie en een aangepast
scoringsscript waren beschikbaar, maar de exacte samengestelde runtime stond niet in de lijst.
De goedgekeurde SDK-terugvaloptie implementeerde het in Studio geregistreerde model met de cursusadapter
en de exacte runtime. Zowel SDK-aanroepen als geverifieerde HTTPS leverden
dezelfde 60 voorspellingen voor de achtergehouden testset op. Aanvragen met ontbrekende kolommen en te grote gehele getallen
werden afgewezen met HTTP 424 en modelstatus 400, en niet als voorspellingen geteld.

Op die onaangeroerde hold-outset was de nauwkeurigheid **71.67%**, tegenover een **68.33%**
baseline voor de meerderheidsklasse. De recall voor de overlijdensklasse was **26.32%** (5 van de 19 gevallen;);
de recall voor de niet-overlijdensklasse was **92.68%** (38 van de 41). Dit zijn andere rijen en
metrieken dan de bovenstaande cross-validatieresultaten. Er werden alleen klasselabels
verzameld, dus er is geen AUC voor de achtergehouden testset berekend.

Het oorspronkelijke tabblad Test werd na de implementatie bekeken. Een door de gebruiker gestarte aanvraag
toonde **Model testen mislukt: netwerkfout**, , dus inferentie in de browser blijft
niet geverifieerd, ondanks de geslaagde servicecontroles. Dit is geen bewering dat de
implementatie uitsluitend via de UI is uitgevoerd of dat de UI van begin tot eind succesvol was. Zie les 19 voor de afzonderlijke resultaten van het met de SDK
getrainde model. Je eigen quotum, machtigingen, compatibiliteit van de omgeving,
implementatie, kosten en opschoning moeten nog steeds worden gecontroleerd; een
eerdere controle is geen garantie en vormt geen klinische validatie.

## Oefentijd

Voltooi de [opdracht](assignment.md). Als cloudtoegang niet beschikbaar is, dien dan
een gegevenscontract en een geannoteerd configuratieplan in, waarbij de praktische stappen expliciet als geblokkeerd
zijn gemarkeerd; verzin geen schermafbeeldingen of metrieken.

Bekijk voor meer achtergrond over klassieke ML het Microsoft-curriculum
[Machine learning voor beginners: classificatie](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Het vult de evaluatieconcepten aan zonder het platform van deze les te wijzigen.

Bekijk voor een afzonderlijk optioneel onderwerp Microsoft's
[Generatieve AI voor beginners](https://github.com/microsoft/generative-ai-for-beginners).
. De lessen over generatieve AI-toepassingen vervangen dit klassieke Azure ML
Studio-experiment niet en voegen geen vereisten aan de opdracht toe.

## Oplossingsbespreking

Vergelijk je configuratie met de tabel en de begrensde taakinstellingen in
[les 19](../19-Azure/README.md). De referentie bevat lokale aanvraagcontroles
en een optionele, afgeschermde Azure-werkwijze. Een ander winnend algoritme of een andere
voorspelling is op zichzelf geen fout.

Controleer in plaats daarvan of de doel-/kenmerken kloppen, de testset achtergehouden is,
de metrieken eindig zijn, de herkomst is vastgelegd en de opschoning is gecontroleerd. Ontbrekend quotum
of een mislukte trainingsrun moet eerlijk worden gedocumenteerd.

## Kenniscontrole

1. Waarom moet een vervolgmeting worden uitgesloten van een baselinevoorspelling?
2. Waarom toont een hoge validatie-AUC geen klinische bruikbaarheid aan?

## Samenvatting van het hoofdstuk

Je hebt datasetbeslissingen gekoppeld aan de AutoML-werkstroom van Studio en geleerd
een klein onderwijsexperiment te onderscheiden van een operationeel systeem. In de
volgende les verwoord je dezelfde beslissingen met de ondersteunde SDK v2.

[Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Herhalen en zelfstudie

Bronnen geraadpleegd op 11 december 2026:

- [AutoML configureren](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Beheerde MLflow-eindpunten en invoerindeling](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Online-eindpunten verifiëren](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI-dataset en naamsvermelding](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

De oudere schermafbeeldingen in de repository zijn historische illustraties, geen bewijs
van het huidige gedrag van de UI. Er wordt niet beweerd dat Azure Container Instances buiten gebruik wordt gesteld;
deze cursus kiest nu voor geverifieerde beheerde eindpunten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->