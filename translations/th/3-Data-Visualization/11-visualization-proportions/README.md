# การแสดงสัดส่วนด้วยภาพ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/th/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|การแสดงสัดส่วนด้วยภาพ - _สเก็ตช์โน้ตโดย [@nitya](https://twitter.com/nitya)_ |

ในบทเรียนนี้ คุณจะได้แสดง **สัดส่วน**: จำนวนรายการในแต่ละหมวดหมู่หารด้วยจำนวนข้อมูลทั้งหมด ชุดข้อมูลเห็ด Agaricus/Lepiota มีตัวอย่างสมมติ 8,124 รายการ และมี 23 คอลัมน์ จำนวนแถวไม่ใช่จำนวนชนิดพันธุ์ที่แตกต่างกัน และไม่ได้ใช้ประมาณความชุกชุมของเห็ดในธรรมชาติ

ตัวอย่างเหล่านี้มีไว้เพื่อเรียนรู้การวิเคราะห์ข้อมูล ไม่ใช่เพื่อใช้ตัดสินว่าเห็ดจริงกินได้อย่างปลอดภัยหรือไม่ คุณจะเปรียบเทียบวิธีแสดงส่วนต่าง ๆ ของทั้งหมด 3 แบบ ได้แก่

- แผนภูมิวงกลม 🥧
- แผนภูมิโดนัท 🍩
- แผนภูมิวาฟเฟิล 🧇

> 💡 ใช้ตัวอย่าง Matplotlib และ PyWaffle ในบทเรียนนี้เพื่อสำรวจชุดข้อมูลเห็ด คลังเก็บของ Microsoft [Charticulator repository](https://github.com/microsoft/charticulator) ถูกเก็บถาวรแล้ว บทเรียนในอดีตของคลังนี้ไม่ใช่เส้นทางการเรียนรู้ที่จำเป็นหรือมีการดูแลปรับปรุง

## [แบบทดสอบก่อนเรียน](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## มาทำความรู้จักเห็ดกัน 🍄

เห็ดน่าสนใจมาก มานำเข้าชุดข้อมูลเพื่อศึกษากัน:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

ตารางที่พิมพ์ออกมามีข้อมูลดี ๆ สำหรับการวิเคราะห์:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

คอลัมน์เหล่านี้อธิบายหมวดหมู่ด้วยข้อความ หากต้องการสร้างกราฟสัดส่วน ให้นับแถวในแต่ละหมวดหมู่ ไม่จำเป็นต้องกำหนดตัวเลขขึ้นเองให้กับชื่อหมวดหมู่ ในโปรไฟล์การสอน pandas 2.3 ของหลักสูตร คอลัมน์ข้อความเหล่านี้ใช้ `object` dtype (ชนิดข้อมูล):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

ผลลัพธ์คือ:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

pandas เวอร์ชันใหม่กว่าอาจอนุมานชนิดข้อมูล string โดยเฉพาะได้ ดังนั้นรายการด้านบนอาจแตกต่างกัน การแปลงแบบไม่บังคับต่อไปนี้จะเปลี่ยนคอลัมน์ข้อความที่ตรวจพบให้เป็น `category` dtype ของ pandas; ขั้นตอนการนับใช้ได้กับทั้งคอลัมน์ข้อความและคอลัมน์ประเภทหมวดหมู่

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` เป็นสรุปใหม่ที่จัดกลุ่มตามคลาส edible/และ poisonous; แถวเดิมใน `mushrooms` ยังคงใช้งานได้ `count()` นับรายการที่ไม่ใช่ค่าว่างในแต่ละคอลัมน์ ในที่นี้จำนวนเหล่านั้นตรงกัน เพราะคอลัมน์ที่ใช้สร้างกราฟเหล่านี้ไม่มีค่าว่าง


| Class | Sample count | Share of 8,124 samples |
| --- | ---: | ---: |
| Edible | 4,208 | 51.8% |
| Poisonous | 3,916 | 48.2% |

ตารางขนาดกะทัดรัดนี้สรุปจำนวนที่ใช้ด้านล่าง คอลัมน์ต้นทาง `population` มีป้ายชื่อหมวดหมู่ เช่น “Scattered”; `edibleclass['population']` มีค่า **จำนวนรายการที่ไม่ใช่ค่าว่าง**, ไม่ใช่จำนวนประชากรเห็ดที่วัดได้จริง

หากทำตามลำดับที่แสดงในตารางนี้เพื่อสร้างป้ายชื่อหมวดหมู่ของคลาส คุณก็สร้างแผนภูมิวงกลมได้:

## วงกลม!

แผนภูมิ **วงกลม** แบ่งวงกลมออกเป็นชิ้นตามสัดส่วนของจำนวนข้อมูล ใช้หมวดหมู่ที่ไม่ทับซ้อนกันและรวมกันเป็นทั้งหมดตามที่ระบุ ควรวางตารางจำนวนไว้ข้างแผนภูมิ เพื่อให้ผู้อ่านไม่ต้องกะค่าจากมุมของชิ้นส่วน

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

เรียบร้อยแล้ว แผนภูมิวงกลมนี้แสดงสัดส่วนของข้อมูลตามคลาสเห็ดสองประเภทนี้ การเรียงลำดับป้ายชื่อให้ถูกต้องมีความสำคัญมาก โดยเฉพาะในกรณีนี้ ดังนั้นอย่าลืมตรวจสอบลำดับที่ใช้สร้างอาร์เรย์ป้ายชื่อ!

![แผนภูมิวงกลม](../../../../translated_images/th/pie1-wb.e201f2fcc3354131.webp)

## โดนัท!

แผนภูมิวงกลมที่ดูน่าสนใจขึ้นอีกหน่อยคือแผนภูมิโดนัท ซึ่งเป็นแผนภูมิวงกลมที่เจาะรูตรงกลาง มาดูข้อมูลของเราด้วยวิธีนี้กัน

ลองดูถิ่นอาศัยต่าง ๆ ที่เห็ดเติบโต:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

ในที่นี้ คุณกำลังจัดกลุ่มข้อมูลตามถิ่นอาศัย ซึ่งมีอยู่ 7 รายการ ดังนั้นให้ใช้รายการเหล่านั้นเป็นป้ายชื่อสำหรับแผนภูมิโดนัท:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![แผนภูมิโดนัท](../../../../translated_images/th/donut-wb.be3c12a22712302b.webp)

โค้ดนี้วางวงกลมสีขาวทับตรงกลางแผนภูมิวงกลม ปรับค่า `0.40` เพื่อเปลี่ยนรัศมีรูตรงกลาง โดยไม่กระทบสัดส่วนของข้อมูล สำหรับ 7 หมวดหมู่ แผนภูมิแท่งแนวนอนที่มีป้ายชื่อมักช่วยให้เปรียบเทียบได้ง่ายกว่าการใช้ชิ้นส่วน

ปรับแต่งแผนภูมิโดนัทได้หลายวิธีเพื่อเปลี่ยนป้ายชื่อ โดยเฉพาะอย่างยิ่ง คุณสามารถเน้นป้ายชื่อให้อ่านง่ายขึ้น เรียนรู้เพิ่มเติมได้จาก [เอกสารประกอบ](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

เมื่อคุณรู้วิธีจัดกลุ่มข้อมูลและแสดงผลเป็นแผนภูมิวงกลมหรือโดนัทแล้ว ก็ลองสำรวจแผนภูมิประเภทอื่นได้ ลองใช้แผนภูมิวาฟเฟิล ซึ่งเป็นอีกวิธีหนึ่งในการสำรวจปริมาณ

## วาฟเฟิล!

แผนภูมิ “วาฟเฟิล” แสดงสัดส่วนในรูปแบบตารางสี่เหลี่ยม ใช้ [PyWaffle](https://pywaffle.readthedocs.io/) จาก [สภาพแวดล้อมหลักสูตรที่ใช้ร่วมกัน](../../INSTALLATION.md)โดยเตรียมไว้ก่อนเปิดโน้ตบุ๊ก แทนที่จะติดตั้งแพ็กเกจภายในเซลล์วิเคราะห์

เลือกส่วนหนึ่งของข้อมูลเพื่อจัดกลุ่ม:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

สร้างแผนภูมิวาฟเฟิลโดยสร้างป้ายชื่อแล้วจัดกลุ่มข้อมูล:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

แต่ละช่องจากทั้งหมด 1,000 ช่องแทนข้อมูลประมาณ 0.1% การปัดเศษโควตาที่แน่นอนลงแล้วจัดสรรช่องที่เหลือให้กับเศษทศนิยมที่มากที่สุด จะทำให้ผลรวมเท่ากับ 1,000 พอดี แต่ละหมวดหมู่จะต่างจากสัดส่วนที่แน่นอนน้อยกว่าหนึ่งช่อง ป้ายชื่อและสีจะอ้างอิงดัชนีหมวดหมู่เดียวกัน จึงไม่คลาดเคลื่อนจากกันโดยไม่รู้ตัว ตัวอย่างสมมติเหล่านี้มีไว้เพื่อการวิเคราะห์ ไม่ใช่คำแนะนำว่าเห็ดกินได้หรือไม่

![แผนภูมิวาฟเฟิล](../../../../translated_images/th/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle ยังรองรับไอคอนจากทรัพยากร Font Awesome ที่มาพร้อมแพ็กเกจด้วย โดยไอคอนที่ใช้ได้จะขึ้นอยู่กับเวอร์ชันที่ติดตั้ง หากลองใช้ไอคอน ให้กำหนดขนาดให้สม่ำเสมอ และแสดงจำนวนหรือเปอร์เซ็นต์เป็นข้อความ แทนการพึ่งพาสีเพียงอย่างเดียว

คุณได้ฝึกใช้วิธีแสดงส่วนต่าง ๆ ของทั้งหมดไปแล้วสามแบบ ก่อนเลือกใช้วิธีใด ให้ตรวจสอบว่าหมวดหมู่ไม่ทับซ้อนกันและจำนวนรวมกันได้เท่ากับยอดรวมที่ระบุ ควรแสดงจำนวนที่แน่นอนไว้ด้วย และใช้แผนภูมิแท่งเมื่อการเปรียบเทียบค่าที่แม่นยำสำคัญกว่าการแสดงสัดส่วนของทั้งหมด

## 🚀 โจทย์ท้าทาย

ใช้ Matplotlib เปรียบเทียบจำนวนในหมวดหมู่เดียวกันด้วยแผนภูมิวงกลมและแผนภูมิแท่ง กำหนดป้ายชื่อและสีของหมวดหมู่ให้สอดคล้องกัน แล้วอธิบายว่าแผนภูมิใดช่วยให้เปรียบเทียบความแตกต่างเล็กน้อยได้ง่ายกว่า

## [แบบทดสอบหลังเรียน](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## ทบทวนและศึกษาด้วยตนเอง

บางครั้งก็ไม่ชัดเจนว่าควรใช้แผนภูมิวงกลม โดนัท หรือวาฟเฟิลเมื่อใด ต่อไปนี้คือบทความเกี่ยวกับหัวข้อนี้ที่ควรอ่าน:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ค้นคว้าเพิ่มเติมเพื่อหาข้อมูลเกี่ยวกับการตัดสินใจที่ชวนลังเลนี้

## งานที่มอบหมาย

[ลองทำใน Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->