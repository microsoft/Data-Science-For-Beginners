# Reprodukovateľný experiment Azure ML SDK v2

## Pokyny

Použite údaje o srdcovom zlyhávaní z lekcie alebo navrhnite inú licencovanú tabuľkovú
klasifikačnú množinu údajov s jednoznačne určeným cieľom a časom predikcie. Nepoužívajte
súkromné záznamy pacientov. Pripravte dátový slovník, zdroj/licenciu/a kontrolný súčet,
tréningovú/a testovaciu množinu a zdôvodnenie vylúčenia úniku údajov.

Spustite lokálne testy/schémy a údajov požiadavky a zostavte úlohu AutoML SDK v2 s
explicitnými verziami údajov, validačnou metrikou a ohraničeným nastavením/času výpočtu.
Vysvetlite, ako by ste výsledky porovnali s jednoduchým základným modelom. Záverečnú testovaciu množinu ponechajte
mimo výberu modelu.

Tréning spustite a vybraný model zaregistrujte iba v schválenom pracovnom priestore, s príslušnými povoleniami, kvótou a rozpočtom.
Zaznamenajte zdrojové/haše rozdelenia, verziu údajov, nadradené
a podradené ID úloh, vyriešenú verziu prostredia, metriku a verziu modelu.
Voliteľné nasadenie spravované služby HTTPS vyžaduje samostatné schválenie rozpočtu, platné
kontroly/požiadaviek a odpovedí a doklad o cielenom vyčistení. Vysvetlite obmedzenia modelu;
netvrďte, že ide o systém klinických predikcií alebo že poskytuje zaručené štítky.

Ak nemáte prístup, odovzdajte lokálne dôkazy a označte každý živý krok ako **zablokovaný**.
Úprimne vypracované offline zadanie môže splniť kritériá hodnotenia; nejde však o cloudové
schválenie. Porovnajte svoju prácu s [referenčným riešením](solution/notebook.ipynb).

## Hodnotiace kritériá

| Kritérium | Vynikajúce | Dostatočné | Vyžaduje zlepšenie |
| --- | --- | --- | --- |
| Údaje a/návrh hodnotenia | Uvádza licenciu a kontrolný súčet; zdôvodňuje príznaky, čas predikcie, rozdelenie, metriku a základný model. | Definuje cieľ a rozdelenie a uvádza niektoré obmedzenia. | Dochádza k úniku cieľovej premennej,/informácií z budúcnosti alebo chýba pôvod údajov. |
| SDK a/reprodukovateľnosť | Používa SDK v2, explicitné verzie a úspešne prechádzajúce offline kontroly/schémy a API; zaznamenáva pôvod v živom prostredí alebo jasne označuje zablokované kroky. | Vytvára platnú úlohu a zaznamenáva väčšinu vstupov. | Používa zastarané API alebo tvrdí, že nevykonané kroky prešli. |
| Interpretácia | Vysvetľuje neistotu, nevyváženosť tried a použitie testovacej množiny bez zaručovania výsledkov. | Uvádza výsledky a ich obmedzenie. | Považuje metriky hodnotenia poradia za dôkaz klinickej platnosti alebo príčinnej súvislosti. |
| Náklady a/prevádzka | Používa tréning s nulovými minútami, ohraničené vyhľadávanie, voliteľné poskytovanie služby a potvrdenie o cielenom vyčistení (alebo výslovný plán vyčistenia nevykonaných zdrojov). | Opisuje výpočtové zdroje a vyčistenie, ale nezohľadňuje zostávajúce náklady. | Nezohľadňuje platené zdroje alebo navrhuje plošné odstránenie. |

## Ďalšie vzdelávanie (voliteľné)

Kurz Microsoftu [Generatívna AI pre začiatočníkov](https://github.com/microsoft/generative-ai-for-beginners)
ponúka samostatnú cestu k tvorbe aplikácií. V rámci nehodnotenej čitateľskej úlohy
porovnajte jeho otázky týkajúce sa hodnotenia s metrikami tejto klasifikačnej úlohy a
vyhradenou testovacou množinou. Nenahrádzajte pracovný postup Azure ML SDK v2 ani nenasadzujte
ďalšie zdroje na účely tohto porovnania.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->