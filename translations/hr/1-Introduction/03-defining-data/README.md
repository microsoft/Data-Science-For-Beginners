# Definiranje podataka

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definiranje podataka - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Podaci se sastoje od činjenica, opažanja i mjerenja kojima se istražuju pitanja i podupire donošenje informiranih odluka. Jedna **podatkovna točka** označava pojedinačno opažanje ili vrijednost unutar **skupa podataka**, zbirke povezanih podataka. Skupovi podataka imaju različite formate i strukture ovisno o izvoru i svrsi. Primjerice, mjesečne zarade mogu biti u proračunskoj tablici, dok pametni sat može bilježiti mjerenja otkucaja srca u formatu JavaScript Object Notation (**JSON**), tekstnom formatu za imenovane vrijednosti i ugniježđene objekte. Jedan skup podataka može sadržavati nekoliko vrsta podataka.

Ova lekcija se fokusira na identificiranje i klasifikaciju podataka prema njihovim karakteristikama i izvorima.

## Ciljevi učenja i preduvjeti

Nakon uvodnih lekcija klasificirat ćete prikaze podataka, razlikovati količine od kodova kategorija te objasniti primarne i sekundarne podatke iz perspektive istraživača. Programiranje nije potrebno. Vježbajte obrazlagati klasifikaciju umjesto da pamtite nastavke datoteka.

## [Predavanje kviz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Kako se podaci opisuje

### Neobrađeni podaci

Sirovi podaci podaci su sačuvani u obliku u kojem su prikupljeni, prije transformacija koje se primjenjuju za analizu. Već mogu imati strukturu: izvorni CSV izvoz senzora i dalje je sirovi podatak. Prije izmjena provjerite izvorni format, mjerne jedinice i nedostajuće vrijednosti te sačuvajte izvornu kopiju. Strukturirani, polustrukturirani i nestrukturirani opisuju organizaciju podataka, a ne to jesu li podaci analizirani.

### Kvantitativni podaci

Kvantitativni podaci su numerička opažanja unutar skupa podataka i mogu se tipično analizirati, mjeriti i matematički koristiti. Neki primjeri kvantitativnih podataka su: populacija neke zemlje, visina osobe ili kvartalni prihodi tvrtke. Uz dodatnu analizu, kvantitativni podaci mogu se koristiti za otkrivanje sezonskih trendova indeksa kvalitete zraka (AQI) ili procjenu vjerojatnosti prometnog špica na uobičajeni radni dan.

### Kvalitativni podaci

Kvalitativni podaci opisuju kategorije ili svojstva, a ne količine. Kategorije se mogu objektivno zabilježiti (model automobila) ili subjektivno (mišljenje neke osobe). Broj telefona je identifikator, a ne količina: izračunavanje prosjeka brojeva telefona nema korisno značenje. Pohranite identifikatore kao nizove znakova kako biste sačuvali početne nule i međunarodne predbrojeve. Vremenske oznake vremenski su podaci: razlike između vremenskih oznaka mogu mjeriti trajanja. Komentari u slobodnom tekstu kvalitativni su sadržaj, ali ne nužno i fiksni skup kategorija.

### Strukturirani podaci

Strukturirani podaci slijede definiranu shemu, najčešće organiziranu u retke i stupce. Svaki stupac ima imenovano značenje i očekivani tip. Pravila provjere valjanosti pomažu osigurati korisne vrijednosti: polje za telefonski broj može zahtijevati međunarodni prefiks i odgovarajući broj znamenki, a pohrana vrijednosti kao teksta omogućuje očuvanje `+` i vodećih nula. Pravilo treba odgovarati svrsi i osobama koje su njime obuhvaćene, umjesto da se pretpostavlja kako je format svake zemlje jednak.

Prednost strukturiranih podataka je što se mogu organizirati na način da se mogu povezati s drugim strukturiranim podacima. Međutim, budući da su podaci dizajnirani da budu organizirani na specifičan način, promjene u cjelokupnoj strukturi mogu zahtijevati mnogo truda. Na primjer, dodavanje stupca za e-poštu u tablicu kupaca koji ne smije biti prazan znači da ćete morati osmisliti kako te vrijednosti dodati postojećim redovima kupaca u skupu podataka.

Primjeri strukturiranih podataka: proračunska tablica dosljedno organizirana u tabličnom obliku, relacijska tablica ili izvezene bankovne transakcije s fiksnom shemom. Telefonski broj vrijednost je polja, a ne struktura skupa podataka; skenirani bankovni izvod slika je, a ne tablica, sve dok se njegov sadržaj ne izdvoji.

### Nestrukturirani podaci

Nestrukturirani sadržaj ne uklapa se izravno u fiksnu tablicu polja. Primjeri uključuju tekst komentara korisnika, audiozapis ili fotografiju. Te datoteke i dalje imaju tehničke formate i pravila kodiranja; „nestrukturirano” ne znači „bez ikakve strukture”.

Kako biste analizirali ovaj sadržaj kao tablicu, najprije možete izdvojiti značajke kao što su broj riječi ili dimenzije slike. Sačuvajte izvorni sadržaj i dokumentirajte kako su te značajke izvedene. Zapis senzora s imenovanim poljima temperature i tlaka obično je strukturiran ili polustrukturiran, čak i ako neke vrijednosti nedostaju ili su nevaljane.

Primjeri nestrukturiranih podataka: tekstualne datoteke, tekstualne poruke, video datoteke

### Polustrukturirani podaci

Polustrukturirani podaci imaju značajke koje ih čine kombinacijom strukturiranih i nestrukturiranih podataka. Obično ne slijede format redaka i stupaca, ali su organizirani na način koji se smatra strukturiranim i mogu slijediti fiksni format ili skup pravila. Struktura varira među izvorima, od jasno definiranih hijerarhija do fleksibilnijih formata koji omogućuju jednostavnu integraciju novih informacija. Metapodaci su indikatori koji pomažu odrediti kako su podaci organizirani i pohranjeni i imate različite nazive ovisno o vrsti podataka. Neki uobičajeni nazivi metapodataka su oznake, elementi, entiteti i atributi. Na primjer, tipična e-mail poruka ima predmet, tijelo i skup primatelja te može biti organizirana po tome tko ju je poslao ili kada.

Primjeri polustrukturiranih podataka: HTML i ugniježđeni JavaScript Object Notation (JSON). CSV s dosljednim stupcima obično je strukturirani tablični podatak; JSON dokument može biti usklađen i sa strogom shemom. Klasificirajte stvarni prikaz i polja, a ne samo datotečni nastavak. Jedan skup podataka može sadržavati kvantitativne iznose, kategoričke identifikatore i nestrukturirane komentare.

## Izvori podataka

Izvor podataka mjesto je na kojem su podaci nastali ili su pribavljeni. **Primarni podaci** prikupljaju se izravno za trenutačno istraživanje istraživača; **sekundarni podaci** prikupljeni su ranije ili ih je prikupio netko drugi pa se ponovno upotrebljavaju. Razlika ovisi o tome tko postavlja pitanje i zašto su podaci prikupljeni, a ne o tome jesu li pristigli putem API-ja ili datoteke. Opažanja iz prašume mogu biti primarni podaci za terenski istraživački tim, a sekundarni za drugi tim koji ih ponovno upotrebljava.

Baze podataka su čest izvor i oslanjaju se na sustav za upravljanje bazama podataka koji domaćini i održavaju podatke gdje korisnici koriste naredbe zvane upiti za istraživanje podataka. Datoteke kao izvori podataka mogu biti audio, slikovne i video datoteke kao i proračunske tablice poput Excela. Internetski izvori su česta lokacija za pohranu podataka, gdje se mogu pronaći baze podataka kao i datoteke. Sučelja za programiranje aplikacija, poznata kao API-ji, omogućuju programerima stvaranje načina za dijeljenje podataka s vanjskim korisnicima putem interneta, dok proces web scrapinga izvlači podatke s web stranice. [Lekcije u radu s podacima](../../../../../../../../../2-Working-With-Data) fokusiraju se na korištenje raznih izvora podataka.

## Zaključak

U ovoj lekciji smo naučili:

- Što su podaci
- Kako se podaci opisuju
- Kako se podaci klasificiraju i kategoriziraju
- Gdje se podaci mogu pronaći

## 🚀 Izazov

Upotrijebite Kaggleov [alat za pretraživanje skupova podataka](https://www.kaggle.com/datasets) kako biste pronašli 3–5 skupova podataka. Provjerite licencu i uvjete pristupa za svaki skup podataka, a zatim klasificirajte njegov stvarni sadržaj:

- Koja su polja kvantitativna, kvalitativna ili vremenska? Skup podataka može sadržavati sve tri vrste.
- Jesu li podaci strukturirani, nestrukturirani ili polustrukturirani?

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Pregled i samostalno učenje

- Ovaj Microsoft Learn modul, pod nazivom [Identificiranje formata podataka](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) sadrži detaljan pregled strukturiranih, polustrukturiranih i nestrukturiranih podataka.

## Zadatak

[Klasificiranje skupova podataka](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->