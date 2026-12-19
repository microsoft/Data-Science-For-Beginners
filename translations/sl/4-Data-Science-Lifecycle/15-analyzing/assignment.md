# Raziskovanje odgovorov

To je nadaljevanje [naloge](../14-Introduction/assignment.md)iz prejšnje lekcije, v kateri smo si na kratko ogledali nabor podatkov. Zdaj si bomo podatke ogledali podrobneje.

Ponovno se zastavlja vprašanje, na katerega želi stranka odgovor: **Ali potniki newyorških rumenih taksijev voznikom dajo več napitnine pozimi ali poleti?**

Vaša ekipa je v fazi [analize](README.md) življenjskega cikla podatkovne znanosti, v kateri morate opraviti eksplorativno analizo podatkovnega nabora. Na voljo sta vam zvezek in nabor podatkov, ki vsebuje 200 voženj s taksijem iz januarja in julija 2019.

## Navodila

V tem imeniku sta [zvezek](assignment.ipynb) in podatki Komisije za [taksije in limuzine](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Za več informacij o podatkih si oglejte [podatkovni slovar](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) in [uporabniški priročnik](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


V zvezku uporabite nekatere tehnike iz te lekcije in sami opravite eksplorativno analizo podatkov (po želji dodajte celice) ter odgovorite na naslednja vprašanja:

- Kateri drugi dejavniki v podatkih bi lahko vplivali na višino napitnine?
- Kateri stolpci najverjetneje ne bodo potrebni za odgovor na vprašanja stranke?
- Ali je glede na doslej predstavljene podatke videti, da ti kažejo na sezonsko vedenje pri dajanju napitnin?


## Ocenjevalna lestvica

| Merilo | Odlično | Zadostno | Potrebne izboljšave |
| --- | --- | --- | --- |
| Ponovljiva analiza | Zvezek se zažene iz tega imenika; preveri 200 vrstic, datume, manjkajoče vrednosti in merske enote ter dokumentira vsa filtriranja. | Koda se zažene in vključuje osnovne povzetke. | Rezultatov ni mogoče ponoviti ali pa filtriranje ni pojasnjeno. |
| Primerjave | Januar in julij primerja s povzetki in označenim grafom; razlikuje med zneskom napitnine in njenim odstotkom ter izrecno obravnava vožnje z ničelnim zneskom. | Pripravi označeno primerjavo z enim ustreznim povzetkom. | Primerja neprimerljive količine ali ne pojasni merskih enot. |
| Pristranskost in moteči dejavniki | Obravnava vrsto plačila (napitnine, plačane z gotovino, niso zabeležene), cene voženj/dolžine voženj in majhen, nereprezentativen vzorec. | Pojasni vsaj en pomemben moteči dejavnik ali omejitev vzorčenja. | Korelacijo obravnava kot dokaz, da letni čas povzroča dajanje napitnin. |
| Odgovor | Na podlagi dokazov in z ustreznim izražanjem negotovosti odgovori na vsa tri vprašanja; sprejemljiv je tudi odgovor »ni dovolj dokazov«. | Odgovori na vprašanja in navede nekaj dokazov. | Vsili sklep o več napitninah pozimi/ali poleti, ne da bi ga podprl z dokazi. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->