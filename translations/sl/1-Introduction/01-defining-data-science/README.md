# Opredelitev podatkovne znanosti

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Opredelitev podatkovne znanosti – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_               |

---

[![Videoposnetek o opredelitvi podatkovne znanosti](../../../../translated_images/sl/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Kaj so podatki?

V vsakdanjem življenju smo nenehno obdani s podatki. Besedilo, ki ga trenutno berete, je podatek. Seznam telefonskih številk vaših prijateljev v pametnem telefonu je podatek, prav tako pa je podatek tudi trenutni čas, prikazan na vaši uri. Ljudje s podatki naravno ravnamo tako, da preštevamo denar, ki ga imamo, ali pišemo pisma prijateljem.

Vendar so podatki postali veliko pomembnejši z nastankom računalnikov. Glavna naloga računalnikov je izvajanje izračunov, za to pa potrebujejo podatke. Zato moramo razumeti, kako računalniki shranjujejo in obdelujejo podatke.

Z razmahom interneta se je povečala vloga računalnikov kot naprav za ravnanje s podatki. Če dobro pomislite, računalnike zdaj vse pogosteje uporabljamo za obdelavo podatkov in komunikacijo, ne pa za dejansko računanje. Ko prijatelju pošljemo e-pošto ali na internetu poiščemo informacije, podatke v bistvu ustvarjamo, shranjujemo, prenašamo in obdelujemo.
> Se spomnite, kdaj ste nazadnje uporabili računalnik za dejanski izračun? 

## Kaj je podatkovna znanost?

Na [Wikipediji](https://en.wikipedia.org/wiki/Data_science), **podatkovna znanost** je opredeljena kot *znanstveno področje, ki uporablja znanstvene metode za pridobivanje znanja in spoznanj iz strukturiranih in nestrukturiranih podatkov ter za uporabo znanja in uporabnih spoznanj iz podatkov na številnih področjih uporabe*. 

Ta opredelitev poudarja naslednje pomembne vidike podatkovne znanosti:

* Glavni cilj podatkovne znanosti je **pridobiti znanje** iz podatkov, z drugimi besedami – **razumeti** podatke, odkriti skrite povezave in zgraditi **model**.
* Podatkovna znanost uporablja **znanstvene metode**, kot sta verjetnost in statistika. Ko se je pravzaprav prvič pojavil izraz *podatkovna znanost* so nekateri trdili, da gre zgolj za novo, privlačnejše ime za statistiko. Danes je jasno, da je to področje veliko širše.    
* Pridobljeno znanje je treba uporabiti za oblikovanje **uporabnih spoznanj**, torej praktičnih spoznanj, ki jih lahko uporabite v resničnih poslovnih okoliščinah.
* Obdelovati moramo tako **strukturirane** kot tudi **nestrukturirane** podatke. O različnih vrstah podatkov bomo več govorili pozneje v tem tečaju.
* **Področje uporabe** je pomemben pojem, podatkovni znanstveniki pa pogosto potrebujejo vsaj nekaj strokovnega znanja s področja obravnavanega problema, na primer s področja financ, medicine, trženja itd.

> Drug pomemben vidik podatkovne znanosti je preučevanje načinov zbiranja, shranjevanja in obdelave podatkov z računalniki. Statistika nam daje matematične temelje, podatkovna znanost pa matematične koncepte uporablja za pridobivanje spoznanj iz podatkov.

Eden od načinov (za katerega je zaslužen [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) je obravnavati podatkovno znanost kot ločeno paradigmo znanosti:

* **Empirična**, pri kateri se zanašamo predvsem na opazovanja in rezultate poskusov
* **Teoretična**, pri kateri novi koncepti izhajajo iz obstoječega znanstvenega znanja
* **Računska**, pri kateri na podlagi računskih poskusov odkrivamo nova načela
* **Podatkovno vodena**, ki temelji na odkrivanju povezav in vzorcev v podatkih  

## Druga sorodna področja

Ker so podatki vseprisotni, je tudi podatkovna znanost široko področje, ki se prepleta s številnimi drugimi disciplinami.

<dl>
<dt>Podatkovne zbirke</dt>
<dd>
Ključno vprašanje je <b>kako shraniti</b> podatke, tj. kako jih strukturirati, da omogočimo hitrejšo obdelavo. Obstajajo različne vrste podatkovnih zbirk za shranjevanje strukturiranih in nestrukturiranih podatkov, ki <a href="../../2-Working-With-Data/README.md">jih bomo obravnavali v našem tečaju</a>.
</dd>
<dt>Veliki podatki</dt>
<dd>
Pogosto moramo shraniti in obdelati zelo velike količine podatkov z razmeroma preprosto strukturo. Za shranjevanje takih podatkov na porazdeljen način v računalniški gruči in njihovo učinkovito obdelavo obstajajo posebni pristopi in orodja.
</dd>
<dt>Strojno učenje</dt>
<dd>
Eden od načinov za razumevanje podatkov je, da <b>zgradimo model</b> ki bo lahko napovedal želeni rezultat. Razvijanje modelov iz podatkov se imenuje <b>strojno učenje</b>. Več o tem lahko izveste v našem učnem načrtu <a href="https://aka.ms/ml-beginners">Strojno učenje za začetnike</a> .
</dd>
<dt>Umetna inteligenca</dt>
<dd>
Umetna inteligenca (AI) razvija sisteme, ki opravljajo naloge, kot so sklepanje, zaznavanje in obdelava jezika. Nekateri pristopi uporabljajo naučene modele, drugi pa izrecna pravila. Strojno učenje je eno od področij umetne inteligence. Ti sistemi lahko pomagajo izluščiti strukturirane informacije iz besedila ali slik, vendar njihove napovedi ne dokazujejo razumevanja, podobnega človeškemu.
</dd>
<dt>Vizualizacija</dt>
<dd>
Ogromne količine podatkov so človeku nerazumljive, ko pa na podlagi teh podatkov ustvarimo uporabne vizualizacije, jih lažje razumemo in lahko iz njih izpeljemo določene sklepe. Zato je pomembno poznati številne načine vizualizacije informacij – nekatere bomo obravnavali v <a href="../../3-Data-Visualization/README.md">3. poglavju</a> našega tečaja. Sorodna področja vključujejo tudi <b>infografiko</b>, in <b>interakcijo med človekom in računalnikom</b> na splošno. 
</dd>
</dl>

## Vrste podatkov

Kot smo že omenili, so podatki povsod. Koristno je razlikovati med **strukturiranimi** in **nestrukturiranimi** predstavitvami. Strukturirani podatki sledijo določeni shemi, pogosto v obliki tabele ali zbirke tabel. Nestrukturirana vsebina, kot sta proza ali slika, ne sledi neposredno tabelarni shemi. **Polstrukturirani** podatki uporabljajo značilnosti, kot so poimenovana polja ali oznake, ne da bi bili nujno del ene same fiksne tabelarične postavitve. Datoteka lahko vsebuje katero koli od teh predstavitev.

| Strukturirani                                                                   | Polstrukturirani                                                                                | Nestrukturirani                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Seznam oseb z njihovimi telefonskimi številkami                                      | Strani Wikipedije s povezavami                                                                     | Besedilo Encyclopaedia Britannica        |
| Temperatura v vseh prostorih stavbe vsako minuto v zadnjih 20 letih | Zbirka znanstvenih člankov v formatu JSON z avtorji, datumom objave in povzetkom | Mapa v skupni rabi s poslovnimi dokumenti     |
| Število obiskovalcev, ki vstopijo v stavbo, po urah                              | Spletne strani                                                                                 | Slike, uporabljene z dovoljenjem             |

## Kje pridobiti podatke

Možnih virov podatkov je veliko in vseh ne bo mogoče našteti! Vseeno omenimo nekaj običajnih virov, kjer lahko pridobite podatke:

* **Strukturirani**
  - **Internet stvari** (IoT), vključno s podatki različnih senzorjev, kot so temperaturni ali tlačni senzorji, zagotavlja veliko uporabnih podatkov. Na primer, če je poslovna stavba opremljena s senzorji IoT, lahko samodejno upravljamo ogrevanje in razsvetljavo, da zmanjšamo stroške. 
  - **Ankete** ki jih uporabnike prosimo, naj izpolnijo po nakupu ali obisku spletnega mesta.
  - **Analiza vedenja** lahko na primer pomaga razumeti, kako poglobljeno uporabnik brska po spletnem mestu in kateri je najpogostejši razlog za njegov odhod.
* **Nestrukturirani**
  - **Besedila** so lahko bogat vir vpogledov, kot je na primer splošna **ocena sentimenta**, ali pridobivanje ključnih besed in semantičnega pomena.
  - **Slike** ali **videoposnetki**. Videoposnetek nadzorne kamere lahko uporabimo za oceno prometa na cesti in obveščanje ljudi o morebitnih zastojih.
* **Polstrukturirani**
  - Za spletni strežnik značilni **dnevniki**, kot so zapisi JSON, lahko pomagajo prešteti zahteve za različne strani. Samo časovni žig zahteve nam ne pove, koliko časa je nekdo bral stran.
  - **Zapisi družbenih omrežij** lahko opisujejo povezave in interakcije. Ne dokazujejo osebnosti ali namenov posameznika. Osebne podatke zbirajte in analizirajte le z ustreznim namenom in dovoljenjem.

Če poznate različne možne vire podatkov, lahko razmislite o različnih primerih, v katerih bi lahko s tehnikami podatkovne znanosti bolje razumeli okoliščine in izboljšali poslovne procese. 

## Kaj lahko počnemo s podatki

V podatkovni znanosti se osredotočamo na naslednje korake na poti podatkov:

<dl>
<dt>1) Pridobivanje podatkov</dt>
<dd>
Prvi korak je zbiranje podatkov. V mnogih primerih je to lahko preprost postopek, na primer ko podatki iz spletne aplikacije prihajajo v zbirko podatkov, včasih pa moramo uporabiti posebne tehnike. Podatki iz senzorjev IoT so lahko na primer preobsežni, zato je dobro uporabiti vmesne končne točke, kot je IoT Hub, da zberemo vse podatke pred nadaljnjo obdelavo.
</dd>
<dt>2) Shranjevanje podatkov</dt>
<dd>
Shranjevanje podatkov je lahko zahtevno, zlasti kadar gre za velike količine podatkov. Pri odločanju o tem, kako shraniti podatke, je smiselno predvideti, kako jih boste želeli poizvedovati v prihodnosti. Podatke lahko shranjujemo na več načinov:
<ul>
<li>Relacijska zbirka podatkov shranjuje zbirko tabel in za poizvedovanje po njih uporablja poseben jezik, imenovan SQL. Tabele so običajno razporejene v različne skupine, imenovane sheme. V mnogih primerih moramo podatke pretvoriti iz izvirne oblike, da ustrezajo shemi.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> sistemi lahko shranjujejo dokumente, pare ključ-vrednost, grafe ali druge modele. Azure Cosmos DB for NoSQL na primer shranjuje dokumente JSON in podpira poizvedbe, podobne SQL. Preverjanje sheme, združevanje tabel in omejitve relacij se razlikujejo glede na izdelek; prilagodljiva shema ne odpravi potrebe po preverjanju podatkov.</li>
<li>Podatkovno <a href="https://en.wikipedia.org/wiki/Data_lake">jezero</a> lahko vsebuje strukturirane, polstrukturirane in nestrukturirane podatke v izvirni ali obdelani obliki. Za obsežne zbirke je morda potrebna porazdeljena obdelava. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, na primer, je stolpično usmerjena oblika za strukturirane tabelarične podatke, ki se pogosto shranjujejo v podatkovnem jezeru.</li>
</ul>
</dd>
<dt>3) Obdelava podatkov</dt>
<dd>
To je najzanimivejši del podatkovnega potovanja, ki vključuje pretvorbo podatkov iz izvirne oblike v obliko, primerno za vizualizacijo/učenje modelov. Pri delu z nestrukturiranimi podatki, kot so besedilo ali slike, bomo morda morali uporabiti tehnike umetne inteligence za pridobivanje <b>značilk</b> iz podatkov in njihovo pretvorbo v strukturirano obliko.
</dd>
<dt>4) Vizualizacija / Človeška spoznanja</dt>
<dd>
Za razumevanje podatkov jih moramo pogosto vizualizirati. Različne vizualizacije lahko razkrijejo vzorce, vrzeli ali presenetljive vrednosti. Statistične tehnike pomagajo preverjati hipoteze in kvantificirati povezanosti, vendar opažena korelacija ne dokazuje vzročnosti.
</dd>
<dt>5) Učenje napovednega modela</dt>
<dd>
Ker je končni cilj podatkovne znanosti sprejemanje odločitev na podlagi podatkov, bomo morda želeli uporabiti tehnike <a href="http://github.com/microsoft/ml-for-beginners">strojnega učenja</a> za izdelavo napovednega modela. Nato lahko z njim napovedujemo na podlagi novih naborov podatkov s podobnimi strukturami.
</dd>
</dl>

Seveda so lahko glede na konkretne podatke nekateri koraki izpuščeni (npr. kadar podatke že imamo v podatkovni zbirki ali kadar nam ni treba učiti modela), nekateri koraki pa se lahko večkrat ponovijo (na primer obdelava podatkov).

## Digitalizacija in digitalna preobrazba

V zadnjem desetletju so mnoga podjetja začela razumeti pomen podatkov pri sprejemanju poslovnih odločitev. Za uporabo načel podatkovne znanosti pri vodenju podjetja je treba najprej zbrati nekaj podatkov, torej poslovne procese pretvoriti v digitalno obliko. Temu pravimo **digitalizacija**.  Uporaba tehnik podatkovne znanosti na teh podatkih za usmerjanje odločitev lahko privede do znatnega povečanja produktivnosti (ali celo preusmeritve poslovanja), kar imenujemo **digitalna preobrazba**.

Oglejmo si primer. Predpostavimo, da imamo tečaj podatkovne znanosti (podoben temu) ki ga izvajamo prek spleta za študente in ga želimo izboljšati s pomočjo podatkovne znanosti. Kako bi se tega lotili?

Začnemo lahko z vprašanjem: »Kaj lahko digitaliziramo?« Najpreprosteje bi bilo meriti čas, ki ga vsak študent potrebuje za dokončanje posameznega modula, in pridobljeno znanje oceniti s kvizom z več možnimi odgovori na koncu vsakega modula. Če izračunamo povprečni čas reševanja za vse študente, lahko ugotovimo, kateri moduli jim povzročajo največ težav, in jih poskusimo poenostaviti.

> Lahko bi trdili, da ta pristop ni idealen, saj so moduli lahko različno dolgi. Verjetno bi bilo pravičneje čas deliti z dolžino modula (izraženo s številom znakov)in namesto tega primerjati te vrednosti.

Ko začnemo analizirati rezultate testov z vprašanji izbirnega tipa, lahko poskusimo ugotoviti, katere koncepte učenci težko razumejo, in te informacije uporabimo za izboljšanje vsebine. Da bi to dosegli, moramo teste zasnovati tako, da se vsako vprašanje nanaša na določen koncept ali sklop znanja.

Prav tako bi lahko primerjali vzorce dokončanja glede na učne pogoje, kot sta vrsta naprave ali dostop do mirnega prostora za učenje, kadar je te podatke mogoče ustrezno zbrati. Sam čas dokončanja ne meri sposobnosti: nanj lahko vplivajo predhodne izkušnje, dostopnost, prekinitve in povezljivost. Meritve združite s prostovoljnimi povratnimi informacijami učečih se, preden spremenite tečaj, namesto da učeče se izključujete na podlagi starosti ali druge demografske kategorije.

## Učni cilji in predpogoji

Opisali boste proces podatkovne znanosti, razlikovali med opažanjem in utemeljenim sklepom ter sledili besedilnemu primeru od pridobivanja do vizualizacije. Predhodno znanje statistike ni potrebno; osnovno znanje Pythona je koristno za izbirni zvezek. Uporabite glavni [namestitveni vodnik](../../INSTALLATION.md).

Pred zbiranjem podatkov določite namen, dovoljenja in obdobje hrambe. Uporabna analiza se lahko konča z jasno vizualizacijo ali odločitvijo; učenje napovednega modela ni vedno potrebno.

## 🚀 Izziv

### Nastavitev in pričakovani rezultat

Sledite glavnemu [vodniku za namestitev](../../INSTALLATION.md) in namestite njegove odvisnosti, preden izberete jedro svojega zvezka. Vsak zvezek zaženite iz njegovega imenika. Dostop do Wikipedije v živo je privzeto zahtevan; v zvezku je pojasnjeno, kako zagotoviti shranjeni članek HTML z `WIKIPEDIA_HTML` ko nimate povezave. Nedostopen članek pomeni blokiran korak pridobivanja, ne pa uspešne analize brez podatkov.

Beležnica ustvari neprazno besedilo članka, ocene ključnih besed, stolpčni grafikon in oblak besed v `outputs` (ali `COURSE_OUTPUT_DIR`). Nikoli ne prepiše sledene ilustracije. [referenčna beležnica](solution/notebook.ipynb) analizira strojno učenje; razvrstitve so odvisne od pridobljenega članka. Primerjajte vsaj tri besedne zveze in pojasnite, zakaj ocena ključne besede ni znanstveni sklep.

V tem izzivu bomo s pomočjo besedil poskusili poiskati koncepte, povezane s področjem podatkovne znanosti. Prenesli in obdelali bomo članek Wikipedije o podatkovni znanosti, nato pa ustvarili oblak besed, kot je ta:

![Oblak besed za podatkovno znanost](../../../../translated_images/sl/ds_wordcloud.664a7c07dca57de0.webp)

Obiščite [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') in si oglejte kodo. Kodo lahko tudi zaženete in v realnem času spremljate, kako izvaja vse pretvorbe podatkov.

> Če ne veste, kako zagnati kodo v Jupyter Notebooku, si oglejte [ta članek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Naloge

* **Naloga 1**: Spremenite zgornjo kodo in poiščite povezane koncepte s področij **velikih podatkov** in **strojnega učenja**
* **Naloga 2**: [Razmislite o primerih uporabe podatkovne znanosti](assignment.md)

## Zasluge

To lekcijo je s ♥️ pripravila [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->