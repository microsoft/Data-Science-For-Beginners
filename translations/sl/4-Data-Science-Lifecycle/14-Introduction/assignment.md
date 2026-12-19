# Ocenjevanje nabora podatkov

Stranka se je obrnila na vašo ekipo za pomoč pri preučevanju sezonskih navad strank newyorških taksijev pri napitninah.

Želijo vedeti: **Ali potniki newyorških rumenih taksijev voznikom pozimi ali poleti pustijo več napitnine?**

Vaša ekipa je v fazi [zajemanja](README.md#capturing) življenjskega cikla podatkovne znanosti, vi pa ste odgovorni za obravnavo nabora podatkov. Na voljo sta vam zvezek in [podatki](../../../../data/taxi.csv) za raziskovanje.

V tem imeniku je [zvezek](notebook.ipynb) ki uporablja Python za nalaganje podatkov o vožnjah z rumenimi taksiji iz ustanove [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Datoteko s podatki o taksijih lahko odprete tudi v urejevalniku besedila ali programu za preglednice, kot je Excel.

## Navodila

- Ocenite, ali lahko podatki v tem naboru pomagajo odgovoriti na vprašanje.
- Raziščite katalog [NYC Open Data](https://data.cityofnewyork.us/browse). Poiščite dodaten nabor podatkov, ki bi lahko pomagal odgovoriti na strankino vprašanje.
- Zapišite tri vprašanja, ki bi jih zastavili stranki, da bi razjasnili problem.

Za več informacij si oglejte [podatkovni slovar](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) in [uporabniški priročnik](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Merila ocenjevanja

| Merilo | Odlično | Ustrezno | Potrebne so izboljšave |
| --- | --- | --- | --- |
| Primernost podatkov | Preveri datume, merske enote, manjkajoče vrednosti in vzorec z 200 vrsticami; razlikuje ta vzorec od vseh voženj v New Yorku. Pojasni, da zabeležene napitnine ne vključujejo gotovinskih napitnin. | Preveri datume in relevantne stolpce; navede vsaj eno omejitev. | Brez preverjanja predpostavlja, da vzorec predstavlja vse vožnje. |
| Dodatni dokazi | Navedе dodaten nabor podatkov ter pojasni ključe za združevanje, pokritost in kako bi pomagal odgovoriti na vprašanje. | Prepozna relevanten nabor podatkov in njegov namen. | Ne navede vira ali povezave z vprašanjem. |
| Vprašanja za deležnike | Zastavi tri različna vprašanja, ki obravnavajo pomen izraza »več« (znesek ali odstotek), populacijo/, časovno obdobje in predvideno odločitev. | Zastavi tri relevantna vprašanja, ki se deloma prekrivajo. | Zastavi manj kot tri relevantna vprašanja. |
| Zaključek | Utemelji, ali so potrebni dodatni dokazi, ne da bi trdil, da sezonski učinek povzroča spremembe. | Predstavi zaključek in navede omejitev. | Brez dokazov razglasi zmagovalno sezono. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->