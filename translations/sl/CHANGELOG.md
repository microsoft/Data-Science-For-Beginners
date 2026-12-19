# Dnevnik sprememb

Ta dnevnik sprememb beleži spremembe učnega načrta angleščine, namenjene udeležencem, in
preverjanja, ki se uporabljajo za njegovo vzdrževanje. Če se vračate v tečaj,
začnite z najnovejšim vnosom.

Za pot skozi lekcije uporabite [učni vodič](study_guide.md).
Za ponovljive ukaze in omejitve posameznih preverjanj uporabite
[VALIDATION.md](VALIDATION.md). Neobjavljeni vnos ne pomeni, da so
spremembe že združene ali uvedene.

## Neobjavljeno

Vprašanja o tečaju in nastavitvi se zdaj obravnavajo v
[namenskem kanalu Discord](https://aka.ms/foundry/discord).
Ponovljive napake in predlogi funkcij še naprej sodijo v GitHub Issues, varnostna
poročila pa ostajajo zasebna, kot je opisano v `SECURITY.md`.

Te popravke in validacijske opombe za nadaljnje delo v Studiu nismo vključili v
spodaj opisano združeno osvežitev.

### Nadaljnje delo v Studiu

- **Postavitev PDF-ja**: Dodali smo stranske robove in poskrbeli, da naslovi ostanejo skupaj z naslednjo
  vsebino, da je izvoženi tečaj preglednejši.
- **Navodila za prijavo v Studio**: Dodali smo navodila za prijavo v celotnem brskalniku in preverjanja,
  ki potrjujejo, da Studio uporablja odobreni račun, namesto da bi predpostavljali, da ima enako
  identiteto kot CLI.
- **Validacija dokazov o streženju**: Popravljeno nadaljnje preverjanje v živo je potrdilo veljavne
  in nepravilno oblikovane zahteve prek SDK-ja in overjenega HTTPS, pri čemer je bilo preverjeno tudi čiščenje z omejenim obsegom. Dokazi iz uporabniškega vmesnika Studia ostajajo ločeni od teh
  preverjanj streženja v živo in regresijskih preverjanj obravnave napak brez povezave.
  preverjanj streženja v živo in regresijskih preverjanj obravnave napak brez povezave.
- **Nalaganje podatkov v Studio**: Popravili smo navodila, ki veljajo samo za CSV, za trenutno različico
  čarovnika (mltable) . Naložite samo pripravljeno učno mapo, ki vsebuje
  CSV in njegova `MLTable` navodila za branje; podatke za preverjanje ohranite lokalno.
- **Shema ciljne spremenljivke za klasifikacijo**: Pomožna skripta za pripravo zdaj izrecno
  pretvori `DEATH_EVENT` v celo število v navodilih MLTable. Studio je
  zavrnil samodejno določene decimalne oznake, čeprav so bile njihove vrednosti 0 in 1.
  Popravek ohrani bajte CSV-ja in razdelitev na učno ter izločeno množico; za obstoječa sredstva
  je potrebna nova različica, ne pa prepis datotek, na katere kažejo. Studio je potrdil
  popravljeno ciljno spremenljivko vrste Integer. Vodič prav tako znova izbere posodobljena sredstva
  in po spremembi izbora podatkov ponovno preveri validacijske pregibe.
- **Omejitve opravil v Studiu**: Dokumentirali smo najmanjšo 15-minutno omejitev za preskusno različico v vmesniku
  in ločen kontrolnik za združevanje modelov. Petminutni preskusi SDK-ja in
  izrecno onemogočanje obeh metod ansambla pomenijo drugačno konfiguracijo;
  niti časovne omejitve iskanja niti gruča z ničelno minimalno velikostjo ne zagotavljajo omejitve porabe.
- **Pregled rezultatov v Studiu**: Dokaze, omejene na krmarjenje, smo nadomestili z
  dokončanim poskusom, oddanim prek brskalnika, razlago matrike zmede,
  pregledom izvajanja MLflow in registracijo modela. Napredna navodila za uvedbo
  zdaj razlikujejo podporo Entra za/ocenjevanje po meri od razpoložljivosti
  točno določene različice kuriranega okolja; za nenavedeno različico je potreben
  izrecni nadomestni postopek SDK-ja, ne pa nepreverjeno novejše izvajalno okolje.
- **Dokazi o streženju v Studiu**: Model, naučen v Studiu, smo preverili prek SDK-ja
  in overjenega HTTPS z veljavnimi in nepravilno oblikovanimi zahtevami. Brskalnikova
  plošča Test je namesto tega prikazala omrežno napako; vodič beleži to
  nerešeno pot v uporabniškem vmesniku, ne da bi trdil, da preverjanja storitve dokazujejo delovanje
  sklepanja v brskalniku ali predlagal šibkejše preverjanje pristnosti.

## 2026-12-11

Osvežitev angleške različice je bila združena v
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Ohranja obstoječo strukturo z 20 lekcijami in klasično učno pot Azure Machine Learning,
hkrati pa posodablja primere, razlage in validacijo.

Prevodi in ustvarjeni razdelki s prevodi niso del te osvežitve.
Obstoječe vaje za udeležence ostajajo vaje: namernih TODO-jev ne izpolnjujemo
zgolj zato, da bi avtomatizirana preverjanja uspešno prestala.

### Dodano

- **Učni vodič za začetnike**: Desettedenska učna pot, kontrolne točke pri lekcijah, postopno zahtevnejši
  primeri Pythona, razlage vaj in izbirni nadaljevalni tečaji za začetnike pri Microsoftu.
  primeri Pythona, razlage vaj in izbirni nadaljevalni tečaji za začetnike pri Microsoftu.
- **Izrecen obseg validacije**: Inventarji razlikujejo med izvedljivimi
  referencami, nastavitvami vaj, praznimi začetnimi predlogami in ločenimi potmi za/R v oblaku.
  Zvezki se izvajajo v svežih jedrih, rezultati pa se zapisujejo zunaj
  delovne kopije.
- **Regresijska preverjanja**: Preizkusi zajemajo uvodne skripte, lokalne SQL-fixture,
  statistiko, pripravo s pandas, izračune v R, grafikone, kvize, poti brskalnika,
  delovanje grafov, dostavo PDF-jev in pogodbe SDK-ja Azure za delovanje brez povezave.
- **Vrata kakovosti Markdowna in delovnih tokov**: Preverjanja samo za angleščino zajemajo strukturo dokumentov
  in lokalne reference. Preverjanja PR poleg tega preverjajo pogodbe delovnih tokov,
  skladnjo delovnih tokov in čiščenje brskalnika ob napaki.
- **Preverjanja z dejanskim preglednicnim mehanizmom**: Kopije začasnih delovnih zvezkov se
  znova izračunajo, njihovi grafikoni pa upodobijo v konfiguraciji Linux CI; primeri s spremenjenimi vhodi
  zaznajo zastarele rezultate formul in nize podatkov v grafikonih.
- **Validacija NoSQL po izbiri**: Ločen profil Cosmos SDK in izvajalnik preverjata
  uvoze, poizvedbe in primere zavrnitev v lekciji. PR-ji izvajajo samo preverjanja
  izolacije fixture/brez povezave; testiranje v živo zahteva pooblaščen namenski
  cilj in izrecno določeno odgovornost za čiščenje.
- **Ponovljive konfiguracije**: Preverjanja v Linuxu in Windowsu zajemajo Python 3.12, 3.13
  in natančno učno osnovo 3.13.5 ter ločeno preverjanje
  združljivosti s pandas 3. Starejša natančna osnovna različica ni priporočilo, naj se
  izogibate aktualnim varnostnim popravkom.

### Spremenjeno

- **Lekcije o klasičnem Azure ML**: Zastareli potek dela SDK v1 smo nadomestili z
  odjemalci SDK v2, različicami vhodnih podatkov, omejenimi opravili AutoML in pogodbami overjenih
  končnih točk. Dovoljenja v oblaku, kvote, omejitve izvajalnega okolja in
  čiščenje smo izrecno opredelili.
- **Učna navodila**: Posodobili smo navodila za nastavitev, odpravljanje težav in učitelje,
  vključno z navedbo, da v repozitoriju ni Dev Containerja,
  trenutnim načinom razvoja kvizov in omrežnimi zahtevami Docsifyja.
- **Kontekst orodij in storitev**: Zgodovinske vire in ukinjene storitve smo ločili od
  podprtih učnih poti. Povezana vsebina o generativni umetni inteligenci je neobvezno nadaljevanje,
  ne pa nadomestilo za klasično strojno učenje.
- **Navodila za vzdrževalce**: Posodobljeno `AGENTS.md` tako, da opisuje dejanska
  okolja, omejitve vsebine samo v angleščini, izvorne inventarje in odgovornosti za validacijo.
  okolja, omejitve vsebine samo v angleščini, izvorne inventarje in odgovornosti za validacijo.

### Popravljeno

- **Analiza in priprava**: Popravili smo statistične razlage, primere SQL,
  združevanje v pandas,/vedenje pri imputaciji, obravnavo koledarskih podatkov in
  poti, ki so bile odvisne od začetnega imenika terminala. Zdaj pravilno pojasnjujemo, da se pri imputaciji z aritmetično sredino uporabijo povprečja posameznih stolpcev, ter obravnavo povsem manjkajočih stolpcev.
  zdaj pravilno pojasnjuje uporabo povprečij posameznih stolpcev in povsem manjkajoče stolpce.
- **Interpretacija podatkov**: Razlikovali smo med številom osebkov posamezne vrste in gostoto populacije,
  med kategorijami »skoraj ogrožena« in »ogrožena«, med povezanostjo in
  vzročnostjo ter med razpoloženjem v besedilu in dokazi o duševnem stanju osebe.
- **Vizualizacije in kvizi**: Popravili smo povezave med referenčnimi grafi,
  razlago grafikonov in dvoumne ali napačne angleške ključe odgovorov, pri tem pa
  ohranili identifikatorje kvizov in namerno začetno stanje.
- **Dostava**: Zastarelo konfiguracijo usmerjanja za Static Web Apps smo nadomestili,
  znova ustvarili sleden izhod kvizov in okrepili preverjanja povezav v/PDF-jih.
- **Inventar virov**: Izključili smo ustvarjene `artifacts` imenike, da se lokalni
  izhod validacije ne zamenja za izvorno gradivo učnega načrta.
- **Pogodbe za streženje**: Dodali smo prilagodilnik za ocenjevanje, ki upošteva podpis modela,
  strukturirane odgovore na neveljavne zahteve, preverjene metapodatke artefakta modela
  in omejeno čakanje na operacije Azure. Dokazi v živo ostajajo ločeni od
  regresijskih preverjanj obravnave napak brez povezave.

### Varnostna osnova in združevanje

- **Varnostni predpogoj**: To delo vključuje predhodno varnostno posodobitev
  v [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  vključno s `css-what` preglasitvijo. Ta posodobitev je predpogoj, ne pa nov
  varnostni popravek, uveden s tem dnevnikom sprememb.
- **Varnost odvisnosti Markdowna**: Odvisnost validatorja za matematične izraze smo omejili na
  popravljeno različico KaTeX 0.18.2 in dodali regresijska preverjanja podedovanih nastavitev zaupanja,
  ne da bi spremenili obstoječi profil združljivosti vmesnika.
- **En PR za osvežitev**: Izbrane dopolnjujoče se izboljšave iz
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  so bile vključene v #877. Podvojeni PR je bil zaprt, njegova veja in
  zgodovina pa sta bili ohranjeni.
- **Ohranjeni popravki sodelavcev**: Koristni namen PR-jev
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  avtorja @kmsudhir in
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  avtorja @aman7052 je zajet v združeni osvežitvi, vključno z razlago povprečja po stolpcih.
  Ti PR-ji so bili po pregledu in potrditvi zaprti kot nadomeščeni,
  njihove veje pa so bile ohranjene.

### Omejitve validacije

- **Lokalna preverjanja in storitve v živo niso isto**: Uspešna gradnja ali
  preizkus SDK-ja brez povezave ne dokazujeta dovoljenj za Azure, registracije modela,
  uvedenega sklepanja ali trenutnega vmesnika Studia.
- **Delovanje preglednic in brskalnika je treba preveriti z izvajanjem**: Struktura delovnega zvezka
  ne dokazuje ponovnega izračuna, uspešno prikazana prazna stran brskalnika pa ne
  dokazuje, da poti in interakcije tečaja delujejo.
- **Dokazi veljajo za določeno revizijo**: Zabeležite natančne ukaze, različice
  programske opreme, rezultate in nerešena preverjanja za preizkušeno objavo. Uporabite
  trenutne dokaze iz PR-ja, namesto da bi staro uspešno izvajanje obravnavali kot dokaz
  za poznejše spremembe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->