# Sodawinsten

## Instructies

Het [Coca Cola Co-spreadsheet](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) mist enkele berekeningen. Open eerst een afzonderlijke kopie in Excel of LibreOffice Calc. Eenvoudige aftrekkingen en `AVERAGE` worden in beide ondersteund, al kan de opmaak verschillen. Laat macro's uitgeschakeld; deze oefening heeft ze niet nodig.

Je opdracht is:

1. Bereken de brutowinst voor boekjaren '15, '16, '17 en '18
    - Brutowinst = netto bedrijfsopbrengsten - kostprijs van de omzet
1. Bereken het gemiddelde van alle brutowinsten. Probeer hiervoor een functie te gebruiken.
    - Gemiddelde = som van de brutowinsten gedeeld door het aantal boekjaren (10)
    - Documentatie over de [AVERAGE-functie](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Bronvermelding voor de gegevens: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Beoordelingsrubriek

Uitstekend | Voldoende | Verbetering nodig
--- | --- | -- |
Voor alle vier ontbrekende brutowinsten worden formules gebruikt, het gemiddelde over tien jaar verwijst naar tien numerieke brutowinsten en één resultaat wordt onafhankelijk gecontroleerd | Brutowinsten en gemiddelde zijn correct, maar formules of een onafhankelijke controle ontbreken | Boekjaren ontbreken, de aftrekking is onjuist of het gemiddelde is over het verkeerde bereik berekend |

## Referentiemethode

Voer voor elke kolom met een boekjaar `=<revenue cell>-<cost cell>` in de rij Brutowinst in en vul dit vervolgens door naar de vier ontbrekende jaren. Gebruik `=AVERAGE(<ten gross-profit cells>)` voor het overzicht en controleer of het bereik tien getallen bevat en geen labels of lege cellen. Selecteer een ingevulde cel om te controleren of de verwijzingen naar **hetzelfde jaar**. `SUM` van die tien brutowinsten, gedeeld door 10, moet overeenkomen met `AVERAGE`.

Voer in de meegeleverde werkmap `=I4-I5` in `I6` en vul dit door tot en met `L6`. De verwachte brutowinsten (miljoen USD) zijn **26,812**, **25,398**, **22,155**, en **20,086**. In `C8`, `=AVERAGE(C6:L6)` levert dit op **25.061,2 miljoen USD**. Controleer `=SUM(C6:L6)/10` dit onafhankelijk. Deze waarden betreffen boekjaren 2009–2018 en geven niet de huidige financiële situatie van het bedrijf weer.

Sla een afzonderlijke ingevulde werkmap op en lever de vier brutowinsten, het gemiddelde over tien jaar, de formuleverwijzingen en een schermafbeelding of toegankelijke teksexport in. Dat het ZIP-archief succesvol kan worden geopend, betekent niet dat de formules opnieuw zijn berekend.

Voer voor herhaalbare controles door beheerders `python 2-Working-With-Data/tests/validate_spreadsheets.py` uit vanuit de hoofdmap van de repository met LibreOffice Calc en Poppler (`pdftotext` en `pdftoppm`) geïnstalleerd. Hiermee worden tijdelijke kopieën ingevuld en opnieuw berekend, wordt één invoerwaarde voor de omzet gewijzigd om te controleren of afhankelijke resultaten worden bijgewerkt, en wordt het grafiekvoorbeeld van les 16 afzonderlijk gecontroleerd. Rapporten en gerenderde bestanden worden opgeslagen in `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Deze headless Calc-controle doet geen uitspraken over compatibiliteit met de Excel-gebruikersinterface en vult de oorspronkelijke werkmap van de cursist niet in.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->