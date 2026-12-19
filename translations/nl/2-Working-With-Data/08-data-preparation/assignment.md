# Gegevens uit een formulier evalueren

Een klant heeft een [klein formulier](../../../../2-Working-With-Data/08-data-preparation/index.html) getest om wat basisgegevens over het klantenbestand te verzamelen. Ze hebben hun bevindingen aan jou voorgelegd om de verzamelde gegevens te valideren. Je kunt de `index.html` pagina in de browser openen om het formulier te bekijken.

Je hebt een [dataset met csv-records](../../../../data/form.csv) gekregen met inzendingen van het formulier en enkele eenvoudige visualisaties. De klant merkte op dat sommige visualisaties er onjuist uitzien, maar weet niet goed hoe dit op te lossen. Je kunt de gegevens verkennen in het [opdrachtennotebook](assignment.ipynb).

## Instructies

Gebruik de technieken uit deze les om aanbevelingen voor het formulier te doen, zodat het nauwkeurige en consistente informatie vastlegt. 

## Beoordelingsrubriek

Uitstekend | Voldoende | Voor verbetering vatbaar
--- | --- | -- |
Identificeert inconsistente staten/maanden en validatieproblemen van het formulier, stelt toegankelijke oplossingen voor, behoudt ruwe waarden en licht ontbrekende/dubbelzinnige invoer toe | Vindt ten minste twee problemen en stelt plausibele oplossingen voor, maar onderbouwt deze onvoldoende of houdt geen rekening met ambiguïteit | Behandelt elke afwijkende spelling als een nieuwe categorie of verwijdert stilzwijgend/gegokte waarden |

## Referentieaanpak

De HTML is een **opzettelijk gebrekkig voorbeeld**, en geen productieformulier om te implementeren. Voer het opdrachtennotebook vanuit deze map uit met de Python-omgeving in de hoofdmap; het laadt 10 rijen en 3 kolommen uit `data/form.csv`.

Inspecteer unieke `state` en `birth_month` waarden voordat je ze opschoont. Zet geverifieerde afkortingen en volledige statennamen om naar één canonieke waarde en normaliseer witruimte//hoofdlettergebruik. Controleer maanden aan de hand van een bekende lijst. Behoud de onbewerkte kolommen, markeer onopgeloste waarden en vergelijk de aantallen vóór//na de bewerking; de categorietotalen plus ontbrekende invoer moeten nog steeds op alle tien rijen uitkomen. Verzin geen staat of geboortemaand voor iemand.

Beveel expliciete veldlabels, duidelijke notaties, geschikte keuzelijsten, toetsenbordtoegankelijkheid en nuttige foutmeldingen aan. Browservalidatie verbetert de feedback, maar moet in een echte toepassing ook op de server worden uitgevoerd. Verzamel alleen informatie die nodig is voor een duidelijk omschreven doel. Lever je mapping, aangepaste grafieken en drie onderbouwde aanbevelingen voor het formulier in; dien geen echte klantgegevens in.

## Referentie voor de uitdaging in het hoofdnotebook

Voor de afzonderlijke laatste TODO in `notebook.ipynb`, moet rij 13 behouden blijven `customer_id=13` en `purchase_amount=150.00`, normaliseer de naam naar `Diana Prince`, koppel `U.S.A.` aan `USA`, en markeer leeftijd 250 als ontbrekend in afwachting van verduidelijking. Voeg deze toe met `pd.concat` en markeer beide overeenkomsten op basis van de genormaliseerde naam ter controle; verwijder de nieuwe aankoop niet en neem niet aan dat de twee records over dezelfde persoon gaan. Een volledig antwoord licht elke transformatie toe en behoudt alle 13 ID's.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->