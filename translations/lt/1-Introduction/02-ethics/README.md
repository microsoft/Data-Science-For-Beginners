# Įvadas į duomenų etiką

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Duomenų mokslo etika – _„Sketchnote“ sukūrė [@nitya](https://twitter.com/nitya)_ |

---

Visi esame duomenų piliečiai duomenimis grįstame pasaulyje.

Duomenų prekyvietės leidžia organizacijoms keistis duomenų rinkiniais. Kaip **programų kūrėjai**, galime integruoti duomenimis grįstas įžvalgas ir algoritmų valdomą automatizavimą į naudotojų patirtį, tačiau duomenų prieinamumas savaime nereiškia leidimo juos naudoti, tinkamos kokybės ar tinkamumo. Taip pat turime įvertinti galimą žalą, kai algoritmai naudojami dideliu mastu.

Duomenų **mokslininkams**, dideli asmens ir elgsenos duomenų rinkiniai leidžia sudaryti išsamius profilius. Tokie profiliai gali paveikti sprendimus žmonėms nesuprantant, kaip tai vyksta. Dėl to kyla klausimų apie privatumą, savarankiškumą, informuotą sutikimą ir tai, ar apskritai būtina rinkti šiuos duomenis. Čia aptariami principai nepriklauso nuo konkrečių pasaulinio duomenų kiekio prognozių.

Duomenų etika yra _būtini apsauginiai principai_ duomenų mokslui ir inžinerijai, padedantys sumažinti galimą žalą ir nenumatytas pasekmes. Toliau pateikta 2020 m. „Gartner“ iliustracija yra istorinis pavyzdys, rodantis pramonės susidomėjimą šiais klausimais, o ne dabartinė prognozė.

![„Gartner“ dirbtinio intelekto ažiotažo ciklas – 2020 m.](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Šioje pamokoje nagrinėsime įdomią duomenų etikos sritį – nuo pagrindinių sąvokų ir iššūkių iki atvejų analizių ir taikomųjų DI temų, pavyzdžiui, valdymo, kurios padeda kurti etikos kultūrą su duomenimis ir DI dirbančiose komandose bei organizacijose.




## Mokymosi tikslai ir būtinosios žinios

Remdamiesi 01 pamokoje aptartu duomenų mokslo procesu, nustatykite paveikiamus žmones, atskirkite etinius klausimus nuo teisinių išvadų ir pasiūlykite praktines apsaugos priemones. Programuoti ar turėti paskyrą nereikia. Istoriniai pavyzdžiai iliustruoja principus, bet nėra dabartinė teisinė konsultacija.

## [Pasirengimo pamokai viktorina](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Pagrindinės apibrėžtys

Pradėkime nuo pagrindinių terminų.

Žodis „etika“ kilęs iš [graikiško žodžio „ethikos“](https://en.wikipedia.org/wiki/Ethics) (ir jo šaknies „ethos“) reiškiančios _charakterį arba moralinę prigimtį_. 

**Etika** apima bendras vertybes ir moralės principus, kuriais vadovaujamasi mūsų elgesyje visuomenėje. Etika grindžiama ne įstatymais, o
visuotinai priimtomis normomis, kas yra „gera ir bloga“. Vis dėlto etiniai aspektai gali turėti įtakos įmonių valdymo iniciatyvoms ir vyriausybių taisyklėms, kuriomis kuriama daugiau paskatų laikytis reikalavimų.

**Duomenų etika** yra [nauja etikos šaka](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) kuri „nagrinėja ir vertina moralines problemas, susijusias su _duomenimis, algoritmais ir atitinkama praktika_". Čia **"duomenys"** apima veiksmus, susijusius su generavimu, įrašymu, tvarkymu, apdorojimu, sklaida, dalijimusi ir naudojimu, **"algoritmai"** apima DI, agentus, mašininį mokymąsi ir robotus, o **"praktika"** apima tokias temas kaip atsakingos inovacijos, programavimas, įsilaužimai ir etikos kodeksai.

**Taikomoji etika** yra [praktinis moralinių aspektų taikymas](https://en.wikipedia.org/wiki/Applied_ethics). Tai procesas, kurio metu nagrinėjamos etinės problemos _realaus pasaulio veiksmuose, produktuose ir procesuose_, ir imamasi korekcinių priemonių, kad jie atitiktų mūsų etines vertybes.

**Etikos kultūra** reiškia [_taikomosios etikos įgyvendinimą_ praktikoje](https://hbr.org/2019/05/how-to-design-an-ethical-organization) siekiant užtikrinti, kad visoje organizacijoje mūsų etikos principai ir praktika būtų nuosekliai taikomi ir lengvai plečiami. Sėkmingą etikos kultūrą kuriančios organizacijos nustato visai organizacijai taikomus etikos principus, numato prasmingas paskatas jų laikytis ir stiprina etikos normas, skatindamos bei puoselėdamos pageidaujamą elgesį visuose organizacijos lygmenyse.


## Etikos sąvokos

Šiame skyriuje aptarsime tokias sąvokas kaip **bendros vertybės** (principai) ir **etiniai iššūkiai** (problemos) duomenų etikos srityje, taip pat nagrinėsime **atvejų analizes** kurios padės suprasti šias sąvokas realaus pasaulio kontekste.

### 1. Etikos principai

Kiekviena duomenų etikos strategija pradedama apibrėžiant _etikos principus_ – „bendras vertybes“, apibūdinančias priimtiną elgesį ir nurodančias, kaip laikytis taisyklių vykdant duomenų bei DI projektus. Juos galima nustatyti asmens arba komandos lygmeniu. Tačiau dauguma didelių organizacijų juos išdėsto _etiško DI_ misijos formuluotėje arba sistemoje, kuri nustatoma organizacijos lygmeniu ir nuosekliai taikoma visose komandose.

**Pavyzdys:** „Microsoft“ [atsakingo DI](https://www.microsoft.com/en-us/ai/responsible-ai) misijos formuluotė skamba taip: _"Esame įsipareigoję plėtoti DI, vadovaudamiesi etikos principais, kuriuose pirmenybė teikiama žmonėms"_ – toliau pateiktoje sistemoje įvardyti 6 etikos principai:

![Atsakingas DI „Microsoft“](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Trumpai apžvelkime šiuos principus. _Skaidrumas_ ir _atskaitomybė_ yra pamatinės vertybės, kuriomis grindžiami kiti principai, tad pradėkime nuo jų:

* [**Atskaitomybė**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) įpareigoja praktikus _atsakyti_ už savo duomenų ir DI veiklą bei šių etikos principų laikymąsi.
* [**Skaidrumas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) užtikrina, kad duomenų ir DI veiksmai būtų _suprantami_ (interpretuojami) naudotojams, paaiškinant sprendimų esmę ir priežastis.
* [**Sąžiningumas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – siekiama užtikrinti, kad DI su _visais žmonėmis_ elgtųsi sąžiningai, sprendžiant sisteminio ar numanomo sociotechninio šališkumo duomenyse ir sistemose problemas.
* [**Patikimumas ir sauga**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – užtikrinama, kad DI veiktų _nuosekliai_ laikydamasis nustatytų vertybių ir mažindamas galimą žalą ar nenumatytas pasekmes.
* [**Privatumas ir saugumas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – svarbu suprasti duomenų kilmę ir suteikti naudotojams _duomenų privatumo apsaugą ir susijusias garantijas_ .
* [**Įtraukumas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – DI sprendimai kuriami apgalvotai ir pritaikomi, kad atitiktų _įvairiausius žmonių poreikius_ ir gebėjimus.

> 🚨 Pagalvokite, kokia galėtų būti jūsų duomenų etikos misijos formuluotė. Susipažinkite su kitų organizacijų etiško DI sistemomis – pavyzdžiai: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [„Google“](https://ai.google/principles), ir [„Facebook“](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Kokias bendras vertybes jos puoselėja? Kaip šie principai susiję su jų kuriamu DI produktu arba pramonės sritimi?

### 2. Etiniai iššūkiai

Apibrėžus etikos principus, kitas žingsnis – įvertinti savo veiksmus su duomenimis ir DI ir nustatyti, ar jie atitinka šias bendras vertybes. Pagalvokite apie dviejų kategorijų veiksmus: _duomenų rinkimą_ ir _algoritmų kūrimą_. 

Renkant duomenis, veiksmai greičiausiai bus susiję su **asmens duomenimis** arba asmens tapatybę leidžiančia nustatyti informacija ((PII)) apie identifikuojamus gyvus asmenis. Tai apima [įvairius neasmeninių duomenų elementus](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) kurie _kartu_ leidžia nustatyti asmens tapatybę. Etiniai iššūkiai gali būti susiję su _duomenų privatumu_, _duomenų nuosavybe_, ir tokiomis susijusiomis temomis kaip _informuotas sutikimas_ ir _intelektinės nuosavybės teisės_ naudotojams.

Kuriant algoritmus renkami ir tvarkomi **duomenų rinkiniai**, kurie naudojami mokyti ir diegti **duomenų modelius** numatančius rezultatus arba automatizuojančius sprendimus realaus pasaulio kontekstuose. Etinių iššūkių gali kilti dėl _duomenų rinkinio šališkumo_, _duomenų kokybės_ problemų, _neteisingumo_ ir _klaidingo vaizdavimo_ algoritmuose, įskaitant kai kurias sisteminio pobūdžio problemas.

Abiem atvejais etiniai iššūkiai atskleidžia sritis, kuriose mūsų veiksmai gali prieštarauti bendroms vertybėms. Norėdami nustatyti, sumažinti, sušvelninti ar pašalinti šias problemas, turime kelti moralinius klausimus „taip/ar ne“ apie savo veiksmus ir prireikus imtis korekcinių veiksmų. Panagrinėkime keletą etinių iššūkių ir jų keliamus moralinius klausimus:


#### 2.1 Duomenų nuosavybė

Renkant duomenis dažnai naudojami asmens duomenys, pagal kuriuos galima nustatyti duomenų subjektų tapatybę. [Duomenų nuosavybė](https://permission.io/blog/data-ownership) apima _kontrolę_ ir [_naudotojų teises_](https://permission.io/blog/data-ownership) į duomenų kūrimą, apdorojimą ir sklaidą. 

Turime užduoti šiuos moralinius klausimus: 

 * Kam priklauso duomenys? (naudotojui ar organizacijai)
 * Kokias teises turi duomenų subjektai? (pvz., prieigą, ištrynimą, perkeliamumą)
 * Kokias teises turi organizacijos? (pvz., taisyti piktavališkus naudotojų atsiliepimus)

#### 2.2 Informuotas sutikimas

[Informuotas sutikimas](https://legaldictionary.net/informed-consent/) apibrėžia naudotojų sutikimą su tam tikru veiksmu, (pavyzdžiui, duomenų rinkimu,) visiškai _suprantant_ svarbius faktus, įskaitant tikslą, galimą riziką ir alternatyvas. 

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar naudotojas ((duomenų subjektas)) leido rinkti ir naudoti duomenis?
 * Ar naudotojas suprato, kokiu tikslu šie duomenys renkami?
 * Ar naudotojas suprato galimą dalyvavimo riziką?

#### 2.3 Intelektinė nuosavybė

[Intelektinė nuosavybė](https://en.wikipedia.org/wiki/Intellectual_property) reiškia nematerialius kūrinius, sukurtus žmogaus iniciatyva, kurie gali _turėti ekonominę vertę_ asmenims ar įmonėms. 

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar surinkti duomenys turėjo ekonominę vertę naudotojui ar įmonei?
 * Ar **naudotojas** turi į juos intelektinės nuosavybės teises?
 * Ar **organizacija** turi į juos intelektinės nuosavybės teises?
 * Jei šios teisės egzistuoja, kaip jas saugome?

#### 2.4 Duomenų privatumas

[Duomenų privatumas](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) arba informacijos privatumas – tai naudotojų privatumo išsaugojimas ir jų tapatybės apsauga, kai tvarkoma asmens tapatybę leidžianti nustatyti informacija. 

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar naudotojų (asmens) duomenys apsaugoti nuo įsilaužimų ir nutekėjimo?
 * Ar naudotojų duomenis gali pasiekti tik įgalioti asmenys ir tik tinkamomis aplinkybėmis?
 * Ar išsaugomas naudotojų anonimiškumas, kai duomenimis dalijamasi arba jie skleidžiami?
 * Ar susiejus šį duomenų rinkinį su kita informacija būtų galima iš naujo nustatyti asmens tapatybę?


#### 2.5 Teisė būti pamirštam

Teisė [būti pamirštam](https://en.wikipedia.org/wiki/Right_to_be_forgotten) arba [teisė ištrinti duomenis](https://www.gdpreu.org/right-to-be-forgotten/) suteikia naudotojams papildomą asmens duomenų apsaugą. Konkrečiai, ji suteikia teisę prašyti ištrinti arba pašalinti asmens duomenis iš interneto paieškos sistemų ir kitų vietų, _tam tikromis aplinkybėmis_ – taip suteikiant galimybę pradėti iš naujo internete, kad ankstesni veiksmai nebūtų panaudoti prieš juos.

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar sistema leidžia duomenų subjektams prašyti ištrinti duomenis?
 * Ar atšaukus naudotojo sutikimą duomenys turėtų būti automatiškai ištrinti?
 * Ar duomenys buvo surinkti be sutikimo arba neteisėtais būdais?
 * Ar laikomės vyriausybės duomenų privatumo taisyklių?


#### 2.6 Duomenų rinkinio šališkumas

Duomenų rinkinio arba [rinkimo šališkumas](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) susijęs su _nereprezentatyvaus_ duomenų pogrupio parinkimu algoritmams kurti, dėl kurio gali atsirasti įvairių grupių rezultatų neteisingumas. Šališkumo rūšys: atrankos arba imties šališkumas, savanorių šališkumas ir priemonės šališkumas. 

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar įtraukėme reprezentatyvią duomenų subjektų imtį?
 * Ar patikrinome surinktą arba tvarkomą duomenų rinkinį, ar jame nėra įvairių šališkumo formų?
 * Ar galime sumažinti arba pašalinti nustatytą šališkumą?

#### 2.7 Duomenų kokybė

[Duomenų kokybė](https://lakefs.io/data-quality-testing/) apima algoritmams kurti naudojamo sutvarkyto duomenų rinkinio tinkamumo vertinimą ir tikrinimą, ar požymiai bei įrašai atitinka mūsų DI tikslui reikalingo tikslumo ir nuoseklumo reikalavimus.

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar surinkome tinkamus _požymius_ savo naudojimo atvejui?
 * Ar duomenys buvo renkami _nuosekliai_ iš įvairių duomenų šaltinių?
 * Ar duomenų rinkinys yra _išsamus_ įvairiomis sąlygomis ar scenarijais?
 * Ar informacija užfiksuota _tiksliai_ ir atspindi tikrovę?

#### 2.8 Algoritmų sąžiningumas

[Algoritmų sąžiningumo](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) vertinimu tikrinama, ar algoritmų kūrimas sistemingai nediskriminuoja konkrečių duomenų subjektų pogrupių ir nesukelia [galimos žalos](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) išteklių _paskirstymo srityje_ (kai tos grupės atstovams neleidžiama gauti išteklių arba jie jų netenka,) bei _paslaugų kokybės srityje_ (kai DI kai kuriems pogrupiams veikia ne taip tiksliai kaip kitiems.). 

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar įvertinome modelio tikslumą įvairiuose pogrupiuose ir skirtingomis sąlygomis?
 * Ar kruopščiai patikrinome, ar sistema gali sukelti žalos, (pvz., stereotipų įtvirtinimo?)?
 * Ar galime peržiūrėti duomenis arba iš naujo mokyti modelius, kad sumažintume nustatytą žalą?

Daugiau sužinoti padės tokie ištekliai kaip [DI sąžiningumo kontroliniai sąrašai](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) .

#### 2.9 Klaidingas vaizdavimas

[Klaidingas duomenų vaizdavimas](https://www.sciencedirect.com/topics/computer-science/misrepresentation) reiškia klausimą, ar sąžiningai pateiktų duomenų įžvalgas perteikiame klaidinamai, siekdami pagrįsti norimą pasakojimą. 

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar pateikiame neišsamius arba netikslius duomenis?
 * Ar vaizduojame duomenis taip, kad susidarytų klaidingos išvados?
 * Ar pasitelkiame atrankinius statistinius metodus rezultatams manipuliuoti?
 * Ar yra alternatyvių paaiškinimų, galinčių lemti kitokią išvadą?

#### 2.10 Laisvas pasirinkimas

Tariamos [laisvo pasirinkimo galimybės](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) atsiranda tada, kai sistemos „pasirinkimų architektūra“ naudoja sprendimų priėmimo algoritmus, kad paskatintų žmones rinktis pageidaujamą variantą, nors atrodo, jog jiems suteikiama pasirinkimo ir kontrolės galimybė. Šie [manipuliatyvūs dizaino sprendimai](https://www.darkpatterns.org/) gali sukelti socialinę ir ekonominę žalą naudotojams. Kadangi naudotojų sprendimai turi įtakos elgsenos profiliams, šie veiksmai gali lemti būsimus pasirinkimus ir sustiprinti arba išplėsti šios žalos poveikį.

Čia reikėtų apsvarstyti šiuos klausimus:

 * Ar naudotojas suprato tokio pasirinkimo pasekmes?
 * Ar naudotojas žinojo apie (alternatyvius) pasirinkimus ir kiekvieno jų privalumus bei trūkumus?
 * Ar naudotojas vėliau gali atšaukti automatinį arba paveiktą pasirinkimą?

### 3. Atvejų analizės

Norint šiuos etinius iššūkius susieti su realiu pasauliu, pravartu išnagrinėti atvejų analizes, kuriose atskleidžiama galima žala ir pasekmės asmenims bei visuomenei, kai tokie etikos pažeidimai ignoruojami. 

Štai keli pavyzdžiai:

| Etikos iššūkis | Atvejo analizė  | 
|--- |--- |
| **Informuotas sutikimas** | 1972 - [Tuskegee sifilio tyrimas](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) – tyrime dalyvavusiems afroamerikiečiams buvo pažadėta nemokama medicininė priežiūra _tačiau jie buvo apgaudinėjami_ tyrėjų, kurie neinformavo tiriamųjų apie diagnozę ar gydymo galimybę. Daug tiriamųjų mirė, o jų partneriai ar vaikai taip pat nukentėjo; tyrimas truko 40 metų. | 
| **Duomenų privatumas** |  2007 m. – [„Netflix“ duomenų premija](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) tyrėjams suteikė _10 mln. anonimizuotų filmų įvertinimų, kuriuos pateikė 50 tūkst. klientų_ siekiant padėti tobulinti rekomendacijų algoritmus. Tačiau tyrėjai sugebėjo susieti anonimizuotus duomenis su asmenį identifikuojančiais duomenimis, esančiais _išoriniuose duomenų rinkiniuose_ (pvz., IMDb komentaruose) – taip kai kurių „Netflix“ prenumeratorių tapatybė iš esmės buvo „išanonimizuota“.|
| **Duomenų rinkimo šališkumas**  | 2013 m. Bostono miestas [sukūrė „Street Bump“](https://www.boston.gov/transportation/street-bump), programėlę, kuria gyventojai galėjo pranešti apie kelio duobes, taip padėdami miestui gauti geresnių kelių duomenų ir rasti bei ištaisyti problemas. Tačiau [mažesnes pajamas gaunantys žmonės rečiau turėjo automobilius ir telefonus](https://hbr.org/2013/04/the-hidden-biases-in-big-data), todėl šios programėlės naudotojų pranešimuose neatsispindėjo jų kelių problemos. Kūrėjai bendradarbiavo su akademikais, siekdami spręsti _lygios prieigos ir skaitmeninės atskirties_ teisingumo problemas. |
| **Algoritminis teisingumas** | 2018 m. „ [Gender Shades“ tyrime](http://gendershades.org/overview.html) buvo išmatuoti komercinių klasifikatorių klaidų dažnio skirtumai tarp vertintų odos atspalvio ir dvejetainės lyties grupių. Atskirai 2019 m. pateikti skundai dėl „Apple Card“ sukėlė susirūpinimą dėl teisingumo; 2021 m. atliktas [Niujorko reguliavimo institucijos tyrimas](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) nenustatė **neteisėtos diskriminacijos įrodymų, tačiau atskleidė skaidrumo ir klientų aptarnavimo trūkumų. Atskirai vertinkite pareikštą kaltinimą, išmatuotą skirtumą ir teisinę išvadą.** neteisėtos diskriminacijos įrodymų, tačiau atskleidė skaidrumo ir klientų aptarnavimo trūkumų. Atskirai vertinkite pareikštą kaltinimą, išmatuotą skirtumą ir teisinę išvadą. |
| **Klaidingas duomenų pateikimas** | 2020 m. – [Džordžijos visuomenės sveikatos departamentas paskelbė COVID-19 diagramas](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) kurios, netiesine tvarka išdėstant x ašies duomenis, galėjo klaidinti gyventojus dėl patvirtintų atvejų skaičiaus tendencijų. Tai klaidinančio pateikimo naudojant vizualizacijos gudrybes pavyzdys. |
| **Laisvo pasirinkimo iliuzija** | 2020 m. – mokymosi programėlė [„ABCmouse“ sumokėjo $10 mln. USD, kad išspręstų FTC skundą](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) dėl to, kad tėvai buvo įtraukiami į prenumeratas, kurių negalėjo atšaukti. Tai parodo tamsiuosius pasirinkimų architektūros modelius, kai naudotojai skatinami rinktis galimai žalingus variantus. |
| **Duomenų privatumas ir naudotojų teisės** | 2021 m. pranešimai apie [daugiau nei 530 mln. „Facebook“ naudotojų atskleistus duomenis](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) iškėlė klausimų dėl pranešimo ir skaidrumo. Tai nebuvo atskiro [2019 $5 mlrd. USD FTC susitarimo dėl privatumo](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)priežastis. Atskirai vertinkite dokumentuotus įvykius, teisines išvadas ir savo etinį vertinimą. |

Norite susipažinti su daugiau atvejų analizių? Peržiūrėkite šiuos išteklius:

* [„Ethics Unwrapped“](https://ethicsunwrapped.utexas.edu/case-studies) – etinės dilemos įvairiose pramonės šakose. 
* [Duomenų mokslo etikos kursas](https://www.coursera.org/learn/data-science-ethics#syllabus) – nagrinėjamos reikšmingos atvejų analizės.
* [Kur viskas pakrypo netinkama linkme](https://deon.drivendata.org/examples/) – „deon“ kontrolinis sąrašas su pavyzdžiais

> 🚨 Pagalvokite apie nagrinėtas atvejų analizes – ar gyvenime patyrėte panašų etinį iššūkį arba nuo jo nukentėjote? Ar galite prisiminti bent vieną kitą atvejo analizę, iliustruojančią vieną iš šiame skyriuje aptartų etinių iššūkių?

## Etikos taikymas

Aptarėme etikos sąvokas, iššūkius ir atvejų analizes realaus pasaulio kontekste. Tačiau nuo ko pradėti _taikyti_ etikos principus ir praktiką savo projektuose? Ir kaip šią praktiką _paversti veiklos dalimi_ siekiant geresnio valdymo? Panagrinėkime keletą realių sprendimų: 

### 1. Profesinės etikos kodeksai

Profesinės etikos kodeksai – viena iš galimybių organizacijoms „skatinti“ narius laikytis etikos principų ir misijos. Kodeksai yra _moralinės gairės_ profesiniam elgesiui, padedančios darbuotojams ar nariams priimti su organizacijos principais derančius sprendimus. Jų veiksmingumas priklauso nuo savanoriško narių laikymosi; vis dėlto daugelis organizacijų siūlo papildomų paskatų ir taiko nuobaudas, kad motyvuotų narius laikytis kodekso.

Pavyzdžiui:

 * [„Oxford Munich“](http://www.code-of-ethics.org/code-of-conduct/) Etikos kodeksas
 * [Duomenų mokslo asociacija](http://datascienceassn.org/code-of-conduct.html) Elgesio kodeksas (sukurtas 2013 m.)
 * [ACM etikos ir profesinio elgesio kodeksas](https://www.acm.org/code-of-ethics) (galioja nuo 1993 m.)

> 🚨 Ar priklausote profesinei inžinerijos ar duomenų mokslo organizacijai? Peržiūrėkite jos svetainę ir sužinokite, ar joje apibrėžtas profesinės etikos kodeksas. Ką tai pasako apie jos etikos principus? Kaip ji „skatina“ narius laikytis kodekso?

### 2. Etikos kontroliniai sąrašai

Profesinės etikos kodeksuose apibrėžiamas praktikuojančių specialistų reikalaujamas _etiškas elgesys_ tačiau šie kodeksai turi žinomų [taikymo apribojimų](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) ypač didelio masto projektuose. Todėl daugelis duomenų mokslo ekspertų [siūlo naudoti kontrolinius sąrašus](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), kurie gali **susieti principus su praktika** konkretesniu ir lengviau įgyvendinamu būdu. 

Kontroliniai sąrašai klausimus paverčia „taip/arba ne“ užduotimis, kurias galima įtraukti į įprastą produktų išleidimo darbo eigą ir stebėti jų vykdymą. 

Pavyzdžiui:

 * [„Deon“](https://deon.drivendata.org/) – bendrosios paskirties duomenų etikos kontrolinis sąrašas, sudarytas remiantis [pramonės rekomendacijomis](https://deon.drivendata.org/#checklist-citations) ir turintis komandinės eilutės įrankį, kad jį būtų lengva integruoti.
 * [Privatumo audito kontrolinis sąrašas](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – pateikia bendrąsias duomenų tvarkymo gaires teisinių ir socialinių rizikų požiūriu.
 * [DI teisingumo kontrolinis sąrašas](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – DI specialistų sukurtas siekiant padėti įdiegti teisingumo patikras į DI kūrimo ciklus.
 * [22 etikos klausimai apie duomenis ir DI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – atviresnė sistema, skirta pradiniam etinių klausimų, susijusių su projektavimu, įgyvendinimu ir organizacija, nagrinėjimui.

### 3. Etikos reglamentavimas

Etika apibrėžia bendras vertybes ir tai, kaip elgtis teisingai _savo noru_. **Atitiktis** reiškia _įstatymų laikymąsi_ kai ir ten, kur jie apibrėžti. **Valdymas** plačiąja prasme apima visus būdus, kuriais organizacijos veikia siekdamos užtikrinti etikos principų laikymąsi ir laikytis galiojančių įstatymų.

Šiandien organizacijose valdymas apima dvi sritis. Pirma, jis susijęs su **etiško DI** principų apibrėžimu ir praktikos, kuri padėtų juos įgyvendinti visuose organizacijos su DI susijusiuose projektuose, nustatymu. Antra, jis susijęs su visų vyriausybės nustatytų **duomenų apsaugos reglamentų** laikymusi regionuose, kuriuose organizacija veikia.

Duomenų apsaugos ir privatumo reglamentų pavyzdžiai:

 * `1974`, [JAV Privatumo įstatymas](https://www.justice.gov/opcl/privacy-act-1974) – reglamentuoja _federalinės valdžios._ vykdomą asmens informacijos rinkimą, naudojimą ir atskleidimą.
 * `1996`, [JAV Sveikatos draudimo perkeliamumo ir atskaitomybės įstatymas (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – saugo asmens sveikatos duomenis.
 * `1998`, [JAV Vaikų privatumo internete apsaugos įstatymas (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – saugo jaunesnių nei 13 metų vaikų duomenų privatumą.
 * `2018`, [Bendrasis duomenų apsaugos reglamentas (BDAR)](https://gdpr-info.eu/) – nustato naudotojų teises ir duomenų apsaugos bei privatumo reikalavimus.
 * `2018`, [Kalifornijos vartotojų privatumo įstatymas (CCPA)](https://www.oag.ca.gov/privacy/ccpa) suteikia vartotojams daugiau _teisių_ į jų (asmens) duomenis.
 * `2021`, Kinijos [Asmens informacijos apsaugos įstatymas](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) buvo priimtas ir įsigaliojo 2021 m. lapkričio 1 d. Tai istorinis įvykis, o ne visų šiuo metu galiojančių prievolių apžvalga. Pasitikrinkite jūsų jurisdikcijai ir datai taikomą įstatymą bei reguliavimo institucijų gaires.

> 🚨 Europos Sąjungos apibrėžtas BDAR – (Bendrasis duomenų apsaugos reglamentas –) ir šiandien tebėra vienas įtakingiausių duomenų privatumo reglamentų. Ar žinojote, kad jame taip pat nustatytos [8 naudotojų teisės](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) piliečių skaitmeniniam privatumui ir asmens duomenims apsaugoti? Sužinokite, kokios jos ir kodėl svarbios.


### 4. Etikos kultūra

Atkreipkite dėmesį, kad išlieka sunkiai apčiuopiamas atotrūkis tarp _atitikties_ (– kai padaroma tiek, kad būtų laikomasi „įstatymo raidės“ –) ir [sisteminių problemų](https://www.coursera.org/learn/data-science-ethics/home/week/4) (sprendimo, pavyzdžiui, institucijų nelankstumo, informacijos asimetrijos ir neteisingo naudos bei žalos pasiskirstymo,) kurios gali paspartinti DI panaudojimą kaip ginklo. 

Pastarajam spręsti reikia [bendradarbiaujant kurti etikos kultūrą](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) kuriant emocinius ryšius ir nuosekliai puoselėjant bendras vertybes _visose organizacijose_ ir pramonės šakoje. Tam reikia labiau [įtvirtintos duomenų etikos kultūros](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) organizacijose, kad _kiekvienas_ galėtų [patraukti „Andon“ virvę](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (ir anksti iškelti etikos klausimus) bei paversti _etinį vertinimą_ (pavyzdžiui, įdarbinant,) pagrindiniu DI projektų komandų formavimo kriterijumi.

---

## [Paskaitos pabaigos testas](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Apžvalga ir savarankiškas mokymasis 

Kursai ir knygos padeda suprasti pagrindines etikos sąvokas bei iššūkius, o atvejų analizės ir įrankiai padeda taikyti etiką realaus pasaulio situacijose. Štai keli ištekliai, nuo kurių galima pradėti.

* [Mašininis mokymasis pradedantiesiems](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – pamoka apie teisingumą iš „Microsoft“.
* [Atsakingo DI principai](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – nemokamas mokymosi kursas iš „Microsoft Learn“.
* [Etika ir duomenų mokslas](https://resources.oreilly.com/examples/0636920203964) – „O’Reilly“ elektroninė knyga (M. Loukides, H. Mason ir kt.)
* [Duomenų mokslo etika](https://www.coursera.org/learn/data-science-ethics#syllabus) – Mičigano universiteto internetinis kursas.
* [„Ethics Unwrapped“](https://ethicsunwrapped.utexas.edu/case-studies) – Teksaso universiteto atvejų analizės.

## Užduotis

[Parašykite duomenų etikos atvejo analizę](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->