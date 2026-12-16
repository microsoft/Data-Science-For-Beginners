# คู่มือการติดตั้ง

คู่มือนี้จะแนะนำวิธีตั้งค่าสภาพแวดล้อมเพื่อใช้งานหลักสูตร Data Science for Beginners

## สารบัญ

- [ข้อกำหนดเบื้องต้น](#prerequisites)
- [ตัวเลือกเริ่มต้นใช้งานด่วน](#quick-start-options)
- [การติดตั้งในเครื่อง](#local-installation)
- [ตรวจสอบการติดตั้ง](#verify-your-installation)

## ข้อกำหนดเบื้องต้น

ก่อนเริ่มต้น คุณควรมีสิ่งต่อไปนี้:

- ความคุ้นเคยพื้นฐานกับบรรทัดคำสั่ง/เทอร์มินัล
- บัญชี GitHub (ฟรี)
- การเชื่อมต่ออินเทอร์เน็ตที่เสถียรสำหรับการตั้งค่าครั้งแรก

## ตัวเลือกเริ่มต้นใช้งานด่วน

### ตัวเลือกที่ 1: GitHub Codespaces

GitHub Codespaces มีเครื่องพัฒนาซอฟต์แวร์ให้ใช้งานผ่านเบราว์เซอร์ ที่เก็บนี้ไม่มีการกำหนดค่า Dev Container แบบกำหนดเอง ดังนั้นการเปิด Codespace จะ **ไม่** ติดตั้งข้อกำหนดของหลักสูตร

1. ไปที่ [ที่เก็บ](https://github.com/microsoft/Data-Science-For-Beginners)
2. คลิกเมนูแบบเลื่อนลง **Code** เมนู
3. เลือกแท็บ **Codespaces** แท็บ
4. คลิก **Create codespace on main**
5. รอให้สภาพแวดล้อมเริ่มต้น จากนั้นทำตามขั้นตอนที่ 3-5 ด้านล่างในเทอร์มินัลของสภาพแวดล้อม

ตรวจสอบโควตา Codespaces ในบัญชีของคุณ และหยุด Codespace เมื่อใช้งานเสร็จ การพัฒนาผ่านเบราว์เซอร์สะดวก แต่การใช้ทรัพยากรประมวลผลเกินโควตาอาจมีค่าใช้จ่าย

### ตัวเลือกที่ 2: การพัฒนาในเครื่อง

หากต้องการทำงานบนคอมพิวเตอร์ของคุณ ให้ทำตามคำแนะนำโดยละเอียดด้านล่าง

## การติดตั้งในเครื่อง

### ขั้นตอนที่ 1: ติดตั้ง Git

ต้องใช้ Git เพื่อโคลนที่เก็บและติดตามการเปลี่ยนแปลงของคุณ

**Windows:**

- ดาวน์โหลดจาก [git-scm.com](https://git-scm.com/download/win)
- เรียกใช้ตัวติดตั้งโดยใช้การตั้งค่าเริ่มต้น

**macOS:**

- ติดตั้งผ่าน Homebrew: `brew install git`
- หรือดาวน์โหลดจาก [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### ขั้นตอนที่ 2: โคลนที่เก็บ

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### ขั้นตอนที่ 3: ติดตั้ง Python และ Jupyter

สภาพแวดล้อมพื้นฐานสำหรับการสอนที่ทำซ้ำได้คือ **CPython 3.13.5**. โปรไฟล์
ข้อกำหนดของหลักสูตรยังรองรับ Python 3.12 และรุ่นบำรุงรักษาปัจจุบันของ Python 3.13 ด้วย
CI จะตรวจสอบรุ่นเหล่านี้ควบคู่กับรุ่นพื้นฐานที่ระบุไว้อย่างเจาะจงบน Linux และ Windows

**หมายเหตุด้านความปลอดภัย:** 3.13.5 เป็นรุ่นแพตช์เก่ากว่า ไม่ใช่รุ่นความปลอดภัยล่าสุด
อย่าลดรุ่นสภาพแวดล้อมที่ยังได้รับการดูแลอยู่ เพียงเพื่อทำตาม
บทเรียน ควรใช้รุ่นแพตช์ 3.13 ปัจจุบันที่ยังรองรับสำหรับการใช้งานทั่วไปครั้งใหม่ และใช้สภาพแวดล้อม
3.13.5 ที่แยกต่างหากเมื่อต้องการทำซ้ำสภาพแวดล้อมพื้นฐานสำหรับการสอนรุ่นนี้โดยเฉพาะ
หน้าเผยแพร่รุ่น [3.13.5](https://www.python.org/downloads/release/python-3135/)
มีตัวติดตั้งอย่างเป็นทางการให้ดาวน์โหลด

อย่ารวมข้อกำหนดของหลักสูตรเข้ากับสภาพแวดล้อม Python ส่วนกลางรุ่นเก่า
บทเรียน Azure Machine Learning มีสภาพแวดล้อมและรายการตรวจสอบสิทธิ์
แยกต่างหากใน [บทเรียนที่ 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. ดาวน์โหลดตัวติดตั้ง Python 3.13 รุ่นที่รองรับจาก [python.org](https://www.python.org/downloads/)หรือใช้รุ่นพื้นฐานที่ระบุไว้อย่างเจาะจงตามลิงก์ด้านบน
2. ระหว่างติดตั้ง ให้เลือก "Add Python to PATH"
3. ตรวจสอบการติดตั้ง:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

หากอยู่นอกช่วง 3.12/ถึง 3.13 ที่รองรับ ให้ติดตั้งตัวแปลภาษารุ่นที่รองรับ
ตามคำแนะนำของดิสทริบิวชันของคุณ หรือใช้ตัวจัดการเวอร์ชันที่ได้รับอนุมัติ
อย่าแทนที่ Python ที่มาพร้อมกับระบบปฏิบัติการ ใน macOS/และ Linux ให้ใช้คำสั่งของตัวแปลภาษาที่
ผ่านการตรวจสอบแล้ว (ตัวอย่างเช่น `python3.13`) แทนที่จะใช้ `python`
เพื่อสร้างสภาพแวดล้อมเสมือนด้านล่าง

### ขั้นตอนที่ 4: ตั้งค่าสภาพแวดล้อม Python

แนะนำให้ใช้สภาพแวดล้อมเสมือนเพื่อแยกข้อกำหนดออกจากกัน

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

หากองค์กรของคุณจำกัดการเปิดใช้งาน PowerShell อย่าเปลี่ยนนโยบาย ให้ใช้ `.\venv\Scripts\python.exe` แทน `python` ในคำสั่งถัดไป

### ขั้นตอนที่ 5: ติดตั้งแพ็กเกจ Python

ติดตั้งโปรไฟล์ข้อกำหนดที่รวมไว้ในที่เก็บลงในสภาพแวดล้อมเสมือนของคุณ:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` แสดงรายการข้อกำหนดโดยตรง `requirements.txt` บันทึกเวอร์ชันที่แก้ไขข้อกำหนดแล้วไว้ ตั้งค่าการกำหนดค่าแพ็กเกจขององค์กรนอกที่เก็บนี้ อย่าคัดลอกโทเค็นหรือที่อยู่รีจิสทรีส่วนตัวลงในไฟล์โครงการ บทเรียน R ต้องติดตั้ง R แยกต่างหากและใช้แพ็กเกจที่ระบุไว้ใน [คู่มือการตั้งค่า](3-Data-Visualization/R/README.md)การติดตั้งแพ็กเกจ Python ไม่ได้ติดตั้ง R

### ขั้นตอนที่ 6: ติดตั้ง Node.js และ npm (สำหรับ Quiz App)

ใช้ **Node.js 22.24 หรือ LTS รุ่นใหม่กว่าที่รองรับและเป็นไปตามข้อกำหนดของแต่ละแอป `engines` ข้อกำหนด**, พร้อมกับ npm ต้องใช้ Node สำหรับแบบทดสอบ โครงการเว็บแสดงภาพข้อมูล และการส่งออก PDF แต่ไม่จำเป็นสำหรับสคริปต์ Python เบื้องต้น

**Windows/macOS:**

- ดาวน์โหลดจาก [nodejs.org](https://nodejs.org/) (แนะนำให้ใช้รุ่น LTS)
- เรียกใช้ตัวติดตั้ง

**Linux:**
ทำตาม [คำแนะนำการติดตั้ง Node.js อย่างเป็นทางการ](https://nodejs.org/en/download)
สำหรับดิสทริบิวชันของคุณ หรือใช้ตัวจัดการเวอร์ชันที่ได้รับอนุมัติ ตรวจสอบว่าเวอร์ชันที่เลือกเป็นไปตาม
ข้อกำหนดของโครงการ รุ่น `engines` ที่ต้องการ โดยแพ็กเกจเริ่มต้นของดิสทริบิวชันอาจเก่ากว่า อย่าส่งข้อมูลดาวน์โหลดที่ยังไม่ได้ตรวจสอบไปยังเชลล์ที่มีสิทธิ์ระดับสูง
แพ็กเกจอาจเก่ากว่า อย่าส่งข้อมูลดาวน์โหลดที่ยังไม่ได้ตรวจสอบไปยังเชลล์ที่มีสิทธิ์ระดับสูง

```bash
# Verify installation
node --version
npm --version
```

### ขั้นตอนที่ 7: ติดตั้งข้อกำหนดของ Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### ขั้นตอนที่ 8: ติดตั้ง Docsify (ไม่บังคับ)

หากต้องการเปิดเอกสารในเครื่อง:

```bash
npm install -g docsify-cli
```

การโฮสต์ในเครื่องไม่เหมือนกับการใช้งานแบบออฟไลน์ เพราะทรัพยากร CDN ของ Docsify วิดีโอ ลิงก์ภายนอก และบริการคลาวด์ยังต้องเชื่อมต่อเครือข่าย

## ตรวจสอบการติดตั้ง

### ทดสอบ Python และ Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

เบราว์เซอร์ควรเปิดอินเทอร์เฟซ Jupyter ให้คุณ เปิด `.ipynb` ไฟล์ของบทเรียน แล้วเลือกเคอร์เนล Python ของสภาพแวดล้อมเสมือน ก่อน **เรียกใช้ทั้งหมด**. ให้ทำตามคำแนะนำเกี่ยวกับไดเรกทอรีทำงานของบทเรียน เนื่องจากโน้ตบุ๊กจำนวนมากโหลดข้อมูลโดยอ้างอิงจากไดเรกทอรีของตนเอง

จากไดเรกทอรีรากของที่เก็บ ให้ตรวจสอบตัวอย่างเบื้องต้น:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

ดู [VALIDATION.md](VALIDATION.md) เพื่อดูขอบเขตการตรวจสอบของโน้ตบุ๊กภาษาอังกฤษ, R, เว็บ และคลาวด์ การตรวจสอบในเครื่องที่ผ่านไม่ได้ยืนยันการทำงาน Azure แบบมีค่าใช้จ่าย

### ทดสอบแอปแบบทดสอบ

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

เปิดที่อยู่ที่ Vite แสดง ซึ่งโดยปกติคือ `http://localhost:5173`หากพอร์ตนั้นไม่ว่าง Vite อาจเลือกพอร์ตอื่น

### ทดสอบเซิร์ฟเวอร์เอกสาร

```bash
# From the root directory of the repository
docsify serve
```

เอกสารควรเข้าถึงได้ที่ `http://localhost:3000`.

## การใช้ VS Code

ติดตั้งส่วนขยาย Python และ Jupyter ของ VS Code เปิดที่เก็บ แล้วเลือกตัวแปลภาษาภายใน `venv`คุณใช้คำสั่งเดียวกับการติดตั้งในเครื่องด้านบนได้

ไม่มีการรวมการกำหนดค่า `.devcontainer` ไว้ในที่เก็บ หากคุณเลือกสร้างขึ้น ให้ติดตั้งโปรไฟล์ข้อกำหนดเดียวกันและตรวจสอบก่อนแชร์กับชั้นเรียน การเลือก “Reopen in Container” เพียงอย่างเดียวไม่ได้ตั้งค่าหลักสูตรอย่างครบถ้วน

## ขั้นตอนถัดไป

- สำรวจ [README.md](README.md) เพื่อดูภาพรวมของหลักสูตร
- อ่าน [USAGE.md](USAGE.md) เพื่อดูเวิร์กโฟลว์และตัวอย่างที่ใช้บ่อย
- ดู [TROUBLESHOOTING.md](TROUBLESHOOTING.md) หากพบปัญหา
- อ่าน [CONTRIBUTING.md](CONTRIBUTING.md) หากต้องการมีส่วนร่วม

## ขอความช่วยเหลือ

หากพบปัญหา:

1. ดูคู่มือ [TROUBLESHOOTING.md](TROUBLESHOOTING.md) คู่มือ
2. ค้นหา [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. เข้าร่วม [ชุมชน Discord ของเรา](https://aka.ms/ds4beginners/discord)
4. สร้าง issue ใหม่พร้อมรายละเอียดเกี่ยวกับปัญหาของคุณ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->