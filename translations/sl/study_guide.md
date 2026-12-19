# Učni vodnik: pridobite samozavest pri delu s podatki

Dobrodošli! Ni vam treba poznati celotnega področja podatkovne znanosti, preden
se lotite dela. Začnite z vprašanjem, ki vam je pomembno, obdelajte majhen primer
in na podlagi naučenega zastavite boljše vprašanje.

Ta vodnik vam pomaga pri uporabi [20-lekcijskega učnega načrta](README.md#lessons).
Je spremljevalec lekcij, ne nadomestilo za njihove razlage,
naborov podatkov, kvizov ali nalog. Med učenjem si zapisujte svoje opombe.

## Uvod

Podatkovna znanost uporablja opažanja za raziskovanje vprašanj. Seznam
dnevnih temperatur vam lahko na primer pomaga opisati teden, ne more pa pojasniti vseh
razlogov za spremembo vremena. Naučiti se razlikovati med tem, kar podatki pokažejo, in tem, česar
z njimi ne moremo dokazati, je enako pomembno kot učenje pisanja kode.

Od vprašanj in odgovorne uporabe podatkov boste prešli k pripravi, grafom
in sporočanju. V poznejših lekcijah so predstavljene storitve v oblaku in strojno
učenje, pri katerem se program uči vzorcev iz primerov. Najprej opravite lokalne
dejavnosti; za začetek ne potrebujete računa Azure.

## Učni cilji

Cilj je pojasniti svoje odločitve, ne le ponoviti rezultata. Uporaben
rezultat vključuje vprašanje, uporabljene podatke, opravljene korake in omejitve
vašega sklepa.

S temi cilji preverite svoj napredek. Če vam je kateri še vedno neznan,
se vrnite k ustrezni lekciji in pred nadaljevanjem poskusite z manjšim primerom.

- **Zastavite uporabno vprašanje**: Opredelite, kaj želite izvedeti in ali vam lahko
  razpoložljiva opažanja pomagajo najti odgovor.
- **S podatki ravnajte odgovorno**: Preverite dovoljenja, zasebnost in morebitno pristranskost,
  torej sistematično izkrivljenost podatkov ali njihove razlage.
- **Pripravite in raziščite opažanja**: Poiščite manjkajoče vrednosti, primerjajte skupine in
  izberite izračune, ki ustrezajo vprašanju.
- **Jasno pojasnite rezultat**: Izberite ustrezen graf, navedite njegove enote
  in ne trdite, da povezava dokazuje vzročno-posledično zvezo.
- **Poskrbite, da bo vaše delo ponovljivo**: Zabeležite dovolj informacij, da lahko druga oseba
  z istimi podatki in programsko opremo ponovi vaše korake.

## Osnovno znanje

Začnite z [vodnikom za namestitev](INSTALLATION.md), nato zaženite enega od
[uvodnih primerov](examples/README.md). Ti kratki programi vam omogočajo, da
preverite nastavitev, preden odprete daljši zvezek.

Zvezek združuje razlage in izvedljive celice kode. Njegovo *jedro* je
proces, ki izvaja kodo in si zapomni vrednosti med celicami. Z vnovičnim zagonom
jedra in izvajanjem celic po vrsti lahko odkrijete korake, ki so po naključju
odvisni od prejšnjega poskusa.

- **Osnove Pythona**: Vadite shranjevanje vrednosti, uporabo seznama elementov in klicanje
  funkcije, torej poimenovane operacije, ki lahko sprejmejo vhode in vrnejo
  rezultat. Lekcija 07 nadgradi te zamisli, ne uči pa celotnega Pythona.
- **Ločeno okolje**: Uporabljajte dokumentirano Pythonovo okolje za ta tečaj,
  zbirko paketov, ločeno od vaših drugih projektov. Namesto
  nameščanja poljubno dostopnih različic upoštevajte podprte različice in varnostno opombo
  v vodniku za namestitev.
- **Prostor za vaše delo**: Opombe in kopije vaj hranite ločeno od
  referenčnih rešitev. Pri deljenju razcepljenega repozitorija ne objavljajte poverilnic, zasebnih zapisov ali ustvarjenih
  rezultatov.

## Načrtujte svojo pot

Tečaj predlaga deset tednov z dvema lekcijama na teden. To vzemite kot
pripomoček za načrtovanje, ne kot rok: statistika ali novo programsko orodje si lahko
zasluži dodatno učno uro.

Tabela za vsako stopnjo navaja majhen cilj. Opravite tudi
dejavnosti v sami lekciji; te kratke kontrolne točke ne nadomeščajo njene
naloge ali navodil za ocenjevanje.

| Teden | Lekcije | Uporabna kontrolna točka |
| --- | --- | --- |
| 1 | [01: Opredelitev podatkovne znanosti](1-Introduction/01-defining-data-science/README.md) in [02: Etika](1-Introduction/02-ethics/README.md) | Zapišite vprašanje in določite, na koga bi lahko vplivala uporaba podatkov. |
| 2 | [03: Opredelitev podatkov](1-Introduction/03-defining-data/README.md) in [04: Statistika in verjetnost](1-Introduction/04-stats-and-probability/README.md) | Opišite vrste vrednosti v naboru podatkov in pojasnite eno povzeto vrednost, ne da bi trdili, da gre za vzročno zvezo. |
| 3 | [05: Relacijski podatki](2-Working-With-Data/05-relational-databases/README.md) in [06: Nerelacijski podatki](2-Working-With-Data/06-non-relational/README.md) | Pojasnite, kdaj so za neko vprašanje primerne povezane tabele ali zapisi v obliki dokumentov. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) in [08: Priprava](2-Working-With-Data/08-data-preparation/README.md) | Naložite tabelo, preglejte manjkajoče vrednosti in pojasnite odločitev glede čiščenja podatkov. |
| 5 | [09: Količine](3-Data-Visualization/09-visualization-quantities/README.md) in [10: Porazdelitve](3-Data-Visualization/10-visualization-distributions/README.md) | Primerjajte skupine in prikažite razpršenost meritev. |
| 6 | [11: Deleži](3-Data-Visualization/11-visualization-proportions/README.md) in [12: Povezave](3-Data-Visualization/12-visualization-relationships/README.md) | Označite primerjavo dela s celoto in pojasnite, zakaj korelacija ni dokaz vzročne zveze. |
| 7 | [13: Smiselne vizualizacije](3-Data-Visualization/13-meaningful-visualizations/README.md) in [14: Življenjski cikel podatkovne znanosti](4-Data-Science-Lifecycle/14-Introduction/README.md) | Izberite graf za ciljno občinstvo in zabeležite izvor podatkov. |
| 8 | [15: Analiza](4-Data-Science-Lifecycle/15-analyzing/README.md) in [16: Sporočanje](4-Data-Science-Lifecycle/16-communication/README.md) | Predstavite eno ugotovitev z dokazili in omejitvami. |
| 9 | [17: Koncepti oblaka](5-Data-Science-In-Cloud/17-Introduction/README.md) in [18: Strojno učenje z malo kode](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Pojasnite, kdaj so viri v oblaku koristni, ter navedite potrebna dovoljenja, stroške in opravila za čiščenje. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) in [20: Primeri iz resničnega sveta](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Razlikujte med učenjem (vzorcev) in sklepanjem (uporabo naučenega modela za napovedovanje), nato ocenite trditev iz resničnega sveta. |

Za alternativni jezik za izris grafov je na voljo
[učna pot vizualizacij v R](3-Data-Visualization/R/README.md) , ki zajema lekcije 09–12.
Upoštevajte lastna navodila za nastavitev; delujoče okolje Python ne namesti R.

## Vzpostavite učno rutino

Zdaj imate načrt za učenje. Ponavljajoča se rutina olajša
ugotavljanje, ali je težava posledica nove zamisli, podatkov ali vaše nastavitve.

Pri vsaki lekciji poskusite slediti istemu zaporedju. Kvizi so priložnost, da opazite,
čemu se morate še posvetiti, ne pa razlog za hitenje ali primerjanje svojega tempa
s tempom drugih.

1. **Poskusite kviz pred lekcijo** in si zapišite neznane izraze.
2. **Berite lekcijo po krajših razdelkih**, in vsako novo zamisel razložite s svojimi
   besedami, preden kopirate njeno kodo.
3. **Zaženite primer v dokumentiranem okolju in delovnem imeniku**.
   Delovni imenik je mapa, ki se uporablja za razreševanje relativnih poti do datotek.
4. **Spremenite en vhodni podatek in napovejte rezultat**. Svojo napoved primerjajte z
   dejanskim izidom, nato poskusite rešiti nalogo, preden odprete njeno rešitev.
5. **Opravite kviz po lekciji in zapišite kratek razmislek**: kaj je delovalo,
   kaj vas je presenetilo in k čemu se želite vrniti.

Neizpolnjena celica vaje je včasih namenoma prazna. Upoštevajte navodila
v lekciji in [vodnik za preverjanje](VALIDATION.md) ter tako ločite študentov
TODO od referenčnega primera, ki bi se moral zagnati brez sprememb.

## Vadite preprost izračun

Pred delom z večjim naborom podatkov poskusite izračun, ki ga lahko preverite ročno.
Tri spodnje mase ptic so **izmišljene vadbene vrednosti v gramih,**, ne pa
opažanja iz nabora podatkov o pticah v tečaju ali vzorec resnične populacije.

Vsak primer zaženite v svoji celici Python. Vsak blok vključuje potrebne
vhodne podatke, zato ga lahko zaženete tudi samostojno. Najprej bomo prešteli opažanja,
nato izračunali njihovo povprečje in nazadnje poskrbeli, da bo izračun mogoče znova uporabiti.

### 1. korak: preštejte opažanja

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Oglati oklepaji ustvarijo *seznam,*, urejeno zbirko vrednosti.
`len` prešteje njegove elemente in `print` prikaže rezultat: `3`. Predstavljajte si, da
preverjate število meritev na zapisnem listu, preden jih povzamete.

### 2. korak: izračunajte povprečje

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Aritmetična *sredina* je vsota meritev, deljena z njihovim številom.
V tem primeru je `20 + 35 + 45` enako `100`, rezultat pa je `100 / 3` približno `33.3` gramov.
Lahko si predstavljate tudi, da skupno maso enakomerno porazdelite med tri opažanja.

Program izpiše `Mean mass: 33.3 g`. Znak `f` pred narekovaji
omogoča, da se vrednost znotraj zavitih oklepajev izpiše v besedilu; `:.1f` prikaže eno decimalno
mesto. Zaokroževanje pri prikazu ne spremeni shranjenega izračuna.

### 3. korak: znova uporabite izračun

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definira funkcijo, `masses` pa poimenuje seznam, ki ji je posredovan ob
klicu. `return` vrne izračunano povprečje klicatelju. Rezultat je
še vedno `Mean mass: 33.3 g`, zdaj pa lahko isti postopek znova uporabite z drugim
seznamom številskih meritev v gramih.

`if not masses` preveri, ali je seznam prazen. V tem primeru
`raise ValueError(...)` se izvajanje ustavi z jasnim sporočilom, namesto da bi prišlo do deljenja z nič.
Prazen seznam ne pomeni, da je povprečje enako nič; pomeni, da povprečja ni mogoče izračunati
iz podanih opažanj.

## Vse skupaj

Ta preprost primer sledi enakemu vzorcu kot obsežnejša analiza: zastavite
vprašanje, preglejte opažanja, izvedite ustrezen izračun in pojasnite,
kaj rezultat pomeni. Graf ali naučeni model razširi ta postopek z dodatnimi orodji;
ne odpravi pa potrebe po presoji.

S tem krožnim postopkom povežite razdelke tečaja. Dovoljenja, zasebnost in morebitna
pristranskost so pomembni skozi ves postopek, nepričakovan rezultat pa vas lahko vrne k
prvotnemu vprašanju.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagram uporablja Mermaid, besedilno obliko za diagrame, ki jo podpira GitHub.
Če bralnik prikaže izvorno kodo namesto diagrama, korake preberite takole:
vprašanje, podatki, priprava, analiza, sporočanje in nato novo vprašanje.

## Vodena vaja

Prešteli ste opažanja in izračunali povprečje. Zdaj spremenite vhodne podatke,
da ugotovite, kateri deli rezultata so odvisni od podatkov in kateri od njihovega
vrstnega reda.

Pred vsako spremembo napovejte rezultat, nato znova zaženite tretji primer.
Prvotne vrednosti si zapišite, da boste lahko rezultate primerjali, namesto da bi se
jih poskušali zapomniti.

1. Dodajte `100` na vadbeni seznam. Napovejte, ali se bo povprečje zvišalo ali znižalo.
2. Obnovite prvotne vrednosti in jih prerazporedite kot `[45, 20, 35]`. Napovejte,
   ali se bo povprečje zaradi spremembe vrstnega reda spremenilo.
3. Poskusite `mean_mass([])` po definiciji funkcije. Preberite sporočilo o napaki
   in pojasnite, zakaj bi bilo zavajajoče vrniti ničlo.
4. Napišite dva stavka: v prvem opišite izračunano povprečje, v drugem pa
   pojasnite, zakaj ta izmišljena opažanja ne morejo opisati vseh ptic.

Kot naslednji korak z dejanskimi podatki iz tečaja poskusite
[primere nalaganja in analize](examples/README.md). Preden razlagate vrednost, preverite njihov vir podatkov,
opise stolpcev in merske enote.

## Razlaga rešitve

Ko poskusite rešiti vajo, primerjajte svoje razmišljanje s temi pojasnili.
Nepričakovan rezultat je uporaben dokaz: preverite vhodne vrednosti in
operacijo, preden sklepate, da potrebujete bolj zapleteno metodo.

Ista funkcija obravnava prvi dve spremembi, ker kot
vhod sprejme seznam. Tretja sprememba namenoma preizkusi preverjanje praznega vhoda; ta
napaka je pričakovana in ne pomeni, da je vaša namestitev pokvarjena.

- **Dodajanje večjega opažanja**: Vsota postane `200` , število pa
  postane `4`, zato je povprečje `50.0 g`. Večja vrednost lahko znatno premakne povprečje,
  zato je dobro pregledati tudi porazdelitev.
- **Spreminjanje vrstnega reda**: Vsota in število ostaneta `100` enaka `3`, zato
  prikazano povprečje ostane enako `33.3 g`.
- **Odstranitev vseh opažanj**: Funkcija sproži izjemo `ValueError` z
  `Provide at least one mass in grams.` Pred izračunom povprečja zberite ali podajte veljavna opažanja
  .
- **Pojasnilo omejitve**: Lahko napišete: »Povprečje teh treh vadbenih
  vrednosti je približno 33,3 g. Izmišljene so za to vajo, zato ne
  določajo povprečne mase nobene populacije ptic.«

## Preverjanje znanja

Ustavite se in te zamisli pojasnite brez vpogleda v kodo. Preprosta razlaga
jezikom je dober način za preverjanje, ali vam je izračun
smiseln.

Če odgovora ne znate pojasniti, se vrnite k preprostemu primeru, namesto da bi dodajali
orodja. Svoje razmišljanje lahko primerjate s predlaganimi odgovori spodaj.

1. Zakaj prazen seznam ne sme dati povprečja, enakega nič?
2. Če se dve meritvi ponavadi povečujeta hkrati, ali to dokazuje, da ena povzroča spremembo
   druge?

<details>
<summary>Primerjajte svoje razmišljanje</summary>

Prazen seznam ne vsebuje opažanj. Nič je lahko izmerjeni rezultat,
ni nadomestilo za manjkajoče dokaze.

Ne. Povezava je lahko posledica drugih vplivov, načina, kako so bila opazovanja
izbrana, ali naključja. Za ugotavljanje vzročnosti so potrebni dodatni dokazi in
ustrezna zasnova študije.

</details>

## Praznujte svoj napredek in izberite naslednji korak

Imate načrt učenja, ponovljivo učno rutino in majhen izračun,
ki ga znate razložiti in prilagoditi. Te navade ohranite tudi, ko nabori podatkov postanejo večji:
preglejte vhodne podatke, preverite operacijo in navedite omejitve rezultata.

Preden dodate drugo platformo, nadaljujte z naslednjo lekcijo učnega načrta.
Dejavnosti v oblaku zahtevajo lastna dovoljenja in čiščenje, uspešno
lokalno ali avtomatizirano preverjanje pa ne potrjuje, da je vsaka gostovana storitev
na voljo za vaš račun.

- **Poglobite znanje klasičnega strojnega učenja**: Nadaljujte z
  [Strojno učenje za začetnike](https://github.com/microsoft/ML-For-Beginners)
  če želite več prakse pri izbiri in ocenjevanju modelov.
- **Raziščite širše koncepte umetne inteligence**: Uporabite
  [Umetna inteligenca za začetnike](https://github.com/microsoft/AI-For-Beginners) za preučevanje
  pristopov, ki presegajo ta tečaj podatkovne znanosti.
- **Ločeno raziščite generativno umetno inteligenco**: Uporabite
  [Generativna umetna inteligenca za začetnike](https://github.com/microsoft/generative-ai-for-beginners)
  za sisteme, ki ustvarjajo vsebino. Ta neobvezna razširitev ne nadomešča
  klasične učne poti Azure Machine Learning v tečaju.

Če korak ne deluje, si oglejte [odpravljanje težav](TROUBLESHOOTING.md) in
[podporo](SUPPORT.md), ali vprašajte v
[namenskem kanalu Discord](https://aka.ms/foundry/discord).
Ko prosite za pomoč, navedite lekcijo, ukaz,
različice programske opreme in sporočilo o napaki, vendar odstranite poverilnice in osebne podatke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->