# การแสดงสัดส่วนด้วยภาพ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/th/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|การแสดงสัดส่วนด้วยภาพ - _สเก็ตช์โน้ตโดย [@nitya](https://twitter.com/nitya)_ |

ในบทเรียนนี้ คุณจะได้แสดง **สัดส่วน**: จำนวนในแต่ละหมวดหมู่หารด้วยจำนวนข้อสังเกตทั้งหมด ชุดข้อมูลเห็ด Agaricus/Lepiota มีตัวอย่างสมมติ 8,124 ตัวอย่าง และมี 23 คอลัมน์ จำนวนแถวไม่ได้บอกจำนวนชนิดพันธุ์ที่แตกต่างกันหรือเป็นค่าประมาณความชุกของเห็ดในธรรมชาติ

ตัวอย่างเหล่านี้มีไว้เพื่อเรียนรู้การวิเคราะห์ข้อมูล ไม่ใช่ใช้ตัดสินว่าเห็ดจริงปลอดภัยที่จะรับประทานหรือไม่ คุณจะเปรียบเทียบวิธีแสดงสัดส่วนของทั้งหมดสามแบบ ได้แก่:

- แผนภูมิวงกลม 🥧
- แผนภูมิโดนัท 🍩
- แผนภูมิวาฟเฟิล 🧇

> 💡 ใช้ตัวอย่าง ggplot2 ในบทเรียนนี้เพื่อสำรวจชุดข้อมูลเห็ด ที่เก็บ [Charticulator ของ Microsoft](https://github.com/microsoft/charticulator) ถูกเก็บถาวรแล้ว บทเรียนในอดีตของที่เก็บนี้ไม่ใช่เส้นทางการเรียนรู้ที่จำเป็นหรือมีการดูแลปรับปรุง

## [แบบทดสอบก่อนเรียน](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## มาทำความรู้จักกับเห็ดกัน 🍄

เริ่มใช้งาน R ในไดเรกทอรีของบทเรียนนี้ด้วย `ggplot2` และ `dplyr` ที่ติดตั้งไว้แล้ว ดู [คู่มือการตั้งค่าและตรวจสอบ R](../README.md)ตัวอย่างเห็ดสมมติเหล่านี้ใช้สอนการวิเคราะห์ ไม่ใช่การระบุชนิดอย่างปลอดภัยหรือการตัดสินว่ารับประทานได้หรือไม่ มาเริ่มนำเข้าข้อมูลกัน:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

มีการพิมพ์ตารางที่มีข้อมูลดี ๆ สำหรับนำไปวิเคราะห์ออกมา:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
คอลัมน์ต่าง ๆ ใช้ข้อความอธิบายหมวดหมู่ หากต้องการสร้างกราฟสัดส่วน ให้นับแถวในแต่ละหมวดหมู่ คุณไม่จำเป็นต้องกำหนดตัวเลขตามอำเภอใจให้กับชื่อหมวดหมู่ `names()` แสดงรายชื่อคอลัมน์ ไม่ใช่ชนิดข้อมูล โดยค่าเริ่มต้น `read.csv()` เปลี่ยนเครื่องหมายยัติภังค์ในชื่อคอลัมน์เป็นจุด นี่จึงเป็นเหตุผลที่โค้ดใช้ `cap.color` แทน `cap-color`:

```r
names(mushrooms)
```

ผลลัพธ์คือ:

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

จัดกลุ่มแถวตามคอลัมน์ `class` จากนั้นใช้ `n()` เพื่อนับตัวอย่างในแต่ละกลุ่ม:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


พิมพ์ข้อมูลสรุปชุดใหม่ `grouped`; แถวข้อมูลเดิมใน `mushrooms` ยังคงใช้งานได้:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



หากเรียงลำดับป้ายชื่อหมวดหมู่ class ตามที่แสดงในตารางนี้ คุณก็สามารถสร้างแผนภูมิวงกลมได้ 

## วงกลม!

แผนภูมิ **วงกลม** แบ่งวงกลมออกเป็นชิ้น ๆ ตามสัดส่วนของจำนวน ทั้งสอง class รวมกันเป็นข้อมูลทั้งหมด 8,124 ตัวอย่าง: รับประทานได้ 51.8% และมีพิษ 48.2% วางตารางไว้ข้างแผนภูมิด้วย เพื่อให้ผู้อ่านไม่ต้องกะค่าจากมุมของชิ้นส่วน

```r
pie(grouped$count,grouped$class, main="Edible?")
```

เรียบร้อย! นี่คือแผนภูมิวงกลมที่แสดงสัดส่วนของข้อมูลตาม class เห็ดทั้งสองประเภทนี้ การเรียงลำดับป้ายชื่อให้ถูกต้องเป็นเรื่องสำคัญมาก โดยเฉพาะในกรณีนี้ ดังนั้นอย่าลืมตรวจสอบลำดับที่ใช้สร้างอาร์เรย์ป้ายชื่อ!

![แผนภูมิวงกลม](../../../../../translated_images/th/pie1-wb.685df063673751f4.webp)

## โดนัท!

แผนภูมิวงกลมที่ดูน่าสนใจขึ้นอีกหน่อยคือแผนภูมิโดนัท ซึ่งเป็นแผนภูมิวงกลมที่มีรูตรงกลาง มาดูข้อมูลของเราด้วยวิธีนี้กัน

มาดูแหล่งที่อยู่อาศัยต่าง ๆ ที่เห็ดเติบโตกัน:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

ผลลัพธ์คือ:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


ในที่นี้ คุณจัดกลุ่มข้อมูลตามแหล่งที่อยู่อาศัย โดยมีทั้งหมด 7 รายการ ดังนั้นให้นำรายการเหล่านั้นไปใช้เป็นป้ายชื่อในแผนภูมิโดนัท:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![แผนภูมิโดนัท](../../../../../translated_images/th/donut-wb.34e6fb275da9d834.webp)

โค้ดนี้ใช้ ggplot2 เท่านั้น: คอลัมน์แบบซ้อนจะกลายเป็นวงแหวนเมื่อใช้พิกัดเชิงขั้ว ป้ายชื่อดึงมาจากคอลัมน์ habitat เดียวกับที่ใช้คำนวณจำนวน

เมื่อมีเจ็ดหมวดหมู่ แผนภูมิแท่งแนวนอนที่มีป้ายชื่อมักเปรียบเทียบได้ง่ายกว่าการใช้ชิ้นส่วนวงกลม วางตารางจำนวนของ habitat ไว้ข้างแผนภูมิทั้งสองแบบด้วย เพื่อให้ยังดูค่าได้โดยไม่ต้องอาศัยสี

เมื่อคุณรู้วิธีจัดกลุ่มข้อมูลและแสดงผลเป็นแผนภูมิวงกลมหรือโดนัทแล้ว คุณก็สามารถสำรวจแผนภูมิประเภทอื่น ๆ ได้ ลองใช้แผนภูมิวาฟเฟิล ซึ่งเป็นอีกวิธีหนึ่งในการสำรวจปริมาณ

## วาฟเฟิล!

แผนภูมิวาฟเฟิลแสดงสัดส่วนเป็นตารางรูปสี่เหลี่ยมจัตุรัส เราสร้างแผนภูมินี้ด้วย ggplot2 ที่โหลดไว้แล้วได้ โดยไม่ต้องติดตั้งแพ็กเกจอื่นระหว่างการวิเคราะห์

เลือกส่วนหนึ่งของข้อมูลเพื่อจัดกลุ่ม:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

สร้างแผนภูมิวาฟเฟิลโดยสร้างป้ายชื่อแล้วจัดกลุ่มข้อมูล:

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

วิธีเศษเหลือมากที่สุดเริ่มจากแบ่งช่องเต็มจำนวนก่อน แล้วจัดสรรช่องที่เหลือให้กับเศษส่วนที่มีค่ามากที่สุด ช่องทั้งหมด 1,000 ช่องรวมกันเป็น 100%; สัดส่วนของแต่ละหมวดหมู่ต่างจากค่าจริงไม่ถึงหนึ่งช่อง ชื่อสีจะจับคู่กับหมวดหมู่ ไม่ได้อิงตามลำดับการเรียงที่ตั้งสมมติไว้

![แผนภูมิวาฟเฟิล](../../../../../translated_images/th/waffle.aaa75c5337735a6e.webp)

คุณได้ฝึกใช้สามวิธีในการแสดงสัดส่วนของทั้งหมด ก่อนเลือกวิธีใด ให้ตรวจสอบว่าหมวดหมู่ไม่ซ้ำซ้อนกัน และจำนวนของหมวดหมู่รวมกันเท่ากับยอดรวมที่ระบุไว้หรือไม่ ควรแสดงจำนวนที่แน่นอนให้ดูได้ และใช้แผนภูมิแท่งเมื่อการเปรียบเทียบอย่างแม่นยำสำคัญกว่าการแสดงสัดส่วนของทั้งหมด

## 🚀 โจทย์ท้าทาย

ใช้ ggplot2 เปรียบเทียบจำนวนในหมวดหมู่เดียวกันด้วยแผนภูมิวงกลมและแผนภูมิแท่ง ใช้ป้ายชื่อและสีของหมวดหมู่ให้สอดคล้องกัน แล้วอธิบายว่าแผนภูมิใดช่วยให้เปรียบเทียบความแตกต่างเล็กน้อยได้ง่ายกว่า

## [แบบทดสอบหลังเรียน](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## ทบทวนและศึกษาด้วยตนเอง

บางครั้งก็ไม่ชัดเจนว่าควรใช้แผนภูมิวงกลม โดนัท หรือวาฟเฟิลเมื่อใด ต่อไปนี้คือบทความเกี่ยวกับหัวข้อนี้ที่คุณอ่านได้:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ค้นคว้าเพิ่มเติมเพื่อหาข้อมูลเกี่ยวกับการตัดสินใจที่ชวนลังเลนี้

## งานที่มอบหมาย

[ลองทำใน Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->