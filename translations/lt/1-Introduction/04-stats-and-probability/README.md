# Trumpas įvadas į statistikącs and Probability

|![ SVizualūs užrašai, autorius [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistika ir tikimybių teorija – _Vizualių užrašų autorė [@nitya](https://twitter.com/nitya)_ |

Statistika ir tikimybių teorija yra dvi glaudžiai susijusios matematikos sritys, labai svarbios duomenų mokslui. Dirbti su duomenimis galima ir neturint gilių matematikos žinių, tačiau vis tiek geriau žinoti bent pagrindines sąvokas. Čia pateiksime trumpą įvadą, kuris padės pradėti.

[![Įvadinis vaizdo įrašas](../../../../translated_images/lt/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Mokymosi tikslai ir būtinosios žinios

Naudokite vidurkius ir grafikus duomenims apibendrinti, atsargiai interpretuokite pasikliautinuosius intervalus ir p reikšmes, o tiesinę koreliaciją atskirkite nuo priežastinio ryšio. Skaitymui pakanka būti susipažinus su 03 pamoka ir mokėti pagrindinius aritmetikos veiksmus. Norėdami praktiškai dirbti su Python, vadovaukitės šakniniame kataloge esančiu [diegimo vadovu](../../INSTALLATION.md) ir paleiskite pagrindinę šio katalogo užrašinę (pavyzdinė užduotis iš `solution`).

## [Priešpaskaitinis testas](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Tikimybė ir atsitiktiniai dydžiai

**Tikimybė** yra skaičius nuo 0 iki 1, nusakantis, kiek tikėtinas **įvykis** . Ji apibrėžiama kaip palankių baigčių skaičius (kurios lemia įvykį), padalytas iš visų baigčių skaičiaus, darant prielaidą, kad visos baigtys yra vienodai tikėtinos. Pavyzdžiui, metant kauliuką, tikimybė išmesti lyginį skaičių yra 3/6 = 0.5.

Kalbėdami apie įvykius, naudojame **atsitiktinius dydžius**. Pavyzdžiui, atsitiktinis dydis, reiškiantis metant kauliuką gautą skaičių, gali įgyti reikšmes nuo 1 iki 6. Skaičių nuo 1 iki 6 aibė vadinama **elementariųjų įvykių erdve**. Galime kalbėti apie tikimybę, kad atsitiktinis dydis įgis tam tikrą reikšmę, pavyzdžiui, P(X=3)=1/6.

Ankstesnio pavyzdžio atsitiktinis dydis vadinamas **diskrečiuoju**, nes jo elementariųjų įvykių erdvė yra skaiti, t. y. joje yra atskiros reikšmės, kurias galima išvardyti. Kartais elementariųjų įvykių erdvė yra realiųjų skaičių intervalas arba visa realiųjų skaičių aibė. Tokie dydžiai vadinami **tolydžiaisiais**. Geras pavyzdys yra autobuso atvykimo laikas.

## Tikimybių skirstinys

Diskrečiųjų atsitiktinių dydžių atveju kiekvieno įvykio tikimybę lengva aprašyti funkcija P(X). Kiekvienai reikšmei *s* iš elementariųjų įvykių erdvės *S* ji priskiria skaičių nuo 0 iki 1 taip, kad visų P reikšmių(X=s) visiems įvykiams suma būtų lygi 1.

Geriausiai žinomas diskretusis skirstinys yra **tolygusis skirstinys**, kurio elementariųjų įvykių erdvėje yra N elementų, o kiekvieno jų tikimybė vienoda ir lygi 1/N. 

Sunkiau aprašyti tolydžiojo dydžio, kurio reikšmės priklauso tam tikram intervalui [a,b]arba visai realiųjų skaičių aibei &Ropf;, tikimybių skirstinį. Panagrinėkime autobuso atvykimo laiką. Tiesą sakant, bet kurio tikslaus atvykimo laiko *t*, atveju tikimybė, kad autobusas atvyks būtent tuo metu, yra 0!

> Dabar žinote, kad nulinės tikimybės įvykiai nutinka, ir labai dažnai! Bent jau kiekvieną kartą, kai atvyksta autobusas!

Galime kalbėti tik apie tikimybę, kad dydis pateks į tam tikrą reikšmių intervalą, pvz., P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Šiuo atveju tikimybių skirstinys aprašomas **tikimybės tankio funkcija** p(x), tokia, kad

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/lt/probability-density.a8aad29f17a14afb.webp)
  
Tolydusis tolygiojo skirstinio analogas vadinamas **tolydžiuoju tolygiuoju skirstiniu**, kuris apibrėžtas baigtiniame intervale. Tikimybė, kad reikšmė X pateks į l ilgio intervalą, yra proporcinga l ir didėja iki 1.

Kitas svarbus skirstinys yra **normalusis skirstinys**, apie kurį toliau kalbėsime išsamiau.

## Vidurkis, dispersija ir standartinis nuokrypis

Tarkime, stebime n atsitiktinio dydžio X reikšmių: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Jų **vidurkis** (arba **aritmetinis vidurkis**) yra (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Populiacijos vidurkis taip pat vadinamas **matematine viltimi**, žymima **E**(X). Esant tinkamoms imties sudarymo prielaidoms, imties vidurkis artėja prie šios matematinės vilties, kai imtis didėja; prie šių prielaidų grįšime aptardami didžiųjų skaičių dėsnį.

> Galima parodyti, kad bet kuriam diskrečiajam skirstiniui, kurio reikšmės yra {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} ir atitinkamos tikimybės yra p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, matematinė viltis lygi E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Norėdami nustatyti, kiek reikšmės yra išsisklaidžiusios, galime apskaičiuoti dispersiją &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, kur &mu; yra sekos vidurkis. Reikšmė &sigma; vadinama **standartiniu nuokrypiu**, o &sigma;<sup>2</sup> vadinama **dispersija**.

Ši formulė aprašo stebėtų reikšmių dispersiją (numatytoji NumPy parinktis). Įvertindami populiacijos dispersiją pagal imtį, naudokite imties dispersiją, kurios vardiklis yra `n - 1`; pandas `var()` ir `std()` pagal numatytuosius nustatymus naudoja šį principą. Dispersijos vienetai yra pakelti kvadratu, o standartinio nuokrypio vienetai yra tokie patys kaip pradinių duomenų.

## Moda, mediana ir kvartiliai

Kartais vidurkis netinkamai atspindi „tipinę“ reikšmę: kelios kraštutinės stebėtos reikšmės gali jį smarkiai pakeisti. **Mediana** yra vidurinė surikiuotų duomenų reikšmė; jei stebėjimų skaičius lyginis, paprastai apskaičiuojame dviejų vidurinių reikšmių vidurkį. Bent pusė stebėtų reikšmių yra ne didesnės už medianą, o bent pusė – ne mažesnės, įskaitant jai lygias reikšmes.

Norint geriau suprasti duomenų skirstinį, naudinga aptarti **kvartilius**:

* Pirmasis kvartilis, arba Q1, yra reikšmė, už kurią mažesni 25 % duomenų
* Trečiasis kvartilis, arba Q3, yra reikšmė, už kurią mažesni 75 % duomenų

Medianos ir kvartilių ryšį galime pavaizduoti grafiškai diagramoje, vadinamoje **stačiakampe diagrama**:

<img src="../../../../translated_images/lt/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Čia taip pat apskaičiuojame **tarpkvartilinį plotį** IQR=Q3-Q1 ir vadinamąsias **išskirtis** – reikšmes, esančias už ribų [Q1-1.5*IQR,Q3+1.5*IQR].

Duomenų **moda** yra dažniausiai pasitaikanti reikšmė. Ji naudinga kategoriniams duomenims, pavyzdžiui, mėgstamiausioms spalvoms, apibūdinti. Jei raudona spalva užkoduota skaičiumi 1, o mėlyna – skaičiumi 2, šių kodų vidurkis nenusako prasmingos mėgstamiausios spalvos, nes kodai yra sutartinės žymos. Moda yra populiariausia spalva. Jei dvi ar daugiau spalvų pasitaiko vienodai dažnai ir dažniau už kitas, yra kelios modos.

## Realaus pasaulio duomenys

Analizuodami realaus gyvenimo duomenis, dažnai susiduriame ne su atsitiktiniais dydžiais tiesiogine prasme, nes neatliekame bandymų, kurių rezultatas nežinomas. Pavyzdžiui, panagrinėkime beisbolo žaidėjų komandą ir jų kūno duomenis, tokius kaip ūgis, svoris ir amžius. Šie skaičiai nėra visiškai atsitiktiniai, tačiau vis tiek galime taikyti tas pačias matematines sąvokas. Pavyzdžiui, žmonių svorių seką galima laikyti tam tikro atsitiktinio dydžio reikšmių seka. Toliau pateikta tikrų beisbolo žaidėjų iš [Major League Baseball](http://mlb.mlb.com/index.jsp)svorių seka, paimta iš [šio duomenų rinkinio](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (patogumo dėlei parodytos tik pirmosios 20 reikšmių):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Pastaba**: Darbo su šiuo duomenų rinkiniu pavyzdį rasite [pridedamoje užrašinėje](notebook.ipynb). Šioje pamokoje taip pat pateikiama įvairių užduočių, kurias galite atlikti įrašydami kodą į tą užrašinę. Jei nežinote, kaip dirbti su duomenimis, nesijaudinkite – prie darbo su duomenimis naudojant Python grįšime vėliau. Jei nežinote, kaip paleisti kodą Jupyter Notebook aplinkoje, peržiūrėkite [šį straipsnį](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Štai stačiakampė diagrama, kurioje parodyti mūsų duomenų vidurkis, mediana ir kvartiliai:

![Svorio stačiakampė diagrama](../../../../translated_images/lt/weight-boxplot.1dbab1c03af26f8a.webp)

Kadangi mūsų duomenyse pateikiama informacija apie skirtingus žaidėjų **vaidmenis**, taip pat galime sudaryti stačiakampę diagramą pagal vaidmenis – tai padės suprasti, kaip parametrų reikšmės skiriasi priklausomai nuo vaidmens. Šį kartą nagrinėsime ūgį:

![Stačiakampė diagrama pagal vaidmenį](../../../../translated_images/lt/boxplot_byrole.036b27a1c3f52d42.webp)

Ši diagrama leidžia manyti, kad šios imties pirmosios bazės žaidėjai vidutiniškai yra aukštesni už antrosios bazės žaidėjus. Vėliau skirtumą patikrinsime formaliau, nurodydami šio palyginimo prielaidas ir ribotumus.

> Tikimybinis modelis gali padėti analizuoti stebėjimus, tačiau turime atsižvelgti į tai, kaip duomenys buvo surinkti. Įrašai gali būti priklausomi arba nereprezentatyvūs. Vien statistinio metodo taikymas savaime nepadaro prognozės patikimos.

Norėdami pamatyti mūsų duomenų skirstinį, galime nubraižyti grafiką, vadinamą **histograma**. X ašyje būtų pateikti įvairūs svorio intervalai (vadinamieji **intervalai**), o vertikalioji ašis rodytų, kiek kartų mūsų atsitiktinio dydžio imties reikšmės pateko į atitinkamą intervalą. 

![Realaus pasaulio duomenų histograma](../../../../translated_images/lt/weight-histogram.bfd00caf7fc30b14.webp)

Šioje histogramoje matyti, kad visos reikšmės telkiasi aplink tam tikrą vidutinį svorį, o kuo labiau nuo jo tolstame, tuo rečiau pasitaiko atitinkamų svorio reikšmių. Kitaip tariant, labai mažai tikėtina, kad beisbolo žaidėjo svoris smarkiai skirsis nuo vidutinio. Svorio dispersija rodo, kiek svoris gali skirtis nuo vidurkio.

> Kitos populiacijos, pavyzdžiui, universiteto studentų, vidurkis, dispersija **ir forma**. gali skirtis. Beisbolo žaidėjų duomenimis išmokytas modelis nebūtinai tinka tai populiacijai. Tai viena iš priežasčių nagrinėti, kam duomenų rinkinys atstovauja.
>
## Normalusis skirstinys

Anksčiau matytas svorio skirstinys yra labai tipiškas, o daugelis realaus pasaulio matavimų pasižymi tos pačios rūšies skirstiniu, tik su kitokiu vidurkiu ir dispersija. Šis skirstinys vadinamas **normaliuoju skirstiniu**, ir statistikoje atlieka labai svarbų vaidmenį.

Normalusis skirstinys yra naudinga kai kurių matavimų aproksimacija, o ne taisyklė, kuriai paklūsta visi matavimai. Patikrinę, ar ši aproksimacija tinka, galime simuliuoti svorius naudodami stebėtą vidurkį ir standartinį nuokrypį:

```python
samples = np.random.normal(mean,std,1000)
``` 

Nubraižę sugeneruotų imties reikšmių histogramą, pamatysime vaizdą, labai panašų į pateiktą aukščiau. Padidinę imties reikšmių ir intervalų skaičių, galime gauti normalesniojo skirstinio vaizdą, artimesnį idealiajam:

![Normalusis skirstinys, kurio vidurkis=0 ir standartinis nuokrypis=1](../../../../translated_images/lt/normal-histogram.dfae0d67c202137d.webp)

*Normalusis skirstinys, kurio vidurkis=0 ir standartinis nuokrypis=1*

## Pasikliautinieji intervalai

Kalbėdami apie beisbolo žaidėjų svorį, darome prielaidą, kad egzistuoja tam tikras **atsitiktinis dydis W** atitinkantis idealų visų beisbolo žaidėjų svorio tikimybių skirstinį (vadinamąją **populiaciją**). Mūsų svorių seka atitinka visų beisbolo žaidėjų poaibį, kurį vadiname **imtimi**. Įdomu, ar galime sužinoti W skirstinio parametrus, t. y. populiacijos vidurkį ir dispersiją?

Paprasčiausias atsakymas būtų apskaičiuoti mūsų imties vidurkį ir dispersiją. Tačiau gali atsitikti taip, kad mūsų atsitiktinė imtis netiksliai atspindi visą populiaciją. Todėl prasminga kalbėti apie **pasikliautinąjį intervalą**.

> Taikant tam tikras prielaidas, **95 % pasikliautinasis intervalas** gaunamas taikant procedūrą, pagal kurią maždaug 95 % atvejų, pakartotinai sudarant nepriklausomas imtis, intervalas apimtų fiksuotą populiacijos vidurkį. Tai nereiškia, kad į intervalą patenka 95 % žaidėjų arba kad jau apskaičiuotas intervalas su 95 % tikimybe apima vidurkį.

Pakartotinėse imtyse imties vidurkis ir intervalo galai kinta, o populiacijos vidurkis &mu; nekinta. Mums reikia reprezentatyvaus imties sudarymo proceso ir tinkamų nepriklausomumo prielaidų. Siauras intervalas negali ištaisyti šališko imties sudarymo.

Užrašinėje naudojamas **Stjudento t pasikliautinasis intervalas**. Nepriklausomų pagal normalųjį skirstinį pasiskirsčiusių stebėjimų standartizuotas imties vidurkis, naudojant įvertintą standartinį nuokrypį, paklūsta Stjudento t skirstiniui. Kitoms populiacijoms tai gali būti aproksimacija; įvertinkite imties dydį, asimetriją ir priklausomybę.

> **Įdomus faktas**: Stjudento skirstinys pavadintas matematiko William Sealy Gosset, kuris paskelbė savo straipsnį slapyvardžiu „Student“, garbei. Jis dirbo Guinness alaus darykloje ir, pagal vieną iš versijų, jo darbdavys nenorėjo, kad visuomenė sužinotų apie statistinių testų naudojimą žaliavų kokybei nustatyti.

teigiamą `(1+p)/2` Stjudento t skirstinio kvantilį A su `n-1` laisvės laipsnių. Intervalas yra X&pm;A*D/&radic;n, kur X yra imties vidurkis, o D – imties standartinis nuokrypis.

> **Pastaba**: Taip pat neaptariame svarbios sąvokos – [laisvės laipsnių](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), kuri svarbi kalbant apie Stjudento skirstinį. Norėdami geriau suprasti šią sąvoką, galite paskaityti išsamesnių statistikos vadovėlių.

Pasikliautinojo intervalo svoriui ir ūgiui apskaičiavimo pavyzdys pateiktas [pridedamuose užrašų sąsiuviniuose](notebook.ipynb).

| p | Vidutinis svoris |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Svoris nurodytas svarais, o ūgis – coliais. Pridedamame TSV faile saugomi duomenys, kuriuose **ūgis pateiktas prieš svorį**. Vieno trūkstamo svorio reikšmės neįtraukiame, o ne išgalvojame ją pagal ankstesnį žaidėją; šiuose intervaluose naudojami 1 033 stebėti svoriai.

Atkreipkite dėmesį, kad kuo didesnis pasikliautinumo lygmuo, tuo platesnis pasikliautinasis intervalas. 

## Hipotezių tikrinimas 

Mūsų beisbolo žaidėjų duomenų rinkinyje yra skirtingų žaidėjų pozicijų, kurias galima apibendrinti taip (pažvelkite į [pridedamą užrašų sąsiuvinį](notebook.ipynb) ir pamatysite, kaip galima apskaičiuoti šią lentelę):

| Pozicija | Ūgis | Svoris | Skaičius |
|------|--------|--------|-------|
| Gaudytojas | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Lauko žaidėjas | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Trumpasis gynėjas | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Galime pastebėti, kad pirmųjų bazių žaidėjų vidutinis ūgis didesnis nei antrųjų bazių žaidėjų. Todėl galime susigundyti padaryti išvadą, kad **pirmųjų bazių žaidėjai yra aukštesni už antrųjų bazių žaidėjus**.

> Šis teiginys vadinamas **hipoteze**, nes nežinome, ar jis iš tiesų teisingas.

Tačiau ne visada akivaizdu, ar galime padaryti tokią išvadą. Iš ankstesnės diskusijos žinome, kad kiekvienas vidurkis turi atitinkamą pasikliautinąjį intervalą, todėl šis skirtumas gali būti vien statistinė paklaida. Hipotezei patikrinti reikia formalesnio būdo.

Apskaičiuokime atskirus pirmųjų ir antrųjų bazių žaidėjų ūgio pasikliautinuosius intervalus:

| Pasikliautinumas | Pirmųjų bazių žaidėjai | Antrųjų bazių žaidėjai |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Pateikti intervalai nesikerta, o tai rodo galimą skirtumą. Atskirų intervalų palyginimas nėra tas pats, kas skirtumo tikrinimas, ir nė vienas iš šių būdų neįrodo teiginio apie kiekvieną žaidėją ar visą populiaciją.

Formaliau tariant, sprendžiame, ar **du tikimybių skirstiniai yra vienodi**, arba bent jau turi tuos pačius parametrus. Tam reikia taikyti skirtingus testus, priklausomai nuo skirstinio. Jei žinome, kad mūsų skirstiniai yra normalieji, galime taikyti **[Stjudento t kriterijų](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Čia taikome **Welcho dviejų imčių t kriterijų**, kuriam nereikia prielaidos, kad populiacijų dispersijos vienodos. Jo nulinė hipotezė teigia, kad dviejų populiacijų vidutinis ūgis yra vienodas. t statistika nusako stebėto vidurkių skirtumo dydį, palyginti su įvertinta standartine paklaida.

SciPy funkcija `ttest_ind(..., equal_var=False)` grąžina t statistiką ir dvipusę p reikšmę. p reikšmė yra tikimybė, **darant prielaidą, kad nulinė hipotezė ir testo prielaidos teisingos,**, gauti bent tiek pat ekstremalų rezultatą, kiek stebėtas. Tai nėra tikimybė, kad nulinė hipotezė teisinga. Prieš atlikdami testą pasirinkite reikšmingumo lygmenį ir nurodykite skirtumą coliais bei p reikšmę.

Pavyzdžiui, palyginę pirmųjų ir antrųjų bazių žaidėjų ūgį, gauname šiuos rezultatus: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Maža p reikšmė, esant testo prielaidoms, yra įrodymas prieš vienodų vidutinių ūgių hipotezę. Šios imties pirmųjų bazių žaidėjai vidutiniškai yra maždaug 2,64 colio aukštesni. Šis stebėjimo duomenimis paremtas palyginimas neįrodo, kad žaidėjo pozicija lemia ūgio skirtumą.

Taip pat galime tikrinti ir kitokio pobūdžio hipotezes, pavyzdžiui:

* Įvertinti, ar stebimi duomenys suderinami su nurodytu skirstiniu; hipotezės neatmetimas neįrodo, kad skirstinys teisingas.
* Patikrinti populiacijos vidurkį, palyginti su nurodyta reikšme
* Palyginti kelių imčių vidurkius (pvz., kuo skiriasi skirtingų amžiaus grupių laimės lygis)

## Didžiųjų skaičių dėsnis ir centrinė ribinė teorema

Ši **centrinė ribinė teorema** paaiškina, kodėl vidurkiams taikomi normaliojo skirstinio aproksimavimai. Nepriklausomiems, vienodai pasiskirsčiusiems stebėjimams, kurių vidurkis baigtinis &mu; ir dispersija baigtinė bei teigiama &sigma;<sup>2</sup>, standartizuotas imties vidurkis, didėjant N, artėja prie normaliojo skirstinio. Kai N pakankamai didelis, imties vidurkis `(X₁ + ... + Xₙ)/N` yra apytiksliai normaliai pasiskirstęs, jo vidurkis yra &mu; o dispersija &sigma;<sup>2</sup>/N.

> Tai susiję su pakartotinių imčių vidurkių skirstiniu, o ne pradinių stebėjimų skirstiniu. Be papildomų sąlygų tai netaikoma savavališkai priklausomiems stebėjimams ar skirstiniams su begaline dispersija.

Tai **didžiųjų skaičių dėsnis** yra atskiras rezultatas: esant tinkamoms prielaidoms, imties vidurkis vis labiau priartėja prie &mu; didėjant imties dydžiui. Jis negarantuoja tikslios lygybės baigtinėje imtyje.

## Kovariacija ir koreliacija

Vienas iš duomenų mokslo uždavinių – rasti ryšius tarp duomenų. Sakome, kad dvi sekos **koreliuoja** kai tuo pačiu metu jų elgsena yra panaši, t. y. jos arba kyla/ir krinta kartu, arba vienai sekai kylant kita krinta, ir atvirkščiai. Kitaip tariant, atrodo, kad tarp sekų yra tam tikras ryšys.

> Vien koreliacija neįrodo priežastinio ryšio. Sąsają gali lemti klaidinantys kintamieji, atrankos poveikis ar atsitiktinumas. Prieš interpretuodami koreliaciją, nubraižykite duomenis ir išsiaiškinkite, kaip jie buvo surinkti.

 Matematiškai pagrindinė sąvoka, parodanti ryšį tarp dviejų atsitiktinių kintamųjų, yra **kovariacija**, kuri apskaičiuojama taip: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Apskaičiuojame abiejų kintamųjų nuokrypius nuo jų vidurkių, o tada šių nuokrypių sandaugą. Jei abu kintamieji nukrypsta ta pačia kryptimi, sandauga visada bus teigiama, todėl jų suma sudarys teigiamą kovariaciją. Jei abiejų kintamųjų nuokrypiai nesutampa (t. y. vienam nukrypus žemiau vidurkio, kitas nukrypsta aukščiau vidurkio), visada gausime neigiamas reikšmes, kurių suma sudarys neigiamą kovariaciją. Jei nuokrypiai nepriklausomi, jų suma bus apytiksliai lygi nuliui.

Kovariacija priklauso nuo matavimo vienetų. Padalijus ją iš abiejų standartinių nuokrypių, gaunama **Pearsono koreliacija**, tarp -1 ir 1, kai abiejų kintamųjų dispersija nelygi nuliui. Reikšmės 1 ir -1 rodo tobulą teigiamą ir neigiamą tiesinį ryšį; 0 reiškia, kad tiesinio ryšio nėra, **bet ne nepriklausomumą**. Pavyzdžiui, simetriškai pasiskirsčiusio X ir X² koreliacija gali būti lygi nuliui, nors šie kintamieji yra priklausomi.

**Pavyzdys**: Galime apskaičiuoti beisbolo žaidėjų svorio ir ūgio koreliaciją iš anksčiau minėto duomenų rinkinio:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Taigi gauname tokią **koreliacijos matricą** :

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Koreliacijos matricoje C elementas C<sub>ij</sub> yra kintamųjų S<sub>i</sub> ir S<sub>j</sub>koreliacija. Įstrižainės elementai lygūs 1, kai kintamojo dispersija nelygi nuliui ir yra pakankamai tinkamų stebėjimų. Nekintantys arba nepakankamai stebėti stulpeliai gali turėti neapibrėžtų (`NaN`) reikšmių.

Mūsų atveju 0,53 reikšmė rodo tam tikrą žmogaus svorio ir ūgio koreliaciją. Ryšiui vizualiai pamatyti taip pat galime sudaryti vienos reikšmės sklaidos diagramą pagal kitą:

![Svorio ir ūgio ryšys](../../../../translated_images/lt/weight-height-relationship.3f06bde4ca2aba99.webp)

> Daugiau koreliacijos ir kovariacijos pavyzdžių rasite [pridedamame užrašų sąsiuvinyje](notebook.ipynb).

## Išvada

Šiame skyriuje sužinojome:

* pagrindines statistines duomenų savybes, tokias kaip vidurkis, dispersija, moda ir kvartiliai
* įvairius atsitiktinių dydžių skirstinius, įskaitant normalųjį skirstinį
* kaip rasti skirtingų savybių koreliaciją
* kaip statistiniais testais įvertinti hipotezių pagrįstumą, neteigant, kad jos įrodytos,
* kaip pagal atsitiktinio dydžio imtį apskaičiuoti pasikliautinuosius intervalus

Tai tikrai nėra išsamus tikimybių ir statistikos temų sąrašas, tačiau jo turėtų pakakti, kad galėtumėte gerai pradėti šį kursą.

## 🚀 Iššūkis

Naudodami užrašų sąsiuvinyje pateiktą pavyzdinį kodą, patikrinkite ir kitas hipotezes: 

1. Pirmųjų bazių žaidėjai yra vyresni už antrųjų bazių žaidėjus
2. Pirmųjų bazių žaidėjai yra aukštesni už trečiųjų bazių žaidėjus
3. Trumpieji gynėjai yra aukštesni už antrųjų bazių žaidėjus

## [Paskaitos viktorina](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Apžvalga ir savarankiškas mokymasis

Tikimybės teorija ir statistika yra tokia plati tema, kad jai verta skirti atskirą kursą. Jei norite giliau išnagrinėti teoriją, galite skaityti šias knygas:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) iš Niujorko universiteto parengė puikius paskaitų užrašus [Tikimybė ir statistika duomenų mokslui](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (prieinama internete)
1. [Peteris ir Andrew Bruce’ai. Praktinė statistika duomenų mokslininkams.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[pavyzdinis kodas R kalba](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Milleris. Statistika duomenų mokslui](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[pavyzdinis kodas R kalba](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Užduotis

[Nedidelis diabeto tyrimas](assignment.md)

## Padėkos

Šią pamoką su ♥️ parengė [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->