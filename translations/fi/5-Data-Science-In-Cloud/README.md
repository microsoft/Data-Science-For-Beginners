# Datatiede pilvessä

![pilvikuva](../../../translated_images/fi/cloud-picture.f5526de3c6c6387b.webp)

> Kuvaaja: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) palvelusta [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Kun data tai koulutustyökuormat kasvavat kannettavan tietokoneen kapasiteettia suuremmiksi, pilviresursseista voi olla apua.
Näissä kolmessa oppitunnissa esitellään pilvi ja tutustutaan sitten perinteiseen taulukkomuotoiseen
luokitteluun Azure Machine Learning Studiossa ja tuetussa Python SDK:ssa
v2 (`azure-ai-ml`). Historiallinen sydämen vajaatoiminnan aineisto kirjaa **kuolemat
sydämen vajaatoimintaa sairastavien potilaiden seurannan aikana**, ei sydänkohtauksia eikä
sydämen vajaatoiminnan puhkeamista. Tämä on opetusesimerkki, ei kliininen päätöksentekotyökalu.

Molemmilla poluilla on yhteinen data/skeemasopimus ja valinnainen hallittu HTTPS-käyttöönotto.
Paikallinen valmistelu ja SDK-objektien tarkistukset eivät edellytä Azure-tiliä. Koulutus
ja käyttöönotto edellyttävät nimenomaista työtilan, käyttöoikeuksien, kiintiön ja budjetin
hyväksyntää; niitä **ei** ole validoitu offline-tarkistuksissa.

![projektin skeema](../../../translated_images/fi/project-schema.420e56d495624541.webp)

## Aiheet

1. [Miksi käyttää pilveä datatieteessä?](17-Introduction/README.md)
2. [Datatiede pilvessä: ”vähäkoodinen/tai kooditon” tapa ](18-Low-Code/README.md)
3. [Datatiede pilvessä: ”Azure ML SDK” -tapa ](19-Azure/README.md)

## Lisäoppimista halukkaille

Microsoftin [Generatiivinen tekoäly aloittelijoille](https://github.com/microsoft/generative-ai-for-beginners)
kurssilla perehdytään generatiiviseen tekoälyyn perustuvien sovellusten rakentamiseen. Se on erillinen, valinnainen oppimispolku
– ei edellytys eikä korvaaja tämän moduulin perinteiselle taulukkomuotoiselle koneoppimiselle
Azure Machine Learning Studion ja SDK v2:n avulla.

## Kiitokset

Nämä oppitunnit on kirjoitettu pilven ☁️ ja rakkauden 💕 voimin; tekijöinä ovat [Maud Levy](https://twitter.com/maudstweets) ja [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Pilviesimerkeissä käytetään aineistoa [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
lisenssillä [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Oppitunnissa 19 yksilöidään tarkka lähdetiedosto ja tarkistussumma, joita molemmissa pilvioppitunneissa käytetään. Aineistosta on myös
saatavilla [Larxelin jakama Kaggle-peiliversio](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
älä korvaa tarkistettua lähdettä huomaamatta peiliversion tavuilla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->