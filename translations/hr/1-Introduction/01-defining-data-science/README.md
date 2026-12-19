# Definiranje znanosti o podacima

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definiranje znanosti o podacima - _Vizualna bilješka autora [@nitya](https://twitter.com/nitya)_               |

---

[![Video o definiranju znanosti o podacima](../../../../translated_images/hr/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Što su podaci?

U svakodnevnom životu stalno smo okruženi podacima. Tekst koji sada čitate podatak je. Popis telefonskih brojeva vaših prijatelja u pametnom telefonu također je podatak, kao i trenutačno vrijeme prikazano na vašem satu. Kao ljudi prirodno radimo s podacima kada brojimo novac koji imamo ili pišemo pisma prijateljima.

Međutim, podaci su postali mnogo važniji pojavom računala. Glavna je uloga računala obavljati izračune, ali za to su im potrebni podaci. Stoga moramo razumjeti kako računala pohranjuju i obrađuju podatke.

Pojavom interneta porasla je uloga računala kao uređaja za obradu podataka. Ako razmislite, danas računala sve više koristimo za obradu podataka i komunikaciju, a ne za same izračune. Kada prijatelju pišemo e-poruku ili tražimo informacije na internetu, zapravo stvaramo, pohranjujemo, prenosimo i obrađujemo podatke.
> Možete li se sjetiti kada ste posljednji put upotrijebili računalo za izračunavanje nečega? 

## Što je znanost o podacima?

Na [Wikipediji](https://en.wikipedia.org/wiki/Data_science), **znanost o podacima** definira se kao *znanstveno područje koje primjenjuje znanstvene metode za izdvajanje znanja i uvida iz strukturiranih i nestrukturiranih podataka te primjenjuje znanje i primjenjive uvide iz podataka u širokom rasponu područja primjene*. 

Ova definicija ističe sljedeće važne aspekte znanosti o podacima:

* Glavni je cilj znanosti o podacima **izdvojiti znanje** iz podataka, odnosno **razumjeti** podatke, pronaći skrivene odnose i izgraditi **model**.
* Znanost o podacima koristi **znanstvene metode**, kao što su vjerojatnost i statistika. Zapravo, kada je pojam *znanost o podacima* prvi put uveden, neki su tvrdili da je to samo nov, pomodan naziv za statistiku. Danas je očito da je to područje mnogo šire.    
* Stečeno znanje treba primijeniti kako bi se dobili **primjenjivi uvidi**, odnosno praktični uvidi koji se mogu primijeniti u stvarnim poslovnim situacijama.
* Trebali bismo moći raditi i sa **strukturiranim** i s **nestrukturiranim** podacima. Različitim vrstama podataka vratit ćemo se kasnije u tečaju.
* **Područje primjene** važan je pojam, a stručnjacima za podatke često je potrebna barem određena razina stručnosti u području problema, primjerice u financijama, medicini, marketingu itd.

> Još jedan važan aspekt znanosti o podacima jest proučavanje načina prikupljanja, pohrane i obrade podataka pomoću računala. Dok nam statistika daje matematičke temelje, znanost o podacima primjenjuje matematičke koncepte kako bi iz podataka doista izvukla uvide.

Jedan od načina (koji se pripisuje [Jimu Grayu](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) promatranja znanosti o podacima jest da je smatramo zasebnom paradigmom znanosti:

* **Empirijska**, u kojoj se uglavnom oslanjamo na opažanja i rezultate eksperimenata
* **Teorijska**, u kojoj novi koncepti nastaju iz postojećeg znanstvenog znanja
* **Računalna**, u kojoj otkrivamo nova načela na temelju računalnih eksperimenata
* **Vođena podacima**, koja se temelji na otkrivanju odnosa i obrazaca u podacima  

## Druga srodna područja

Budući da su podaci sveprisutni, i sama znanost o podacima široko je područje koje se dotiče mnogih drugih disciplina.

<dl>
<dt>Baze podataka</dt>
<dd>
Ključno je razmotriti <b>kako pohraniti</b> podatke, odnosno kako ih strukturirati tako da se mogu brže obrađivati. Postoje različite vrste baza podataka koje pohranjuju strukturirane i nestrukturirane podatke, a koje ćemo <a href="../../2-Working-With-Data/README.md">obraditi na našem kolegiju</a>.
</dd>
<dt>Veliki podaci</dt>
<dd>
Često je potrebno pohraniti i obraditi vrlo velike količine podataka relativno jednostavne strukture. Postoje posebni pristupi i alati za pohranu tih podataka na distribuiran način u računalnom klasteru i njihovu učinkovitu obradu.
</dd>
<dt>Strojno učenje</dt>
<dd>
Jedan od načina za razumijevanje podataka jest <b>izgraditi model</b> koji će moći predvidjeti željeni ishod. Razvoj modela na temelju podataka naziva se <b>strojnim učenjem</b>. Možete pogledati naš <a href="https://aka.ms/ml-beginners">Nastavni plan za strojno učenje za početnike</a> kako biste saznali više o tome.
</dd>
<dt>Umjetna inteligencija</dt>
<dd>
Umjetna inteligencija (UI) razvija sustave koji izvršavaju zadatke poput zaključivanja, percepcije i obrade jezika. Neki pristupi koriste modele naučene iz podataka, a drugi izričita pravila. Strojno učenje jedno je od područja umjetne inteligencije. Ti sustavi mogu pomoći u izdvajanju strukturiranih informacija iz teksta ili slika, no njihova predviđanja ne pokazuju razumijevanje nalik ljudskom.
</dd>
<dt>Vizualizacija</dt>
<dd>
Ogromne količine podataka čovjeku su neshvatljive, no kada na temelju tih podataka izradimo korisne vizualizacije, možemo ih bolje razumjeti i izvući neke zaključke. Stoga je važno poznavati mnoge načine vizualizacije informacija – nešto što ćemo obraditi u <a href="../../3-Data-Visualization/README.md">3. poglavlju</a> našeg kolegija. Povezana područja uključuju <b>Infografiku</b>, kao i <b>interakciju čovjeka i računala</b> općenito. 
</dd>
</dl>

## Vrste podataka

Kao što smo već spomenuli, podaci su posvuda. Korisno je razlikovati između **strukturiranih** i **nestrukturiranih** prikaza. Strukturirani podaci slijede definiranu shemu, često u obliku tablice ili zbirke tablica. Nestrukturirani sadržaj, poput proze ili slike, ne slijedi izravno tabličnu shemu. **Polustrukturirani** podaci koriste značajke kao što su imenovana polja ili oznake, a da pritom ne moraju dijeliti jedan fiksni raspored tablice. Datoteka može sadržavati bilo koji od ovih prikaza.

| Strukturirani                                                                   | Polustrukturirani                                                                                | Nestrukturirani                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Popis osoba s njihovim telefonskim brojevima                                      | Stranice Wikipedije s poveznicama                                                                     | Tekst Encyclopedije Britannice        |
| Temperatura u svim prostorijama zgrade svake minute tijekom posljednjih 20 godina | Zbirka znanstvenih radova u JSON formatu s autorima, datumom objave i sažetkom | Dijeljena mapa s korporativnim dokumentima     |
| Broj posjetitelja koji ulaze u zgradu po satu                              | Internetske stranice                                                                                 | Slike koje se upotrebljavaju uz dopuštenje             |

## Gdje pronaći podatke

Postoji mnogo mogućih izvora podataka i nemoguće ih je sve navesti! Ipak, spomenimo neka od uobičajenih mjesta na kojima možete pronaći podatke:

* **Strukturirani**
  - **Internet stvari** (IoT), uključujući podatke s različitih senzora, kao što su senzori temperature ili tlaka, pruža mnogo korisnih podataka. Primjerice, ako je poslovna zgrada opremljena IoT senzorima, možemo automatski upravljati grijanjem i rasvjetom kako bismo smanjili troškove. 
  - **Ankete** koje tražimo od korisnika da ispune nakon kupnje ili nakon posjeta web-mjestu.
  - **Analiza ponašanja** može nam, primjerice, pomoći da razumijemo koliko duboko korisnik istražuje web-mjesto i koji je tipičan razlog njegova napuštanja.
* **Nestrukturirani**
  - **Tekstovi** mogu biti bogat izvor uvida, kao što je ukupna **ocjena sentimenta**, ili izdvajanje ključnih riječi i semantičkog značenja.
  - **Slike** ili **videozapisi**. Videozapis s nadzorne kamere može se koristiti za procjenu prometa na cesti i obavještavanje ljudi o mogućim prometnim gužvama.
* **Polustrukturirani**
  - Web-poslužiteljski **zapisnici**, kao što su JSON zapisi, mogu pomoći u brojanju zahtjeva za različite stranice. Sama vremenska oznaka zahtjeva ne govori nam koliko je dugo netko čitao stranicu.
  - **Zapisi s društvenih mreža** mogu opisivati veze i interakcije. Oni ne utvrđuju nečiju osobnost ni namjere. Osobne podatke prikupljajte i analizirajte samo uz odgovarajuću svrhu i dopuštenje.

Poznavanjem različitih mogućih izvora podataka možete razmišljati o različitim scenarijima u kojima se tehnike znanosti o podacima mogu primijeniti za bolje razumijevanje situacije i poboljšanje poslovnih procesa. 

## Što možete učiniti s podacima

U znanosti o podacima usredotočujemo se na sljedeće korake u životnom ciklusu podataka:

<dl>
<dt>1) Prikupljanje podataka</dt>
<dd>
Prvi je korak prikupiti podatke. Iako je to u mnogim slučajevima jednostavan postupak, primjerice kada podaci iz web-aplikacije pristižu u bazu podataka, ponekad moramo primijeniti posebne tehnike. Primjerice, podataka s IoT senzora može biti previše, pa je dobro upotrijebiti međuspremničke krajnje točke kao što je IoT Hub kako bi se prikupili svi podaci prije daljnje obrade.
</dd>
<dt>2) Pohrana podataka</dt>
<dd>
Pohrana podataka može biti zahtjevna, osobito kada je riječ o velikim podacima. Pri odlučivanju o načinu pohrane podataka ima smisla unaprijed razmotriti kako ćete ih ubuduće htjeti dohvaćati. Podatke je moguće pohraniti na nekoliko načina:
<ul>
<li>Relacijska baza podataka pohranjuje skup tablica i za njihovo dohvaćanje upotrebljava poseban jezik nazvan SQL. Tablice su obično organizirane u različite grupe koje se nazivaju shemama. U mnogim slučajevima podatke moramo pretvoriti iz izvornog oblika kako bi odgovarali shemi.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> sustavi mogu pohranjivati dokumente, parove ključ-vrijednost, grafove ili druge modele. Primjerice, Azure Cosmos DB for NoSQL pohranjuje JSON dokumente i podržava upite nalik SQL-u. Provjera valjanosti sheme, spajanja i ograničenja veza razlikuju se ovisno o proizvodu; fleksibilna shema ne uklanja potrebu za provjerom valjanosti podataka.</li>
<li>Jedno <a href="https://en.wikipedia.org/wiki/Data_lake">jezero podataka</a> može sadržavati strukturirane, polustrukturirane i nestrukturirane podatke u izvornom ili obrađenom obliku. Za velike zbirke možda će biti potrebna distribuirana obrada. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, primjerice, format je usmjeren na stupce za strukturirane tablične podatke koji se često pohranjuju u jezeru podataka.</li>
</ul>
</dd>
<dt>3) Obrada podataka</dt>
<dd>
Ovo je najuzbudljiviji dio putovanja podataka, koji obuhvaća pretvaranje podataka iz izvornog oblika u oblik koji se može upotrijebiti za vizualizaciju/treniranje modela. Pri radu s nestrukturiranim podacima kao što su tekst ili slike možda ćemo morati primijeniti neke tehnike umjetne inteligencije kako bismo izdvojili <b>značajke</b> iz podataka i tako ih pretvorili u strukturirani oblik.
</dd>
<dt>4) Vizualizacija / Ljudski uvidi</dt>
<dd>
Često moramo vizualizirati podatke kako bismo ih razumjeli. Različiti prikazi mogu otkriti obrasce, nedostatke ili neočekivane vrijednosti. Statističke tehnike pomažu u procjeni hipoteza i kvantificiranju povezanosti, no uočena korelacija ne dokazuje uzročnost.
</dd>
<dt>5) Treniranje prediktivnog modela</dt>
<dd>
Budući da je krajnji cilj znanosti o podacima omogućiti donošenje odluka na temelju podataka, možda ćemo htjeti primijeniti tehnike <a href="http://github.com/microsoft/ml-for-beginners">strojnog učenja</a> za izradu prediktivnog modela. Zatim ga možemo upotrijebiti za predviđanja na temelju novih skupova podataka slične strukture.
</dd>
</dl>

Naravno, ovisno o konkretnim podacima, neki koraci mogu izostati (primjerice kada podatke već imamo u bazi podataka ili kada nam treniranje modela nije potrebno), a neki se koraci mogu ponoviti više puta (primjerice obrada podataka).

## Digitalizacija i digitalna transformacija

U posljednjem desetljeću mnoge su tvrtke počele shvaćati važnost podataka pri donošenju poslovnih odluka. Da bi se načela znanosti o podacima primijenila u poslovanju, najprije je potrebno prikupiti podatke, odnosno pretvoriti poslovne procese u digitalni oblik. To se naziva **digitalizacija**.  Primjena tehnika znanosti o podacima na te podatke radi usmjeravanja odluka može dovesti do znatnog povećanja produktivnosti (ili čak do zaokreta u poslovanju), a naziva se **digitalna transformacija**.

Razmotrimo primjer. Pretpostavimo da imamo tečaj znanosti o podacima (poput ovoga) koji polaznicima pružamo putem interneta i da ga želimo poboljšati pomoću znanosti o podacima. Kako to možemo učiniti?

Možemo početi pitanjem „Što se može digitalizirati?” Najjednostavnije bi bilo izmjeriti vrijeme potrebno svakom polazniku da završi svaki modul te provjeriti stečeno znanje testom s višestrukim izborom na kraju svakog modula. Izračunom prosječnog vremena završetka za sve polaznike možemo saznati koji im moduli zadaju najviše poteškoća i poraditi na njihovu pojednostavnjenju.

> Moglo bi se reći da ovaj pristup nije idealan jer moduli mogu biti različite duljine. Vjerojatno je pravednije podijeliti vrijeme duljinom modula (izraženom brojem znakova)i umjesto toga usporediti te vrijednosti.

Kada počnemo analizirati rezultate testova s višestrukim izborom, možemo pokušati utvrditi koje pojmove učenici teško razumiju i upotrijebiti te informacije za poboljšanje sadržaja. Da bismo to učinili, testove trebamo osmisliti tako da se svako pitanje odnosi na određeni pojam ili skup znanja.

Mogli bismo usporediti i obrasce dovršavanja u različitim uvjetima učenja, primjerice ovisno o vrsti uređaja ili dostupnosti mirnog prostora za učenje, kada se ti podaci mogu prikupiti na odgovarajući način. Samo vrijeme dovršavanja ne mjeri sposobnost: na njega mogu utjecati prethodno iskustvo, pristupačnost, prekidi i kvaliteta internetske veze. Prije izmjena tečaja kombinirajte ta mjerenja s povratnim informacijama polaznika koje daju dobrovoljno, umjesto da isključujete polaznike na temelju dobi ili neke druge demografske kategorije.

## Ciljevi učenja i preduvjeti

Opisat ćete proces znanosti o podacima, razlikovati opažanje od opravdanog zaključka i pratiti tekstualni primjer od prikupljanja do vizualizacije. Nije potrebno prethodno znanje statistike; osnovno poznavanje Pythona korisno je za rad s izbornom bilježnicom. Upotrijebite glavni [vodič za instalaciju](../../INSTALLATION.md).

Prije prikupljanja podataka odredite svrhu, dozvole i razdoblje čuvanja. Korisna analiza može završiti jasnom vizualizacijom ili odlukom; treniranje prediktivnog modela nije uvijek nužno.

## 🚀 Izazov

### Postavljanje i očekivani rezultat

Slijedite korijenski [vodič za instalaciju](../../INSTALLATION.md) i instalirajte njegove preduvjete prije odabira jezgre bilježnice. Pokrenite svaku bilježnicu iz njezina vlastitog direktorija. Pristup Wikipediji uživo potreban je prema zadanim postavkama; u bilježnici je objašnjeno kako navesti spremljeni HTML članak pomoću `WIKIPEDIA_HTML` kada ste izvan mreže. Nedostupan članak predstavlja blokirani korak dohvaćanja, a ne uspješnu analizu s praznim rezultatom.

Bilježnica generira neprazan tekst članka, ocjene ključnih riječi, stupčasti grafikon i oblak riječi u `outputs` (ili `COURSE_OUTPUT_DIR`). Nikad ne prepisuje praćenu ilustraciju. Bilježnica [s referentnim primjerom](solution/notebook.ipynb) analizira strojno učenje; poredak ovisi o dohvaćenom članku. Usporedite barem tri fraze i objasnite zašto ocjena ključne riječi nije znanstveni zaključak.

U ovom ćemo izazovu pokušati pronaći pojmove povezane s područjem podatkovne znanosti analizom tekstova. Preuzet ćemo članak s Wikipedije o podatkovnoj znanosti, preuzeti i obraditi tekst, a zatim izraditi oblak riječi poput ovoga:

![Oblak riječi za podatkovnu znanost](../../../../translated_images/hr/ds_wordcloud.664a7c07dca57de0.webp)

Posjetite [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') kako biste pregledali kod. Možete i pokrenuti kod te vidjeti kako izvodi sve transformacije podataka u stvarnom vremenu. 

> Ako ne znate kako pokrenuti kod u Jupyter Notebooku, pogledajte [ovaj članak](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Zadaci

* **Zadatak 1**: Izmijenite gornji kod kako biste pronašli povezane pojmove za područja **velikih podataka** i **strojnog učenja**
* **Zadatak 2**: [Razmislite o scenarijima podatkovne znanosti](assignment.md)

## Zasluge

Ovu je lekciju s ♥️ izradio [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->