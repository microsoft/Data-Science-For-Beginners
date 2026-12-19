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
Svarbus aspektas yra <b>kaip saugoti</b> duomenis, t. y. kaip juos struktūruoti, kad juos būtų galima apdoroti greičiau. Yra įvairių tipų duomenų bazių, kuriose saugomi struktūruoti ir nestruktūruoti duomenys, kurias <a href="../../2-Working-With-Data/README.md">aptarsime šiame kurse</a>.
</dd>
<dt>Didieji duomenys</dt>
<dd>
Dažnai reikia saugoti ir apdoroti labai didelius gana paprastos struktūros duomenų kiekius. Yra specialių metodų ir įrankių, leidžiančių šiuos duomenis paskirstytai saugoti kompiuterių klasteryje ir efektyviai apdoroti.
</dd>
<dt>Mašininis mokymasis</dt>
<dd>
Vienas iš būdų suprasti duomenis – <b>sukurti modelį</b> kuris galės numatyti norimą rezultatą. Modelių kūrimas pagal duomenis vadinamas <b>mašininiu mokymusi</b>. Galbūt norėsite peržiūrėti mūsų <a href="https://aka.ms/ml-beginners">Mašininio mokymosi pradžiamokslis</a> programą ir sužinoti daugiau.
</dd>
<dt>Dirbtinis intelektas</dt>
<dd>
Dirbtinis intelektas (DI) kuria sistemas, atliekančias tokias užduotis kaip samprotavimas, suvokimas ir kalbos apdorojimas. Kai kuriuose metoduose naudojami išmokti modeliai, kituose – aiškios taisyklės. Mašininis mokymasis yra viena iš DI sričių. Šios sistemos gali padėti iš teksto ar vaizdų išgauti struktūruotą informaciją, tačiau jų prognozės neįrodo, kad jos geba suprasti kaip žmonės.
</dd>
<dt>Vizualizavimas</dt>
<dd>
Žmogui sunku aprėpti milžiniškus duomenų kiekius, tačiau sukūrę naudingas šių duomenų vizualizacijas galime geriau juos suprasti ir padaryti tam tikras išvadas. Todėl svarbu išmanyti daugybę informacijos vizualizavimo būdų – apie tai kalbėsime <a href="../../3-Data-Visualization/README.md">3 skyriuje</a> mūsų kurso. Susijusios sritys taip pat apima <b>infografiką</b>, ir <b>žmogaus ir kompiuterio sąveiką</b> apskritai. 
</dd>
</dl>

## Duomenų tipai

Kaip jau minėjome, duomenų yra visur. Naudinga atskirti **struktūrizuotas** ir **nestruktūrizuotas** pateikimo formas. Struktūrizuoti duomenys atitinka apibrėžtą schemą, dažnai lentelės arba lentelių rinkinio pavidalu. Nestruktūrizuotas turinys, pavyzdžiui, proza ar vaizdas, tiesiogiai neatitinka lentelinės schemos. **Pusiau struktūrizuoti** duomenys pasižymi tokiomis ypatybėmis kaip įvardyti laukai ar žymos, tačiau nebūtinai turi vieną fiksuotą lentelės išdėstymą. Faile gali būti bet kuri iš šių formų.

| Struktūruoti                                                                   | Pusiau struktūruoti                                                                                | Nestruktūruoti                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Žmonių sąrašas su jų telefono numeriais                                      | Vikipedijos puslapiai su nuorodomis                                                                     | Encyclopedia Britannica tekstas        |
| Temperatūra visose pastato patalpose kas minutę per pastaruosius 20 metų | Mokslinių straipsnių rinkinys JSON formatu su autoriais, paskelbimo data ir santrauka | Failų bendrinimo vieta su įmonės dokumentais     |
| Į pastatą įeinančių lankytojų skaičius pagal valandas                              | Interneto puslapiai                                                                                 | Vaizdai, kuriuos naudoti leista             |

## Kur gauti duomenų

Galimų duomenų šaltinių yra daug, todėl visų išvardyti neįmanoma! Tačiau paminėkime kelias įprastas vietas, kuriose galite gauti duomenų:

* **Struktūrizuoti**
  - **Daiktų internetas** (IoT), įskaitant duomenis iš įvairių jutiklių, pavyzdžiui, temperatūros ar slėgio jutiklių, suteikia daug naudingų duomenų. Pavyzdžiui, jei biurų pastate įrengti IoT jutikliai, galime automatiškai valdyti šildymą ir apšvietimą, kad sumažintume išlaidas. 
  - **Apklausos** kurias prašome naudotojų užpildyti po pirkimo arba apsilankius svetainėje.
  - **Elgsenos analizė** gali, pavyzdžiui, padėti suprasti, kiek giliai naudotojas naršo svetainėje ir kokia yra įprasta priežastis, dėl kurios jis ją palieka.
* **Nestruktūrizuoti**
  - **Tekstai** gali būti gausus įžvalgų šaltinis, pavyzdžiui, bendras **sentimento įvertis**, arba raktažodžių ir semantinės reikšmės išskyrimas.
  - **Vaizdai** arba **vaizdo įrašai**. Vaizdo įrašas iš stebėjimo kameros gali būti naudojamas eismo srautui kelyje įvertinti ir žmonėms informuoti apie galimas spūstis.
* **Pusiau struktūrizuoti**
  - Žiniatinklio serverio **žurnalai**, pavyzdžiui, JSON įrašai, gali padėti suskaičiuoti užklausas į skirtingus puslapius. Vien užklausos laiko žyma nepasako, kiek laiko kas nors skaitė puslapį.
  - **Socialinių tinklų įrašai** gali apibūdinti ryšius ir sąveikas. Jie nenustato žmogaus asmenybės ar ketinimų. Asmens duomenis rinkite ir analizuokite tik turėdami tinkamą tikslą ir leidimą.

Žinodami įvairius galimus duomenų šaltinius, galite apgalvoti skirtingus scenarijus, kuriuose duomenų mokslo metodai padėtų geriau suprasti situaciją ir tobulinti verslo procesus.

## Ką galite daryti su duomenimis

Duomenų moksle daugiausia dėmesio skiriame šiems duomenų kelionės etapams:

<dl>
<dt>1) Duomenų rinkimas</dt>
<dd>
Pirmasis žingsnis – surinkti duomenis. Nors daugeliu atvejų tai gali būti paprastas procesas, pavyzdžiui, kai duomenys iš žiniatinklio programos patenka į duomenų bazę, kartais reikia taikyti specialius metodus. Pavyzdžiui, daiktų interneto jutiklių duomenų gali būti labai daug, todėl pravartu naudoti buferizuojančius galinius įrenginius, tokius kaip IoT Hub, kad būtų surinkti visi duomenys prieš juos toliau apdorojant.
</dd>
<dt>2) Duomenų saugojimas</dt>
<dd>
Duomenų saugojimas gali kelti sunkumų, ypač jei kalbame apie didžiuosius duomenis. Sprendžiant, kaip saugoti duomenis, verta iš anksto numatyti, kaip norėsite juos užklausti ateityje. Duomenis galima saugoti keliais būdais:
<ul>
<li>Reliacinė duomenų bazė saugo lentelių rinkinį ir naudoja specialią kalbą SQL šioms lentelėms užklausti. Paprastai lentelės grupuojamos į skirtingas grupes, vadinamas schemomis. Daugeliu atvejų duomenis reikia konvertuoti iš pradinės formos, kad jie atitiktų schemą.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> sistemos gali saugoti dokumentus, rakto ir reikšmės poras, grafus ar kitus modelius. Pavyzdžiui, Azure Cosmos DB for NoSQL saugo JSON dokumentus ir palaiko į SQL panašias užklausas. Schemos tikrinimas, jungtys ir sąryšių apribojimai skiriasi priklausomai nuo produkto; lanksti schema nepanaikina poreikio tikrinti duomenis.</li>
<li>Vienas <a href="https://en.wikipedia.org/wiki/Data_lake">duomenų ežeras</a> gali saugoti struktūrizuotus, pusiau struktūrizuotus ir nestruktūrizuotus duomenis pradiniu arba apdorotu pavidalu. Didelėms duomenų sankaupoms gali prireikti paskirstytojo apdorojimo. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, pavyzdžiui, yra stulpelinis struktūrizuotų lentelinių duomenų formatas, dažnai saugomas duomenų ežere.</li>
</ul>
</dd>
<dt>3) Duomenų apdorojimas</dt>
<dd>
Tai įdomiausia duomenų kelionės dalis, kurios metu duomenys iš pradinės formos paverčiami forma, tinkama vizualizacijai/modelio mokymui. Dirbant su nestruktūrizuotais duomenimis, pavyzdžiui, tekstu ar vaizdais, gali tekti taikyti dirbtinio intelekto metodus, kad būtų išgauti <b>požymiai</b> iš duomenų ir taip jie būtų paversti struktūrizuota forma.
</dd>
<dt>4) Vizualizacija / Žmogaus įžvalgos</dt>
<dd>
Dažnai, norint suprasti duomenis, reikia juos vizualizuoti. Įvairios vizualizacijos gali atskleisti dėsningumus, spragas ar netikėtas reikšmes. Statistiniai metodai padeda įvertinti hipotezes ir kiekybiškai apibrėžti sąsajas, tačiau pastebėta koreliacija neįrodo priežastinio ryšio.
</dd>
<dt>5) Nuspėjamojo modelio mokymas</dt>
<dd>
Kadangi galutinis duomenų mokslo tikslas – priimti duomenimis pagrįstus sprendimus, galime norėti pasitelkti <a href="http://github.com/microsoft/ml-for-beginners">mašininio mokymosi</a> metodus nuspėjamajam modeliui sukurti. Tuomet galėsime jį naudoti prognozėms pagal naujus panašios struktūros duomenų rinkinius.
</dd>
</dl>

Žinoma, atsižvelgiant į konkrečius duomenis, kai kurių etapų gali nebūti (pvz., jei duomenys jau yra duomenų bazėje arba nereikia mokyti modelio), o kai kuriuos gali tekti kartoti kelis kartus (pavyzdžiui, duomenų apdorojimą).

## Skaitmeninimas ir skaitmeninė transformacija

Per pastarąjį dešimtmetį daugelis įmonių pradėjo suprasti duomenų svarbą priimant verslo sprendimus.  Norint taikyti duomenų mokslo principus verslo valdymui, pirmiausia reikia surinkti duomenų, t. y. verslo procesus perkelti į skaitmeninę formą. Tai vadinama **skaitmeninimu**.  Taikant duomenų mokslo metodus šiems duomenims ir jais remiantis priimant sprendimus, galima gerokai padidinti produktyvumą (ar net pakeisti verslo kryptį); tai vadinama **skaitmenine transformacija**.

Panagrinėkime pavyzdį.  Tarkime, turime duomenų mokslo kursą (tokį kaip šis), kurį vedame internetu studentams, ir norime jį patobulinti pasitelkdami duomenų mokslą.  Kaip galėtume tai padaryti?

Galime pradėti klausdami: „Ką galima suskaitmeninti?“  Paprasčiausia būtų matuoti, kiek laiko kiekvienam studentui reikia kiekvienam moduliui užbaigti, ir įvertinti įgytas žinias kiekvieno modulio pabaigoje pateikiant testą su keliais atsakymų variantais.  Apskaičiavę vidutinį visų studentų modulio užbaigimo laiką, galime nustatyti, kurie moduliai kelia daugiausia sunkumų, ir juos supaprastinti.

> Galite teigti, kad toks metodas nėra idealus, nes moduliai gali būti skirtingo ilgio.  Tikriausiai teisingiau būtų laiką padalyti iš modulio ilgio (simbolių skaičiaus) ir palyginti gautas reikšmes.

Pradėję analizuoti testų su keliais atsakymų variantais rezultatus, galime pabandyti nustatyti, kurias sąvokas mokiniams sunku suprasti, ir panaudoti šią informaciją turiniui tobulinti.  Tam turime sukurti testus taip, kad kiekvienas klausimas būtų susietas su tam tikra sąvoka arba žinių bloku.

Taip pat galėtume palyginti kurso užbaigimo tendencijas skirtingomis mokymosi sąlygomis, pavyzdžiui, pagal įrenginio tipą arba galimybę naudotis ramia mokymosi vieta, jei tokią informaciją galima tinkamai surinkti. Vien užbaigimo laikas neparodo gebėjimų: jam įtakos gali turėti ankstesnė patirtis, prieinamumo aspektai, trukdžiai ir interneto ryšys. Prieš keisdami kursą, šiuos matavimus derinkite su savanoriškai pateiktais besimokančiųjų atsiliepimais, o ne atmeskite besimokančiuosius dėl amžiaus ar kitos demografinės kategorijos.

## Mokymosi tikslai ir būtinosios sąlygos

Aprašysite duomenų mokslo procesą, atskirsite stebėjimą nuo pagrįstos išvados ir atseksite tekstinio pavyzdžio kelią nuo įsigijimo iki vizualizavimo. Išankstinių statistikos žinių nereikia; pagrindinės Python žinios pravers naudojant pasirenkamą užrašinę. Naudokitės pagrindiniu [diegimo vadovu](../../INSTALLATION.md).

Prieš rinkdami duomenis, nustatykite tikslą, leidimus ir saugojimo laikotarpį. Naudinga analizė gali baigtis aiškia vizualizacija arba sprendimu; prognozavimo modelį mokyti ne visada būtina.

## 🚀 Iššūkis

### Sąranka ir numatomas rezultatas

Vadovaukitės pagrindiniu [diegimo vadovu](../../INSTALLATION.md) ir įdiekite jo priklausomybes prieš pasirinkdami užrašinės branduolį. Kiekvieną užrašinę paleiskite iš jos katalogo. Pagal numatytuosius nustatymus reikalinga tiesioginė prieiga prie Vikipedijos; užrašinėje paaiškinama, kaip pateikti išsaugotą HTML straipsnį naudojant `WIKIPEDIA_HTML` kai nėra interneto ryšio. Jei straipsnis nepasiekiamas, duomenų gavimo etapas laikomas užblokuotu, o ne sėkmingai atlikta tuščia analize.

Užrašinė sugeneruoja netuščio straipsnio tekstą, raktažodžių įverčius, stulpelinę diagramą ir žodžių debesį naudojant `outputs` (arba `COURSE_OUTPUT_DIR`). Ji niekada neperrašo sekamos iliustracijos. Pavyzdinė [užrašinė](solution/notebook.ipynb) analizuoja mašininį mokymąsi; reitingai priklauso nuo gauto straipsnio. Palyginkite bent tris frazes ir paaiškinkite, kodėl raktažodžio įvertis nėra mokslinė išvada.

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