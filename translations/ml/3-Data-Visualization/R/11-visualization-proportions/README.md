# അനുപാതങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ml/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|അനുപാതങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ - _സ്കെച്ച്നോട്ട് തയ്യാറാക്കിയത് [@nitya](https://twitter.com/nitya)_ |

ഈ പാഠത്തിൽ, നിങ്ങൾ ദൃശ്യവൽക്കരിക്കുക **അനുപാതങ്ങൾ**: ആകെ നിരീക്ഷണങ്ങളുടെ എണ്ണത്താൽ ഹരിച്ച വിഭാഗങ്ങളുടെ എണ്ണമാണ്. Agaricus/Lepiota കൂൺ ഡാറ്റാസെറ്റിൽ 23 നിരകളുള്ള 8,124 സാങ്കൽപ്പിക സാമ്പിളുകളുണ്ട്. നിരകളുടെ എണ്ണം വ്യത്യസ്ത ഇനങ്ങളുടെ എണ്ണമോ പ്രകൃതിയിലെ അവയുടെ വ്യാപ്തിയുടെ കണക്കുകൂട്ടലോ അല്ല.

ഈ സാമ്പിളുകൾ ഡാറ്റാ വിശകലനം പഠിക്കാനുള്ളതാണ്; യഥാർത്ഥ കൂൺ ഭക്ഷിക്കാൻ സുരക്ഷിതമാണോ എന്ന് തീരുമാനിക്കാനുള്ളതല്ല. ഒരു സമഗ്രത്തിന്റെ ഭാഗങ്ങൾ പ്രദർശിപ്പിക്കുന്ന മൂന്ന് രീതികൾ നിങ്ങൾ താരതമ്യം ചെയ്യും:

- പൈ ചാർട്ടുകൾ 🥧
- ഡോണട്ട് ചാർട്ടുകൾ 🍩
- വാഫിൾ ചാർട്ടുകൾ 🧇

> 💡 കൂൺ ഡാറ്റാസെറ്റ് പരിശോധിക്കാൻ ഈ പാഠത്തിലെ ggplot2 ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുക. Microsoft-ന്റെ [Charticulator ശേഖരം](https://github.com/microsoft/charticulator) ആർക്കൈവ് ചെയ്തതാണ്; അതിലെ പഴയ ട്യൂട്ടോറിയലുകൾ നിർബന്ധമായോ പരിപാലിക്കപ്പെടുന്ന പഠനപാതയായോ ഇല്ല.

## [പാഠത്തിനു മുമ്പുള്ള ക്വിസ്](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## നിങ്ങളുടെ കൂണുകളെ പരിചയപ്പെടൂ 🍄

ഈ പാഠത്തിന്റെ ഡയറക്ടറിയിൽ R ആരംഭിക്കുക `ggplot2` കൂടാതെ `dplyr` മുൻകൂട്ടി ഇൻസ്റ്റാൾ ചെയ്തിരിക്കണം; കാണുക [R സജ്ജീകരണവും സാധൂകരണ മാർഗ്ഗനിർദ്ദേശവും](../README.md). ഈ സാങ്കൽപ്പിക കൂൺ സാമ്പിളുകൾ വിശകലനം പഠിപ്പിക്കാനാണ്; സുരക്ഷിതമായി തിരിച്ചറിയാനോ ഭക്ഷ്യയോഗ്യത നിർണയിക്കാനോ അല്ല. അവ ഇറക്കുമതി ചെയ്യാം:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

വിശകലനത്തിന് ഉപയോഗപ്രദമായ ചില ഡാറ്റകളുള്ള ഒരു പട്ടിക അച്ചടിക്കുന്നു:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
നിരകൾ വിഭാഗങ്ങളെ വാചകങ്ങളായി വിവരിക്കുന്നു. അനുപാതങ്ങൾ വരയ്ക്കാൻ, ഓരോ വിഭാഗത്തിലെയും നിരകൾ എണ്ണുക; വിഭാഗനാമങ്ങൾക്ക് ഇഷ്ടാനുസൃത സംഖ്യകൾ നൽകേണ്ടതില്ല. `names()` നിരകളുടെ പേരുകളാണ് കാണിക്കുന്നത്, അവയുടെ ഡാറ്റാ തരങ്ങളല്ല. സ്ഥിരസ്ഥിതിയായി, `read.csv()` നിരകളുടെ പേരിലെ ഹൈഫനുകൾ ഡോട്ടുകളാക്കി മാറ്റുന്നു; അതുകൊണ്ടാണ് കോഡ് ഉപയോഗിക്കുന്നത് `cap.color` അതിനുപകരം `cap-color`:

```r
names(mushrooms)
```

ഫലം ഇതാണ്:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

നിരകളെ ഗ്രൂപ്പുചെയ്യുക `class` നിര, തുടർന്ന് ഉപയോഗിക്കുക `n()` ഓരോ ഗ്രൂപ്പിലെയും സാമ്പിളുകൾ എണ്ണാൻ:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


പുതിയ സംഗ്രഹം അച്ചടിക്കുക `grouped`; യഥാർത്ഥ നിരകൾ `mushrooms` ലഭ്യമായി തുടരും:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



ഈ പട്ടികയിൽ കാണിച്ച ക്രമം പിന്തുടർന്ന് നിങ്ങളുടെ ക്ലാസ് വിഭാഗ ലേബലുകൾ സൃഷ്ടിച്ചാൽ, ഒരു പൈ ചാർട്ട് നിർമ്മിക്കാം. 

## പൈ!

ഒരു **പൈ ചാർട്ട്** എണ്ണങ്ങൾക്ക് ആനുപാതികമായി ഒരു വൃത്തത്തെ കഷണങ്ങളായി വിഭജിക്കുന്നു. രണ്ട് ക്ലാസുകളും ചേർന്ന് 8,124 സാമ്പിളുകളുടെ സമഗ്രമാണ്: 51.8% ഭക്ഷ്യയോഗ്യവും 48.2% വിഷമുള്ളതും. കഷണങ്ങളുടെ കോണുകളിൽ നിന്ന് മൂല്യങ്ങൾ ഊഹിക്കേണ്ടിവരാതിരിക്കാൻ പട്ടിക ചാർട്ടിനൊപ്പം വയ്ക്കുക.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

ഇതാ, കൂണുകളുടെ ഈ രണ്ട് ക്ലാസുകൾ അനുസരിച്ച് ഡാറ്റയുടെ അനുപാതങ്ങൾ കാണിക്കുന്ന ഒരു പൈ ചാർട്ട്. ലേബലുകളുടെ ക്രമം ശരിയായിരിക്കേണ്ടത് വളരെ പ്രധാനമാണ്, പ്രത്യേകിച്ച് ഇവിടെ; അതിനാൽ ലേബൽ നിര നിർമ്മിച്ചിരിക്കുന്ന ക്രമം ഉറപ്പായും പരിശോധിക്കുക!

![പൈ ചാർട്ട്](../../../../../translated_images/ml/pie1-wb.685df063673751f4.webp)

## ഡോണട്ട് ചാർട്ടുകൾ!

കാഴ്ചയ്ക്ക് അൽപ്പം കൂടുതൽ ആകർഷകമായ പൈ ചാർട്ടാണ് ഡോണട്ട് ചാർട്ട്; നടുവിൽ ഒരു ദ്വാരമുള്ള പൈ ചാർട്ടാണിത്. ഈ രീതി ഉപയോഗിച്ച് നമ്മുടെ ഡാറ്റ നോക്കാം.

കൂണുകൾ വളരുന്ന വിവിധ ആവാസവ്യവസ്ഥകൾ പരിശോധിക്കൂ:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

ഫലം ഇതാണ്:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


ഇവിടെ, ആവാസവ്യവസ്ഥ അനുസരിച്ചാണ് നിങ്ങളുടെ ഡാറ്റ ഗ്രൂപ്പുചെയ്യുന്നത്. പട്ടികയിൽ 7 വിഭാഗങ്ങളുണ്ട്; അവ ഡോണട്ട് ചാർട്ടിന്റെ ലേബലുകളായി ഉപയോഗിക്കുക:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![ഡോണട്ട് ചാർട്ട്](../../../../../translated_images/ml/donut-wb.34e6fb275da9d834.webp)

ഈ കോഡ് ggplot2 മാത്രം ഉപയോഗിക്കുന്നു: സ്റ്റാക്ക് ചെയ്ത ഒരു കോളം ധ്രുവീയ കോർഡിനേറ്റുകളിൽ വളയമാകുന്നു. എണ്ണങ്ങളിലുള്ള അതേ ആവാസവ്യവസ്ഥ നിരയിൽ നിന്നാണ് ലേബലുകൾ ലഭിക്കുന്നത്.

ഏഴ് വിഭാഗങ്ങൾക്കായി, കഷണങ്ങളെക്കാൾ ലേബലുകളുള്ള തിരശ്ചീന ബാർ ചാർട്ടിൽ താരതമ്യം ചെയ്യുന്നത് പലപ്പോഴും എളുപ്പമാണ്. നിറങ്ങളെ ആശ്രയിക്കാതെ മൂല്യങ്ങൾ ലഭ്യമാക്കാൻ ആവാസവ്യവസ്ഥകളുടെ എണ്ണപ്പട്ടിക ഏതെങ്കിലും ചാർട്ടിനൊപ്പം വയ്ക്കുക.

ഡാറ്റ ഗ്രൂപ്പുചെയ്ത് പൈ അല്ലെങ്കിൽ ഡോണട്ട് ചാർട്ടായി പ്രദർശിപ്പിക്കുന്നത് ഇപ്പോൾ നിങ്ങൾക്കറിയാം. ഇനി മറ്റ് ചാർട്ട് തരങ്ങളും പരീക്ഷിക്കാം. അളവ് പരിശോധിക്കാനുള്ള മറ്റൊരു രീതിയായ വാഫിൾ ചാർട്ട് പരീക്ഷിക്കുക.

## വാഫിൾ ചാർട്ടുകൾ!

ഒരു വാഫിൾ ചാർട്ട് അനുപാതങ്ങളെ ചതുരങ്ങളുടെ ഗ്രിഡായി കാണിക്കുന്നു. വിശകലനത്തിനിടെ മറ്റൊരു പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്യാതെ, ഇതിനകം ലോഡ് ചെയ്ത ggplot2 ഉപയോഗിച്ച് നമുക്കിത് നിർമ്മിക്കാം.

ഗ്രൂപ്പുചെയ്യാൻ നിങ്ങളുടെ ഡാറ്റയിലെ ഒരു വിഭാഗം തിരഞ്ഞെടുക്കുക:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

ലേബലുകൾ സൃഷ്ടിച്ചശേഷം ഡാറ്റ ഗ്രൂപ്പുചെയ്ത് ഒരു വാഫിൾ ചാർട്ട് ഉണ്ടാക്കുക:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

ഏറ്റവും വലിയ ശേഷിപ്പിന്റെ രീതി ആദ്യം പൂർണ്ണ ടൈലുകൾ നൽകുകയും തുടർന്ന് ശേഷിക്കുന്ന ടൈലുകൾ ഏറ്റവും വലിയ ഭിന്നസംഖ്യകൾക്ക് അനുവദിക്കുകയും ചെയ്യുന്നു. 1,000 ടൈലുകളും ചേർന്ന് 100% ആകുന്നു; ഓരോ വിഭാഗത്തിന്റെയും മൂല്യം അതിന്റെ കൃത്യമായ വിഹിതത്തിൽ നിന്ന് ഒരു ടൈലിൽ താഴെ മാത്രമേ വ്യത്യാസപ്പെടൂ. നിറങ്ങളുടെ പേരുകൾ വിഭാഗങ്ങളുമായി ബന്ധിപ്പിച്ചിരിക്കുന്നു; കരുതിയെടുത്ത അടുക്കൽക്രമവുമായി അല്ല.

![വാഫിൾ ചാർട്ട്](../../../../../translated_images/ml/waffle.aaa75c5337735a6e.webp)

ഒരു സമഗ്രത്തിന്റെ ഭാഗങ്ങൾ പ്രദർശിപ്പിക്കുന്ന മൂന്ന് രീതികൾ നിങ്ങൾ പരിശീലിച്ചു. ഒന്ന് തിരഞ്ഞെടുക്കുന്നതിന് മുമ്പ്, വിഭാഗങ്ങൾ തമ്മിൽ അതിക്രമിക്കുന്നില്ലെന്നും അവയുടെ എണ്ണങ്ങൾ പറഞ്ഞിരിക്കുന്ന ആകെ തുകയാകുന്നുവെന്നും ഉറപ്പാക്കുക. കൃത്യമായ എണ്ണങ്ങൾ ലഭ്യമാക്കി വയ്ക്കുക; ഭാഗവും സമഗ്രവും കാണിക്കുന്ന കാഴ്ചയെക്കാൾ കൃത്യമായ താരതമ്യമാണ് പ്രധാനം എങ്കിൽ ബാർ ചാർട്ട് ഉപയോഗിക്കുക.

## 🚀 വെല്ലുവിളി

ഒരേ വിഭാഗങ്ങളുടെ എണ്ണങ്ങൾ പൈ ചാർട്ടിലും ബാർ ചാർട്ടിലും താരതമ്യം ചെയ്യാൻ ggplot2 ഉപയോഗിക്കുക. വിഭാഗ ലേബലുകളും നിറങ്ങളും ഒരേപോലെ നിലനിർത്തി, ചെറിയ വ്യത്യാസങ്ങൾ ഏത് ചാർട്ടിലാണ് എളുപ്പം താരതമ്യം ചെയ്യാനാകുന്നതെന്ന് വിശദീകരിക്കുക.

## [പാഠത്തിനു ശേഷമുള്ള ക്വിസ്](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## ആവർത്തനവും സ്വയംപഠനവും

പൈ, ഡോണട്ട്, വാഫിൾ ചാർട്ടുകൾ എപ്പോൾ ഉപയോഗിക്കണമെന്ന് ചിലപ്പോൾ വ്യക്തമാകില്ല. ഈ വിഷയത്തിൽ വായിക്കാനുള്ള ചില ലേഖനങ്ങൾ ഇതാ:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ഈ തീരുമാനത്തെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾ കണ്ടെത്താൻ ഗവേഷണം നടത്തുക.

## അസൈൻമെന്റ്

[Excel-ൽ പരീക്ഷിച്ചുനോക്കൂ](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->