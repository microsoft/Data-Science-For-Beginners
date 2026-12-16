# คู่มือแก้ไขปัญหา

คู่มือนี้นำเสนอวิธีแก้ไขปัญหาทั่วไปที่คุณอาจพบขณะใช้งานหลักสูตร Data Science for Beginners

## สารบัญ

- [ปัญหาเกี่ยวกับ Python และ Jupyter](#python-and-jupyter-issues)
- [ปัญหาเกี่ยวกับแพ็กเกจและการขึ้นต่อกัน](#package-and-dependency-issues)
- [ปัญหาเกี่ยวกับ Jupyter Notebook](#jupyter-notebook-issues)
- [ปัญหาเกี่ยวกับแอปแบบทดสอบ](#quiz-application-issues)
- [ปัญหาเกี่ยวกับ Git และ GitHub](#git-and-github-issues)
- [ปัญหาเกี่ยวกับเอกสาร Docsify](#docsify-documentation-issues)
- [ปัญหาเกี่ยวกับข้อมูลและไฟล์](#data-and-file-issues)
- [ปัญหาด้านประสิทธิภาพ](#performance-issues)
- [ขอความช่วยเหลือเพิ่มเติม](#getting-additional-help)

## ปัญหาเกี่ยวกับ Python และ Jupyter

### ไม่พบ Python หรือพบเวอร์ชันไม่ถูกต้อง

**ปัญหา:** `python: command not found` หรือเป็น Python เวอร์ชันที่ไม่ถูกต้อง

**วิธีแก้ไข:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**วิธีแก้ไขสำหรับ Windows:**

1. ติดตั้ง Python ใหม่จาก [python.org](https://www.python.org/)
2. ระหว่างติดตั้ง ให้เลือก "Add Python to PATH"
3. เปิดเทอร์มินัลอีกครั้ง/พร้อมท์คำสั่ง

### ปัญหาในการเปิดใช้งานสภาพแวดล้อมเสมือน

**ปัญหา:** เปิดใช้งานสภาพแวดล้อมเสมือนไม่ได้

**วิธีแก้ไข:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**ตรวจสอบการเปิดใช้งาน:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### ปัญหาเกี่ยวกับเคอร์เนล Jupyter

**ปัญหา:** "ไม่พบเคอร์เนล" หรือ "เคอร์เนลหยุดทำงานซ้ำ ๆ"

**วิธีแก้ไข:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**ปัญหา:** ใช้ Python เวอร์ชันไม่ถูกต้องใน Jupyter

**วิธีแก้ไข:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## ปัญหาเกี่ยวกับแพ็กเกจและการขึ้นต่อกัน

### ข้อผิดพลาดในการนำเข้า

**ปัญหา:** `ModuleNotFoundError: No module named 'pandas'` (หรือแพ็กเกจอื่น ๆ)

**วิธีแก้ไข:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### การติดตั้งด้วย Pip ล้มเหลว

**ปัญหา:** `pip install` ล้มเหลวเนื่องจากข้อผิดพลาดเกี่ยวกับสิทธิ์

**วิธีแก้ไข:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**ปัญหา:** `pip install` ล้มเหลวเนื่องจากข้อผิดพลาดเกี่ยวกับใบรับรอง SSL

**วิธีแก้ไข:**

ตรวจสอบนาฬิการะบบ การตั้งค่าพร็อกซี และสายโซ่ใบรับรอง หากใช้เครือข่ายที่มีการจัดการ ให้สอบถามผู้ดูแลระบบเกี่ยวกับการกำหนดค่าแพ็กเกจและใบรับรอง CA ที่ได้รับอนุมัติ เปิดใช้การตรวจสอบใบรับรองไว้ อย่าใช้ `--trusted-host` เพื่อข้ามการตรวจสอบความน่าเชื่อถือที่ล้มเหลว อย่าคัดลอกที่อยู่ฟีดส่วนตัวหรือข้อมูลรับรองลงในไฟล์หลักสูตร

### แพ็กเกจเวอร์ชันขัดแย้งกัน

**ปัญหา:** แพ็กเกจเวอร์ชันที่เข้ากันไม่ได้

**วิธีแก้ไข:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## ปัญหาเกี่ยวกับ Jupyter Notebook

### เปิด Jupyter ไม่ได้

**ปัญหา:** `jupyter lab` ไม่พบคำสั่ง

**วิธีแก้ไข:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### เปิดหรือบันทึกโน้ตบุ๊กไม่ได้

**ปัญหา:** "โหลดโน้ตบุ๊กไม่สำเร็จ" หรือมีข้อผิดพลาดในการบันทึก

**วิธีแก้ไข:**

1. ตรวจสอบสิทธิ์ของไฟล์

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ตรวจสอบว่าไฟล์เสียหายหรือไม่

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. ปิดแล้วเปิด JupyterLab อีกครั้งหลังจากบันทึกสำเนางานของคุณแล้ว หากไฟล์ไม่ใช่ JSON ที่ถูกต้อง การล้างแคชของเบราว์เซอร์จะไม่ช่วยซ่อมแซม ให้เปรียบเทียบกับไฟล์ต้นฉบับในที่เก็บโดยไม่เขียนทับงานที่ยังไม่ได้บันทึก

### เรียกใช้เซลล์ไม่ได้

**ปัญหา:** เซลล์ค้างอยู่ที่ "In [*]" หรือใช้เวลานานมาก

**วิธีแก้ไข:**

1. **ขัดจังหวะเคอร์เนล**: คลิกปุ่ม "Interrupt" หรือกด `I, I`
2. **เริ่มเคอร์เนลใหม่**: เมนู Kernel → Restart
3. **ตรวจสอบว่ามีลูปไม่สิ้นสุดหรือไม่** ในโค้ดของคุณ
4. **ล้างเอาต์พุต**: Cell → All Output → Clear

### ไม่แสดงกราฟ

**ปัญหา:** `matplotlib` กราฟไม่แสดงในโน้ตบุ๊ก

**วิธีแก้ไข:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**กราฟแบบโต้ตอบ (ไม่บังคับ):** ติดตั้ง `ipympl` แบ็กเอนด์ที่เข้ากันได้ในสภาพแวดล้อมของคุณก่อนใช้คำสั่ง magic ที่ใช้ได้เฉพาะในโน้ตบุ๊กต่อไปนี้ การตรวจสอบมาตรฐานของหลักสูตรใช้กราฟแบบคงที่ จึงไม่จำเป็นต้องใช้สิ่งนี้

```python
%matplotlib widget
```

## ปัญหาเกี่ยวกับแอปแบบทดสอบ

### npm ci ล้มเหลว

**ปัญหา:** ข้อผิดพลาดระหว่าง `npm ci`

**วิธีแก้ไข:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

เก็บไฟล์ lockfile ที่ติดตามอยู่ในที่เก็บไว้ อย่าลบไฟล์นี้หรือใช้ `--legacy-peer-deps` เพื่อซ่อนความขัดแย้งของการขึ้นต่อกัน หากข้อผิดพลาดเกี่ยวข้องกับการยืนยันตัวตนหรือเครือข่าย ให้ใช้การตั้งค่าแพ็กเกจที่องค์กรอนุมัติ ระบุข้อผิดพลาดที่แน่ชัดและเวอร์ชันของ runtime ในคำขอรับการสนับสนุน แต่ลบโทเค็นและรายละเอียดโฮสต์ส่วนตัวออก

### เปิดแอปแบบทดสอบไม่ได้

**ปัญหา:** `npm run serve` ล้มเหลว

**วิธีแก้ไข:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### มีการใช้พอร์ตอยู่แล้ว

**ปัญหา:** พอร์ตเริ่มต้นของแอปแบบทดสอบคือ 5173 และมีการใช้งานอยู่แล้ว

**วิธีแก้ไข:** ใช้ที่อยู่ที่ Vite แสดง ซึ่งอาจเลือกพอร์ตอื่น หรือระบุพอร์ตที่ยังไม่มีการใช้งานอย่างชัดเจน อย่าปิดแอปพลิเคชันอื่นที่ไม่เกี่ยวข้องเพียงเพื่อให้พอร์ตว่าง

```bash
# From quiz-app
npm run serve -- --port 5174
```

### แบบทดสอบไม่โหลดหรือหน้าเว็บว่างเปล่า

**ปัญหา:** แอปแบบทดสอบโหลดแล้วแต่แสดงหน้าเว็บว่างเปล่า

**วิธีแก้ไข:**

1. ตรวจสอบข้อผิดพลาดในคอนโซลของเบราว์เซอร์ (F12)
2. ล้างแคชและคุกกี้ของเบราว์เซอร์
3. ลองใช้เบราว์เซอร์อื่น
4. ตรวจสอบว่าเปิดใช้งาน JavaScript แล้ว
5. ตรวจสอบว่าส่วนขยายบล็อกโฆษณารบกวนหรือไม่

```bash
# Rebuild the app
npm run build
npm run serve
```

## ปัญหาเกี่ยวกับ Git และ GitHub

### ไม่รู้จัก Git

**ปัญหา:** `git: command not found`

**วิธีแก้ไข:**

**Windows:**

- ติดตั้ง Git จาก [git-scm.com](https://git-scm.com/)
- เปิดเทอร์มินัลอีกครั้งหลังติดตั้ง

**macOS:**

> **หมายเหตุ:** หากคุณยังไม่ได้ติดตั้ง Homebrew ให้ทำตามคำแนะนำที่ [https://brew.sh/](https://brew.sh/) เพื่อติดตั้งก่อน

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### โคลนไม่สำเร็จ

**ปัญหา:** `git clone` ล้มเหลวเนื่องจากข้อผิดพลาดในการยืนยันตัวตน

**วิธีแก้ไข:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### ถูกปฏิเสธการอนุญาต (publickey)

**ปัญหา:** การยืนยันตัวตนด้วยคีย์ SSH ล้มเหลว

**วิธีแก้ไข:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## ปัญหาเกี่ยวกับเอกสาร Docsify

### ไม่พบคำสั่ง Docsify

**ปัญหา:** `docsify: command not found`

**วิธีแก้ไข:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### โหลดเอกสารไม่ได้

**ปัญหา:** Docsify ทำงานได้ แต่โหลดเนื้อหาไม่ขึ้น

**วิธีแก้ไข:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### ไม่แสดงรูปภาพ

**ปัญหา:** รูปภาพแสดงไอคอนลิงก์เสีย

**วิธีแก้ไข:**

1. ตรวจสอบว่าเส้นทางรูปภาพเป็นแบบสัมพันธ์
2. ตรวจสอบว่ามีไฟล์รูปภาพอยู่ในที่เก็บ
3. ล้างแคชของเบราว์เซอร์
4. ตรวจสอบว่านามสกุลไฟล์ตรงกัน (บางระบบแยกตัวพิมพ์เล็กและตัวพิมพ์ใหญ่)

## ปัญหาเกี่ยวกับข้อมูลและไฟล์

### ข้อผิดพลาดไม่พบไฟล์

**ปัญหา:** `FileNotFoundError` ขณะโหลดข้อมูล

**วิธีแก้ไข:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### ข้อผิดพลาดในการอ่าน CSV

**ปัญหา:** เกิดข้อผิดพลาดขณะอ่านไฟล์ CSV

**วิธีแก้ไข:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### ข้อผิดพลาดหน่วยความจำเมื่อใช้ชุดข้อมูลขนาดใหญ่

**ปัญหา:** `MemoryError` ขณะโหลดไฟล์ขนาดใหญ่

**วิธีแก้ไข:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## ปัญหาด้านประสิทธิภาพ

### โน้ตบุ๊กทำงานช้า

**ปัญหา:** โน้ตบุ๊กทำงานช้ามาก

**วิธีแก้ไข:**

1. **เริ่มเคอร์เนลใหม่และล้างเอาต์พุต**
   - Kernel → Restart & Clear Output

2. **ปิดโน้ตบุ๊กที่ไม่ได้ใช้งาน**

3. **ปรับโค้ดให้มีประสิทธิภาพ:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **สุ่มตัวอย่างชุดข้อมูลขนาดใหญ่:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### เบราว์เซอร์ขัดข้อง

**ปัญหา:** เบราว์เซอร์ขัดข้องหรือไม่ตอบสนอง

**วิธีแก้ไข:**

1. ปิดแท็บที่ไม่ได้ใช้งาน
2. ล้างแคชของเบราว์เซอร์
3. เพิ่มหน่วยความจำของเบราว์เซอร์ (Chrome: `chrome://settings/system`)
4. ใช้ JupyterLab แทน:

```bash
pip install jupyterlab
jupyter lab
```

## ขอความช่วยเหลือเพิ่มเติม

### ก่อนขอความช่วยเหลือ

1. ตรวจสอบคู่มือแก้ไขปัญหานี้
2. ค้นหา [ปัญหาใน GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ตรวจดู [INSTALLATION.md](INSTALLATION.md) และ [USAGE.md](USAGE.md)
4. ลองค้นหาข้อความแสดงข้อผิดพลาดทางออนไลน์

### วิธีขอความช่วยเหลือ

เมื่อสร้าง issue หรือขอความช่วยเหลือ ให้ระบุข้อมูลต่อไปนี้:

1. **ระบบปฏิบัติการ**: Windows, macOS หรือ Linux (และดิสทริบิวชันที่ใช้)
2. **เวอร์ชัน Python**: เรียกใช้ `python --version`
3. **ข้อความแสดงข้อผิดพลาด**: คัดลอกข้อความแสดงข้อผิดพลาดทั้งหมด
4. **ขั้นตอนในการทำให้เกิดปัญหาซ้ำ**: สิ่งที่คุณทำก่อนเกิดข้อผิดพลาด
5. **สิ่งที่ลองทำไปแล้ว**: วิธีแก้ไขที่คุณได้ลองแล้ว

**ตัวอย่าง:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### แหล่งข้อมูลจากชุมชน

- **ปัญหาใน GitHub**: [รายงานข้อบกพร่องในบทเรียนหรือตัวอย่างที่ทำให้เกิดซ้ำได้](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [สอบถามเกี่ยวกับหลักสูตรหรือการตั้งค่าในช่องเฉพาะ](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [ฟอรัมถามตอบ](https://docs.microsoft.com/answers/)

### เอกสารที่เกี่ยวข้อง

- [INSTALLATION.md](INSTALLATION.md) - คำแนะนำในการตั้งค่า
- [USAGE.md](USAGE.md) - วิธีใช้หลักสูตร
- [CONTRIBUTING.md](CONTRIBUTING.md) - วิธีมีส่วนร่วม
- [README.md](README.md) - ภาพรวมโครงการ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->