# Reprodukovatelný experiment Azure ML SDK v2

## Pokyny

Použijte data o srdečním selhání z lekce nebo navrhněte jinou licencovanou tabulkovou
klasifikační datovou sadu s výslovně určeným cílem a časem predikce. Nepoužívejte
soukromé záznamy pacientů. Připravte datový slovník, zdrojovou/licenci/kontrolní součet,
trénovací/a testovací rozdělení a zdůvodnění vyloučení úniku dat.

Spusťte lokální testy schématu/a datové části požadavku a sestavte úlohu AutoML SDK v2 s
výslovně uvedenými verzemi dat, validační metrikou a omezeným nastavením doby/výpočtu.
Vysvětlete, jak byste výsledky porovnali s jednoduchým výchozím modelem. Konečnou testovací sadu ponechte
mimo výběr modelu.

Trénování spusťte a vybraný model zaregistrujte pouze v případě, že máte schválený pracovní prostor, potřebná oprávnění, kvótu a rozpočet.
Zaznamenejte zdrojové/hashe rozdělení, verzi dat, ID nadřazené
i podřízené úlohy, vyřešenou verzi prostředí, metriku a verzi modelu.
Volitelné nasazení spravované služby HTTPS vyžaduje samostatné schválení rozpočtu a platné
kontroly požadavku/a odpovědi a doklad o cíleném úklidu. Vysvětlete omezení modelu;
netvrďte, že jde o systém klinických predikcí nebo že jsou jeho výsledky zaručené.

Pokud nemáte přístup, odevzdejte místní důkazy a u každého aktivního kroku označte, že je **blokován**.
Poctivé odevzdání vytvořené offline může splnit hodnoticí kritéria; nejde však o přijetí
v cloudu. Porovnejte svou práci s [referenčním řešením](solution/notebook.ipynb).

## Hodnoticí kritéria

| Kritérium | Vynikající | Dostačující | Vyžaduje zlepšení |
| --- | --- | --- | --- |
| Návrh/hodnocení dat | Uvádí licenci a kontrolní součet; zdůvodňuje příznaky, čas predikce, rozdělení, metriku a výchozí model. | Definuje cíl a rozdělení a uvádí některá omezení. | Dochází k úniku cílových hodnot/nebo budoucích informací, případně chybí původ dat. |
| SDK/reprodukovatelnost | Používá SDK v2, výslovně uvedené verze a úspěšné offline kontroly schématu/a API; zaznamenává živou linii původu, případně jasně označuje blokované kroky. | Vytvoří platnou úlohu a zaznamená většinu vstupů. | Používá zastaralá rozhraní API nebo tvrdí, že neprovedené kroky proběhly úspěšně. |
| Interpretace | Vysvětluje nejistotu, nevyváženost tříd a použití vyhrazené testovací sady, aniž by zaručoval výsledky. | Uvádí výsledky i s omezením. | Považuje metriky pořadí za důkaz klinické validity nebo příčinné souvislosti. |
| Náklady/provozu | Používá trénování s nulovým počtem minut, omezené hledání, volitelné poskytování služby a doklad o cíleném úklidu (nebo výslovný plán úklidu, který nebyl proveden). | Popisuje výpočetní prostředky a úklid, ale opomíjí zbytkové náklady. | Nezohledňuje placené prostředky nebo navrhuje jejich hromadné odstranění. |

## Další možnosti vzdělávání

Microsoftův kurz [Generativní AI pro začátečníky](https://github.com/microsoft/generative-ai-for-beginners)
nabízí samostatnou cestu k tvorbě aplikací. Jako nehodnocené čtenářské cvičení
porovnejte jeho otázky týkající se hodnocení s metrikami této klasifikační úlohy a
vyhrazenou testovací sadou. Nenahrazujte tím pracovní postup Azure ML SDK v2 ani nenasazujte
další prostředky pro toto porovnání.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->