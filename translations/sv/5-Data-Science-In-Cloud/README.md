# Datavetenskap i molnet

![molnbild](../../../translated_images/sv/cloud-picture.f5526de3c6c6387b.webp)

> Foto av [Jelleke Vanooteghem](https://unsplash.com/@ilumire) från [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

När data- eller träningsarbetsbelastningar växer ur en laptop kan molnresurser vara till hjälp.
De här tre lektionerna introducerar molnet och utforskar sedan klassisk tabellbaserad
klassificering med Azure Machine Learning Studio och det Python-SDK v2 som stöds
v2 (`azure-ai-ml`). Den historiska datamängden om hjärtsvikt registrerar **dödsfall under
uppföljningen av patienter med hjärtsvikt**, inte hjärtinfarkter eller uppkomsten av
hjärtsvikt. Detta är ett utbildningsexempel, inte ett kliniskt beslutsstöd.

Båda vägarna delar ett data/schemaavtal och valfri hanterad HTTPS-distribution.
Lokal förberedelse och kontroller av SDK-objekt kräver inget Azure-konto. Träning i realtid
och distribution kräver att arbetsyta, behörigheter, kvot och budget får ett uttryckligt
godkännande; de har **inte** validerats genom offlinekontrollerna.

![project-schema](../../../translated_images/sv/project-schema.420e56d495624541.webp)

## Ämnen

1. [Varför använda molnet för datavetenskap?](17-Introduction/README.md)
2. [Datavetenskap i molnet: sättet ”med lite kod/ingen kod” ](18-Low-Code/README.md)
3. [Datavetenskap i molnet: sättet med Azure ML SDK ](19-Azure/README.md)

## Valfri vidareutbildning

Microsofts [Generativ AI för nybörjare](https://github.com/microsoft/generative-ai-for-beginners)
utforskar hur man bygger generativa AI-applikationer. Det är en separat, valfri inlärningsväg
– inte en förutsättning för eller ersättning till den här modulens klassiska tabellbaserade ML
med Azure Machine Learning Studio och SDK v2.

## Erkännanden

De här lektionerna har skrivits med ☁️ och 💕 av [Maud Levy](https://twitter.com/maudstweets) och [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Molnexemplen använder [UCI:s dataset med kliniska hjärtsviktsjournaler](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
som är licensierat under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lektion 19 anger den exakta källfilen och kontrollsumman som används av båda molnlektionerna. Datasetet har också en
Kaggle-spegel som delats av Larxel [;](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
ersätt inte i tysthet den kontrollerade källan med data från en spegel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->