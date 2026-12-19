# Uvod v podatkovno znanost v oblaku

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Podatkovna znanost v oblaku: uvod – _Sketchnote avtorice [@nitya](https://twitter.com/nitya)_ |


V tej lekciji boste spoznali temeljna načela oblaka, nato pa izvedeli, zakaj bi bilo za vas lahko zanimivo uporabljati oblačne storitve za izvajanje projektov s področja podatkovne znanosti. Ogledali si bomo tudi nekaj primerov projektov s področja podatkovne znanosti, izvedenih v oblaku. 


## [Kviz pred lekcijo](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Kaj je oblak?

Oblak oziroma računalništvo v oblaku pomeni zagotavljanje širokega nabora računalniških storitev, ki gostujejo na infrastrukturi prek interneta in se plačujejo po porabi. Med storitve spadajo rešitve, kot so shranjevanje, zbirke podatkov, omrežja, programska oprema, analitika in inteligentne storitve. 

Običajno razlikujemo med javnim, zasebnim in hibridnim oblakom: 

* Javni oblak: javni oblak je v lasti ponudnika oblačnih storitev, ki je tretja oseba, in ga ta tudi upravlja. Svoje računalniške vire prek interneta zagotavlja javnosti. 
* Zasebni oblak: nanaša se na računalniške vire v oblaku, ki jih uporablja izključno posamezno podjetje ali organizacija, pri čemer se storitve in infrastruktura vzdržujejo v zasebnem omrežju. 
* Hibridni oblak: povezuje infrastrukturo zasebnega oblaka ali infrastrukturo na mestu uporabe z javnimi oblačnimi storitvami, kar organizacijam omogoča, da izberejo, kje bodo izvajale različne delovne obremenitve in hranile podatke.

Večina storitev računalništva v oblaku spada v eno od treh kategorij: infrastruktura kot storitev (IaaS), platforma kot storitev (PaaS) in programska oprema kot storitev (SaaS).

* Infrastruktura kot storitev (IaaS): uporabniki najamejo infrastrukturo IT, kot so strežniki in navidezni računalniki (navidezni računalniki), shramba, omrežja in operacijski sistemi 
* Platforma kot storitev (PaaS): uporabniki najamejo okolje za razvoj, preizkušanje, dostavo in upravljanje programskih aplikacij. Ni jim treba skrbeti za vzpostavitev ali upravljanje osnovne infrastrukture strežnikov, shrambe, omrežij in zbirk podatkov, potrebne za razvoj. 
* Programska oprema kot storitev (SaaS): uporabniki imajo prek interneta dostop do programskih aplikacij na zahtevo, običajno na podlagi naročnine. Ni jim treba skrbeti za gostovanje in upravljanje programske aplikacije, osnovne infrastrukture ali vzdrževanje, na primer nadgradnje programske opreme in varnostne popravke. 

Med največjimi ponudniki oblačnih storitev so Amazon Web Services, Google Cloud Platform in Microsoft Azure.

Odgovornost je deljena: tudi kadar ponudnik upravlja strežnike in posodobitve programske opreme
morate še vedno ustrezno določiti dovoljenja za podatke, nadzor dostopa,
konfiguracijo in odločitve glede hrambe. Plačevanje po porabi ne pomeni omejitve porabe.
Stroški shrambe in omogočene končne točke za sklepanje se lahko še naprej obračunavajo, tudi ko se ne izvaja nobeno učenje
modela.

## Zakaj izbrati oblak za podatkovno znanost? 

Razvijalci in strokovnjaki za IT se odločajo za delo z oblakom iz številnih razlogov, med drugim:

* Inovativnost: svoje aplikacije lahko izboljšate z neposredno vključitvijo inovativnih storitev ponudnikov oblačnih storitev.
* Prilagodljivost: plačujete samo za storitve, ki jih potrebujete, izbirate pa lahko med širokim naborom storitev. Običajno plačujete po porabi in storitve prilagajate svojim spreminjajočim se potrebam. 
* Proračun: ni vam treba vnaprej vlagati v nakup strojne in programske opreme ter vzpostavitev in delovanje podatkovnih centrov na mestu uporabe; plačate lahko samo za to, kar uporabljate. 
* Razširljivost: vire lahko prilagajate potrebam svojega projekta, kar pomeni, da lahko vaše aplikacije kadar koli glede na zunanje dejavnike uporabljajo več ali manj računske moči, prostora za shranjevanje in pasovne širine. 
* Produktivnost: osredotočite se lahko na svoje poslovanje, namesto da bi porabljali čas za opravila, ki jih lahko upravlja nekdo drug, na primer za upravljanje podatkovnih centrov. 
* Zanesljivost: računalništvo v oblaku ponuja več načinov za neprekinjeno varnostno kopiranje podatkov. Nastavite lahko tudi načrte za obnovitev po nesrečah, da vaše poslovanje in storitve delujejo tudi v kriznih časih.
* Varnost: izkoristite lahko pravilnike, tehnologije in nadzorne mehanizme, ki krepijo varnost vašega projekta. 

 To je nekaj najpogostejših razlogov, zakaj se ljudje odločajo za uporabo oblačnih storitev. Zdaj, ko bolje razumemo, kaj je oblak in katere so njegove glavne prednosti, si podrobneje oglejmo naloge podatkovnih znanstvenikov in razvijalcev, ki delajo s podatki, ter kako jim lahko oblak pomaga pri nekaterih izzivih, s katerimi se lahko srečajo: 

* Shranjevanje velikih količin podatkov: namesto da bi kupovali, upravljali in varovali velike strežnike, lahko podatke shranite neposredno v oblaku z rešitvami, kot so Azure Cosmos DB, Azure SQL Database in Azure Data Lake Storage.
* Izvajanje integracije podatkov: integracija podatkov je bistven del podatkovne znanosti, ki omogoča prehod od zbiranja podatkov k ukrepanju. S storitvami za integracijo podatkov v oblaku lahko zbirate, preoblikujete in združujete podatke iz različnih virov v eno samo podatkovno skladišče, in sicer z orodjem Data Factory. 
* Obdelava podatkov: za obdelavo velikih količin podatkov je potrebna velika računska moč, do dovolj zmogljivih naprav pa nimajo dostopa vsi. Zato se veliko ljudi odloči za neposredno uporabo ogromne računske moči oblaka za izvajanje in uvajanje svojih rešitev. 
* Uporaba storitev za analitiko podatkov: oblačne storitve, kot so Azure Synapse Analytics, Azure Stream Analytics in Azure Databricks, vam pomagajo pretvoriti podatke v uporabne vpoglede. 
* Uporaba storitev strojnega učenja in podatkovne inteligence: namesto da bi začeli od začetka, lahko uporabite algoritme strojnega učenja, ki jih ponuja ponudnik oblačnih storitev, na primer v storitvah, kot je AzureML. Uporabite lahko tudi kognitivne storitve, kot so pretvorba govora v besedilo, pretvorba besedila v govor, računalniški vid in druge.

## Učni cilji in predpogoji

Na podlagi življenjskega cikla podatkov pojasnite, kdaj je oddaljena računska moč/in shramba koristna,
primerjajte odgovornosti in stroške oblačnih storitev ter ugotovite, kdaj zadostuje lokalna
analiza. To je bralna/raziskovalna lekcija: račun, uvajanje
ali plačljivi viri niso potrebni. Naslednji dve lekciji ostajata osredotočeni na Azure Machine
Learning za klasično strojno učenje nad tabelarnimi podatki.

## Primeri podatkovne znanosti v oblaku 

Poglejmo nekaj primerov, da bo vse skupaj bolj oprijemljivo. 
 
### Analiza sentimenta družbenih medijev v realnem času

To je zgodovinski prikaz arhitekture, ne vaja, ki bi jo bilo mogoče izvesti. Po stanju na dan
pregleda tega tečaja (11. decembra 2026), podatki iz omrežja X v živo/zahtevajo ločen preverjen dostop do API-ja, upoštevanje pogojev, odločitve glede zasebnosti in soglasja ter plačilo. Oblačni viri za pretakanje v Azure lahko povzročijo tudi stroške. Za raziskovalno nalogo v tej lekciji jih ne vzpostavljajte; za razpravo o zasnovi uporabite ustrezno licenciran statični vzorec.
pogoje, zasebnost/in odločitve glede soglasja ter cene. Oblačni viri za pretakanje v Azure
lahko povzročijo tudi stroške. Za raziskovalno nalogo v tej lekciji jih ne vzpostavljajte;
za razpravo o zasnovi uporabite ustrezno licenciran statični vzorec.

Začeli bomo s primerom, ki ga pogosto preučujejo ljudje, ki se začnejo ukvarjati s strojnim učenjem: analizo sentimenta družbenih medijev v realnem času. 

Recimo, da vodite spletno mesto z novicami in želite uporabiti podatke v živo, da bi razumeli, katera vsebina bi lahko zanimala vaše bralce. To lahko ugotovite tako, da izdelate program za analizo sentimenta podatkov iz objav na Twitterju v realnem času, in sicer o temah, ki so pomembne za vaše bralce. 

Ključni kazalniki, ki jih boste spremljali, so število tvitov o določenih temah (ključnikih) in sentiment, ki ga določijo z analitičnimi orodji za analizo sentimenta v zvezi z izbranimi temami. 

Za izdelavo tega projekta so potrebni naslednji koraki: 

* Ustvarite središče dogodkov za vhodni tok, ki bo zbiralo podatke s Twitterja 
* Konfigurirajte in zaženite odjemalsko aplikacijo za Twitter, ki bo klicala API-je za pretakanje Twitterja 
* Ustvarite opravilo Stream Analytics 
* Določite vhod in poizvedbo opravila 
* Ustvarite izhodni ponor in določite izhod opravila 
* Zaženite opravilo 

Celoten postopek si oglejte v [dokumentaciji](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analiza znanstvenih člankov

Oglejmo si še en primer projekta, ki ga je ustvaril [Dmitry Soshnikov](http://soshnikov.com), eden od avtorjev tega učnega načrta. 

Dmitry je ustvaril orodje za analizo člankov o bolezni COVID-19. Ob pregledu tega projekta boste videli, kako lahko izdelate orodje, ki iz znanstvenih člankov pridobiva znanje, odkriva vpoglede in raziskovalcem pomaga učinkovito krmariti po velikih zbirkah člankov.

Oglejmo si posamezne korake: 

* Pridobivanje in predhodna obdelava informacij z orodjem [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Uporaba orodja [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) za vzporedno izvajanje obdelave
* Shranjevanje informacij in poizvedovanje po njih z orodjem [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Izdelava interaktivne nadzorne plošče za raziskovanje in vizualizacijo podatkov z orodjem Power BI

Celoten postopek si oglejte na [Dmitryjevem spletnem dnevniku](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Kot lahko vidite, lahko oblačne storitve na več načinov uporabimo za izvajanje podatkovne znanosti. 

## Opomba

Viri:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Kviz po lekciji

## [Kviz po lekciji](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Naloga

[Tržna raziskava](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->