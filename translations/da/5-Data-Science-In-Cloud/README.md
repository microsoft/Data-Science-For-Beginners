# Datavidenskab i skyen

![sky-billede](../../../translated_images/da/cloud-picture.f5526de3c6c6387b.webp)

> Foto af [Jelleke Vanooteghem](https://unsplash.com/@ilumire) fra [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Når data- eller træningsopgaver vokser ud over, hvad en bærbar computer kan håndtere, kan cloudressourcer hjælpe.
Disse tre lektioner introducerer skyen og udforsker derefter klassisk tabulær
klassifikation med Azure Machine Learning Studio og det understøttede Python SDK
v2 (`azure-ai-ml`). Det historiske datasæt om hjertesvigt registrerer **død i løbet af
opfølgningen blandt patienter med hjertesvigt**, ikke hjerteanfald eller udviklingen af
hjertesvigt. Dette er et undervisningseksempel, ikke et værktøj til kliniske beslutninger.

Begge veje deler en data/skemakontrakt og valgfri administreret HTTPS-udrulning.
Lokal forberedelse og kontrol af SDK-objekter kræver ikke en Azure-konto. Aktiv træning
og udrulning kræver udtrykkelig godkendelse af arbejdsområde, tilladelser, kvote og budget; de har
ikke **ikke** blevet valideret af offlinekontrollerne.

![projektskema](../../../translated_images/da/project-schema.420e56d495624541.webp)

## Emner

1. [Hvorfor bruge skyen til datavidenskab?](17-Introduction/README.md)
2. [Datavidenskab i skyen: "low code/no code"-metoden ](18-Low-Code/README.md)
3. [Datavidenskab i skyen: "Azure ML SDK"-metoden ](19-Azure/README.md)

## Valgfri videre læring

Microsofts [Generativ AI for begyndere](https://github.com/microsoft/generative-ai-for-beginners)
handler om at bygge generative AI-applikationer. Det er en separat, valgfri læringsvej
— ikke en forudsætning eller erstatning for dette moduls klassiske tabulære ML
med Azure Machine Learning Studio og SDK v2.

## Anerkendelser

Disse lektioner er skrevet med ☁️ og 💕 af [Maud Levy](https://twitter.com/maudstweets) og [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Skyeeksemplerne bruger [UCI-datasættet med kliniske journaler om hjertesvigt](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
licenseret under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lektion 19 angiver den nøjagtige kildefil og kontrolsum, som bruges af begge cloudlektioner.
Datasættet findes også som et [Kaggle-spejl delt af Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
erstat ikke stiltiende bytes fra et spejl med bytes fra den kontrollerede kilde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->