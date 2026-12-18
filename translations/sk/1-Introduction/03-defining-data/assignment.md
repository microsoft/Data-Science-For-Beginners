# Klasifikácia súborov údajov

## Pokyny

Podľa pokynov v tomto zadaní určte a klasifikujte údaje tak, aby ste použili po jednom z nasledujúcich typov údajov:

**Typy štruktúry**: Štruktúrované, pološtruktúrované alebo neštruktúrované

**Typy hodnôt**: Kvalitatívne alebo kvantitatívne 

**Typy zdrojov**: Primárne alebo sekundárne

Uveďte, z koho perspektívy vychádzate a ktoré polia klasifikujete. Každú voľbu zdôvodnite jednou vetou; zmiešané polia a obhájiteľné alternatívy sú vítané. Samotná prípona súboru neurčuje odpoveď.

1. Spoločnosť bola odkúpená a teraz má materskú spoločnosť. Dátoví vedci dostali od materskej spoločnosti tabuľkový hárok s telefónnymi číslami zákazníkov. 

Typ štruktúry:

Typ hodnoty: 

Typ zdroja: 

---

2. Inteligentné hodinky zbierali údaje o srdcovej frekvencii osoby, ktorá ich nosila, a nespracované údaje sú vo formáte JSON.

Typ štruktúry:

Typ hodnoty: 

Typ zdroja: 

---

3. Prieskum nálady zamestnancov na pracovisku, uložený v súbore CSV. 

Typ štruktúry:

Typ hodnoty: 

Typ zdroja: 

---

4. Astrofyzici pristupujú k databáze galaxií, ktorú zhromaždila vesmírna sonda. Údaje obsahujú počet planét v každej galaxii.

Typ štruktúry:

Typ hodnoty: 

Typ zdroja: 

---

5. Aplikácia na správu osobných financií využíva API na prepojenie s finančnými účtami používateľa, aby vypočítala jeho čistú hodnotu majetku. Všetky transakcie sa zobrazujú v riadkoch a stĺpcoch a vyzerajú podobne ako tabuľkový hárok.

Typ štruktúry:

Typ hodnoty: 

Typ zdroja: 

## Kritériá hodnotenia

Vynikajúce | Dostatočné | Vyžaduje zlepšenie
--- | --- | -- |
Klasifikuje všetkých päť scenárov, vysvetľuje typy polí a perspektívu skúmajúcej osoby a zdôvodňuje nejednoznačnosti | Uvádza obhájiteľné klasifikácie a zdôvodnenia aspoň pre tri scenáre | Uvádza nepodložené označenia alebo sa venuje menej než trom scenárom |

## Vzorové zdôvodnenie

1. **Telefónne čísla zákazníkov**: štruktúrovaný tabuľkový hárok; kvalitatívne identifikátory; sekundárne údaje pre analytikov, ktorí ich prijali. Aritmetické operácie s telefónnymi číslami nemajú zmysel.
2. **Údaje z hodiniek**: pološtruktúrovaný JSON (alebo štruktúrované, ak je vynútená pevná schéma); kvantitatívna srdcová frekvencia a časové značky; primárne údaje pre osobu, ktorá zbiera merania pre túto štúdiu, sekundárne pre výskumníka, ktorý ich použije znova.
3. **Prieskum nálady zamestnancov**: štruktúrovaný CSV; ordinálne kategórie pri hodnotiacich škálach a kvalitatívny voľný text. Skóre si vyžadujú odôvodnenú analýzu, nie predpoklad rovnakých vzdialeností medzi kategóriami. Primárne údaje pre tím, ktorý prieskum vykonáva; sekundárne pri opätovnom použití.
4. **Databáza galaxií**: štruktúrovaná tabuľka; kvantitatívne počty a kvalitatívne kategórie identifikátorov galaxií; primárne údaje pre štúdiu misie, ktorá ich zhromaždila, sekundárne pre ostatných analytikov. To, či merania skutočne podporujú uvedené počty planét, je samostatná otázka kvality údajov.
5. **Finančná aplikácia**: štruktúrovaná tabuľka transakcií obsahujúca kvantitatívne sumy, kvalitatívne identifikátory účtov a časové údaje. Pri analýze aplikácie sú údaje zvyčajne sekundárne, pretože transakcie zhromaždila banka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->