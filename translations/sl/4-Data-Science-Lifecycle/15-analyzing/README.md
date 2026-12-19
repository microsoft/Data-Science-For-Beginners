# Življenjski cikel podatkovne znanosti: analiza

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Življenjski cikel podatkovne znanosti: analiza – _Sketchnote avtorice [@nitya](https://twitter.com/nitya)_ |

## [Kv iz predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Učni cilji in predpogoji

Uporabite Pythonovo okolje za ta tečaj in zaženite zvezek te lekcije v
imeniku. Nadgradili bomo snov iz 7. in 14. lekcije ter povzeli podatke, vzorčili in
poizvedovali po njih, prepoznali nedoslednosti ter pojasnili, zakaj vzorci sami po sebi ne dokazujejo vzročnosti ali reprezentativnosti.
themselves establish causation or representativeness.

Analiza v življenjskem ciklu podatkov preverja, ali lahko razpoložljivi podatki pomagajo odgovoriti na vprašanje. Lahko razkrije, da potrebujemo več dokazov ali drugačne dokaze. V tem koraku lahko ocenimo tudi, ali model rešuje predvideni problem. Ta lekcija se osredotoča na raziskovalno analizo podatkov (EDA): tehnike za odkrivanje značilnosti, povezav in omejitev pred modeliranjem.

 Uporabili bomo primer nabora podatkov s spletnega mesta [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) in pokazali, kako ga lahko obdelamo s Pythonom in knjižnico Pandas. Ta nabor podatkov vsebuje število nekaterih pogostih besed v e-poštnih sporočilih, katerih viri so anonimni. Za spremljanje uporabite [zvezek](notebook.ipynb) v tem imeniku.

## Raziskovalna analiza podatkov

V fazi zajema življenjskega cikla pridobimo podatke ter opredelimo obravnavane težave in vprašanja. Toda kako vemo, ali nam podatki lahko pomagajo doseči želeni rezultat? 
Spomnimo se, da si lahko podatkovni znanstvenik ob pridobivanju podatkov zastavi naslednja vprašanja:

-   Ali imam dovolj podatkov za rešitev tega problema?
-   Ali so podatki za ta problem dovolj kakovostni?
-   Če s temi podatki odkrijem dodatne informacije, ali bi morali razmisliti o spremembi ali ponovni opredelitvi ciljev?
Raziskovalna analiza podatkov je postopek spoznavanja podatkov. Z njo lahko odgovorimo na ta vprašanja in prepoznamo izzive pri delu z naborom podatkov. Oglejmo si nekaj tehnik, s katerimi to dosežemo.

## Profiliranje podatkov, opisna statistika in Pandas

Kako ocenimo, ali imamo za rešitev tega problema dovolj podatkov? S profiliranjem podatkov lahko z metodami opisne statistike povzamemo in zberemo splošne informacije o naboru podatkov. Profiliranje podatkov nam pomaga razumeti, kaj imamo na voljo, opisna statistika pa nam pomaga ugotoviti, koliko podatkov imamo na voljo. 

V prejšnjih lekcijah smo uporabili Pandasovo [`describe()` metodo](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) za povzemanje numeričnih stolpcev. Poroča o številu vrednosti, ki niso manjkajoče, najmanjših in največjih vrednostih, povprečjih, standardnih odklonih in kvantilih. Ti povzetki vam pomagajo preveriti pokritost in neobičajne vrednosti, vendar sami po sebi ne dokazujejo, da so podatki zadostni ali reprezentativni.

## Vzorčenje in poizvedovanje

Raziskovanje velikega nabora podatkov v celoti je lahko zamudno. Vzorec je manjši izbor, ki nam pomaga pregledati podatke. Večji, dobro zasnovan vzorec lahko zmanjša naključno negotovost, vendar samo velikost ne more odpraviti pristranskosti pri izbiri. Za posploševanje na populacijo moramo razumeti, kako so bila opazovanja izbrana. Zvezek uporablja `random_state=42` tako, da je pregled desetih vrstic ponovljiv; to pa ne pomeni, da je osnovni vir e-poštnih sporočil reprezentativen.
Pandas ima v svoji knjižnici [`sample()` funkcijo](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) , ki ji lahko podate argument za število naključnih vzorcev, ki jih želite dobiti in uporabiti. 

Splošno poizvedovanje po podatkih vam lahko pomaga odgovoriti na nekatera splošna vprašanja in preveriti zamisli. V nasprotju z vzorčenjem vam poizvedbe omogočajo, da nadzorujete izbor in se osredotočite na določene dele podatkov, o katerih imate vprašanja. 
Metoda [`query()` metodo](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtrira **vrstice** z uporabo pogoja. V zvezku `email_df.query("the < to")` izbere e-poštna sporočila, v katerih se beseda »to« pojavi pogosteje kot beseda »the«. Izbiranje stolpcev je ločen postopek, na primer `email_df[["the", "to"]]`.

## Raziskovanje z vizualizacijami

Ni vam treba čakati, da so podatki temeljito očiščeni in analizirani, preden začnete ustvarjati vizualizacije. Pravzaprav lahko vizualna predstavitev med raziskovanjem pomaga prepoznati vzorce, povezave in težave v podatkih. Poleg tega so vizualizacije način komuniciranja z ljudmi, ki ne sodelujejo pri upravljanju podatkov, in priložnost za izmenjavo ter razjasnitev dodatnih vprašanj, ki v fazi zajema niso bila obravnavana. Za več informacij glejte [razdelek o vizualizacijah](../../3-Data-Visualization/README.md) in spoznajte nekaj priljubljenih načinov vizualnega raziskovanja.

## Raziskovanje za prepoznavanje nedoslednosti

Vse teme te lekcije lahko pomagajo prepoznati manjkajoče ali nedosledne vrednosti, vendar Pandas ponuja funkcije za preverjanje nekaterih od njih. [isna() ali isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) lahko preveri manjkajoče vrednosti. Pri raziskovanju takšnih vrednosti v podatkih je pomembno ugotoviti, zakaj so sploh nastale. To vam lahko pomaga pri odločitvi, katere [ukrepe sprejeti za njihovo odpravo](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Naloga

[Iskanje odgovorov z raziskovanjem](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->