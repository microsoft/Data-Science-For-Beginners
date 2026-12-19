# Zadanie spracovania údajov v Pythone

V tomto zadaní vás požiadame, aby ste rozvinuli kód, ktorého vývoj sme začali v našich výzvach. Zadanie pozostáva z dvoch častí:

## Modelovanie šírenia COVID-19

 - [ ] Vykreslite pomer rastu nahlásených prípadov za štyri dni v notebooku pre 5 až 6 krajín za zodpovedajúce dátumy; označte ho ako zástupný ukazovateľ, nie ako validovaný odhad Rₜ
 - [ ] Pozrite sa, ako počet úmrtí a vyliečení koreluje s počtom nahlásených prípadov infekcie.
 - [ ] Porovnajte posunuté krivky prípadov/a úmrtí a diskutujte o oneskoreniach v nahlasovaní a anomáliách. Vysvetlite, prečo z agregovaných kriviek nemožno určiť trvanie ochorenia jednotlivca.
 - [ ] Vypočítajte opisný pomer nahlásených úmrtí/k nahláseným prípadom s explicitným spracovaním/nulových a chýbajúcich hodnôt. Vysvetlite, prečo nejde o mieru úmrtnosti nakazených a ako ju ovplyvňuje neúplné zachytenie prípadov a ich sledovanie.

## Analýza článkov o COVID-19

- [ ] Vytvorte maticu súbežného výskytu rôznych liekov a zistite, ktoré lieky sa často vyskytujú spoločne (t. j. spomenuté v jednom abstrakte). Kód na vytváranie matice súbežného výskytu liekov môžete upraviť.
- [ ] Vizualizujte túto maticu pomocou teplotnej mapy.
- [ ] Ako rozširujúci cieľ môžete vizualizovať súbežný výskyt liekov pomocou [tetivového diagramu](https://en.wikipedia.org/wiki/Chord_diagram). [Táto knižnica](https://pypi.org/project/chord/) vám môže pomôcť nakresliť tetivový diagram.
- [ ] Ako ďalší rozširujúci cieľ extrahujte dávkovania rôznych liekov (napríklad **400 mg** vo výraze *užívať 400 mg chlorochínu denne*) pomocou regulárnych výrazov a vytvorte dátový rámec, ktorý zobrazuje rôzne dávkovania jednotlivých liekov. **Poznámka**: zvážte číselné hodnoty, ktoré sa v texte nachádzajú v tesnej blízkosti názvu lieku.

## Hodnotiace kritériá

Vynikajúce | Dostatočné | Potrebuje zlepšenie
--- | --- | -- |
Dokončí štyri úlohy s časovými radmi a teplotnú mapu súbežného výskytu liekov/uvedie pôvod a obmedzenia vstupných údajov a overí zmysluplné invarianty | Dokončí aspoň štyri základné úlohy s čitateľnými grafmi a uvedie niektoré obmedzenia | Menej ako štyri základné úlohy alebo medicínske/kauzálne závery nepodložené týmito údajmi |

Rozširujúce ciele sú nepovinné a na získanie plného počtu bodov nie sú potrebné. Pracujte s predvolenými syntetickými abstraktmi alebo s výslovne identifikovanou reálnou verziou CORD-19; syntetické výsledky nikdy neuvádzajte ako biomedicínske zistenia.

## Referenčné kontroly

V prípade liekov/súbežného výskytu vytvorte binárnu maticu prítomnosti `present = df[medications].gt(0).to_numpy(dtype=int)` a vypočítajte `present.T @ present`. Výsledok má rozmer 11 × 11, je symetrický a nezáporný a jeho diagonála sa rovná počtu abstraktov, v ktorých sa spomína každý liek. Opakované zmienky v jednom abstrakte sa počítajú iba raz.

V prípade COVID-19 musí každý agregát za krajinu/a dátum zodpovedať súčtu jej provincií. Ponechajte chýbajúce okná pomeru rastu ako chýbajúce, ak sú menovatele nulové alebo sú opravy hlásení záporné. Uveďte skutočné dátumy snímky údajov a rozlišujte medzi historickými nahlásenými počtami a súčasnými podmienkami. Dobré vysvetlenie neistoty je dôležitejšie než vizuálne hladká krivka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->