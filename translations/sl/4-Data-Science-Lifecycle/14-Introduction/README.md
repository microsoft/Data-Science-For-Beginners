# Uvod v življenjski cikel podatkovne znanosti

|![ Sketchnote je pripravila [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Uvod v življenjski cikel podatkovne znanosti – _Sketchnote je pripravila [@nitya](https://twitter.com/nitya)_ |

## [Preizkus pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Učni cilji in predpogoji

Nadgradite znanje iz lekcij 1–8: razlikujte med odločitvami o zajemanju, obdelavi in vzdrževanju;
zastavljajte merljiva vprašanja deležnikom; ter ocenite, ali nabor podatkov omogoča
odgovore nanje. Pri nalogi boste uporabili priloženo datoteko CSV s podatki o taksijih in osnovno znanje knjižnice pandas iz lekcije 7
(ali program za pregledovanje preglednic). Računa za oblak ne potrebujete.

Verjetno ste do zdaj ugotovili, da je podatkovna znanost proces. Ta proces lahko razdelimo na 5 stopenj:

- Zajemanje
- Obdelava
- Analiza
- Sporočanje
- Vzdrževanje


Ta lekcija se osredotoča na 3 dele življenjskega cikla: zajemanje, obdelavo in vzdrževanje.

![Diagram življenjskega cikla podatkovne znanosti](../../../../translated_images/sl/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotografija: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Zajemanje

Preden začnete z nalogo, uporabite okolje Python za ta tečaj in odprite
`notebook.ipynb` z mapo te lekcije kot delovno mapo. Računa Azure
ne potrebujete: vzorčni podatki o taksijih so že vključeni v repozitorij.

Prva stopnja življenjskega cikla je zelo pomembna, saj so od nje odvisne naslednje stopnje. V praksi gre za dve stopnji, združeni v eno: pridobivanje podatkov ter opredelitev namena in problemov, ki jih je treba obravnavati. 
Opredelitev ciljev projekta zahteva poglobljeno razumevanje problema ali vprašanja. Najprej moramo prepoznati tiste, ki potrebujejo rešitev, in navezati stik z njimi. To so lahko deležniki v podjetju ali pokrovitelji projekta, ki lahko pomagajo ugotoviti, kdo ali kaj bo imel od projekta koristi ter kaj potrebujejo in zakaj. Dobro opredeljen cilj mora biti merljiv in količinsko določljiv, da lahko opredelimo sprejemljiv rezultat. 

Podatkovni znanstvenik lahko zastavi naslednja vprašanja:

-	Ali so se tega problema že lotili? Kaj so ugotovili?
-	Ali vsi vpleteni razumejo namen in cilj?
-	Ali obstaja dvoumnost in kako jo lahko zmanjšamo?
-	Kakšne so omejitve?
-	Kako bi lahko bil videti končni rezultat?
-	Koliko virov (časa, ljudi in računalniških zmogljivosti) je na voljo?

Naslednji korak je prepoznavanje in zbiranje podatkov, potrebnih za doseganje opredeljenih ciljev, nato pa še njihovo raziskovanje. V tej fazi pridobivanja morajo podatkovni znanstveniki oceniti tudi količino in kakovost podatkov. To zahteva nekaj raziskovanja podatkov, da potrdimo, ali bodo pridobljeni podatki pomagali doseči želeni rezultat.  

Podatkovni znanstvenik lahko o podatkih zastavi naslednja vprašanja:

-	Kateri podatki so mi že na voljo?
-	Kdo je lastnik teh podatkov?
-	Kakšni so pomisleki glede zasebnosti? 
-	Ali imam dovolj podatkov za rešitev tega problema?
-	Ali so podatki za ta problem sprejemljive kakovosti?
-	Če na podlagi teh podatkov odkrijem dodatne informacije, ali bi morali razmisliti o spremembi ali ponovni opredelitvi ciljev?

## Obdelava

Faza obdelave v življenjskem ciklu je osredotočena na odkrivanje vzorcev v podatkih in modeliranje. Nekatere tehnike, uporabljene v fazi obdelave, za odkrivanje vzorcev zahtevajo statistične metode. Za človeka bi bila to pri velikem naboru podatkov običajno zamudna naloga, zato se za pospešitev postopka pri zahtevnejšem delu zanašamo na računalnike. V tej fazi se prepletata tudi podatkovna znanost in strojno učenje. Kot ste spoznali v prvi lekciji, je strojno učenje proces ustvarjanja modelov za razumevanje podatkov. Modeli predstavljajo odnose med spremenljivkami v podatkih in pomagajo napovedovati rezultate.

Pogoste tehnike, uporabljene v tej fazi, so predstavljene v učnem načrtu ML for Beginners. Sledite povezavam in izvedite več o njih:

- [Klasifikacija](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Razvrščanje podatkov v kategorije za učinkovitejšo uporabo.
- [Gručenje](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Združevanje podatkov v podobne skupine.
- [Regresija](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Ugotavljanje odnosov med spremenljivkami za napovedovanje ali ocenjevanje vrednosti.

## Vzdrževanje

Na diagramu življenjskega cikla ste morda opazili, da je vzdrževanje umeščeno med zajemanje in obdelavo. Vzdrževanje je stalen proces upravljanja, shranjevanja in varovanja podatkov skozi celoten projekt, zato ga je treba upoštevati v vseh njegovih fazah. 

### Shranjevanje podatkov

Odločitve o tem, kako in kje shranjujemo podatke, lahko vplivajo na stroške shranjevanja in hitrost dostopa do njih. Takšnih odločitev podatkovni znanstvenik verjetno ne sprejema sam, lahko pa se znajde v položaju, ko izbira, kako bo delal s podatki, glede na to, kje in kako so shranjeni.

Tukaj je nekaj značilnosti sodobnih sistemov za shranjevanje podatkov, ki lahko vplivajo na te odločitve: 

**Lokalno ali zunanje gostovanje oziroma javni ali zasebni oblak**

**Lokalno gostovanje** pomeni gostovanje in upravljanje podatkov na infrastrukturi na lokaciji vaše organizacije; **zunanje gostovanje** pomeni gostovanje podatkov drugje. Ponudniki javnega oblaka si temeljno infrastrukturo delijo med strankami, njihove vire pa logično ločujejo. Še vedno morate izbrati ustrezne regije, nastavitve nadzora dostopa in hranjenja ter ukrepe za varstvo podatkov; uporaba oblaka vas teh odgovornosti ne razbremeni. Zasebni oblak je namenjen eni organizaciji in lahko gostuje lokalno ali zunaj nje. Te možnosti boste raziskali v [lekcijah o oblaku](../../5-Data-Science-In-Cloud/README.md).

**Hladni in vroči podatki**

Pri učenju modelov boste morda potrebovali več učnih podatkov. Ko ste z modelom zadovoljni, bo zanj prihajalo več podatkov, da bo lahko opravljal svoj namen. V vsakem primeru se bodo stroški shranjevanja in dostopa do podatkov povečevali, ko jih bo vse več. Ločevanje redko uporabljenih podatkov, imenovanih hladni podatki, od pogosto dostopanih vročih podatkov je lahko cenejša možnost shranjevanja, ki jo omogočajo strojne ali programske storitve. Če je treba dostopati do hladnih podatkov, lahko njihovo pridobivanje traja nekoliko dlje kot pri vročih podatkih.

### Upravljanje podatkov

Pri delu s podatki boste morda ugotovili, da je treba nekatere podatke očistiti z uporabo tehnik, obravnavanih v lekciji o [pripravi podatkov](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) za izdelavo natančnih modelov. Ko prispejo novi podatki, bo treba za ohranjanje dosledne kakovosti uporabiti nekatere iste postopke. Nekateri projekti vključujejo uporabo samodejnega orodja za čiščenje, združevanje in stiskanje podatkov, preden jih premaknemo na končno lokacijo. Azure Data Factory je primer takšnega orodja.

### Varovanje podatkov

Eden glavnih ciljev varovanja podatkov je zagotoviti, da imajo tisti, ki z njimi delajo, nadzor nad tem, kaj se zbira in v kakšnem kontekstu se uporablja. Varovanje podatkov vključuje omejevanje dostopa na tiste, ki ga potrebujejo, upoštevanje lokalnih zakonov in predpisov ter spoštovanje etičnih standardov, kot je obravnavano v [lekciji o etiki](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Tukaj je nekaj ukrepov, ki jih lahko ekipa sprejme za zagotavljanje varnosti:

- Preverite, ali so vsi podatki šifrirani
- Stranke obvestite o tem, kako se uporabljajo njihovi podatki
- Odstranite dostop do podatkov tistim, ki so zapustili projekt 
- Spreminjanje podatkov dovolite samo nekaterim članom projekta


## 🚀 Izziv

Obstaja veliko različic življenjskega cikla podatkovne znanosti. Posamezni koraki se lahko različno imenujejo, število faz pa se lahko razlikuje, vendar vse različice vključujejo iste procese, omenjene v tej lekciji.

Raziščite [življenjski cikel Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) in [Cross-industry standard process for data mining](https://www.datascience-pm.com/crisp-dm-2/). Navedite 3 podobnosti in razlike med njima.

|Team Data Science Process (TDSP)|Cross-industry standard process for data mining (CRISP-DM)|
|--|--|
|![Življenjski cikel podatkovne znanosti](../../../../translated_images/sl/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Slika Data Science Process Alliance](../../../../translated_images/sl/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Avtor slike: [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Avtor slike: [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Preizkus po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Povzetek in samostojno učenje

Uporaba življenjskega cikla podatkovne znanosti vključuje različne vloge in naloge, pri čemer se lahko nekatere osredotočajo na posamezne dele vsake faze. Team Data Science Process ponuja nekaj virov, ki pojasnjujejo vrste vlog in nalog, ki jih lahko ima posameznik v projektu.

* [Vloge in naloge v Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Izvajanje nalog podatkovne znanosti: raziskovanje, modeliranje in uvajanje](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Naloga

[Ocenjevanje nabora podatkov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->