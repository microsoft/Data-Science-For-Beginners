# Een low-code-classificatie-experiment plannen en evalueren

## Instructies

Gebruik de dataset uit de les of stel een dataset met tabelgegevens voor waarvoor een licentie geldt en die geen privégegevens bevat.
Beschrijf het doel, het voorspellingstijdstip, de bron/en de licentie, de kolomtypen en de risico's op datalekken.
Bereid afzonderlijke trainings- en eindtestgegevens voor en onderbouw een evaluatie-
maatstaf en een eenvoudige baseline.

Configureer (of documenteer, als je geen toegang hebt,) een begrensde Azure ML Studio AutoML-taak:
gegevens met versiebeheer, minimaal nul/en maximaal één trainingsknooppunt, één gelijktijdige proef en
expliciete limieten voor de duur en het aantal/proeven. Voor uitvoering in Azure zijn een goedgekeurde werkruimte, rollen,
quota en budget vereist. Noteer de werkelijke gegevens-,/model-,/omgeving-/en taak-ID's en metrische gegevens alleen
als je de taak hebt uitgevoerd; markeer die stappen anders als **geblokkeerd**.

Implementatie via beheerde HTTPS is optioneel en vereist een afzonderlijk budget. Als je dit uitvoert,
controleer dan de vorm van het geauthenticeerde/antwoord en de afhandeling van ongeldige invoer, evalueer
de definitieve holdout zonder de parameters opnieuw af te stellen en controleer of de verwijdering binnen de juiste scope plaatsvindt. Leg uit waarom het
model geen klinisch hulpmiddel is. Beweer niet dat een bepaald algoritme of label
gegarandeerd is.

## Beoordelingsrubriek

| Criterium | Uitmuntend | Voldoende | Verbetering nodig |
| --- | --- | --- | --- |
| Gegevenscontract | Verwijst naar de licentie/bron, controleert het schema en de versies, en legt het voorspellingstijdstip en uitgesloten datalekken uit. | Definieert het doel en controleert de meeste kolommen. | Vermeldt de herkomst niet of bevat lekkage van een toekomstig/doellabel. |
| Experiment | Reproduceerbare, begrensde instellingen, onderbouwde validatie,/holdout en baseline; legt bewijs van uitvoering of expliciete blokkades vast. | Beschrijft de belangrijkste instellingen, maar mist enkele limieten of bewijs. | Gebruikt ongecontroleerde standaardinstellingen of verzint een geslaagde uitvoering. |
| Interpretatie | Legt de maatstaf, onbalans, onzekerheid en niet-causale verklaringen uit. | Rapporteert resultaten met één beperking. | Beschouwt de winnaar van een ranglijst als bewijs van veiligheid in de praktijk. |
| Uitvoering | Optionele serving is geautoriseerd; verwijdering binnen de juiste scope en resterende kosten worden vastgelegd, of eerlijk als gepland maar niet uitgevoerd vermeld. | Vermeldt de verwijdering, maar ziet enkele resources over het hoofd. | Houdt geen rekening met resources die blijven draaien of stelt verwijdering op grote schaal voor. |

## Optioneel verder leren

Lees Microsoft's [Generatieve AI voor beginners](https://github.com/microsoft/generative-ai-for-beginners)
om het genereren van inhoud te vergelijken met het voorspellen van een classificatiedoel met tabelgegevens.
Dit afzonderlijke onderwerp wordt hier niet beoordeeld en vereist geen aanvullende implementatie;
houd deze opdracht gericht op de klassieke Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->