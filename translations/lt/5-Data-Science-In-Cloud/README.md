# Duomenų mokslas debesijoje

![debesies paveikslėlis](../../../translated_images/lt/cloud-picture.f5526de3c6c6387b.webp)

> Nuotrauka: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) iš [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Kai duomenų ar mokymo darbo krūviai viršija nešiojamojo kompiuterio galimybes, gali padėti debesijos ištekliai.
Šios trys pamokos pristato debesiją, tada nagrinėja klasikinę lentelinių duomenų
klasifikaciją naudojant Azure Machine Learning Studio ir palaikomą Python SDK
v2 (`azure-ai-ml`). Istoriniame širdies nepakankamumo duomenų rinkinyje užfiksuota **mirtis per
stebėjimo laikotarpį tarp pacientų, sergančių širdies nepakankamumu,**, o ne širdies priepuoliai ar
širdies nepakankamumo pradžia. Tai mokomasis pavyzdys, o ne klinikinių sprendimų priemonė.

Abi kryptys naudoja bendrą duomenų/schemos sutartį ir pasirenkamą valdomą HTTPS diegimą.
Vietiniam paruošimui ir SDK objektų patikroms Azure paskyros nereikia. Tiesioginiam mokymui
ir diegimui būtinas aiškus darbo srities, teisių, kvotos ir biudžeto
patvirtinimas; jų **ne** patvirtino neprisijungus atliekamos patikros.

![projekto schema](../../../translated_images/lt/project-schema.420e56d495624541.webp)

## Temos

1. [Kodėl duomenų mokslui naudoti debesiją?](17-Introduction/README.md)
2. [Duomenų mokslas debesijoje: „mažo kodo/be kodo“ būdas ](18-Low-Code/README.md)
3. [Duomenų mokslas debesijoje: „Azure ML SDK“ būdas ](19-Azure/README.md)

## Papildoma pasirenkama medžiaga

„Microsoft“ [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
nagrinėja generatyvinio DI programėlių kūrimą. Tai atskira, pasirenkama mokymosi
kryptis, o ne būtina sąlyga ar šio modulio klasikinio lentelinių duomenų ML
su Azure Machine Learning Studio ir SDK v2 pakaitalas.

## Padėkos

Šias pamokas su ☁️ ir 💕 parašė [Maud Levy](https://twitter.com/maudstweets) ir [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Debesijos pavyzdžiuose naudojamas [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
duomenų rinkinys, licencijuotas pagal [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
19-oje pamokoje nurodomas tikslus šaltinio failas ir kontrolinė suma, naudoti abiejose debesijos
pamokose. Duomenų rinkinys taip pat turi [„Kaggle“ veidrodinę kopiją, kuria pasidalijo Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
nepakeiskite patikrinto šaltinio baitų veidrodinės kopijos baitais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->