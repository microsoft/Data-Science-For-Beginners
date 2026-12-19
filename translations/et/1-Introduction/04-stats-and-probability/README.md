# Lühike sissejuhatus statistikasse ja tõenäosusteooriasse

|![ Visuaalmärkmiku autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistika ja tõenäosusteooria – _Visuaalmärkmiku autor [@nitya](https://twitter.com/nitya)_ |

Statistika ja tõenäosusteooria on kaks omavahel tihedalt seotud matemaatikavaldkonda, mis on andmeteaduse jaoks väga olulised. Andmetega saab töötada ka matemaatikat põhjalikult tundmata, kuid vähemalt mõnede põhimõistete tundmine tuleb siiski kasuks. Siin anname lühikese sissejuhatuse, mis aitab sul alustada.

[![Sissejuhatav video](../../../../translated_images/et/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Õpieesmärgid ja eelteadmised

Kasuta andmete kokkuvõtmiseks keskmisi ja graafikuid, tõlgenda usaldusvahemikke ja p-väärtusi ettevaatlikult ning erista lineaarset korrelatsiooni põhjuslikkusest. Selle materjali lugemiseks piisab 03. õppetunni tundmisest ja elementaarsest arvutamisoskusest. Pythonis harjutamiseks järgi juurkausta [paigaldusjuhendit](../../INSTALLATION.md) ja käivita sellest kataloogist põhimärkmik (viiteülesanne pärineb allikast `solution`).

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Tõenäosus ja juhuslikud suurused

**Tõenäosus** on arv vahemikus 0 kuni 1, mis väljendab, kui tõenäoline on **sündmus** . See on soodsate tulemuste arv (mis viivad sündmuse toimumiseni), jagatuna tulemuste koguarvuga, eeldusel et kõik tulemused on võrdtõenäolised. Näiteks täringu veeretamisel on paarisarvu saamise tõenäosus 3/6 = 0.5.

Sündmustest rääkides kasutame mõistet **juhuslikud suurused**. Näiteks täringu veeretamisel saadavat arvu tähistav juhuslik suurus võib võtta väärtusi 1-st 6-ni. Arvude hulka 1-st 6-ni nimetatakse **valimiruumiks**. Saame rääkida tõenäosusest, et juhuslik suurus võtab kindla väärtuse, näiteks P(X=3)=1/6.

Eelmises näites toodud juhuslikku suurust nimetatakse **diskreetseks**, , sest selle valimiruum on loenduv, st väärtused on eraldiseisvad ja neid saab üles lugeda. Mõnikord on valimiruum reaalarvude vahemik või kõik reaalarvud. Selliseid suurusi nimetatakse **pidevateks**. Hea näide on bussi saabumise aeg.

## Tõenäosusjaotus

Diskreetsete juhuslike suuruste korral on iga sündmuse tõenäosust lihtne kirjeldada funktsiooniga P(X). Iga väärtuse *s* valimiruumist *S* korral annab see arvu vahemikus 0 kuni 1, nii et kõigi P väärtuste summa(X=s) kõigi sündmuste korral oleks 1.

Tuntuim diskreetne jaotus on **ühtlane jaotus**, , mille valimiruumis on N elementi ja mille iga elemendi tõenäosus on 1/N. 

Pideva suuruse tõenäosusjaotust on raskem kirjeldada, sest väärtused pärinevad mingist vahemikust [a,b]või kõigi reaalarvude hulgast &Ropf;. Vaatleme bussi saabumise aega. Tegelikult on iga konkreetse saabumisaja *t*, korral tõenäosus, et buss saabub täpselt sel ajal, 0!

> Nüüd tead, et nulltõenäosusega sündmused siiski juhtuvad, ja seda üsna sageli! vähemalt iga kord, kui buss saabub!

Saame rääkida ainult tõenäosusest, et suuruse väärtus jääb etteantud väärtusvahemikku, näiteks P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Sel juhul kirjeldab tõenäosusjaotust **tõenäosustihedusfunktsioon** p(x), nii et

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/et/probability-density.a8aad29f17a14afb.webp)
  
Ühtlase jaotuse pidevat analoogi nimetatakse **pidevaks ühtlaseks jaotuseks**, , mis on määratud lõplikul vahemikul. Tõenäosus, et X väärtus jääb pikkusega l vahemikku, on võrdeline l-ga ja kasvab kuni väärtuseni 1.

Teine oluline jaotus on **normaaljaotus**, , mida käsitleme allpool üksikasjalikumalt.

## Keskväärtus, dispersioon ja standardhälve

Oletame, et vaatleme juhusliku suuruse X n väärtust: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Nende **aritmeetiline keskmine** (ehk **keskmine**) on (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Üldkogumi keskmist nimetatakse ka **ootuseks**, ja tähistatakse **E**(X). Sobivate valimieelduste korral läheneb valimi keskmine valimi suurenedes sellele ootusele; vaatame neid eeldusi uuesti suurte arvude seaduse juures.

> Saab näidata, et iga diskreetse jaotuse korral, mille väärtused on {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} ja vastavad tõenäosused p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, võrdub ootus E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Väärtuste hajuvuse mõõtmiseks saame arvutada dispersiooni &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, kus &mu; on jada keskmine. Seda väärtust &sigma; nimetatakse **standardhälbeks**, ja &sigma;<sup>2</sup> nimetatakse **dispersiooniks**.

See valem kirjeldab vaadeldud väärtuste dispersiooni (NumPy vaikeväärtus); üldkogumi dispersiooni hindamisel valimi põhjal kasuta valimi dispersiooni, mille nimetajas on `n - 1`; pandas `var()` ja `std()` kasutavad vaikimisi seda kokkulepet. Dispersiooni ühikud on ruutühikud, standardhälbe ühikud aga algsed ühikud.

## Mood, mediaan ja kvartiilid

Mõnikord ei kirjelda keskmine piisavalt hästi „tüüpilist” väärtust: mõned äärmuslikud vaatlused võivad seda märgatavalt mõjutada. The **mediaan** on järjestatud andmete keskmine väärtus; paarisarvu vaatluste korral arvutame tavaliselt kahe keskmise väärtuse keskmise. Vähemalt pooled vaatlused on sellest väiksemad või sellega võrdsed ja vähemalt pooled suuremad või sellega võrdsed, arvestades ka võrdseid väärtusi.

Andmete jaotuse mõistmiseks on kasulik rääkida **kvartiilidest**:

* Esimene kvartiil ehk Q1 on väärtus, millest 25% andmetest jääb allapoole
* Kolmas kvartiil ehk Q3 on väärtus, millest 75% andmetest jääb allapoole

Mediaani ja kvartiilide suhet saab graafiliselt kujutada diagrammil, mida nimetatakse **karpdiagrammiks**:

<img src="../../../../translated_images/et/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Siin arvutame ka **kvartiilidevahemiku** IQR=Q3-Q1 ja niinimetatud **erindid** – väärtused, mis jäävad piiridest väljapoole [Q1-1.5*IQR,Q3+1.5*IQR].

Niinimetatud **mood** on kõige sagedamini esinev väärtus ning see on kasulik kategooriliste andmete, näiteks lemmikvärvide puhul. Kui punast tähistatakse arvuga 1 ja sinist arvuga 2, ei kirjelda nende koodide keskmine ühtki tähenduslikku lemmikvärvi, sest koodid on suvalised tähised. Mood on kõige populaarsem värv. Kui kaks või enam värvi jagavad suurimat sagedust, on moode mitu.

## Andmed päriselust

Päriselust pärit andmeid analüüsides ei ole need sageli iseenesest juhuslikud suurused selles mõttes, et me ei tee teadmata tulemusega katseid. Vaatleme näiteks pesapallurite meeskonda ja nende kehalisi näitajaid, nagu pikkus, kaal ja vanus. Need arvud pole päris juhuslikud, kuid saame siiski rakendada samu matemaatilisi mõisteid. Näiteks võib inimeste kaalude jada käsitleda juhuslikust suurusest võetud väärtuste jadana. Allpool on tegelike pesapallurite kaalude jada, mis pärineb allikast [Major League Baseball](http://mlb.mlb.com/index.jsp), ja on võetud andmestikust [see andmestik](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (mugavuse huvides on näidatud ainult esimesed 20 väärtust):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Märkus**: Selle andmestikuga töötamise näite leiad [kaasnevast märkmikust](notebook.ipynb). Kogu õppetunni jooksul on ka mitu ülesannet, mille saad lahendada, lisades sellesse märkmikku koodi. Kui sa pole kindel, kuidas andmetega töötada, ära muretse – tuleme hiljem tagasi Pythoniga andmetega töötamise juurde. Kui sa ei tea, kuidas Jupyter Notebookis koodi käivitada, vaata [seda artiklit](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Siin on meie andmete keskmist, mediaani ja kvartiile kujutav karpdiagramm:

![Kaalude karpdiagramm](../../../../translated_images/et/weight-boxplot.1dbab1c03af26f8a.webp)

Kuna meie andmed sisaldavad teavet mängijate eri **positsioonide kohta**, , saame teha karpdiagrammi ka positsioonide kaupa – see aitab mõista, kuidas näitajate väärtused positsiooniti erinevad. Seekord vaatleme pikkust:

![Positsioonide kaupa karpdiagramm](../../../../translated_images/et/boxplot_byrole.036b27a1c3f52d42.webp)

Diagramm näitab, et selles valimis on esimese baasi mängijad keskmiselt pikemad kui teise baasi mängijad. Hiljem kontrollime seda erinevust põhjalikumalt, tuues välja võrdluse eeldused ja piirangud.

> Tõenäosusmudel võib aidata meil vaatluste üle arutleda, kuid peame arvestama, kuidas andmed koguti. Kirjed võivad olla sõltuvad või mitte esinduslikud. Statistilise meetodi rakendamine ei muuda ennustust iseenesest usaldusväärseks.

Andmete jaotuse nägemiseks saame joonistada graafiku, mida nimetatakse **histogrammiks**. X-teljel on erinevad kaaluvahemikud (nn **klassid**), vertikaalteljel aga juhusliku suuruse valimi väärtuste arv igas vahemikus. 

![Pärisandmete histogramm](../../../../translated_images/et/weight-histogram.bfd00caf7fc30b14.webp)

Histogrammist on näha, et kõik väärtused koonduvad mingi keskmise kaalu ümber ning mida kaugemale sellest kaalust liigume, seda harvemini selliseid väärtusi esineb. Teisisõnu on väga ebatõenäoline, et pesapalluri kaal erineb keskmisest kaalust väga palju. Kaalude dispersioon näitab, kui palju kaalud tõenäoliselt keskmisest erinevad.

> Teistsugusel üldkogumil, näiteks üliõpilastel, võib olla teistsugune keskmine, dispersioon **ja jaotuse kuju**. Pesapallurite andmetel treenitud mudel ei sobi automaatselt sellele üldkogumile. Seetõttu on oluline uurida, kes on andmestikus esindatud.
>
## Normaaljaotus

Eespool nähtud kaalude jaotus on väga tüüpiline ning paljud pärismaailma mõõtmised järgivad sama tüüpi jaotust, kuid erineva keskmise ja dispersiooniga. Seda jaotust nimetatakse **normaaljaotuseks**, ning sellel on statistikas väga oluline roll.

Normaaljaotus on mõne mõõtmise puhul kasulik lähendus, mitte reegel, millele kõik mõõtmised vastavad. Pärast lähenduse sobivuse kontrollimist saame kaalud simuleerida vaadeldud keskmise ja standardhälbe abil:

```python
samples = np.random.normal(mean,std,1000)
``` 

Loodud valimite histogramm sarnaneb eespool näidatuga. Kui suurendame valimi suurust ja klasside arvu, saame luua ideaalsemale normaaljaotusele lähedasema pildi:

![Normaaljaotus keskmisega=0 ja standardhälbega=1](../../../../translated_images/et/normal-histogram.dfae0d67c202137d.webp)

*Normaaljaotus keskmisega=0 ja standardhälbega=1*

## Usaldusvahemikud

Pesapallurite kaaludest rääkides eeldame, et on olemas kindel **juhuslik suurus W** , mis vastab kõigi pesapallurite kaalude ideaalsele tõenäosusjaotusele (nn **üldkogumile**). Meie kaalude jada vastab osale kõigist pesapalluritest, mida nimetame **valimiks**. Huvitav küsimus on, kas saame teada W jaotuse parameetrid ehk üldkogumi keskmise ja dispersiooni?

Lihtsaim vastus oleks arvutada meie valimi keskmine ja dispersioon. Juhuslik valim ei pruugi aga kogu üldkogumit täpselt esindada. Seetõttu on mõttekas rääkida **usaldusvahemikust**.

> 95% **usaldusvahemik** saadakse protseduuriga, mis eelduste kehtides sisaldab fikseeritud üldkogumi keskmist umbes 95% korduvatest sõltumatutest valimitest. See ei tähenda, et 95% mängijatest jääb vahemikku või et juba arvutatud vahemiku puhul on keskmise sellesse jäämise tõenäosus 95%.

Korduvate valimite korral muutuvad valimi keskmine ja vahemiku otspunktid; üldkogumi keskmine &mu; ei muutu. Vajame esinduslikku valimivõtumeetodit ja sobivaid sõltumatuse eeldusi. Kitsas vahemik ei korva kallutatud valimit.

Märkmikus kasutatakse **Studendi t-usaldusvahemikku**. Sõltumatute normaaljaotusega vaatluste korral järgib hinnatud standardhälbe abil standarditud valimi keskmine Studenti t-jaotust. Teiste üldkogumite puhul võib see olla lähendus; kontrolli valimi suurust, asümmeetriat ja sõltuvust.

> **Huvitav fakt**: Studendi jaotus on saanud nime matemaatik William Sealy Gosseti järgi, kes avaldas oma artikli varjunime „Student” all. Ta töötas Guinnessi õlletehases ning ühe versiooni kohaselt ei soovinud tema tööandja, et üldsus teaks, et nad kasutavad tooraine kvaliteedi määramiseks statistilisi teste.

usaldusnivoo p korral võtame Studenti t-jaotuse positiivse `(1+p)/2` kvantiili A, millel on `n-1` vabadusastet. Intervall on X&pm;A*D/&radic;n, kus X on valimi keskmine ja D valimi standardhälve.

> **Märkus**: Jätame käsitlemata ka olulise mõiste [vabadusastmed](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), mis on Studenti jaotuse puhul tähtis. Selle mõiste paremaks mõistmiseks võite tutvuda põhjalikumate statistikateemaliste raamatutega.

Näide kaalu ja pikkuse usaldusvahemiku arvutamisest on toodud [kaasnevates märkmikes](notebook.ipynb).

| p | Kaalu keskmine |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Kaalud on naeltes ja pikkused tollides. Komplektis olev TSV-fail salvestab **pikkuse enne kaalu**. Jätame ühe puuduva kaalu välja, selle asemel et eelmise mängija põhjal väärtus välja mõelda; nendesse intervallidesse panustavad 1033 vaadeldud kaalu.

Pange tähele, et mida suurem on usaldustõenäosus, seda laiem on usaldusvahemik. 

## Hüpoteeside kontrollimine 

Meie pesapallurite andmestikus on erinevate rollidega mängijaid, keda saab kokku võtta alljärgnevalt (vaadake [kaasnevat märkmikku](notebook.ipynb) et näha, kuidas seda tabelit arvutada):

| Roll | Pikkus | Kaal | Arv |
|------|--------|--------|-------|
| Püüdja | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Välismängija | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Lühimängija | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Võime märgata, et esimese baasi mängijate keskmine pikkus on suurem kui teise baasi mängijatel. Seega võib tekkida kiusatus järeldada, et **esimese baasi mängijad on pikemad kui teise baasi mängijad**.

> Seda väidet nimetatakse **hüpoteesiks**, sest me ei tea, kas see on tegelikult tõsi või mitte.

Seda järeldust pole aga alati lihtne teha. Eespool arutatu põhjal teame, et iga keskmisega kaasneb usaldusvahemik ning seega võib erinevus olla pelgalt statistiline viga. Hüpoteesi kontrollimiseks vajame formaalsemat meetodit.

Arvutame esimese ja teise baasi mängijate pikkuse usaldusvahemikud eraldi:

| Usaldusnivoo | Esimese baasi mängijad | Teise baasi mängijad |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Näidatud vahemikud ei kattu, mis viitab erinevusele. Eraldi vahemike võrdlemine ei ole sama mis erinevuse kontrollimine ning kumbki meetod ei tõesta väidet iga mängija ega kogu populatsiooni kohta.

Formaalsemalt öeldes on meie lahendatav ülesanne kontrollida, kas **kaks tõenäosusjaotust on samad**, või on neil vähemalt samad parameetrid. Selleks tuleb sõltuvalt jaotusest kasutada erinevaid teste. Kui teame, et jaotused on normaaljaotused, saame rakendada **[Studenti t-testi](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Siin kasutame **Welchi kahe valimi t-testi**, mis ei eelda populatsioonide dispersioonide võrdsust. Selle nullhüpotees on, et kahe populatsiooni keskmised pikkused on võrdsed. T-statistik väljendab vaadeldud keskmiste erinevust suhtena selle hinnangulisse standardveasse.

SciPy `ttest_ind(..., equal_var=False)` tagastab t-statistiku ja kahepoolse p-väärtuse. P-väärtus on tõenäosus, **eeldades nullhüpoteesi kehtivust ja testi eelduste täidetust,**, saada vähemalt sama äärmuslik tulemus kui vaadeldud tulemus. See ei ole tõenäosus, et nullhüpotees on tõene. Valige olulisuse nivoo enne testi tegemist ning esitage lisaks p-väärtusele ka erinevus tollides.

Näiteks saame esimese ja teise baasi mängijate pikkuste võrdlemisel järgmised tulemused: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Väike p-väärtus on testi eelduste korral tõend selle vastu, et keskmised pikkused on võrdsed. Selle valimi esimese baasi mängijad on keskmiselt umbes 2,64 tolli pikemad. See vaatluslik võrdlus ei tõesta, et mängupositsioon põhjustab pikkuse erinevuse.

On ka mitmesuguseid muid hüpoteese, mida võiksime kontrollida, näiteks:

* Hinnata, kas vaadeldud andmed sobivad etteantud jaotusega; hüpoteesi tagasilükkamata jätmine ei tõesta, et andmed järgivad seda jaotust.
* Kontrollida populatsiooni keskmist etteantud väärtuse suhtes
* Võrrelda mitme valimi keskmisi (nt milline on õnnelikkuse taseme erinevus eri vanuserühmade vahel)

## Suurte arvude seadus ja tsentraalne piirteoreem

Tsentraalne **piirteoreem** selgitab, miks keskmiste puhul tekivad normaaljaotuse lähendid. Sõltumatute, identselt jaotunud vaatluste korral, kui nende keskväärtus on lõplik &mu; ja dispersioon on lõplik ning positiivne &sigma;<sup>2</sup>, läheneb standardiseeritud valimi keskmine N-i kasvades normaaljaotusele. Piisavalt suure N korral on valimi keskmine `(X₁ + ... + Xₙ)/N` ligikaudu normaaljaotusega, keskväärtusega &mu; ja dispersiooniga &sigma;<sup>2</sup>/N.

> See puudutab korduvate valimite keskmiste jaotust, mitte algsete vaatluste jaotust. Ilma lisatingimusteta ei kehti see suvaliselt sõltuvate vaatluste ega lõpmatu dispersiooniga jaotuste korral.

Suurte **arvude seadus** on eraldiseisev tulemus: sobivate eelduste korral läheneb valimi keskmine suvaliselt &mu; suurusele, kui valimi maht kasvab. See ei taga lõpliku valimi korral täpset võrdsust.

## Kovariatsioon ja korrelatsioon

Üks asi, mida andmeteadus teeb, on andmete vaheliste seoste leidmine. Ütleme, et kaks jada **korreleeruvad** kui nad käituvad samal ajal sarnaselt, st kas tõusevad/või langevad samaaegselt või tõuseb üks jada, kui teine langeb, ja vastupidi. Teisisõnu näib, et kahe jada vahel on mingi seos.

> Korrelatsioon üksi ei tõesta põhjuslikku seost. Seose võivad tekitada segavad muutujad, valikuefektid ja juhus. Enne korrelatsiooni tõlgendamist joonistage andmed graafikule ja uurige, kuidas need koguti.

 Matemaatiliselt on peamine mõiste, mis näitab kahe juhusliku muutuja vahelist seost, **kovariatsioon**, mida arvutatakse järgmiselt: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Arvutame mõlema muutuja hälbe nende keskmisest ja korrutame seejärel need hälbed omavahel. Kui mõlemad muutujad kalduvad keskmisest samas suunas kõrvale, on korrutis alati positiivne ja annab kokku positiivse kovariatsiooni. Kui mõlema muutuja hälbed on vastassuunalised (st üks jääb alla keskmise, kui teine tõuseb üle keskmise), saame alati negatiivsed arvud, mille summa annab negatiivse kovariatsiooni. Kui hälbed ei sõltu teineteisest, on nende summa ligikaudu null.

Kovariatsioon sõltub mõõtühikutest. Jagades selle mõlema standardhälbega, saame **Pearsoni korrelatsiooni**, mis jääb vahemikku -1 kuni 1, kui mõlema muutuja dispersioon on nullist erinev. Väärtused 1 ja -1 tähistavad täiuslikku positiivset ja negatiivset lineaarset seost; 0 tähendab lineaarse seose puudumist, **mitte sõltumatust**. Näiteks võivad sümmeetrilise X-jaotuse korral X ja X² olla nullkorrelatsiooniga, kuid siiski sõltuvad.

**Näide**: Saame arvutada eespool nimetatud andmestiku pesapallurite kaalu ja pikkuse korrelatsiooni:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Tulemuseks saame **korrelatsioonimaatriksi** nagu see:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Korrelatsioonimaatriksis C on C<sub>ij</sub> muutujate S<sub>i</sub> ja S<sub>j</sub>korrelatsioon. Diagonaalil on väärtus 1, kui muutuja dispersioon ei ole null ja olemas on piisavalt kehtivaid vaatlusi. Konstantsete veergude või liiga väheste vaatlustega veergude korral võivad väärtused olla määratlemata; (`NaN`) sellisel juhul on ka maatriksi vastavad kirjed määratlemata.

Meie puhul näitab väärtus 0,53, et inimese kaalu ja pikkuse vahel on teatav korrelatsioon. Seost saab visuaalselt uurida ka nii, et joonistame ühe väärtuse teise suhtes hajuvusdiagrammile:

![Kaalu ja pikkuse seos](../../../../translated_images/et/weight-height-relationship.3f06bde4ca2aba99.webp)

> Rohkem näiteid korrelatsiooni ja kovariatsiooni kohta leiab [kaasnevast märkmikust](notebook.ipynb).

## Kokkuvõte

Selles jaotises õppisime:

* andmete põhilisi statistilisi omadusi, näiteks keskmist, dispersiooni, moodi ja kvartiile
* juhuslike muutujate erinevaid jaotusi, sealhulgas normaaljaotust
* kuidas leida erinevate tunnuste vahelist korrelatsiooni
* kuidas kasutada statistilisi teste hüpoteeside kohta tõendite hindamiseks, väitmata, et need tõestavad midagi,
* kuidas arvutada valimiandmete põhjal juhusliku muutuja usaldusvahemikke

Kuigi see pole kaugeltki ammendav loetelu tõenäosuse ja statistika teemadest, peaks sellest piisama, et anda teile kursusel hea algus.

## 🚀 Väljakutse

Kasutage märkmikus olevat näidiskoodi järgmiste hüpoteeside kontrollimiseks: 

1. Esimese baasi mängijad on vanemad kui teise baasi mängijad
2. Esimese baasi mängijad on pikemad kui kolmanda baasi mängijad
3. Lühimängijad on pikemad kui teise baasi mängijad

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Kordamine ja iseseisev õpe

Tõenäosus ja statistika on nii lai valdkond, et väärib omaette kursust. Kui soovite teooriasse sügavamale minna, võite jätkata mõne järgmise raamatu lugemist:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) New Yorgi ülikoolist on koostanud suurepärased loengumärkmed [Tõenäosus ja statistika andmeteaduse jaoks](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (saadaval veebis)
1. [Peter ja Andrew Bruce. „Praktiline statistika andmeteadlastele”.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[näidiskood R-is](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. „Statistika andmeteaduse jaoks”.](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[näidiskood R-is](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Ülesanne

[Väike diabeediuuring](assignment.md)

## Tänuavaldused

Selle õppetunni autor on ♥️ abil [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->