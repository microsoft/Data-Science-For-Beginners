# விகிதங்களைக் காட்சிப்படுத்துதல்

|![ ஸ்கெட்ச்நோட் உருவாக்கியவர் [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ta/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|விகிதங்களைக் காட்சிப்படுத்துதல் - _ஸ்கெட்ச்நோட் உருவாக்கியவர் [@nitya](https://twitter.com/nitya)_ |

இந்தப் பாடத்தில், நீங்கள் காட்சிப்படுத்தப் போவது **விகிதங்கள்**: மொத்த அவதானிப்புகளின் எண்ணிக்கையால் வகுக்கப்பட்ட வகைப் பிரிவுகளின் எண்ணிக்கை. Agaricus/Lepiota காளான் தரவுத்தொகுப்பில் 23 நெடுவரிசைகளுடன் 8,124 கற்பனையான மாதிரிகள் உள்ளன. வரிசைகளின் எண்ணிக்கை தனித்துவமான இனங்களின் எண்ணிக்கையையோ இயற்கையில் அவற்றின் மிகுதியின் மதிப்பீட்டையோ குறிக்காது.

இந்த மாதிரிகள் தரவு பகுப்பாய்வைக் கற்றுக்கொள்வதற்கானவை; உண்மையான காளான் உண்பதற்குப் பாதுகாப்பானதா என்பதைத் தீர்மானிப்பதற்கானவை அல்ல. முழுமையின் பகுதிகளைக் காட்டும் மூன்று வழிகளை ஒப்பிடுவீர்கள்:

- வட்ட விளக்கப்படங்கள் 🥧
- டோனட் விளக்கப்படங்கள் 🍩
- வாஃபிள் விளக்கப்படங்கள் 🧇

> 💡 காளான் தரவுத்தொகுப்பை ஆராய, இந்தப் பாடத்தில் உள்ள ggplot2 எடுத்துக்காட்டுகளைப் பயன்படுத்துங்கள். Microsoft-இன் [Charticulator களஞ்சியம்](https://github.com/microsoft/charticulator) காப்பகப்படுத்தப்பட்டுள்ளது; அதன் பழைய பயிற்சிகள் கட்டாயமான அல்லது தொடர்ந்து பராமரிக்கப்படும் கற்றல் பாதை அல்ல.

## [பாடத்திற்கு முந்தைய வினாடி வினா](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## உங்கள் காளான்களை அறிந்துகொள்ளுங்கள் 🍄

இந்தப் பாடக் கோப்பகத்தில் R-ஐத் தொடங்க, `ggplot2` மற்றும் `dplyr` ஏற்கனவே நிறுவப்பட்டிருக்க வேண்டும்; பார்க்கவும் [R அமைப்பு மற்றும் சரிபார்ப்பு வழிகாட்டி](../README.md). இந்தக் கற்பனையான காளான் மாதிரிகள் பகுப்பாய்வைக் கற்பிக்கின்றன; பாதுகாப்பாக அடையாளம் காண்பதையோ உண்ணத்தக்கதையோ அல்ல. அவற்றை இறக்குமதி செய்வோம்:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

பகுப்பாய்வுக்கு ஏற்ற சில சிறந்த தரவுகளுடன் ஒரு அட்டவணை அச்சிடப்படுகிறது:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
நெடுவரிசைகள் உரை வடிவில் வகைகளை விவரிக்கின்றன. விகிதங்களை வரைய, ஒவ்வொரு வகையிலும் உள்ள வரிசைகளை எண்ணுங்கள்; வகைப் பெயர்களுக்கு தன்னிச்சையான எண்களை ஒதுக்க வேண்டியதில்லை. `names()` நெடுவரிசைப் பெயர்களைப் பட்டியலிடுகிறது; தரவு வகைகளை அல்ல. இயல்பாக, `read.csv()` நெடுவரிசைப் பெயர்களிலுள்ள ஹைபன்களை புள்ளிகளாக மாற்றுகிறது; அதனால்தான் குறியீடு இதைப் பயன்படுத்துகிறது `cap.color` இதற்குப் பதிலாக `cap-color`:

```r
names(mushrooms)
```

வெளியீடு இதோ:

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

வரிசைகளை இந்த `class` நெடுவரிசையின்படி குழுவாக்கி, ஒவ்வொரு குழுவிலும் உள்ள மாதிரிகளைக் கணக்கிட `n()` பயன்படுத்துங்கள்:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


புதிய சுருக்கத்தை அச்சிடுங்கள் `grouped`; அசல் வரிசைகள் `mushrooms` இல் தொடர்ந்து கிடைக்கும்:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



இந்த அட்டவணையில் கொடுக்கப்பட்டுள்ள வரிசைப்படி உங்கள் வகைப் பிரிவு லேபிள்களை உருவாக்கினால், ஒரு வட்ட விளக்கப்படத்தை உருவாக்கலாம். 

## வட்ட விளக்கப்படங்கள்!

ஒரு **வட்ட விளக்கப்படம்** எண்ணிக்கைகளுக்கு விகிதாசாரமாக ஒரு வட்டத்தைத் துண்டுகளாகப் பிரிக்கிறது. இந்த இரண்டு வகைகளும் 8,124 மாதிரிகளைக் கொண்ட முழுமையை உருவாக்குகின்றன: 51.8% உண்ணத்தக்கவை, 48.2% நச்சுத்தன்மை கொண்டவை. துண்டுகளின் கோணங்களைக் கொண்டு வாசகர்கள் மதிப்புகளை ஊகிக்க வேண்டியதில்லை என்பதற்காக, விளக்கப்படத்துடன் அட்டவணையையும் வையுங்கள்.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

இதோ, இந்த இரண்டு வகை காளான்களின்படி தரவின் விகிதங்களைக் காட்டும் வட்ட விளக்கப்படம். லேபிள்களின் வரிசையைச் சரியாக அமைப்பது மிகவும் முக்கியம்; குறிப்பாக இங்கே, லேபிள் வரிசை உருவாக்கப்படும் வரிசையைச் சரிபார்க்கவும்!

![வட்ட விளக்கப்படம்](../../../../../translated_images/ta/pie1-wb.685df063673751f4.webp)

## டோனட் விளக்கப்படங்கள்!

கண்ணின் பார்வைக்கு சற்றே சுவாரசியமான வட்ட விளக்கப்படம் டோனட் விளக்கப்படம்; இது நடுவில் துளை கொண்ட வட்ட விளக்கப்படமாகும். இந்த முறையைப் பயன்படுத்தி நமது தரவைப் பார்ப்போம்.

காளான்கள் வளரும் பல்வேறு வாழிடங்களைப் பாருங்கள்:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

வெளியீடு இதோ:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


இங்கே, உங்கள் தரவை வாழிடத்தின்படி குழுவாக்குகிறீர்கள். பட்டியலில் 7 வாழிடங்கள் உள்ளன; எனவே டோனட் விளக்கப்படத்திற்கான லேபிள்களாக அவற்றைப் பயன்படுத்துங்கள்:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![டோனட் விளக்கப்படம்](../../../../../translated_images/ta/donut-wb.34e6fb275da9d834.webp)

இந்தக் குறியீடு ggplot2-ஐ மட்டுமே பயன்படுத்துகிறது: அடுக்கப்பட்ட நெடுவரிசை துருவ ஆயத்தொலைவுகளில் வளையமாக மாறுகிறது. எண்ணிக்கைகள் இருக்கும் அதே habitat நெடுவரிசையிலிருந்தே லேபிள்கள் பெறப்படுகின்றன.

ஏழு வகைகளுக்கு, துண்டுகளைவிட லேபிள்களுடன் கூடிய கிடைமட்ட பட்டை விளக்கப்படத்தை ஒப்பிடுவது பெரும்பாலும் எளிது. நிறங்களை நம்பாமல் மதிப்புகளைப் பார்க்க, எந்த விளக்கப்படத்துடன் பயன்படுத்தினாலும் வாழிட எண்ணிக்கை அட்டவணையையும் அருகில் வையுங்கள்.

உங்கள் தரவை எப்படிக் குழுவாக்கி, பின்னர் அதை வட்ட அல்லது டோனட் விளக்கப்படமாகக் காட்டுவது என்று இப்போது தெரிந்துகொண்டீர்கள். பிற வகை விளக்கப்படங்களையும் ஆராயலாம். அளவுகளை ஆராய்வதற்கான வேறொரு வழியான வாஃபிள் விளக்கப்படத்தை முயற்சிக்கவும்.

## வாஃபிள் விளக்கப்படங்கள்!

வாஃபிள் விளக்கப்படம் விகிதங்களைச் சதுரங்களின் கட்டமாகக் காட்டுகிறது. பகுப்பாய்வின்போது வேறொரு தொகுப்பை நிறுவாமல், ஏற்கனவே ஏற்றப்பட்டுள்ள ggplot2-ஐக் கொண்டு இதை உருவாக்கலாம்.

குழுவாக்க, உங்கள் தரவின் ஒரு பகுதியைத் தேர்ந்தெடுக்கவும்:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

லேபிள்களை உருவாக்கி, பின்னர் உங்கள் தரவைக் குழுவாக்குவதன் மூலம் வாஃபிள் விளக்கப்படத்தை உருவாக்குங்கள்:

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

மிகப்பெரிய மீதமுறை முதலில் முழுமையான கட்டங்களை அமைத்து, பின்னர் மீதமுள்ள கட்டங்களை மிகப்பெரிய பின்னங்களுக்கு ஒதுக்குகிறது. 1,000 கட்டங்களின் மொத்தம் 100%; ஒவ்வொரு வகையின் மதிப்பும் அதன் துல்லியமான விகிதத்திலிருந்து ஒரு கட்டுக்கும் குறைவாகவே வேறுபடுகிறது. வண்ணப் பெயர்கள் வகைகளுடன் இணைக்கப்பட்டவை; ஊகிக்கப்பட்ட வரிசையுடன் அல்ல.

![வாஃபிள் விளக்கப்படம்](../../../../../translated_images/ta/waffle.aaa75c5337735a6e.webp)

ஒரு முழுமையின் பகுதிகளைக் காட்டும் மூன்று வழிகளைப் பயிற்சி செய்துள்ளீர்கள். அவற்றில் ஒன்றைத் தேர்ந்தெடுப்பதற்கு முன், வகைகள் ஒன்றுடன் ஒன்று மோதவில்லை என்பதையும் அவற்றின் எண்ணிக்கைகள் குறிப்பிடப்பட்ட மொத்தத்திற்குச் சமமாக உள்ளன என்பதையும் சரிபார்க்கவும். துல்லியமான எண்ணிக்கைகளைப் பார்க்கக் கிடைக்கச் செய்யுங்கள்; முழுமையின் பகுதிகளைக் காட்டுவதைவிடத் துல்லியமான ஒப்பீடுகள் முக்கியமானால் பட்டை விளக்கப்படத்தைப் பயன்படுத்துங்கள்.

## 🚀 சவால்

ஒரே வகை எண்ணிக்கைகளை வட்ட விளக்கப்படத்திலும் பட்டை விளக்கப்படத்திலும் ஒப்பிட ggplot2-ஐப் பயன்படுத்துங்கள். வகை லேபிள்களையும் வண்ணங்களையும் ஒரே மாதிரியாக வைத்திருந்து, சிறிய வேறுபாடுகளை எந்த விளக்கப்படம் எளிதாக ஒப்பிட உதவுகிறது என்பதை விளக்குங்கள்.

## [பாடத்திற்குப் பிந்தைய வினாடி வினா](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## மீளாய்வு மற்றும் சுயக் கற்றல்

வட்ட, டோனட் அல்லது வாஃபிள் விளக்கப்படம் எப்போது பயன்படுத்துவது என்பது சில நேரங்களில் தெளிவாக இருக்காது. இந்தத் தலைப்பைப் பற்றிப் படிக்க சில கட்டுரைகள் இதோ:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

இந்தச் சிக்கலான முடிவைப் பற்றிய கூடுதல் தகவல்களைக் கண்டறிய ஆய்வு செய்யுங்கள்.

## ஒப்படைப்பு

[Excel-இல் முயற்சிக்கவும்](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->