# Paglalarawan ng mga Dami

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Paglalarawan ng mga Dami - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Sa araling ito, gagamit ka ng Python upang paghambingin ang mga sukat at bilangin ang mga kategorya sa isang dataset ng mga uri ng ibon sa Minnesota. Bawat isa sa 443 row ay naglalarawan ng isang uri ng ibon, hindi ng isang indibidwal na ibon o ng isang sarbey sa populasyon. Sisiyasatin mo rin ang mga kahina-hinalang sukat sa halip na ipagpalagay na walang mali ang inihandang dataset.

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Suriin ang lawak ng pakpak gamit ang Matplotlib

Isang mahusay na library para gumawa ng mga simple at sopistikadong plot at chart ng iba't ibang uri ay ang [Matplotlib](https://matplotlib.org/stable/index.html). Sa pangkalahatan, kabilang sa proseso ng pag-plot ng datos gamit ang mga library na ito ang pagtukoy sa mga bahagi ng iyong dataframe na gusto mong suriin, pagsasagawa ng mga kinakailangang pagbabago sa datos na iyon, pagtatalaga ng mga halaga sa x at y axis nito, pagpapasya kung anong uri ng plot ang ipapakita, at pagkatapos ay pagpapakita nito. Nag-aalok ang Matplotlib ng maraming uri ng visualization, ngunit sa araling ito, pagtuunan natin ang mga pinakanaaangkop sa paglalarawan ng dami: mga line chart, scatterplot, at bar plot.

> ✅ Piliin ang chart na pinakanaaangkop sa estruktura ng iyong datos at sa kuwentong nais mong sabihin. 
>
> - Para suriin ang mga trend sa paglipas ng panahon: line
> - Para paghambingin ang mga halaga ng kategorya: bar o column
> - Para ipakita kung paano nauugnay ang mga bahagi sa kabuuan: pie
> - Para ipakita ang distribusyon ng mga numerikal na halaga: histogram o box plot
> - Para ipakita ang ugnayan sa pagitan ng dalawang sukat: scatterplot

Kung mayroon kang dataset at kailangan mong alamin kung gaano karami ang isang partikular na bagay, isa sa mga unang dapat mong gawin ay suriin ang mga halaga nito. 

✅ May napakahuhusay na “cheat sheet” para sa Matplotlib na makikita sa [dito](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Gumawa ng line plot ng mga halaga ng lawak ng pakpak ng mga ibon

Buksan ang `notebook.ipynb` file sa root folder ng folder ng araling ito at magdagdag ng cell.

> Tandaan: nakaimbak ang datos sa root folder ng repo na ito, sa `/data` folder.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Halo ng teksto at mga numero ang datos na ito:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

I-plot natin ang pinakamalalaking halaga ng lawak ng pakpak. Iniuugnay ng unang linyang ito ang mga row ayon sa pagkakasunod-sunod ng mga ito sa dataset, hindi ayon sa panahon: demonstrasyon lamang sa pag-plot ang mga nagdurugtong na segment, hindi katibayan ng trend. Itinuturing na sentimetro ang haba at lawak ng pakpak (cm), at gramo naman ang bigat ng katawan (g), at sisiyasatin sa ibaba ang mga kahina-hinalang halaga.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Pinakamalaking lawak ng pakpak](../../../../translated_images/tl/max-wingspan-02.e79fd847b2640b89.webp)

Ano ang agad mong napansin? Mukhang may kahit isang outlier—napakalaki ng lawak ng pakpak na iyon! Ang lawak ng pakpak na 2300 sentimetro ay katumbas ng 23 metro—may mga Pterodactyl ba na gumagala sa Minnesota? Siyasatin natin.

Maaari mong ayusin ang mga sukat sa Excel upang makita ang mga di-pangkaraniwang halagang ito. Dito, ipagpatuloy ang pagsisiyasat sa mga ito nang direkta sa plot; huwag itama ang mga ito nang hindi muna sinusuri ang pinagmulan at mga yunit.

Magdagdag ng mga label sa x-axis upang ipakita kung anong uri ng mga ibon ang tinutukoy:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![lawak ng pakpak na may mga label](../../../../translated_images/tl/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Kahit nakatakda sa 45 digri ang pag-ikot ng mga label, napakarami pa rin ng mga ito para mabasa. Subukan natin ang ibang paraan: lagyan lamang ng label ang mga outlier at ilagay ang mga label sa loob ng chart. Gumamit ng scatter chart upang magkaroon ng mas maraming espasyo para sa mga label:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Ano ang nangyayari rito? Ginamit mo ang `tick_params` upang itago ang mga label sa ibaba, at pagkatapos ay gumawa ka ng loop sa dataset ng mga ibon. Sa pag-plot ng chart gamit ang maliliit at bilog na asul na tuldok sa pamamagitan ng `bo`, sinuri mo kung may ibong may pinakamalaking lawak ng pakpak na higit sa 500 at, kung mayroon, ipinakita ang label nito sa tabi ng tuldok. Inilipat mo nang kaunti ang mga label sa y axis (`y * (1 - 0.05)`) at ginamit mo ang pangalan ng ibon bilang label.

Ano ang natuklasan mo?

![mga outlier](../../../../translated_images/tl/labeled-wingspan-02.6110e2d2401cd523.webp)

## Salain ang iyong datos

Di-pangkaraniwang laki ang nakatalang lawak ng pakpak ng Bald eagle at Prairie falcon. Ang **outlier** ay halagang malayo sa karamihan ng iba pang halaga; maaaring sanhi ito ng hindi pagtutugma ng mga yunit, pagkakamali sa pagtatala, o tunay na obserbasyon. Hindi masasabi ng chart lamang kung alin dito ang dahilan. Bilang paghahambing, gumuhit ng plot na pansamantalang hindi isinasama ang dalawang uri ng ibong ito:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Pansamantalang hindi isinama sa plot na ito ang dalawang kahina-hinalang sukat ng lawak ng pakpak; hindi nito binabago ang `birds`. Tiyakin ang mga yunit batay sa pinagmulan bago itama ang mga sukat. Isama pa rin ang lahat ng ibon sa mga bilang at sukat ng haba, na hindi nakadepende sa mga sukat ng lawak ng pakpak na ito.

![scatterplot ng lawak ng pakpak](../../../../translated_images/tl/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Ngayong mas madaling paghambingin ang natitirang mga sukat ng lawak ng pakpak, bumalik tayo sa kumpletong dataset para sa iba pang tanong.

Maaaring magpakita ng impormasyon tungkol sa mga halaga ng datos at sa mga distribusyon ng mga ito ang mga line at scatter plot, pero gusto nating pag-isipan ang mga halagang likas na makikita sa dataset na ito. Maaari kang gumawa ng mga visualization upang masagot ang mga sumusunod na tanong tungkol sa dami:

> - Ilang nakalistang uri ng ibon ang kabilang sa bawat kategorya ng ibon?
> - Ilang nakalistang uri ng ibon ang may bawat naitalang estado ng konserbasyon?
> - Ilang nakalistang uri ng ibon ang kabilang sa bawat genus o order (mga pangkat sa biyolohikal na klasipikasyon)?

## Suriin ang mga bar chart

Praktikal gamitin ang mga bar chart kapag kailangan mong magpakita ng mga pangkat ng datos. Suriin natin ang mga kategorya ng mga ibong nasa dataset na ito upang malaman kung alin ang pinakamarami.

Gumawa ng payak na bar chart sa notebook file.

✅ Gamitin ang mga tala ng lahat ng 443 uri ng ibon sa pagbibilang ng mga kategorya. Hindi nawawalan ng bisa ang kategorya ng isang uri ng ibon dahil lamang sa kahina-hinalang sukat ng lawak ng pakpak nito.

Pumili ng daming may iisang malinaw na yunit. Bilangin ang mga uri ng ibon sa bawat kategorya sa halip na pagsamahin ang haba at bigat, na walang makabuluhang paraan para idagdag:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Siksikan ang pahalang na axis sa dami ng pangalan ng kategorya. Gawing pahalang ang mga bar upang mas madaling basahin ang mga label nang hindi binabago ang mga bilang.

✅ Pansinin na ginagamit mo ang Pandas upang pamahalaan ang datos, at pagkatapos ay ipinauubaya mo sa Matplotlib ang paggawa ng chart.

Dahil maraming kategorya, ilagay ang mga label ng mga ito sa patayong axis at gumamit ng mga pahalang na bar:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategorya at haba](../../../../translated_images/tl/category-counts-02.0b9a0a4de42275ae.webp)

Ang Ducks/Geese/Waterfowl ang kategoryang may pinakamaraming nakalistang uri ng ibon: 45. Hindi ito nangangahulugang dito kabilang ang pinakamaraming indibidwal na ibon sa Minnesota; hindi sinusukat ng dataset ang dami ng populasyon. Isama ang mga bilang ng kategorya sa isang talahanayan sa tabi ng chart upang makita ng mga mambabasa ang eksaktong mga halaga nang hindi umaasa sa larawan.

✅ Subukan ang iba pang pagbibilang gamit ang dataset na ito. May ikinagulat ka ba?

## Paghahambing ng datos

Maaari mong subukan ang iba't ibang paghahambing ng pinangkat na datos sa pamamagitan ng paggawa ng mga bagong axes. Subukang paghambingin ang MaxLength ng isang ibon batay sa kategorya nito:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![paghahambing ng datos](../../../../translated_images/tl/category-length-02.7304bf519375c980.webp)

Paghambingin ang mga halaga sa inaasahan mo tungkol sa mga ibong ito, ngunit tingnan ang talahanayan bago tanggapin ang resulta. Hindi patunay na tama ang mga sukat sa likod ng datos ang isang chart na mukhang kapani-paniwala.

Makakagawa ka ng mas kawili-wiling mga visualization ng bar chart sa pamamagitan ng pagpapatong-patong ng datos. Pagpatung-patungin natin ang Minimum at Maximum Length para sa isang kategorya ng ibon:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

May isang bar ang bawat kategorya para sa pinakamataas na maximum at isa pa para sa pinakamababang minimum. Maaaring magmula sa magkakaibang uri ng ibon ang mga sukdulang halagang ito, kaya hindi ang agwat ng mga ito ang saklaw ng paglaki ng isang indibidwal na ibon. Ipinapakita ng mga makasaysayang larawan ang mga naunang bersyon; gamitin ang tahasang aggregation at legend sa kasalukuyang code.

![mga pinatong na halaga](../../../../translated_images/tl/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Hamon

Napakaraming impormasyong maiaalok ng dataset ng mga ibong ito tungkol sa iba't ibang uri ng ibon sa isang partikular na ekosistema. Maghanap sa internet ng iba pang dataset tungkol sa mga ibon. Magsanay gumawa ng mga chart at graph tungkol sa mga ibong ito upang makatuklas ng mga bagay na hindi mo pa alam.

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Pagbabalik-aral at Sariling Pag-aaral

Nagbigay sa iyo ang unang araling ito ng ilang impormasyon tungkol sa paggamit ng Matplotlib sa paglalarawan ng mga dami. Magsaliksik tungkol sa iba pang paraan ng paggamit ng mga dataset para sa visualization. [Plotly](https://github.com/plotly/plotly.py) ay isa sa mga hindi natin tatalakayin sa mga araling ito, kaya tingnan kung ano ang maiaalok nito.

## Takdang-aralin

[Mga Linya, Scatter, at Bar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->