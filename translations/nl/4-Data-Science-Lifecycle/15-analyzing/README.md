# De levenscyclus van datawetenschap: analyseren

|![ Schetsnotitie door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Levenscyclus van datawetenschap: analyseren - _Schetsnotitie door [@nitya](https://twitter.com/nitya)_ |

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Leerdoelen en vereisten

Gebruik de Python-omgeving van de cursus en start het notebook in de map
van deze les. Voortbouwend op les 7 en les 14 vat je gegevens samen, neem je steekproeven en
doorzoek je gegevens; identificeer je inconsistenties; en leg je uit waarom patronen op zichzelf geen oorzakelijk verband of representativiteit
aantonen.

Bij de analysefase van de levenscyclus van data onderzoek je of de beschikbare gegevens een antwoord op een vraag kunnen ondersteunen. Mogelijk blijkt dat er meer of ander bewijs nodig is. In deze stap kan ook worden beoordeeld of een model het beoogde probleem aanpakt. Deze les richt zich op verkennende data-analyse (EDA): technieken om kenmerken, verbanden en beperkingen te ontdekken voordat je gaat modelleren.

 We gebruiken een voorbeeldgegevensset van [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) om te laten zien hoe je dit kunt toepassen met Python en de Pandas-bibliotheek. Deze gegevensset bevat aantallen van enkele veelvoorkomende woorden in e-mails; de bronnen van deze e-mails zijn anoniem. Gebruik het [notebook](notebook.ipynb) in deze map om mee te doen.

## Verkennende data-analyse

Tijdens de vastleggingsfase van de levenscyclus worden de gegevens verkregen en worden de problemen en vragen in kaart gebracht. Maar hoe weten we of de gegevens het uiteindelijke resultaat kunnen ondersteunen? 
Bedenk dat een datawetenschapper bij het verkrijgen van de gegevens de volgende vragen kan stellen:

-   Heb ik genoeg gegevens om dit probleem op te lossen?
-   Is de kwaliteit van de gegevens aanvaardbaar voor dit probleem?
-   Als ik met deze gegevens aanvullende informatie ontdek, moeten we dan overwegen de doelen te wijzigen of opnieuw te definiëren?
Verkennende data-analyse is het proces waarbij je de gegevens leert kennen. Je kunt dit gebruiken om deze vragen te beantwoorden en om vast te stellen welke uitdagingen het werken met de gegevensset met zich meebrengt. Laten we enkele technieken bekijken waarmee je dit kunt doen.

## Dataprofielen, beschrijvende statistiek en Pandas

Hoe beoordelen we of we genoeg gegevens hebben om dit probleem op te lossen? Met dataprofilering kun je via technieken uit de beschrijvende statistiek algemene informatie over de gegevensset samenvatten en verzamelen. Dataprofilering helpt ons te begrijpen welke gegevens beschikbaar zijn, en beschrijvende statistiek helpt ons te begrijpen hoeveel gegevens er beschikbaar zijn. 

In eerdere lessen gebruikten we de [`describe()` methode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) van pandas om numerieke kolommen samen te vatten. Deze geeft het aantal niet-ontbrekende waarden, minimum- en maximumwaarden, gemiddelden, standaarddeviaties en kwantielen weer. Met deze samenvattingen kun je de dekking en ongebruikelijke waarden controleren, maar ze tonen op zichzelf niet aan dat de gegevens toereikend of representatief zijn.

## Steekproeven nemen en gegevens opvragen

Het kan veel tijd kosten om een grote gegevensset volledig te onderzoeken. Een steekproef is een kleinere selectie waarmee we de gegevens kunnen inspecteren. Een grotere, zorgvuldig samengestelde steekproef kan de willekeurige onzekerheid verminderen, maar alleen de omvang kan selectiebias niet verhelpen. Om uitspraken te kunnen doen over een populatie, moet je weten hoe de waarnemingen zijn geselecteerd. In het notebook wordt `random_state=42` gebruikt, zodat de inspectie van tien rijen reproduceerbaar is; dit maakt de onderliggende e-mailbron niet representatief.
Pandas heeft de [`sample()` functie in de bibliotheek](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) waaraan je kunt opgeven hoeveel willekeurige steekproeven je wilt ontvangen en gebruiken. 

Door de gegevens op te vragen kun je algemene vragen en ideeën onderzoeken. In tegenstelling tot steekproeven kun je met query's specifieke delen van de gegevens waarop je vragen hebt gericht onderzoeken. 
De [`query()` methode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtert **rijen** op basis van een voorwaarde. In het notebook `email_df.query("the < to")` worden e-mails geselecteerd waarin “to” vaker voorkomt dan “the”. Kolommen selecteren is een afzonderlijke bewerking, bijvoorbeeld `email_df[["the", "to"]]`.

## Verkennen met visualisaties

Je hoeft niet te wachten tot de gegevens grondig zijn opgeschoond en geanalyseerd om visualisaties te maken. Een visuele weergave tijdens het verkennen kan juist helpen patronen, verbanden en problemen in de gegevens te herkennen. Bovendien maken visualisaties communicatie mogelijk met mensen die niet betrokken zijn bij het beheer van de gegevens. Ook bieden ze de gelegenheid om aanvullende vragen te delen en te verduidelijken die tijdens de vastleggingsfase niet aan bod kwamen. Raadpleeg het [onderdeel over visualisaties](../../3-Data-Visualization/README.md) voor meer informatie over enkele populaire manieren om gegevens visueel te verkennen.

## Verkennen om inconsistenties te herkennen

Alle onderwerpen in deze les kunnen helpen ontbrekende of inconsistente waarden te herkennen, maar pandas biedt functies om sommige hiervan te controleren. [isna() of isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) kunnen ontbrekende waarden controleren. Een belangrijk onderdeel van het onderzoeken van deze waarden in je gegevens is nagaan waarom ze in eerste instantie zo zijn geworden. Dit kan je helpen bepalen welke [acties je kunt ondernemen om ze op te lossen](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Opdracht

[Op zoek naar antwoorden](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->