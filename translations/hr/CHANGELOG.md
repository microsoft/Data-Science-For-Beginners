# Dnevnik promjena

Ovaj dnevnik bilježi promjene u nastavnom programu na engleskom jeziku koje utječu na polaznike i
provjere kojima se on održava. Počnite od najnovijeg unosa ako se
vraćate tečaju.

Za raspored prolaska kroz lekcije upotrijebite [vodič za učenje](study_guide.md).
Za ponovljive naredbe i ograničenja svake provjere pogledajte
[VALIDATION.md](VALIDATION.md). Unos za neobjavljenu verziju ne znači da su
promjene već spojene ili uvedene.

## Neobjavljeno

Pitanja o tečaju i postavljanju sada se postavljaju na
[namjenskom kanalu na Discordu](https://aka.ms/foundry/discord).
Ponovljive greške i zahtjevi za nove značajke i dalje se prijavljuju putem GitHub Issues, a sigurnosne
prijave ostaju privatne, kako je opisano u datoteci `SECURITY.md`.

Ovi naknadni ispravci za Studio i napomene o provjeri nisu uključeni u
spojeno ažuriranje u nastavku.

### Naknadne izmjene za Studio

- **Izgled PDF-a**: Dodane su bočne margine i osigurano da naslovi ostanu uz sadržaj koji
  slijedi radi bolje čitljivosti izvezenog tečaja.
- **Upute za prijavu u Studio**: Dodane su upute za prijavu putem punog preglednika i provjere
  da Studio koristi odobreni račun, umjesto pretpostavke da dijeli identitet
  s CLI-jem.
- **Dokazi provjere posluživanja**: Ispravljena naknadna provjera u aktivnom okruženju potvrdila je ispravne
  i neispravne zahtjeve putem SDK-a i autentificiranog HTTPS-a, uz
  potvrđeno čišćenje ograničenog opsega. Dokazi iz sučelja Studija ostaju odvojeni od ovih
  provjera aktivnog posluživanja i izvanmrežnih regresijskih testova obrade pogrešaka.
- **Prijenos podataka u Studio**: Ispravljene su upute koje su se odnosile samo na CSV za trenutačni
  čarobnjak Table (mltable) . Prenesite samo pripremljenu mapu za treniranje koja sadrži
  CSV i pripadajuće `MLTable` upute za čitanje; izdvojene podatke zadržite lokalno.
- **Shema ciljne varijable klasifikacije**: Pomoćni alat za pripremu sada izričito
  pretvara `DEATH_EVENT` u cijeli broj u uputama za MLTable. Studio je
  odbio oznake izvedene kao decimalne brojeve iako su im vrijednosti bile 0 i 1.
  Ispravak ne mijenja bajtove CSV-a ni izdvojeni skup; postojeća sredstva
  zahtijevaju novu verziju umjesto prepisivanja pripadajućih datoteka. Studio je potvrdio
  ispravljenu ciljnu varijablu tipa Integer. Vodič također ponovno odabire ažurirana sredstva
  i provjerava validacijske podskupove nakon promjene odabira podataka.
- **Ograničenja poslova u Studiju**: Dokumentirani su minimalno vremensko ograničenje od 15 minuta po pokušaju u sučelju
  i njegova zasebna kontrola za slaganje modela. Petominutni pokušaji SDK-a i
  izričito isključivanje obiju ansamblskih metoda pripadaju drugom profilu;
  ni vremenska ograničenja pretraživanja ni klaster s minimumom od nula ne jamče gornju granicu potrošnje.
- **Pregled rezultata u Studiju**: Dokazi koji su prikazivali samo navigaciju zamijenjeni su
  dovršenim eksperimentom pokrenutim putem preglednika, tumačenjem matrice zabune,
  pregledom izvođenja u MLflowu i registracijom modela. Napredne upute za implementaciju
  sada razlikuju podršku za prilagođeno bodovanje putem Entre/od dostupnosti
  točne verzije kuriranog okruženja; verzija koja nije navedena zahtijeva
  izričitu pričuvnu opciju putem SDK-a, a ne neprovjereno novije izvršno okruženje.
- **Dokazi posluživanja iz Studija**: Model treniran u Studiju provjeren je putem SDK-a
  i autentificiranog HTTPS-a s ispravnim i neispravnim zahtjevima. Ploča
  Test u pregledniku umjesto toga prikazala je mrežnu pogrešku; vodič bilježi ovaj
  neriješeni postupak u sučelju bez tvrdnje da provjere servisa dokazuju
  inferenciju u pregledniku ili predlaganja slabije autentifikacije.

## 2026-12-11

Ažuriranje engleskog sadržaja spojeno je u
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Zadržava postojeću strukturu od 20 lekcija i smjer klasičnog strojnog učenja u Azure Machine Learningu
uz ažuriranje primjera, objašnjenja i provjera.

Prijevodi i generirani dijelovi prijevoda nisu obuhvaćeni ovim ažuriranjem.
Postojeći zadaci za polaznike ostaju zadaci: namjerno ostavljene oznake TODO ne popunjavaju se
samo kako bi automatizirane provjere prošle.

### Dodano

- **Vodič za učenje za početnike**: Desetotjedni plan, kontrolne točke u lekcijama, postupni
  primjeri u Pythonu, objašnjenja za vježbu i neobavezni Microsoftovi
  početnički tečajevi za nastavak učenja.
- **Jasno definirana pokrivenost provjerama**: Popisi razlikuju izvršive
  referentne primjere, postavke vježbi, prazne početne predloške i zasebne R/putanje u oblaku.
  Bilježnice se izvršavaju u novim jezgrama, a rezultati se zapisuju izvan
  lokalne kopije repozitorija.
- **Regresijske provjere**: Testovi obuhvaćaju uvodne skripte, lokalne SQL testne podatke,
  statistiku, pripremu u pandas-u, izračune u R-u, grafikone, kvizove, putanje
  u pregledniku, ponašanje grafova, isporuku PDF-a i izvanmrežne ugovore Azure SDK-a.
- **Kontrole kvalitete Markdowna i radnih tijekova**: Provjere ograničene na engleski jezik obuhvaćaju
  strukturu dokumenata i lokalne reference. Provjere PR-ova također potvrđuju ugovore radnih tijekova,
  sintaksu radnih tijekova i čišćenje preglednika u slučaju neuspjeha.
- **Provjere stvarnim mehanizmom za proračunske tablice**: Privremene kopije radnih knjiga
  ponovno se izračunavaju, a njihovi se grafikoni iscrtavaju u Linux CI profilu; slučajevi s promijenjenim ulaznim podacima
  otkrivaju neažurne rezultate formula i nizove podataka u grafikonima.
- **Neobavezna provjera NoSQL-a**: Zaseban profil i pokretač za Cosmos SDK provjeravaju
  uvoze, upite i slučajeve odbijanja iz lekcije. U PR-ovima se izvode samo izvanmrežne
  provjere testnih podataka/i izolacije; testiranje u aktivnom okruženju zahtijeva ovlašteno namjensko
  odredište i jasno dodijeljenu odgovornost za čišćenje.
- **Ponovljivi profili**: Provjere za Linux i Windows obuhvaćaju Python 3.12, 3.13
  i točnu nastavnu osnovnu verziju 3.13.5, uz zasebnu provjeru
  kompatibilnosti s pandas 3. Starija točna osnovna verzija nije preporuka da se
  izbjegavaju aktualne sigurnosne zakrpe.

### Promijenjeno

- **Lekcije o klasičnom Azure ML-u**: Zastarjeli radni tijek SDK v1 zamijenjen je
  klijentima SDK v2, verzioniranim ulaznim podacima, ograničenim AutoML poslovima i autentificiranim
  ugovorima za krajnje točke. Izričito su navedeni dopuštenja u oblaku, kvote, ograničenja vremena izvođenja i
  čišćenje.
- **Smjernice za učenje**: Ažurirane su upute za postavljanje, otklanjanje poteškoća i
  nastavnike, uključujući činjenicu da Dev Container nije pohranjen u repozitoriju,
  trenutačno ponašanje pri razvoju kvizova i mrežne potrebe Docsifyja.
- **Kontekst alata i servisa**: Razlikovani su povijesni resursi i
  ugašeni servisi od podržanih putanja učenja. Povezani materijal o generativnoj umjetnoj inteligenciji
  neobavezan je nastavak, a ne zamjena za klasično strojno učenje.
- **Smjernice za održavatelje**: Ažurirana je datoteka `AGENTS.md` kako bi opisivala stvarna
  okruženja, granice sadržaja na engleskom jeziku, popise izvora i odgovornosti
  za provjeru.

### Ispravljeno

- **Analiza i priprema**: Ispravljena su statistička objašnjenja, SQL
  primjeri, ponašanje agregacije/i imputacije u pandas-u, rukovanje kalendarom i
  putanje koje su ovisile o početnom direktoriju terminala. Imputacija srednjom vrijednošću
  sada ispravno objašnjava srednje vrijednosti po stupcima i stupce u kojima sve vrijednosti nedostaju.
- **Tumačenje podataka**: Razlikovani su broj vrsta i
  gustoća populacije, kategorija gotovo ugroženih i kategorije ugroženih vrsta, povezanost i
  uzročnost te sentiment teksta i dokazi o mentalnom stanju osobe.
- **Vizualizacija i kvizovi**: Ispravljene su veze u referentnim grafovima,
  tumačenje grafikona i dvosmisleni ili netočni ključevi odgovora na engleskom jeziku uz
  zadržavanje identifikatora kvizova i namjernog početnog stanja.
- **Isporuka**: Zamijenjena je zastarjela konfiguracija usmjeravanja za Static Web Apps,
  ponovno je izgrađen izlaz kviza koji se prati u repozitoriju i pojačane su provjere PDF-a/i poveznica.
- **Popis izvora**: Isključeni su generirani direktoriji `artifacts` kako se lokalni
  rezultati provjere ne bi zamijenili za izvor nastavnog programa.
- **Ugovori za posluživanje**: Dodan je prilagodnik za bodovanje koji uvažava potpis modela,
  strukturirani odgovori na neispravne zahtjeve, provjereni metapodaci artefakata modela
  i ograničeno čekanje na operacije u Azureu. Dokazi iz aktivnog okruženja ostaju odvojeni od
  izvanmrežnih regresijskih testova obrade pogrešaka.

### Sigurnosna osnova i objedinjavanje

- **Sigurnosni preduvjet**: Ovaj rad uključuje ranije sigurnosno ažuriranje
  u [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  uključujući nadjačavanje `css-what` . To je ažuriranje preduvjet, a ne novi
  sigurnosni ispravak uveden ovim dnevnikom promjena.
- **Sigurnost Markdown ovisnosti**: Matematička ovisnost validatora ograničena je na
  zakrpani KaTeX 0.18.2 i dodane su regresijske provjere za naslijeđene postavke
  povjerenja, bez promjene postojećeg profila kompatibilnosti korisničkog sučelja.
- **Jedan PR za ažuriranje**: Odabrana komplementarna poboljšanja iz
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  uključena su u #877. Duplikat je zatvoren uz očuvanje pripadajuće grane i
  povijesti.
- **Zadržani ispravci suradnika**: Korisna namjera PR-a
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  autora @kmsudhir i PR-ova
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  autora @aman7052 obuhvaćena je objedinjenim ažuriranjem, uključujući
  objašnjenje srednje vrijednosti po stupcima. Ti su PR-ovi nakon pregleda i potvrde
  zatvoreni jer ih je zamijenilo objedinjeno ažuriranje, a njihove su grane sačuvane.

### Granice provjere

- **Lokalne provjere i aktivni servisi nisu isto**: Uspješna izgradnja ili
  izvanmrežni test SDK-a ne potvrđuju dopuštenja u Azureu, registraciju modela,
  inferenciju u implementiranom sustavu ni trenutačno sučelje Studija.
- **Ponašanje proračunskih tablica i preglednika treba provjeriti izvođenjem**: Struktura radne knjige
  nije dokaz ponovnog izračuna, a uspješno učitana prazna stranica preglednika nije
  dokaz da putanje i interakcije u tečaju rade.
- **Dokazi pripadaju određenoj reviziji**: Zabilježite točne naredbe, verzije
  softvera, rezultate i neriješene provjere za testirani commit. Upotrijebite
  trenutačne dokaze iz PR-a umjesto da starije uspješno izvođenje smatrate dokazom
  za kasnije izmjene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->