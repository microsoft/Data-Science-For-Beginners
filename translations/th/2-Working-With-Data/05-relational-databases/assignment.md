# การแสดงข้อมูลสนามบิน

คุณได้รับ [ฐานข้อมูล](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ที่สร้างขึ้นบน [SQLite](https://sqlite.org/index.html) ซึ่งมีข้อมูลเกี่ยวกับสนามบิน แสดงสคีมาด้านล่าง คุณจะใช้ [ส่วนขยาย SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ใน [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) เพื่อแสดงข้อมูลสนามบินของเมืองต่าง ๆ

## คำแนะนำ

ในการเริ่มทำงาน คุณต้องดำเนินการสองสามขั้นตอน ได้แก่ ติดตั้งเครื่องมือบางอย่างและดาวน์โหลดฐานข้อมูลตัวอย่าง

### ตั้งค่าระบบของคุณ

คุณสามารถใช้ Visual Studio Code และส่วนขยาย SQLite เพื่อโต้ตอบกับฐานข้อมูลได้

1. ไปที่ [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) แล้วทำตามคำแนะนำเพื่อติดตั้ง Visual Studio Code
1. ติดตั้ง [ส่วนขยาย SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ตามคำแนะนำในหน้า Marketplace

### ดาวน์โหลดและเปิดฐานข้อมูล

จากนั้นดาวน์โหลดและเปิดฐานข้อมูล

1. ดาวน์โหลด [ไฟล์ฐานข้อมูลจาก GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) แล้วบันทึกไว้ในไดเรกทอรี
1. เปิด Visual Studio Code
1. เปิดฐานข้อมูลในส่วนขยาย SQLite โดยเลือก **Ctl-Shift-P** (หรือ **Cmd-Shift-P** บน Mac) แล้วพิมพ์ `SQLite: Open database`
1. เลือก **Choose database from file** แล้วเปิดไฟล์ **airports.db** ที่คุณดาวน์โหลดไว้ก่อนหน้านี้
1. หลังจากเปิดฐานข้อมูลแล้ว (คุณจะไม่เห็นการเปลี่ยนแปลงบนหน้าจอ)ให้สร้างหน้าต่างคิวรีใหม่โดยเลือก **Ctl-Shift-P** (หรือ **Cmd-Shift-P** บน Mac) แล้วพิมพ์ `SQLite: New query`

เมื่อเปิดแล้ว คุณสามารถใช้หน้าต่างคิวรีใหม่เพื่อเรียกใช้คำสั่ง SQL กับฐานข้อมูลได้ คุณสามารถใช้คำสั่ง **Ctl-Shift-Q** (หรือ **Cmd-Shift-Q** บน Mac) เพื่อเรียกใช้คิวรีกับฐานข้อมูล

> [!NOTE] 
> ดูข้อมูลเพิ่มเติมเกี่ยวกับส่วนขยาย SQLite ได้ที่ [เอกสารประกอบ](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## สคีมาฐานข้อมูล

สคีมาของฐานข้อมูลคือการออกแบบและโครงสร้างของตาราง ฐานข้อมูล **airports** มีสองตาราง ได้แก่ `cities`ซึ่งมีรายชื่อเมืองในสหราชอาณาจักรและไอร์แลนด์ และ `airports`ซึ่งมีรายชื่อสนามบินทั้งหมด เนื่องจากบางเมืองอาจมีสนามบินหลายแห่ง จึงสร้างตารางสองตารางเพื่อจัดเก็บข้อมูล ในแบบฝึกหัดนี้ คุณจะใช้การเชื่อมตารางเพื่อแสดงข้อมูลของเมืองต่าง ๆ

| เมือง           |
| ---------------- |
| id (คีย์หลัก, จำนวนเต็ม) |
| city (ข้อความ)      |
| country (ข้อความ)   |

| สนามบิน                         |
| -------------------------------- |
| id (คีย์หลัก, จำนวนเต็ม)                 |
| name (ข้อความ)                      |
| code (ข้อความ)                      |
| city_id (คีย์นอกที่อ้างอิง id ในตาราง **Cities**) |

## งานที่มอบหมาย

สร้างคิวรีเพื่อแสดงข้อมูลต่อไปนี้:

1. ชื่อเมืองทั้งหมดในตาราง `Cities` ตาราง
1. เมืองทั้งหมดในไอร์แลนด์ในตาราง `Cities` ตาราง
1. ชื่อสนามบินทั้งหมดพร้อมเมืองและประเทศ
1. สนามบินทั้งหมดในลอนดอน สหราชอาณาจักร

## เกณฑ์การประเมิน

| ดีเยี่ยม | เพียงพอ | ควรปรับปรุง |
| --------- | -------- | ----------------- |
| คิวรีแบบอ่านอย่างเดียวที่เรียกใช้ได้ทั้งสี่รายการแสดงคอลัมน์และแถวที่ต้องการได้ถูกต้อง พร้อมอธิบายสนามบินที่ไม่มีรายการตรงกัน | คิวรีใช้งานได้อย่างน้อยสามรายการ แต่ต้องชี้แจงการเชื่อมตารางหรือการตีความเพิ่มเติม | มีคิวรีที่ถูกต้องน้อยกว่าสามรายการ หรือมีการเชื่อมตารางโดยไม่มีคีย์ที่ตรงกัน |

## คิวรีอ้างอิงและการตรวจสอบ

ในที่เก็บมี `airports.db`อยู่แล้ว จึงไม่จำเป็นต้องดาวน์โหลดหลังจากโคลนที่เก็บแล้ว คุณสามารถใช้โปรแกรมแก้ไขที่รองรับ SQLite หรือไลบรารีมาตรฐานของ Python `sqlite3` เพื่อเรียกใช้คิวรีในเครื่องได้ อย่าแก้ไขฐานข้อมูลเพื่อให้จำนวนแถวตรงกัน

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

สำหรับเวอร์ชันที่รวมมา ให้คาดว่าจะได้ **170**, **16**, **180** และ **6** แถวตามลำดับ มีสนามบิน 181 แห่ง แต่แห่งหนึ่งไม่มีเมืองที่ตรงกัน การเชื่อมแบบ inner join จะไม่รวมสนามบินแห่งนี้ ค้นหาได้ด้วยคำสั่ง `LEFT JOIN` และ `WHERE cities.id IS NULL`การเชื่อมตารางอาจเพิ่มจำนวนแถวได้เช่นกันเมื่อคีย์ไม่เป็นค่าเฉพาะ ดังนั้นควรตรวจสอบคีย์เสมอ แทนที่จะคิดว่าทุกตารางมีจำนวนแถวเท่ากัน

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->