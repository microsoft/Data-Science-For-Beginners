# Úkol zpracování dat v Pythonu

V tomto úkolu vás požádáme, abyste rozšířili kód, jehož vývoj jsme zahájili v našich výzvách. Úkol se skládá ze dvou částí:

## Modelování šíření COVID-19

 - [ ] Vykreslete čtyřdenní poměr nárůstu hlášených případů z notebooku pro 5–6 zemí ve shodných časových obdobích; označte jej jako zástupný ukazatel, nikoli jako ověřený odhad Rₜ
 - [ ] Zjistěte, jak počet úmrtí a uzdravení koreluje s počtem nakažených případů.
 - [ ] Porovnejte posunuté křivky případů/a úmrtí a proberte zpoždění v hlášení a anomálie. Vysvětlete, proč z agregovaných křivek nelze určit délku onemocnění jednotlivce.
 - [ ] Vypočítejte popisný poměr hlášených úmrtí/k hlášeným případům s výslovným ošetřením nulových/a chybějících hodnot. Vysvětlete, proč nejde o poměr smrtnosti infekce a jak jej ovlivňuje neúplné zachycení případů a následné sledování.

## Analýza článků o COVID-19

- [ ] Vytvořte matici souběžného výskytu různých léků a zjistěte, které léky se často objevují společně (tj. jsou zmíněny ve stejném abstraktu). Kód pro vytvoření matice souběžného výskytu léků a diagnóz můžete upravit.
- [ ] Tuto matici vizualizujte pomocí teplotní mapy.
- [ ] Jako náročnější cíl navíc můžete vizualizovat souběžný výskyt léků pomocí [kruhového diagramu](https://en.wikipedia.org/wiki/Chord_diagram). [Tato knihovna](https://pypi.org/project/chord/) vám může pomoci kruhový diagram vytvořit.
- [ ] Jako další náročnější cíl extrahujte dávkování různých léků (například **400mg** ve výrazu *užívejte 400mg chlorochinu denně*) pomocí regulárních výrazů a vytvořte datový rámec zobrazující různá dávkování jednotlivých léků. **Poznámka**: Zvažte číselné hodnoty, které se v textu nacházejí v blízkosti názvu léku.

## Hodnoticí kritéria

Vynikající | Dostačující | Vyžaduje zlepšení
--- | --- | -- |
Dokončí čtyři úlohy s časovými řadami a matici souběžného výskytu léků v podobě/teplotní mapy, uvede původ vstupních dat a omezení a ověří smysluplné invarianty | Dokončí alespoň čtyři základní úlohy, vytvoří přehledné grafy a uvede některá omezení | Méně než čtyři základní úlohy nebo nepodložené/kauzální závěry o zdravotních jevech na základě těchto dat |

Náročnější cíle jsou volitelné a pro získání plného počtu bodů nejsou nutné. Pracujte s výchozími syntetickými abstrakty nebo s jasně označenou skutečnou verzí CORD-19; syntetické výsledky nikdy nevydávejte za biomedicínská zjištění.

## Kontrolní ověření

U léků/a jejich souběžného výskytu vytvořte binární matici přítomnosti `present = df[medications].gt(0).to_numpy(dtype=int)` a vypočítejte `present.T @ present`. Výsledná matice má rozměr 11 × 11, je symetrická a nezáporná a její diagonála se rovná počtu abstraktů zmiňujících jednotlivé léky. Opakované zmínky v jednom abstraktu se započítávají pouze jednou.

U COVID-19 se agregovaná hodnota pro každou zemi a/datum musí rovnat součtu hodnot za její provincie. Pokud jsou jmenovatele nulové nebo jsou opravy hlášení záporné, ponechte chybějící hodnoty v oknech poměru růstu jako chybějící. Uveďte skutečná data snímku a odlište historické nahlášené počty od současné situace. Dobré vysvětlení nejistoty je důležitější než vizuálně hladká křivka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->