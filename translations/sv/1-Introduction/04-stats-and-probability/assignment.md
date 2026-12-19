# Liten diabetesstudie

I den här uppgiften arbetar vi med en liten datamängd med diabetespatienter hämtad från [här](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instruktioner

* Öppna [uppgiftens anteckningsbok](assignment.ipynb) i en Jupyter Notebook-miljö
* Slutför alla uppgifter som anges i anteckningsboken, nämligen:
   * [ ] Beräkna medelvärde och varians för alla värden
   * [ ] Rita lådagram för BMI, BP och Y utifrån den registrerade SEX-kategorin; dra inga slutsatser om könsidentitet utifrån den här koden
   * [ ] Hur ser fördelningen ut för variablerna Age, Sex, BMI och Y?
   * [ ] Testa korrelationen mellan olika variabler och sjukdomsprogression (Y)
   * [ ] Använd ett tvåsidigt Welch-test för att jämföra medelvärdet för Y mellan de två registrerade SEX-kategorierna; rapportera teststatistikan, p-värdet och begränsningarna

Kör från den här lektionskatalogen med rotens Python-miljö. Den medföljande datamängden har **442 rader och 11 kolumner**. Y är ett kvantitativt mått på sjukdomsprogressionen efter ett år. SEX är kategorisk trots sin numeriska kodning, så dess aritmetiska medelvärde motsvarar inte någon meningsfull fysisk storhet. S5 är logaritmen av triglycerider i serum och S6 är blodsocker.

## Referensutfall

Lösningsanteckningsboken [lösningsanteckningsboken](solution/assignment.ipynb) körs från sin `solution` katalog. BMI och S5 har de starkaste positiva korrelationerna med Y bland egenskaperna. Welch-testet ger ungefär `p = 0.3674`: vid en i förväg vald signifikansnivå på 0,05 är detta otillräckliga belägg för att medelvärdet för Y skiljer sig åt, men det bevisar inte att medelvärdena är lika och säger inget om orsakssamband. Histogram i sig bevisar inte att data följer en viss fördelning. Den här historiska observationsövningen är inte medicinsk rådgivning.
   
## Bedömningsmatris

Utmärkt | Godtagbar | Behöver förbättras
--- | --- | -- |
Alla obligatoriska uppgifter är slutförda, illustrerade grafiskt och förklarade | De flesta uppgifterna är slutförda, men förklaringar eller slutsatser från diagram och/erhållna värden saknas | Endast grundläggande uppgifter, såsom beräkning av medelvärde/varians och enkla diagram är slutförda, inga slutsatser dras utifrån data

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->