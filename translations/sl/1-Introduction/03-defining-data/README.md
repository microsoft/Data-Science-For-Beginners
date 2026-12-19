# Opredelitev podatkov

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Opredelitev podatkov - _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

Podatki so skupek dejstev, opažanj in meritev, ki se uporabljajo za raziskovanje vprašanj in podporo premišljenemu odločanju. Ena **podatkovna točka** je posamezno opazovanje ali vrednost v **naboru podatkov**, , zbirki povezanih podatkov. Nabori podatkov se razlikujejo po obliki in strukturi glede na njihov vir in namen. Mesečni zaslužki so lahko na primer v preglednici, pametna ura pa lahko beleži meritve srčnega utripa v JavaScript Object Notation (**JSON**), besedilnem formatu za poimenovane vrednosti in vgnezdene objekte. En nabor podatkov lahko vsebuje več vrst podatkov.

Ta lekcija se osredotoča na prepoznavanje in razvrščanje podatkov glede na njihove značilnosti in vire.

## Učni cilji in predpogoji

Po uvodnih lekcijah boste razvrščali predstavitve, razlikovali med količinami in kategoričnimi kodami ter z vidika raziskovalca pojasnili razliko med primarnimi in sekundarnimi podatki. Programiranje ni potrebno. Vadite utemeljevanje razvrstitve, namesto da bi si zapomnili končnice.

## [Predpredavalni kviz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Kako so podatki opisani

### Surovi podatki

Neobdelani podatki so podatki, ohranjeni v obliki, v kateri so bili zbrani, pred pretvorbami, uporabljenimi za analizo. Že lahko imajo strukturo: izvirni izvoz senzorja v CSV je še vedno neobdelan podatek. Preden jih spremenite, preverite izvorno obliko, merske enote in manjkajoče vrednosti ter ohranite izvirno kopijo. Izrazi strukturirani, delno strukturirani in nestrukturirani opisujejo organiziranost podatkov, ne pa tega, ali so bili podatki analizirani.

### Kvantitativni podatki

Kvantitativni podatki so številčna opazovanja znotraj podatkovnega nabora, ki jih je običajno mogoče analizirati, meriti in uporabljati matematično. Nekaj primerov kvantitativnih podatkov so: prebivalstvo države, višina osebe ali četrtletni dobiček podjetja. Z dodatno analizo bi lahko kvantitativne podatke uporabili za odkrivanje sezonskih trendov indeksa kakovosti zraka (AQI) ali ocenjevanje verjetnosti prometnih konic na običajni delovni dan.

### Kvalitativni podatki

Kvalitativni podatki opisujejo kategorije ali lastnosti, ne pa količin. Kategorije je mogoče objektivno zabeležiti (model avtomobila) ali subjektivno (mnenje posameznika). Telefonska številka je identifikator, ne količina: povprečenje telefonskih številk nima uporabnega pomena. Identifikatorje shranjujte kot nize, da ohranite začetne ničle in mednarodne predpone. Časovni žigi so časovni podatki: razlike med časovnimi žigi lahko merijo trajanja. Prosto besedilni komentarji so kvalitativna vsebina, vendar ne nujno vnaprej določen nabor kategorij.

### Strukturirani podatki

Strukturirani podatki sledijo določeni shemi, običajno z vrsticami in stolpci. Vsak stolpec ima poimenovan pomen in pričakovani podatkovni tip. Pravila preverjanja pomagajo zagotoviti uporabne vrednosti: polje za telefonsko številko lahko zahteva mednarodno predpono in ustrezno število števk, vrednost pa se shrani kot besedilo za ohranitev `+` in začetnih ničel. Pravilo mora ustrezati namenu in ljudem, ki jih predstavlja, namesto da bi predpostavljali, da imajo vse države enako obliko.

Prednost strukturiranih podatkov je v tem, da jih je mogoče organizirati tako, da so povezani z drugimi strukturiranimi podatki. Vendar pa zaradi zasnove strukture podatkov spremembe v njeni celotni strukturi lahko zahtevajo veliko truda. Na primer, dodajanje stolpca z elektronsko pošto v preglednico strank, ki ne sme biti prazna, pomeni, da boste morali ugotoviti, kako dodati te vrednosti v obstoječe vrstice strank v podatkovnem naboru.

Primeri strukturiranih podatkov: preglednica z dosledno tabelarično strukturo, relacijska tabela ali izvožene bančne transakcije s fiksno shemo. Telefonska številka je vrednost polja, ne struktura nabora podatkov; skeniran bančni izpisek je slika in ne tabela, dokler njegova vsebina ni izvlečena.

### Nestrukturirani podatki

Nestrukturirana vsebina se ne prilega neposredno fiksni tabeli polj. Primeri vključujejo besedilo v komentarju stranke, zvočni posnetek ali fotografijo. Te datoteke imajo še vedno tehnične formate in pravila kodiranja; »nestrukturirano« ne pomeni »brez kakršne koli strukture«.

Za analizo te vsebine kot tabele lahko najprej izluščite značilnosti, kot sta število besed ali dimenzije slike. Ohranite izvirno vsebino in dokumentirajte, kako ste izpeljali te značilnosti. Zapis senzorja z imenovanima poljema za temperaturo in tlak je običajno strukturiran ali polstrukturiran, tudi če nekatere vrednosti manjkajo ali so neveljavne.

Primeri nestrukturiranih podatkov: besedilne datoteke, besedilna sporočila, video datoteke

### Polstrukturirani podatki

Polstrukturirani podatki imajo značilnosti, ki jih naredijo kombinacijo strukturiranih in nestrukturiranih podatkov. Običajno niso oblikovani po vrsticah in stolpcih, so pa organizirani na način, ki velja za strukturiran in lahko sledijo določenemu formatu ali sklopu pravil. Struktura se razlikuje med viri, od dobro definirane hierarhije do nečesa bolj prilagodljivega, kar omogoča enostavno integracijo novih informacij. Metapodatki so kazalci, ki pomagajo ugotoviti, kako so podatki organizirani in shranjeni, ter imajo različna imena, glede na vrsto podatkov. Nekaj pogostih imen za metapodatke so označbe (tags), elementi, entitete in atributi. Na primer, tipično elektronsko sporočilo ima zadevo, telo in nabor prejemnikov ter je lahko organizirano po tem, kdo ali kdaj je bilo poslano.

Primeri polstrukturiranih podatkov: HTML in vgnezdeni JavaScript Object Notation (JSON). Datoteka CSV z doslednimi stolpci je običajno strukturiran tabelarični podatek; dokument JSON je lahko tudi skladen s strogo shemo. Razvrstite dejansko predstavitev in polja, ne zgolj končnice imena datoteke. En nabor podatkov lahko hkrati vsebuje količinske vrednosti, kategorične identifikatorje in nestrukturirane komentarje.

## Viri podatkov

Vir podatkov je kraj, kjer so bili podatki ustvarjeni ali pridobljeni. **Primarni podatki** se zbirajo neposredno za trenutno raziskavo raziskovalca; **sekundarni podatki** so bili zbrani že prej ali jih je zbral nekdo drug in se ponovno uporabijo. Razlika je odvisna od tega, kdo postavlja vprašanje in zakaj so bili podatki zbrani, ne pa od tega, ali so prispeli prek API-ja ali datoteke. Opazovanja v deževnem gozdu so lahko primarni podatki za terensko raziskovalno skupino, sekundarni pa za drugo skupino, ki jih ponovno uporabi.

Baze podatkov so pogost vir in se zanašajo na sistem za upravljanje baz podatkov, ki gosti in vzdržuje podatke, pri čemer uporabniki uporabljajo ukaze, imenovane poizvedbe, za raziskovanje podatkov. Datoteke kot viri podatkov so lahko avdio, slikovne in video datoteke, kot tudi preglednice, npr. Excel. Internetni viri so pogosta lokacija za gostovanje podatkov, kjer lahko najdemo baze podatkov in datoteke. Application programming interfaces, znani tudi kot API-ji, omogočajo programerjem ustvarjanje načinov za deljenje podatkov z zunanjimi uporabniki preko interneta, medtem ko postopek spletnega strganja (web scraping) izvleče podatke s spletne strani. [Lekcije v delu z podatki](../../../../../../../../../2-Working-With-Data) se osredotočajo na uporabo različnih virov podatkov.

## Zaključek

V tej lekciji smo se naučili:

- Kaj so podatki
- Kako so podatki opisani
- Kako so podatki razvrščeni in kategorizirani
- Kje lahko podatke najdemo

## 🚀 Izziv

Uporabite Kagglovo [orodje za iskanje naborov podatkov](https://www.kaggle.com/datasets) za iskanje 3–5 naborov podatkov. Preverite licenco in zahteve za dostop za vsak nabor podatkov, nato razvrstite njegovo dejansko vsebino:

- Katera polja so količinska, kvalitativna ali časovna? Nabor podatkov lahko vključuje vse tri vrste.
- Ali so podatki strukturirani, nestrukturirani ali polstrukturirani?

## [Popredavalni kviz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Pregled in samostojno učenje

- Ta Microsoft Learn enota z naslovom [Prepoznajte formate podatkov](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) ima podrobno razčlenitev strukturiranih, polstrukturiranih in nestrukturiranih podatkov.

## Domača naloga

[Razvrščanje podatkovnih nizov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->