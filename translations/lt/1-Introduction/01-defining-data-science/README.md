# Duomenų mokslo apibrėžimas

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Duomenų mokslo apibrėžimas – _Sketchnote: [@nitya](https://twitter.com/nitya)_               |

---

[![Vaizdo įrašas apie duomenų mokslo apibrėžimą](../../../../translated_images/lt/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Kas yra duomenys?
Kasdieniame gyvenime mus nuolat supa duomenys. Šiuo metu skaitomas tekstas yra duomenys.  Draugų telefonų numerių sąrašas jūsų išmaniajame telefone yra duomenys, kaip ir laikrodyje rodomas dabartinis laikas. Žmonės natūraliai naudojasi duomenimis skaičiuodami turimus pinigus ar rašydami laiškus draugams.

Tačiau atsiradus kompiuteriams duomenys tapo daug svarbesni.  Pagrindinė kompiuterių paskirtis – atlikti skaičiavimus, tačiau jiems reikia duomenų, su kuriais galėtų dirbti.  Todėl turime suprasti, kaip kompiuteriai saugo ir apdoroja duomenis.

Atsiradus internetui, kompiuterių kaip duomenis tvarkančių įrenginių vaidmuo išaugo.  Pagalvojus, dabar kompiuterius vis dažniau naudojame duomenims apdoroti ir bendrauti, o ne tikriems skaičiavimams atlikti. Kai rašome draugui el. laišką arba ieškome informacijos internete, iš esmės kuriame, saugome, perduodame ir apdorojame duomenis.
> Ar prisimenate, kada paskutinį kartą naudojote kompiuterius, kad iš tikrųjų ką nors apskaičiuotumėte?

## Kas yra duomenų mokslas?

[Vikipedijoje](https://en.wikipedia.org/wiki/Data_science) **duomenų mokslas** apibrėžiamas kaip *mokslo sritis, kurioje moksliniais metodais iš struktūrizuotų ir nestruktūrizuotų duomenų išgaunamos žinios ir įžvalgos, o žinios ir pritaikomos įžvalgos iš duomenų taikomos įvairiose taikymo srityse*.

Šiame apibrėžime išskiriami šie svarbūs duomenų mokslo aspektai:

* Pagrindinis duomenų mokslo tikslas – **išgauti žinias** iš duomenų, kitaip tariant, **suprasti** duomenis, rasti paslėptus ryšius ir sukurti **modelį**.
* Duomenų mokslas naudoja **mokslinius metodus**, pavyzdžiui, tikimybių teoriją ir statistiką.  Tiesą sakant, kai pirmą kartą buvo pavartotas terminas *duomenų mokslas*, kai kurie teigė, kad tai tik naujas, madingas statistikos pavadinimas.  Šiais laikais tapo aišku, kad ši sritis yra daug platesnė.
* Įgytas žinias reikėtų pritaikyti ir gauti **pritaikomas įžvalgas**, t. y. praktines įžvalgas, kurias galima panaudoti realiose verslo situacijose.
* Turėtume gebėti dirbti tiek su **struktūrizuotais**, tiek su **nestruktūrizuotais** duomenimis.  Vėliau kurse dar aptarsime skirtingus duomenų tipus.
* **Taikymo sritis** yra svarbi sąvoka, o duomenų mokslininkams dažnai reikia bent tam tikros patirties konkrečioje probleminėje srityje, pavyzdžiui, finansų, medicinos, rinkodaros ir kt.

> Kitas svarbus duomenų mokslo aspektas – nagrinėti, kaip duomenis galima rinkti, saugoti ir apdoroti kompiuteriais.  Statistika suteikia matematinius pagrindus, o duomenų mokslas taiko matematines sąvokas, kad iš duomenų būtų galima gauti įžvalgų.

Vienas iš būdų (priskiriamų [Jimui Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) pažvelgti į duomenų mokslą – laikyti jį atskira mokslo paradigma:
* **Empirinis**, kai daugiausia remiamės stebėjimais ir eksperimentų rezultatais
* **Teorinis**, kai naujos sąvokos kyla iš esamų mokslinių žinių
* **Skaičiuojamasis**, kai naujus principus atrandame remdamiesi skaičiavimo eksperimentais
* **Duomenimis grindžiamas**, pagrįstas duomenų ryšių ir dėsningumų atradimu  

## Kitos susijusios sritys

Kadangi duomenys yra visur, pats duomenų mokslas taip pat yra plati sritis, apimanti daugelį kitų disciplinų.

<dl>
<dt>Duomenų bazės</dt>
<dd>
Svarbu apsvarstyti, <b>kaip saugoti</b> duomenis, t. y. kaip juos struktūrizuoti, kad būtų galima greičiau apdoroti.  Yra įvairių tipų duomenų bazių, kuriose saugomi struktūrizuoti ir nestruktūrizuoti duomenys; jas <a href="../../2-Working-With-Data/README.md">aptarsime šiame kurse</a>.
</dd>
<dt>Didieji duomenys</dt>
<dd>
Dažnai reikia saugoti ir apdoroti labai didelius gana paprastos struktūros duomenų kiekius.  Tokiems duomenims paskirstytai saugoti kompiuterių klasteryje ir veiksmingai apdoroti naudojami specialūs metodai ir įrankiai.
</dd>
<dt>Mašininis mokymasis</dt>
<dd>
Vienas iš būdų suprasti duomenis – <b>sukurti modelį</b>, galintį numatyti norimą rezultatą.  Modelių kūrimas iš duomenų vadinamas <b>mašininiu mokymusi</b>. Jei norite sužinoti daugiau, peržiūrėkite mūsų <a href="https://aka.ms/ml-beginners">Mašininio mokymosi pradedantiesiems</a> mokymo programą.
</dd>
<dt>Dirbtinis intelektas</dt>
<dd>
Dirbtinis intelektas (DI) taip pat remiasi duomenimis ir apima sudėtingų modelių, imituojančių žmogaus mąstymo procesus, kūrimą.  Mašininis mokymasis yra viena iš DI sričių. DI metodai dažnai leidžia nestruktūrizuotus duomenis (pvz., natūraliąją kalbą) paversti struktūrizuotomis įžvalgomis.
</dd>
<dt>Vizualizavimas</dt>
<dd>
Žmogui suprasti didžiulius duomenų kiekius sunku, bet sukūrę naudingas vizualizacijas galime geriau juos suprasti ir padaryti išvadas. Todėl svarbu išmanyti įvairius informacijos vizualizavimo būdus – tai aptarsime mūsų kurso <a href="../../3-Data-Visualization/README.md">3 skyriuje</a>. Susijusios sritys taip pat apima <b>infografiką</b> ir apskritai <b>žmogaus ir kompiuterio sąveiką</b>.
</dd>
</dl>

## Duomenų tipai

Kaip jau minėjome, duomenys yra visur.  Tereikia juos tinkamai užfiksuoti!  Naudinga skirti **struktūrizuotus** ir **nestruktūrizuotus** duomenis. Pirmieji paprastai pateikiami kokia nors gerai struktūrizuota forma, dažnai kaip lentelė arba lentelių rinkinys, o antrieji tėra failų rinkinys.  Kartais kalbame ir apie **pusiau struktūrizuotus** duomenis, kurie turi tam tikrą struktūrą, tačiau ji gali labai skirtis.

| Struktūrizuoti                                                                   | Pusiau struktūrizuoti                                                                        | Nestruktūrizuoti                         |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Žmonių sąrašas su jų telefono numeriais                                      | Vikipedijos puslapiai su nuorodomis                                                            | „Encyclopedia Britannica“ tekstas       |
| Temperatūra visuose pastato kambariuose kas minutę per pastaruosius 20 metų | Mokslinių straipsnių rinkinys JSON formatu su autoriais, publikavimo data ir santrauka         | Įmonės dokumentų failų saugykla         |
| Visų į pastatą įeinančių žmonių amžiaus ir lyties duomenys                   | Interneto puslapiai                                                                            | Neapdorotas stebėjimo kameros vaizdo įrašas |

## Kur gauti duomenų

Galimų duomenų šaltinių yra daug, todėl visų išvardyti neįmanoma! Tačiau paminėkime kelias įprastas vietas, kuriose galite gauti duomenų:

* **Struktūrizuoti**
  - **Daiktų internetas** (IoT), įskaitant duomenis iš įvairių jutiklių, pavyzdžiui, temperatūros ar slėgio jutiklių, suteikia daug naudingų duomenų.  Pavyzdžiui, jei biurų pastate įrengti IoT jutikliai, galime automatiškai valdyti šildymą ir apšvietimą, kad sumažintume išlaidas.
  - **Apklausos**, kurias prašome užpildyti naudotojų po pirkimo arba apsilankius svetainėje.
  - **Elgsenos analizė** gali, pavyzdžiui, padėti suprasti, kiek giliai naudotojas naršo svetainėje ir kokia yra įprasta išėjimo iš svetainės priežastis.
* **Nestruktūrizuoti**
  - **Tekstai** gali būti gausus įžvalgų šaltinis, pavyzdžiui, bendras **nuotaikos įvertis** arba iš jų išgauti raktažodžiai ir semantinė reikšmė.
  - **Vaizdai** arba **vaizdo įrašai**. Stebėjimo kameros vaizdo įrašą galima naudoti eismo intensyvumui kelyje įvertinti ir žmonėms įspėti apie galimas spūstis.
  - Žiniatinklio serverio **žurnalai** gali padėti suprasti, kurie mūsų svetainės puslapiai lankomi dažniausiai ir kiek laiko juose praleidžiama.
* Pusiau struktūrizuoti
  - **Socialinių tinklų** grafai gali būti puikus informacijos apie naudotojų asmenybes ir galimą informacijos sklaidos veiksmingumą šaltinis.
  - Turėdami krūvą vakarėlio nuotraukų, galime pabandyti išgauti **grupės dinamikos** duomenis, sudarydami žmonių, kurie fotografuojasi vieni su kitais, grafą.

Žinodami įvairius galimus duomenų šaltinius, galite apgalvoti skirtingus scenarijus, kuriuose duomenų mokslo metodai padėtų geriau suprasti situaciją ir tobulinti verslo procesus.

## Ką galite daryti su duomenimis

Duomenų moksle daugiausia dėmesio skiriame šiems duomenų kelionės etapams:

<dl>
<dt>1) Duomenų gavimas</dt>
<dd>
Pirmasis žingsnis – surinkti duomenis.  Daugeliu atvejų tai gali būti paprastas procesas, pavyzdžiui, kai duomenys iš žiniatinklio programos patenka į duomenų bazę, tačiau kartais reikia naudoti specialius metodus. Pavyzdžiui, IoT jutiklių duomenų gali būti labai daug, todėl verta naudoti buferizavimo galinius taškus, tokius kaip IoT Hub, kad visi duomenys būtų surinkti prieš tolesnį apdorojimą.
</dd>
<dt>2) Duomenų saugojimas</dt>
<dd>
Duomenų saugojimas gali būti sudėtingas, ypač kai kalbame apie didžiuosius duomenis.  Sprendžiant, kaip saugoti duomenis, verta numatyti, kaip ateityje norėsite jų ieškoti.  Duomenis galima saugoti keliais būdais:
<ul>
<li>Sąryšinėje duomenų bazėje saugomas lentelių rinkinys, o joms užklausti naudojama speciali kalba SQL. Paprastai lentelės grupuojamos į skirtingas grupes, vadinamas schemomis. Dažnai reikia konvertuoti pradinio formato duomenis, kad jie atitiktų schemą.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> duomenų bazė, tokia kaip <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, nenustato duomenims schemų ir leidžia saugoti sudėtingesnius duomenis, pavyzdžiui, hierarchinius JSON dokumentus arba grafus. Tačiau NoSQL duomenų bazės neturi tokių išsamių užklausų galimybių kaip SQL ir negali užtikrinti nuorodų vientisumo, t. y. taisyklių, apibrėžiančių, kaip duomenys išdėstyti lentelėse ir kaip lentelės tarpusavyje susijusios.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Duomenų ežero</a> saugykla naudojama dideliems neapdorotų, nestruktūrizuotų duomenų rinkiniams. Duomenų ežerai dažnai naudojami dirbant su didžiaisiais duomenimis, kai visi duomenys netelpa viename kompiuteryje ir turi būti saugomi bei apdorojami serverių klasteryje. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> yra duomenų formatas, dažnai naudojamas kartu su didžiaisiais duomenimis.</li> 
</ul>
</dd>
<dt>3) Duomenų apdorojimas</dt>
<dd>
Tai įdomiausia duomenų kelionės dalis: duomenys iš pradinio formato paverčiami tokiu, kurį galima naudoti vizualizavimui arba modeliams mokyti.  Dirbant su nestruktūrizuotais duomenimis, pavyzdžiui, tekstu ar vaizdais, gali prireikti DI metodų, kad iš duomenų būtų išskirti <b>požymiai</b> ir jie paversti struktūrizuota forma.
</dd>
<dt>4) Vizualizavimas / žmogaus įžvalgos</dt>
<dd>
Dažnai, norint suprasti duomenis, reikia juos vizualizuoti.  Turėdami įvairių vizualizavimo metodų, galime rasti tinkamą vaizdavimo būdą įžvalgai gauti.  Duomenų mokslininkui dažnai reikia „pažaisti su duomenimis“: daug kartų juos vizualizuoti ir ieškoti ryšių.  Taip pat galime naudoti statistinius metodus hipotezei patikrinti arba koreliacijai tarp skirtingų duomenų rinkinių įrodyti.
</dd>
<dt>5) Nuspėjamojo modelio mokymas</dt>
<dd>
Kadangi galutinis duomenų mokslo tikslas – priimti sprendimus remiantis duomenimis, nuspėjamajam modeliui sukurti galime naudoti <a href="http://github.com/microsoft/ml-for-beginners">mašininio mokymosi</a> metodus.  Tuomet šį modelį galima naudoti prognozėms pagal naujus panašios struktūros duomenų rinkinius.
</dd>
</dl>

Žinoma, atsižvelgiant į konkrečius duomenis, kai kurių etapų gali nebūti (pvz., jei duomenys jau yra duomenų bazėje arba nereikia mokyti modelio), o kai kuriuos gali tekti kartoti kelis kartus (pavyzdžiui, duomenų apdorojimą).

## Skaitmeninimas ir skaitmeninė transformacija

Per pastarąjį dešimtmetį daugelis įmonių pradėjo suprasti duomenų svarbą priimant verslo sprendimus.  Norint taikyti duomenų mokslo principus verslo valdymui, pirmiausia reikia surinkti duomenų, t. y. verslo procesus perkelti į skaitmeninę formą. Tai vadinama **skaitmeninimu**.  Taikant duomenų mokslo metodus šiems duomenims ir jais remiantis priimant sprendimus, galima gerokai padidinti produktyvumą (ar net pakeisti verslo kryptį); tai vadinama **skaitmenine transformacija**.

Panagrinėkime pavyzdį.  Tarkime, turime duomenų mokslo kursą (tokį kaip šis), kurį vedame internetu studentams, ir norime jį patobulinti pasitelkdami duomenų mokslą.  Kaip galėtume tai padaryti?

Galime pradėti klausdami: „Ką galima suskaitmeninti?“  Paprasčiausia būtų matuoti, kiek laiko kiekvienam studentui reikia kiekvienam moduliui užbaigti, ir įvertinti įgytas žinias kiekvieno modulio pabaigoje pateikiant testą su keliais atsakymų variantais.  Apskaičiavę vidutinį visų studentų modulio užbaigimo laiką, galime nustatyti, kurie moduliai kelia daugiausia sunkumų, ir juos supaprastinti.

> Galite teigti, kad toks metodas nėra idealus, nes moduliai gali būti skirtingo ilgio.  Tikriausiai teisingiau būtų laiką padalyti iš modulio ilgio (simbolių skaičiaus) ir palyginti gautas reikšmes.

Pradėję analizuoti testų su keliais atsakymų variantais rezultatus, galime pabandyti nustatyti, kurias sąvokas mokiniams sunku suprasti, ir panaudoti šią informaciją turiniui tobulinti.  Tam turime sukurti testus taip, kad kiekvienas klausimas būtų susietas su tam tikra sąvoka arba žinių bloku.

Jei norime dar labiau apsunkinti užduotį, galime nubraižyti laiką, skirtą kiekvienam moduliui, pagal mokinių amžiaus grupę. Galime pastebėti, kad kai kurių amžiaus grupių mokiniams moduliui užbaigti reikia neproporcingai daug laiko arba kad mokiniai jį meta nebaigę. Tai gali padėti pateikti modulio amžiaus rekomendacijas ir sumažinti žmonių nepasitenkinimą, kylantį dėl neteisingų lūkesčių.

## 🚀 Iššūkis

Šiame iššūkyje bandysime rasti duomenų mokslo sričiai aktualias sąvokas, nagrinėdami tekstus. Atsisiųsime Vikipedijos straipsnį apie duomenų mokslą, apdorosime jo tekstą ir sukursime štai tokį žodžių debesį:

![Duomenų mokslo žodžių debesis](../../../../translated_images/lt/ds_wordcloud.664a7c07dca57de0.webp)

Apsilankykite [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') ir peržiūrėkite kodą. Taip pat galite paleisti kodą ir realiuoju laiku pamatyti, kaip atliekamos visos duomenų transformacijos. 

> Jei nežinote, kaip paleisti kodą „Jupyter Notebook“, peržiūrėkite [šį straipsnį](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Paskaitos pabaigos testas](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Užduotys

* **1 užduotis**: Pakeiskite aukščiau pateiktą kodą, kad rastumėte susijusias **didžiųjų duomenų** ir **mašininio mokymosi** sričių sąvokas
* **2 užduotis**: [Pagalvokite apie duomenų mokslo scenarijus](assignment.md)

## Padėkos

Šią pamoką su ♥️ parengė [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->