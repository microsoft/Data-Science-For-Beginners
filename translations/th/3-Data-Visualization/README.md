# การแสดงข้อมูลด้วยภาพ

![ผึ้งบนดอกลาเวนเดอร์](../../../translated_images/th/bee.0aa1d91132b12e3a.webp)
> ภาพถ่ายโดย <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> บน <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


การแสดงข้อมูลด้วยภาพเป็นหนึ่งในงานที่สำคัญที่สุดของนักวิทยาศาสตร์ข้อมูล ภาพหนึ่งภาพแทนคำพูดได้นับพันคำ และการแสดงข้อมูลด้วยภาพช่วยให้คุณระบุองค์ประกอบที่น่าสนใจในข้อมูลได้หลายรูปแบบ เช่น จุดพุ่งสูง ค่าผิดปกติ การจัดกลุ่ม แนวโน้ม และอื่น ๆ ซึ่งช่วยให้คุณเข้าใจเรื่องราวที่ข้อมูลกำลังบอกได้

ในบทเรียนทั้งห้านี้ คุณจะสำรวจข้อมูลที่มาจากธรรมชาติ และสร้างการแสดงข้อมูลด้วยภาพที่น่าสนใจและสวยงามโดยใช้เทคนิคหลากหลาย

เตรียม [สภาพแวดล้อม Python ที่ใช้ร่วมกัน](../INSTALLATION.md) ก่อนเปิดโน้ตบุ๊ก (pandas, NumPy, Matplotlib, Seaborn และ PyWaffle). เรียกใช้โน้ตบุ๊กแต่ละรายการโดยกำหนดไดเรกทอรีของตนเองเป็นไดเรกทอรีทำงาน: ตัวอย่างใน README ของบทเรียนใช้ `../../data`, ส่วนโน้ตบุ๊กอ้างอิงใน `solution` ใช้ `../../../data`. โน้ตบุ๊กเริ่มต้นที่มีเพียงหัวข้อจงใจเว้นส่วนการวิเคราะห์ไว้ให้คุณทำเอง สำหรับแพ็กเกจ R ไดเรกทอรีทำงาน และการตรวจสอบการเรียกใช้ ให้ทำตาม [คู่มือการตั้งค่า R](R/README.md).

เรียกใช้การตรวจสอบ Python เฉพาะส่วนจากรูทของ repository ด้วย `python -m unittest discover -s 3-Data-Visualization/tests -v`. การตรวจสอบเหล่านี้จะเรียกใช้โน้ตบุ๊กอ้างอิงสี่รายการ โน้ตบุ๊กความสัมพันธ์ และบล็อกโค้ดบทเรียน Python ภาษาอังกฤษ บันทึกกราฟที่แสดงผลแล้วไว้ใต้ `artifacts`Machine Learning for Beginners [ของ Microsoft](https://github.com/microsoft/ML-For-Beginners) ต่อยอดจากทักษะการสำรวจข้อมูลเหล่านี้

| หมายเลขหัวข้อ | หัวข้อ | บทเรียนที่เชื่อมโยง | ผู้เขียน |
| :-----------: | :--: | :-----------: | :----: |
| 1. | การแสดงปริมาณด้วยภาพ | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | การแสดงการกระจายด้วยภาพ | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | การแสดงสัดส่วนด้วยภาพ | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | การแสดงความสัมพันธ์ด้วยภาพ | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | การสร้างการแสดงข้อมูลด้วยภาพที่สื่อความหมาย | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## กิตติกรรมประกาศ

บทเรียนการแสดงข้อมูลด้วยภาพเหล่านี้เขียนขึ้นด้วยความรัก 🌸 โดย [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) และ [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 ข้อมูลการผลิตน้ำผึ้งของสหรัฐฯ มาจากโครงการของ Jessica Li บน [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [ข้อมูล](https://usda.library.cornell.edu/concern/publications/rn301137d) ได้มาจาก [กระทรวงเกษตรสหรัฐอเมริกา](https://www.nass.usda.gov/About_NASS/index.php).

🍄 ข้อมูลเห็ด Agaricus/และ Lepiota มาจาก [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)โดย Hatteras Dunton เป็นผู้ปรับปรุงข้อมูล ข้อมูลนี้อธิบายตัวอย่างสมมติที่สอดคล้องกับเห็ดมีครีบ 23 สปีชีส์ โดยอ้างอิงจาก *The Audubon Society Field Guide to North American Mushrooms* (1981). ชุดข้อมูลต้นฉบับมอบให้แก่ UCI Machine Learning Repository ในปี 1987 นี่เป็นแบบฝึกหัดการวิเคราะห์ ไม่ใช่คู่มือสำหรับระบุเห็ดที่รับประทานได้

🦆 ข้อมูลนกในมินนิโซตามาจาก [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ซึ่งดึงข้อมูลมาจาก [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) โดย Hannah Collins

ชุดข้อมูลทั้งหมดนี้เผยแพร่ภายใต้สัญญาอนุญาต [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->