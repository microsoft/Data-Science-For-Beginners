# Een reproduceerbaar Azure ML SDK v2-experiment

## Instructies

Gebruik de gegevens over hartfalen uit de les of stel een andere gelicentieerde tabelvormige
classificatiedataset voor met een expliciet doel en voorspellingstijdstip. Gebruik geen
privégegevens van patiënten. Stel een gegevenswoordenboek op, de bron,/licentie/checksum,
trainings-/testverdeling en een onderbouwing voor het uitsluiten van datalekken.

Voer de lokale schema-/en payloadtests uit en bouw een AutoML-taak met SDK v2 met
expliciete gegevensversies, validatiemetriek en begrensde instellingen voor de/rekentijd.
Leg uit hoe je de resultaten zou vergelijken met een eenvoudige baseline. Houd de uiteindelijke testset
buiten de modelselectie.

Voer de training alleen uit met een goedgekeurde werkruimte, machtigingen, quota en budget, en
registreer het geselecteerde model. Leg de bron-/en splitsingshashes, gegevensversie, bovenliggende
en onderliggende taak-ID's, opgeloste omgevingsversie, metriek en modelversie vast.
Voor optionele beheerde HTTPS-implementatie is afzonderlijke budgetgoedkeuring nodig, evenals geldige
aanvraag-/en antwoordcontroles en bewijs van afgebakende opschoning. Leg de beperkingen van het model uit;
beweer niet dat het een klinisch voorspellingssysteem is of gegarandeerde labels oplevert.

Dien bij gebrek aan toegang het lokale bewijs in en markeer elke live stap als **geblokkeerd**.
Een eerlijke offline inzending kan aan de leerdoelen voldoen; het is geen
goedkeuring voor de cloud. Vergelijk je werk met [de referentie](solution/notebook.ipynb).

## Beoordelingsrubriek

| Criterium | Uitmuntend | Voldoende | Voor verbetering vatbaar |
| --- | --- | --- | --- |
| Gegevens-/en evaluatieontwerp | Vermeldt de licentie en checksum; onderbouwt kenmerken, voorspellingstijdstip, verdeling, metriek en baseline. | Definieert het doel en de verdeling en benoemt enkele beperkingen. | Lekt doelinformatie/toekomstige informatie of de herkomst ontbreekt. |
| SDK-/reproduceerbaarheid | Gebruikt SDK v2, expliciete versies en doorstaat offline schema-/en API-controles; legt de live-herkomst vast of markeert duidelijk welke stappen geblokkeerd zijn. | Bouwt een geldige taak en legt de meeste invoer vast. | Gebruikt verouderde API's of beweert dat niet-uitgevoerde stappen zijn geslaagd. |
| Interpretatie | Legt onzekerheid, klasse-ongelijkheid en het gebruik van de holdout-set uit, zonder resultaten te garanderen. | Rapporteert resultaten en vermeldt een beperking. | Beschouwt rangschikkingsmetrieken als klinische validiteit of causaliteit. |
| Kosten/beheer | Gebruikt training met een minimumaantal van nul instanties, begrensde zoekruimte, optionele serving en bewijs van afgebakende opschoning (of een expliciet plan voor niet-uitgevoerde opschoning). | Beschrijft rekenkracht en opschoning, maar houdt geen rekening met resterende kosten. | Laat betaalde resources buiten de kostenberekening of stelt brede verwijdering voor. |

## Optioneel: verder leren

Microsofts [Generatieve AI voor beginners](https://github.com/microsoft/generative-ai-for-beginners)
biedt een afzonderlijk traject voor het bouwen van toepassingen. Vergelijk als ongenoteerde leesopdracht
de evaluatievragen daarin met de metrieken en de
afzonderlijke testset van deze classificatietaak. Vervang de Azure ML SDK v2-workflow niet en implementeer geen
aanvullende resources voor deze vergelijking.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->