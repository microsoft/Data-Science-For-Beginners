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
Ključno je pitanje <b>kako pohraniti</b> podatke, odnosno kako ih strukturirati tako da se mogu brže obrađivati. Postoje različite vrste baza podataka koje pohranjuju strukturirane i nestrukturirane podatke, a koje <a href="../../2-Working-With-Data/README.md">ćemo razmotriti u našem tečaju</a>.
</dd>
<dt>Veliki podaci</dt>
<dd>
Često trebamo pohraniti i obraditi vrlo velike količine podataka relativno jednostavne strukture. Postoje posebni pristupi i alati za distribuiranu pohranu tih podataka na računalnom klasteru i njihovu učinkovitu obradu.
</dd>
<dt>Strojno učenje</dt>
<dd>
Jedan je način razumijevanja podataka <b>izgraditi model</b> koji će moći predvidjeti željeni ishod. Razvoj modela na temelju podataka naziva se <b>strojno učenje</b>. Ako želite saznati više, pogledajte naš <a href="https://aka.ms/ml-beginners">program Strojno učenje za početnike</a> koji se bavi tom temom.
</dd>
<dt>Umjetna inteligencija</dt>
<dd>
Umjetna inteligencija (AI) također se oslanja na podatke i uključuje izgradnju vrlo složenih modela koji oponašaju ljudske misaone procese. Strojno učenje jedno je od područja umjetne inteligencije. Metode umjetne inteligencije često nam omogućuju pretvaranje nestrukturiranih podataka (primjerice prirodnog jezika) u strukturirane uvide.
</dd>
<dt>Vizualizacija</dt>
<dd>
Ogromne količine podataka čovjeku su nerazumljive, ali kada pomoću njih izradimo korisne vizualizacije, možemo ih bolje razumjeti i donijeti neke zaključke. Stoga je važno poznavati mnogo načina vizualizacije informacija, što ćemo obraditi u <a href="../../3-Data-Visualization/README.md">odjeljku 3</a> našeg tečaja. Srodna područja također uključuju <b>infografiku</b>i <b>interakciju čovjeka i računala</b> općenito. 
</dd>
</dl>

## Vrste podataka

Kao što smo već spomenuli, podaci su posvuda. Samo ih trebamo prikupiti na odgovarajući način!  Korisno je razlikovati **strukturirane** i **nestrukturirane** podatke. Prvi su obično prikazani u dobro strukturiranom obliku, često kao jedna tablica ili više njih, dok su drugi samo zbirka datoteka. Ponekad možemo govoriti i o **polustrukturiranim** podacima, koji imaju neku vrstu strukture, ali ona može znatno varirati.

| Strukturirani                                                                   | Polustrukturirani                                                                                | Nestrukturirani                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Popis ljudi i njihovih telefonskih brojeva                                      | Stranice Wikipedije s poveznicama                                                                     | Tekst enciklopedije Britannica        |
| Temperatura u svim prostorijama zgrade za svaku minutu u posljednjih 20 godina | Zbirka znanstvenih radova u formatu JSON s autorima, datumom objave i sažetkom | Dijeljeni prostor za datoteke s poslovnim dokumentima     |
| Podaci o dobi i spolu svih ljudi koji ulaze u zgradu                  | Internetske stranice                                                                                 | Izvorni videosignal nadzorne kamere |

## Gdje pronaći podatke

Postoji mnogo mogućih izvora podataka i nemoguće ih je sve navesti! Ipak, spomenimo neka od uobičajenih mjesta na kojima možete pronaći podatke:

* **Strukturirani**
  - **Internet stvari** (IoT), uključujući podatke s različitih senzora, kao što su senzori temperature ili tlaka, pruža mnogo korisnih podataka. Primjerice, ako je poslovna zgrada opremljena IoT senzorima, možemo automatski upravljati grijanjem i rasvjetom kako bismo smanjili troškove. 
  - **Ankete** koje tražimo od korisnika da ispune nakon kupnje ili posjeta mrežnoj stranici.
  - **Analiza ponašanja** može nam, primjerice, pomoći razumjeti koliko duboko korisnik istražuje mrežnu stranicu i koji je uobičajeni razlog njezina napuštanja.
* **Nestrukturirani**
  - **Tekstovi** mogu biti bogat izvor uvida, poput ukupne **ocjene sentimenta**, ili izdvojenih ključnih riječi i semantičkog značenja.
  - **Slike** ili **videozapisi**. Videozapis nadzorne kamere može se upotrijebiti za procjenu prometa na cesti i obavještavanje ljudi o mogućim prometnim gužvama.
  - Web poslužitelja **dnevnici** mogu se koristiti za utvrđivanje stranica našeg web-mjesta koje se najčešće posjećuju i trajanja tih posjeta.
* Polustrukturirani
  - **Društvenih mreža** grafovi mogu biti izvrstan izvor podataka o osobnosti korisnika i potencijalnoj učinkovitosti širenja informacija.
  - Kada imamo mnogo fotografija sa zabave, možemo pokušati izdvojiti podatke o **grupnoj dinamici** izradom grafa ljudi koji se međusobno fotografiraju.

Poznavanjem različitih mogućih izvora podataka možete razmišljati o različitim scenarijima u kojima se tehnike znanosti o podacima mogu primijeniti za bolje razumijevanje situacije i poboljšanje poslovnih procesa. 

## Što možete učiniti s podacima

U znanosti o podacima usredotočujemo se na sljedeće korake u životnom ciklusu podataka:

<dl>
<dt>1) Prikupljanje podataka</dt>
<dd>
Prvi je korak prikupiti podatke. Iako to u mnogim slučajevima može biti jednostavan postupak, primjerice kada podaci iz web-aplikacije pristižu u bazu podataka, ponekad moramo upotrijebiti posebne tehnike. Na primjer, količina podataka s IoT senzora može biti prevelika pa je dobra praksa koristiti završne točke s međuspremnikom, kao što je IoT Hub, za prikupljanje svih podataka prije daljnje obrade.
</dd>
<dt>2) Pohrana podataka</dt>
<dd>
Pohrana podataka može biti izazovna, osobito kada je riječ o velikim podacima. Pri odlučivanju o načinu pohrane podataka ima smisla predvidjeti kako ćete ih u budućnosti željeti pretraživati. Podaci se mogu pohraniti na nekoliko načina:
<ul>
<li>Relacijska baza podataka pohranjuje skup tablica i za njihovo pretraživanje koristi poseban jezik SQL. Tablice su obično organizirane u različite skupine koje se nazivaju sheme. U mnogim slučajevima podatke moramo pretvoriti iz izvornog oblika kako bi odgovarali shemi.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> baza podataka, kao što je <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, ne nameće sheme podacima i omogućuje pohranu složenijih podataka, primjerice hijerarhijskih JSON dokumenata ili grafova. Međutim, NoSQL baze podataka nemaju bogate mogućnosti postavljanja upita koje nudi SQL i ne mogu osigurati referencijalni integritet, odnosno pravila o strukturi podataka u tablicama i odnosima među tablicama.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Podatkovno jezero</a> služi za pohranu velikih zbirki podataka u izvornom, nestrukturiranom obliku. Podatkovna jezera često se koriste za velike podatke kada svi podaci ne mogu stati na jedno računalo pa ih mora pohraniti i obraditi klaster poslužitelja. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> format je podataka koji se često koristi za velike podatke.</li> 
</ul>
</dd>
<dt>3) Obrada podataka</dt>
<dd>
Ovo je najuzbudljiviji dio životnog ciklusa podataka, koji uključuje pretvaranje podataka iz izvornog oblika u oblik koji se može koristiti za vizualizaciju/treniranje modela. Pri radu s nestrukturiranim podacima, kao što su tekst ili slike, možda ćemo morati primijeniti neke tehnike umjetne inteligencije kako bismo izdvojili <b>značajke</b> iz podataka i tako ih pretvorili u strukturirani oblik.
</dd>
<dt>4) Vizualizacija / Ljudski uvidi</dt>
<dd>
Da bismo razumjeli podatke, često ih moramo vizualizirati. Kada imamo na raspolaganju mnogo različitih tehnika vizualizacije, možemo pronaći odgovarajući prikaz koji će nam pružiti uvid. Stručnjak za podatke često se mora „igrati podacima”, više ih puta vizualizirati i tražiti odnose među njima. Također možemo primijeniti statističke tehnike za provjeru hipoteze ili dokazivanje korelacije između različitih podataka.   
</dd>
<dt>5) Treniranje prediktivnog modela</dt>
<dd>
Budući da je krajnji cilj znanosti o podacima omogućiti donošenje odluka na temelju podataka, možemo upotrijebiti tehnike <a href="http://github.com/microsoft/ml-for-beginners">strojnog učenja</a> za izgradnju prediktivnog modela. Zatim ga možemo koristiti za predviđanja na temelju novih skupova podataka slične strukture.
</dd>
</dl>

Naravno, ovisno o konkretnim podacima, neki koraci mogu izostati (primjerice kada podatke već imamo u bazi podataka ili kada nam treniranje modela nije potrebno), a neki se koraci mogu ponoviti više puta (primjerice obrada podataka).

## Digitalizacija i digitalna transformacija

U posljednjem desetljeću mnoge su tvrtke počele shvaćati važnost podataka pri donošenju poslovnih odluka. Da bi se načela znanosti o podacima primijenila u poslovanju, najprije je potrebno prikupiti podatke, odnosno pretvoriti poslovne procese u digitalni oblik. To se naziva **digitalizacija**.  Primjena tehnika znanosti o podacima na te podatke radi usmjeravanja odluka može dovesti do znatnog povećanja produktivnosti (ili čak do zaokreta u poslovanju), a naziva se **digitalna transformacija**.

Razmotrimo primjer. Pretpostavimo da imamo tečaj znanosti o podacima (poput ovoga) koji polaznicima pružamo putem interneta i da ga želimo poboljšati pomoću znanosti o podacima. Kako to možemo učiniti?

Možemo početi pitanjem „Što se može digitalizirati?” Najjednostavnije bi bilo izmjeriti vrijeme potrebno svakom polazniku da završi svaki modul te provjeriti stečeno znanje testom s višestrukim izborom na kraju svakog modula. Izračunom prosječnog vremena završetka za sve polaznike možemo saznati koji im moduli zadaju najviše poteškoća i poraditi na njihovu pojednostavnjenju.

> Moglo bi se reći da ovaj pristup nije idealan jer moduli mogu biti različite duljine. Vjerojatno je pravednije podijeliti vrijeme duljinom modula (izraženom brojem znakova)i umjesto toga usporediti te vrijednosti.

Kada počnemo analizirati rezultate testova s višestrukim izborom, možemo pokušati utvrditi koje pojmove učenici teško razumiju i upotrijebiti te informacije za poboljšanje sadržaja. Da bismo to učinili, testove trebamo osmisliti tako da se svako pitanje odnosi na određeni pojam ili skup znanja.

Ako želimo ići korak dalje, možemo prikazati vrijeme potrebno za svaki modul u odnosu na dobnu kategoriju učenika. Mogli bismo otkriti da je nekim dobnim kategorijama potrebno neprikladno mnogo vremena za dovršetak modula ili da učenici odustaju prije nego što ga dovrše. To nam može pomoći da damo preporuke o dobi za modul i smanjimo nezadovoljstvo ljudi zbog pogrešnih očekivanja.

## 🚀 Izazov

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