# Hľadanie odpovedí

Toto je pokračovanie [zadania z predchádzajúcej lekcie](../14-Introduction/assignment.md), v ktorom sme sa stručne pozreli na súbor údajov. Teraz sa na údaje pozrieme podrobnejšie.

Opäť, otázka, na ktorú chce klient poznať odpoveď: **Dávajú cestujúci žltými taxíkmi v New Yorku vodičom v zime alebo v lete vyššie prepitné?**

Váš tím sa nachádza vo fáze [analýzy](README.md) , v ktorej zodpovedáte za vykonanie exploratívnej analýzy súboru údajov. Dostali ste notebook a súbor údajov obsahujúci 200 jázd taxíkom z januára a júla 2019.

## Pokyny

V tomto adresári sa nachádza [notebook](assignment.ipynb) a údaje od [Komisie pre taxíky a limuzíny](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Pozrite si [slovník k súboru údajov](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) a [používateľskú príručku](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) , kde nájdete ďalšie informácie o údajoch.


Použite niektoré techniky z tejto lekcie a vykonajte vlastnú EDA v notebooku (podľa potreby pridajte bunky) a odpovedzte na nasledujúce otázky:

- Aké ďalšie faktory v údajoch by mohli ovplyvniť výšku prepitného?
- Ktoré stĺpce pravdepodobne nebudú potrebné na zodpovedanie otázok klienta?
- Na základe doteraz poskytnutých údajov naznačujú tieto údaje nejaké sezónne správanie pri dávaní prepitného?


## Hodnotiace kritériá

| Kritérium | Vynikajúce | Dostatočné | Vyžaduje zlepšenie |
| --- | --- | --- | --- |
| Reprodukovateľná analýza | Notebook sa spustí z tohto adresára; kontroluje 200 riadkov, dátumy, chýbajúce hodnoty a jednotky a zaznamenáva všetky použité filtre. | Kód sa spustí a obsahuje základné súhrny. | Výsledky sa nedajú reprodukovať alebo použité filtre nie sú vysvetlené. |
| Porovnania | Porovnáva január a júl pomocou súhrnných štatistík a označeného grafu; rozlišuje medzi výškou prepitného a percentom prepitného a výslovne rieši jazdy s nulovým cestovným. | Vytvára označené porovnanie s jedným vhodným súhrnom. | Porovnáva neporovnateľné veličiny alebo neuvádza jasne jednotky. |
| Skreslenie a mätúce faktory | Opisuje typ platby (prepitné v hotovosti sa nezaznamenáva), cestovné/dĺžky jázd a malú nereprezentatívnu vzorku. | Vysvetľuje aspoň jeden relevantný skresľujúci faktor alebo obmedzenie vzorkovania. | Považuje koreláciu za dôkaz, že ročné obdobie spôsobuje dávanie prepitného. |
| Odpoveď | Odpovedá na všetky tri otázky a uvádza dôkazy aj mieru neistoty; prijateľná je aj odpoveď „nedostatok dôkazov“. | Odpovedá na otázky a uvádza určité dôkazy. | Vynucuje záver v prospech zimy/leta bez opory v dôkazoch. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->