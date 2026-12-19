# Naplánujte a vyhodnoťte experiment klasifikácie s minimom kódu

## Pokyny

Použite dátovú množinu z lekcie alebo navrhnite licencovanú tabuľkovú dátovú množinu, ktorá neobsahuje súkromné údaje.
Opíšte cieľovú premennú, čas predikcie, zdroj/licenciu, typy stĺpcov a riziká úniku
údajov. Pripravte oddelené tréningové údaje a údaje na záverečné testovanie a zdôvodnite hodnotiacu
metriky a jednoduchý základný model.

Nakonfigurujte (alebo ak nemáte prístup, zdokumentujte) ohraničenú úlohu AutoML v Azure ML Studio:
verzované údaje, minimálne nula a maximálne/jeden tréningový uzol, jeden súbežný pokus a
výslovné časové/limity počtu pokusov. Spustenie v reálnom prostredí si vyžaduje schválený pracovný priestor, roly,
kvótu a rozpočet. Zaznamenajte skutočné ID údajov/modelu/prostredia/a úlohy a metriky iba
ak ste ju spustili; inak označte tieto kroky ako **zablokované**.

Nasadenie spravované cez HTTPS je voliteľné a má samostatný rozpočet. Ak ho vykonáte,
skontrolujte tvar autentifikovanej požiadavky a/odpovede a spracovanie nesprávne formátovaných vstupov, vyhodnoťte
záverečnú kontrolnú množinu bez opätovného ladenia a overte vyčistenie v určenom rozsahu. Vysvetlite, prečo
model nie je klinický nástroj. Netvrďte, že konkrétny algoritmus alebo označenie je
zaručené.

## Hodnotiace kritériá

| Kritérium | Vynikajúce | Dostatočné | Vyžaduje zlepšenie |
| --- | --- | --- | --- |
| Dátová špecifikácia | Uvádza licenciu/a zdroj, kontroluje schému a verzie, vysvetľuje čas predikcie a vylúčenie úniku údajov. | Definuje cieľ a kontroluje väčšinu stĺpcov. | Chýba pôvod údajov alebo zahŕňa budúci/únik cieľovej premennej. |
| Experiment | Reprodukovateľné obmedzené nastavenia, zdôvodnená validácia/kontrolnej množiny a základného modelu; zaznamenáva dôkazy zo spustenia alebo výslovné prekážky. | Opisuje základné nastavenia, ale vynecháva niektoré limity alebo dôkazy. | Používa nekontrolované predvolené nastavenia alebo si vymýšľa úspešné spustenie. |
| Interpretácia | Vysvetľuje metriku, nevyváženosť, neistotu a nekauzálne vysvetlenia. | Uvádza výsledky a jedno obmedzenie. | Považuje víťaza rebríčka za dôkaz bezpečnosti v reálnom svete. |
| Prevádzka | Voliteľné poskytovanie je autorizované; vyčistenie v určenom rozsahu a zostávajúce náklady sú zaznamenané, prípadne je otvorene uvedené, že sú naplánované, ale nevykonané. | Zahŕňa vyčistenie, ale prehliada niektoré zdroje. | Ponecháva spustené zdroje bez vyúčtovania alebo navrhuje rozsiahle odstránenie. |

## Voliteľné ďalšie vzdelávanie

Prečítajte si od Microsoftu [Generatívna AI pre začiatočníkov](https://github.com/microsoft/generative-ai-for-beginners)
a porovnajte generovanie obsahu s predikciou cieľa klasifikácie tabuľkových údajov.
Táto samostatná téma sa tu nehodnotí a nevyžaduje ďalšie nasadenie;
túto úlohu zamerajte na klasické Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->