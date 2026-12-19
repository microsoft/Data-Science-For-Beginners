# Uvod u znanost o podacima u oblaku

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Znanost o podacima u oblaku: uvod – _Sketchnote autora [@nitya](https://twitter.com/nitya)_ |


U ovoj ćete lekciji naučiti temeljna načela oblaka, a zatim ćete vidjeti zašto bi vam moglo biti korisno upotrebljavati usluge u oblaku za pokretanje projekata iz znanosti o podacima. Pogledat ćemo i nekoliko primjera projekata iz znanosti o podacima pokrenutih u oblaku. 


## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Što je oblak?

Oblak ili računalstvo u oblaku pruža širok raspon računalnih usluga koje se plaćaju prema potrošnji, a koje se putem interneta isporučuju iz infrastrukture. Usluge obuhvaćaju rješenja kao što su pohrana, baze podataka, umrežavanje, softver, analitika i inteligentne usluge. 

Javne, privatne i hibridne oblake obično razlikujemo na sljedeći način: 

* Javni oblak: javni oblak u vlasništvu je pružatelja usluga u oblaku treće strane, koji upravlja njime i javnosti putem interneta pruža svoje računalne resurse. 
* Privatni oblak: odnosi se na resurse računalstva u oblaku koje upotrebljava samo jedno poduzeće ili organizacija, a usluge i infrastruktura održavaju se na privatnoj mreži. 
* Hibridni oblak: povezuje infrastrukturu privatnog oblaka ili lokalnu infrastrukturu s uslugama javnog oblaka te organizacijama omogućuje da odaberu gdje će se nalaziti različita radna opterećenja i podaci.

Većina usluga računalstva u oblaku pripada jednoj od tri kategorije: infrastruktura kao usluga (IaaS), platforma kao usluga (PaaS) i softver kao usluga (SaaS).

* Infrastruktura kao usluga (IaaS): korisnici unajmljuju IT infrastrukturu, kao što su poslužitelji i virtualni strojevi (VM-ovi), pohrana, mreže i operacijski sustavi 
* Platforma kao usluga (PaaS): korisnici unajmljuju okruženje za razvoj, testiranje, isporuku i upravljanje softverskim aplikacijama. Ne moraju se brinuti o postavljanju ni upravljanju temeljnom infrastrukturom poslužitelja, pohrane, mreže i baza podataka potrebnom za razvoj. 
* Softver kao usluga (SaaS): korisnici na zahtjev pristupaju softverskim aplikacijama putem interneta, obično na temelju pretplate. Ne moraju se brinuti o hostingu i upravljanju softverskom aplikacijom, temeljnom infrastrukturom ni održavanju, kao što su nadogradnje softvera i sigurnosne zakrpe. 

Neki od najvećih pružatelja usluga u oblaku su Amazon Web Services, Google Cloud Platform i Microsoft Azure.

Odgovornost je podijeljena: čak i kada pružatelj upravlja poslužiteljima i ažuriranjima softvera
i dalje morate pravilno postaviti dopuštenja za podatke i kontrole pristupa te donijeti odluke o
konfiguraciji i zadržavanju podataka. Plaćanje prema potrošnji ne ograničava potrošnju.
Pohrana i dodijeljena krajnja točka za izvođenje zaključivanja mogu i dalje stvarati troškove čak i kada se ne izvodi nijedan zadatak
uvježbavanja.

## Zašto odabrati oblak za znanost o podacima? 

Razvojni programeri i IT stručnjaci odlučuju se za rad s oblakom iz brojnih razloga, među kojima su sljedeći:

* Inovacije: svoje aplikacije možete unaprijediti integracijom inovativnih usluga koje su pružatelji usluga u oblaku izradili izravno u svoje aplikacije.
* Fleksibilnost: plaćate samo usluge koje su vam potrebne i možete birati među brojnim uslugama. Obično plaćate prema potrošnji i prilagođavate usluge svojim promjenjivim potrebama. 
* Proračun: ne morate unaprijed ulagati u kupnju hardvera i softvera ni u postavljanje i rad lokalnih podatkovnih centara; možete jednostavno plaćati ono što upotrebljavate. 
* Skalabilnost: resursi se mogu skalirati u skladu s potrebama vašeg projekta, što znači da vaše aplikacije mogu upotrebljavati više ili manje računalne snage, prostora za pohranu i propusnosti te se u bilo kojem trenutku prilagoditi vanjskim čimbenicima. 
* Produktivnost: možete se usredotočiti na svoje poslovanje umjesto da trošite vrijeme na zadatke kojima može upravljati netko drugi, primjerice na upravljanje podatkovnim centrima. 
* Pouzdanost: računalstvo u oblaku nudi nekoliko načina za kontinuirano sigurnosno kopiranje podataka, a možete postaviti i planove oporavka od katastrofe kako bi vaše poslovanje i usluge nastavili funkcionirati, čak i u kriznim situacijama.
* Sigurnost: možete iskoristiti pravila, tehnologije i kontrole koje jačaju sigurnost vašeg projekta. 

 Ovo su neki od najčešćih razloga zbog kojih se ljudi odlučuju na upotrebu usluga u oblaku. Sada kada bolje razumijemo što je oblak i koje su njegove glavne prednosti, pobliže ćemo razmotriti posao podatkovnih znanstvenika i razvojnih programera koji rade s podacima te kako im oblak može pomoći u rješavanju nekih izazova s kojima se mogu susresti: 

* Pohrana velikih količina podataka: umjesto da kupujete, upravljate i štitite velike poslužitelje, podatke možete pohraniti izravno u oblak pomoću rješenja kao što su Azure Cosmos DB, Azure SQL Database i Azure Data Lake Storage.
* Provođenje integracije podataka: integracija podataka ključan je dio znanosti o podacima koji omogućuje prijelaz od prikupljanja podataka do poduzimanja radnji. Usluge integracije podataka u oblaku omogućuju prikupljanje, pretvorbu i integraciju podataka iz različitih izvora u jedno skladište podataka, uz pomoć alata Data Factory. 
* Obrada podataka: za obradu velikih količina podataka potrebna je velika računalna snaga, a nemaju svi pristup dovoljno snažnim strojevima. Zato mnogi odlučuju izravno iskoristiti golemu računalnu snagu oblaka za pokretanje i implementaciju svojih rješenja. 
* Upotreba usluga analize podataka: usluge u oblaku kao što su Azure Synapse Analytics, Azure Stream Analytics i Azure Databricks pomažu vam da podatke pretvorite u korisne uvide. 
* Upotreba usluga strojnog učenja i podatkovne inteligencije: umjesto da počinjete od nule, možete upotrebljavati algoritme strojnog učenja koje nudi pružatelj usluga u oblaku, uz usluge kao što je AzureML. Možete upotrebljavati i kognitivne usluge kao što su pretvorba govora u tekst, pretvorba teksta u govor, računalni vid i druge.

## Ciljevi učenja i preduvjeti

Nadovežite se na životni ciklus podataka kako biste objasnili kada su udaljeni računalni resursi/i pohrana korisni,
usporedite odgovornosti i troškove usluga u oblaku te utvrdite kada je lokalna
analiza dovoljna. Ovo je istraživačka lekcija u obliku štiva/: račun, implementacija
ni plaćeni resursi nisu potrebni. Sljedeće dvije lekcije ostaju usmjerene na Azure Machine
Learning i klasično strojno učenje na tabličnim podacima.

## Primjeri znanosti o podacima u oblaku 

Pogledajmo nekoliko scenarija kako bismo to učinili konkretnijim. 
 
### Analiza sentimenta na društvenim mrežama u stvarnom vremenu

Ovo je povijesni prikaz arhitekture, a ne vježba koju možete pokrenuti. Na dan
pregleda ovog tečaja (11. prosinca 2026.), podaci s X-a uživo/i Twittera zahtijevaju zaseban
provjereni API pristup, poštivanje uvjeta i odluke o privatnosti i/privoli te o cijenama. Resursi za strujanje u Azureu
mogu također stvarati troškove. Nemojte ih dodjeljivati za istraživački
zadatak ove lekcije; za raspravu o dizajnu upotrijebite statički uzorak s odgovarajućom licencom.

Započet ćemo scenarijem koji često proučavaju oni koji se počinju baviti strojnim učenjem: analizom sentimenta na društvenim mrežama u stvarnom vremenu. 

Recimo da vodite internetsku stranicu s vijestima i želite iskoristiti podatke uživo kako biste saznali koji bi sadržaj mogao zanimati vaše čitatelje. Da biste to utvrdili, možete izraditi program koji u stvarnom vremenu analizira sentiment objava na Twitteru o temama relevantnima za vaše čitatelje. 

Ključni pokazatelji koje ćete pratiti su broj tvitova o određenim temama (i hashtagovima) te sentiment, koji se utvrđuje pomoću analitičkih alata za analizu sentimenta povezanog s navedenim temama. 

Za izradu ovog projekta potrebni su sljedeći koraci: 

* Izradite event hub za ulazne tokove podataka, koji će prikupljati podatke s Twittera 
* Konfigurirajte i pokrenite klijentsku aplikaciju za Twitter koja će pozivati Twitter Streaming API-je 
* Izradite zadatak Stream Analytics 
* Navedite ulazne podatke i upit za zadatak 
* Izradite odredište za izlazne podatke i navedite izlaz zadatka 
* Pokrenite zadatak 

Cijeli postupak pogledajte u [dokumentaciji](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analiza znanstvenih radova

Pogledajmo još jedan primjer projekta koji je izradio [Dmitry Soshnikov](http://soshnikov.com), jedan od autora ovog kurikuluma. 

Dmitry je izradio alat za analizu radova o bolesti COVID-19. Pregledom tog projekta vidjet ćete kako izraditi alat koji iz znanstvenih radova izvlači znanje i uvide te pomaže istraživačima da učinkovito pregledavaju velike zbirke radova.

Pogledajmo različite korake u tom postupku: 

* Izdvajanje i predobrada informacija pomoću usluge [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Upotreba usluge [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) za paralelizaciju obrade
* Pohrana i upit nad informacijama pomoću usluge [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Izradite interaktivnu nadzornu ploču za istraživanje i vizualizaciju podataka pomoću usluge Power BI

Cijeli postupak možete vidjeti na [Dmitryjevu blogu](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Kao što vidite, usluge u oblaku možemo iskoristiti na mnogo načina za provođenje znanosti o podacima. 

## Fusnota

Izvori:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Kviz nakon predavanja

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Zadatak

[Istraživanje tržišta](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->