# Hướng dẫn khắc phục sự cố

Hướng dẫn này cung cấp giải pháp cho các sự cố thường gặp mà bạn có thể gặp phải khi học chương trình Khoa học dữ liệu cho người mới bắt đầu.

## Mục lục

- [Sự cố với Python và Jupyter](#python-and-jupyter-issues)
- [Sự cố về gói và phần phụ thuộc](#package-and-dependency-issues)
- [Sự cố với Jupyter Notebook](#jupyter-notebook-issues)
- [Sự cố với ứng dụng bài kiểm tra](#quiz-application-issues)
- [Sự cố với Git và GitHub](#git-and-github-issues)
- [Sự cố với tài liệu Docsify](#docsify-documentation-issues)
- [Sự cố về dữ liệu và tệp](#data-and-file-issues)
- [Sự cố về hiệu suất](#performance-issues)
- [Nhận thêm trợ giúp](#getting-additional-help)

## Sự cố với Python và Jupyter

### Không tìm thấy Python hoặc sai phiên bản

**Sự cố:** `python: command not found` hoặc phiên bản Python không đúng

**Giải pháp:**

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

**Giải pháp cho Windows:**

1. Cài đặt lại Python từ [python.org](https://www.python.org/)
2. Trong quá trình cài đặt, chọn "Add Python to PATH"
3. Khởi động lại thiết bị đầu cuối/dấu nhắc lệnh

### Sự cố kích hoạt môi trường ảo

**Sự cố:** Không thể kích hoạt môi trường ảo

**Giải pháp:**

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

**Xác minh việc kích hoạt:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Sự cố với nhân Jupyter

**Sự cố:** "Không tìm thấy nhân" hoặc "Nhân liên tục bị dừng"

**Giải pháp:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Sự cố:** Jupyter sử dụng sai phiên bản Python

**Giải pháp:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Sự cố về gói và phần phụ thuộc

### Lỗi nhập

**Sự cố:** `ModuleNotFoundError: No module named 'pandas'` (hoặc các gói khác)

**Giải pháp:**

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

### Lỗi cài đặt bằng pip

**Sự cố:** `pip install` bị lỗi quyền truy cập

**Giải pháp:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Sự cố:** `pip install` bị lỗi chứng chỉ SSL

**Giải pháp:**

Kiểm tra đồng hồ hệ thống, cài đặt proxy và chuỗi chứng chỉ. Trong mạng do tổ chức quản lý, hãy hỏi quản trị viên về cấu hình gói được phê duyệt và chứng chỉ CA. Luôn bật xác minh chứng chỉ; không sử dụng `--trusted-host` để bỏ qua bước kiểm tra độ tin cậy bị lỗi. Không sao chép địa chỉ nguồn cấp dữ liệu riêng tư hoặc thông tin xác thực vào tệp khóa học.

### Xung đột phiên bản gói

**Sự cố:** Các phiên bản gói không tương thích

**Giải pháp:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Sự cố với Jupyter Notebook

### Jupyter không khởi động

**Sự cố:** `jupyter lab` không tìm thấy lệnh

**Giải pháp:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Không thể tải hoặc lưu notebook

**Sự cố:** "Không tải được notebook" hoặc lỗi khi lưu

**Giải pháp:**

1. Kiểm tra quyền truy cập tệp

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Kiểm tra xem tệp có bị hỏng không

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Đóng rồi mở lại JupyterLab sau khi lưu một bản sao công việc của bạn. Nếu bản thân tệp không phải là JSON hợp lệ thì xóa bộ nhớ đệm của trình duyệt cũng không khắc phục được; hãy so sánh với phiên bản gốc trong kho lưu trữ mà không ghi đè lên công việc chưa lưu.

### Ô không chạy

**Sự cố:** Ô bị treo ở trạng thái "In [*]" hoặc chạy mãi không xong

**Giải pháp:**

1. **Ngắt nhân**: Nhấp vào nút "Interrupt" hoặc nhấn `I, I`
2. **Khởi động lại nhân**: Menu Kernel → Restart
3. **Kiểm tra vòng lặp vô hạn** trong mã của bạn
4. **Xóa đầu ra**: Cell → All Output → Clear

### Biểu đồ không hiển thị

**Sự cố:** `matplotlib` biểu đồ không hiện trong notebook

**Giải pháp:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Biểu đồ tương tác tùy chọn:** cài đặt gói tương thích `ipympl` vào môi trường của bạn trước khi dùng magic chỉ dành cho notebook dưới đây. Các bài kiểm tra tiêu chuẩn của khóa học sử dụng biểu đồ tĩnh và không yêu cầu gói này.

```python
%matplotlib widget
```

## Sự cố với ứng dụng bài kiểm tra

### npm ci không thành công

**Sự cố:** Lỗi trong quá trình `npm ci`

**Giải pháp:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Giữ nguyên tệp khóa đã được đưa vào kho lưu trữ. Đừng xóa tệp đó hoặc dùng `--legacy-peer-deps` để che giấu xung đột phần phụ thuộc. Nếu lỗi liên quan đến xác thực hoặc mạng, hãy sử dụng cấu hình gói được tổ chức của bạn phê duyệt. Khi gửi yêu cầu hỗ trợ, hãy cung cấp chính xác thông báo lỗi và phiên bản môi trường chạy, nhưng loại bỏ token và thông tin máy chủ riêng tư.

### Ứng dụng bài kiểm tra không khởi động

**Sự cố:** `npm run serve` không thành công

**Giải pháp:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Cổng đã được sử dụng

**Sự cố:** Cổng mặc định 5173 của ứng dụng bài kiểm tra đã được sử dụng.

**Giải pháp:** Sử dụng địa chỉ Vite hiển thị; Vite có thể chọn cổng khác, hoặc chỉ định một cổng chưa được sử dụng. Đừng chấm dứt một ứng dụng không liên quan chỉ để giải phóng cổng.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Bài kiểm tra không tải hoặc trang trống

**Sự cố:** Ứng dụng bài kiểm tra tải nhưng chỉ hiển thị trang trống

**Giải pháp:**

1. Kiểm tra lỗi trong bảng điều khiển của trình duyệt (F12)
2. Xóa bộ nhớ đệm và cookie của trình duyệt
3. Thử trình duyệt khác
4. Đảm bảo JavaScript được bật
5. Kiểm tra xem trình chặn quảng cáo có gây trở ngại không

```bash
# Rebuild the app
npm run build
npm run serve
```

## Sự cố với Git và GitHub

### Không nhận diện được Git

**Sự cố:** `git: command not found`

**Giải pháp:**

**Windows:**

- Cài đặt Git từ [git-scm.com](https://git-scm.com/)
- Khởi động lại thiết bị đầu cuối sau khi cài đặt

**macOS:**

> **Lưu ý:** Nếu chưa cài Homebrew, hãy làm theo hướng dẫn tại [https://brew.sh/](https://brew.sh/) để cài đặt Homebrew trước.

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

### Không thể sao chép kho lưu trữ

**Sự cố:** `git clone` bị lỗi xác thực

**Giải pháp:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Quyền truy cập bị từ chối (publickey)

**Sự cố:** Xác thực bằng khóa SSH không thành công

**Giải pháp:**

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

## Sự cố với tài liệu Docsify

### Không tìm thấy lệnh Docsify

**Sự cố:** `docsify: command not found`

**Giải pháp:**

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

### Không tải được tài liệu

**Sự cố:** Docsify chạy nhưng nội dung không tải

**Giải pháp:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Hình ảnh không hiển thị

**Sự cố:** Hình ảnh hiện biểu tượng liên kết bị hỏng

**Giải pháp:**

1. Kiểm tra để đảm bảo đường dẫn hình ảnh là đường dẫn tương đối
2. Đảm bảo các tệp hình ảnh có trong kho lưu trữ
3. Xóa bộ nhớ đệm của trình duyệt
4. Xác minh phần mở rộng của tệp trùng khớp (phân biệt chữ hoa chữ thường trên một số hệ thống)

## Sự cố về dữ liệu và tệp

### Lỗi không tìm thấy tệp

**Sự cố:** `FileNotFoundError` khi tải dữ liệu

**Giải pháp:**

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

### Lỗi đọc CSV

**Sự cố:** Lỗi khi đọc tệp CSV

**Giải pháp:**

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

### Lỗi bộ nhớ với tập dữ liệu lớn

**Sự cố:** `MemoryError` khi tải tệp lớn

**Giải pháp:**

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

## Sự cố về hiệu suất

### Notebook chạy chậm

**Sự cố:** Notebook chạy rất chậm

**Giải pháp:**

1. **Khởi động lại nhân và xóa đầu ra**
   - Kernel → Restart & Clear Output

2. **Đóng các notebook không sử dụng**

3. **Tối ưu hóa mã:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Lấy mẫu các tập dữ liệu lớn:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Trình duyệt bị lỗi

**Sự cố:** Trình duyệt bị lỗi hoặc không phản hồi

**Giải pháp:**

1. Đóng các thẻ không sử dụng
2. Xóa bộ nhớ đệm của trình duyệt
3. Tăng bộ nhớ trình duyệt (Chrome: `chrome://settings/system`)
4. Thay vào đó, hãy dùng JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Nhận thêm trợ giúp

### Trước khi yêu cầu trợ giúp

1. Xem hướng dẫn khắc phục sự cố này
2. Tìm kiếm [Vấn đề trên GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Xem lại [INSTALLATION.md](INSTALLATION.md) và [USAGE.md](USAGE.md)
4. Thử tìm kiếm thông báo lỗi trực tuyến

### Cách yêu cầu trợ giúp

Khi tạo vấn đề hoặc yêu cầu trợ giúp, hãy cung cấp:

1. **Hệ điều hành**: Windows, macOS hoặc Linux (bản phân phối nào)
2. **Phiên bản Python**: Chạy `python --version`
3. **Thông báo lỗi**: Sao chép toàn bộ thông báo lỗi
4. **Các bước tái hiện**: Bạn đã làm gì trước khi xảy ra lỗi
5. **Những cách bạn đã thử**: Các giải pháp bạn đã thử

**Ví dụ:**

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

### Tài nguyên cộng đồng

- **Vấn đề trên GitHub**: [Báo cáo lỗi có thể tái hiện trong bài học hoặc ví dụ](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Đặt câu hỏi về khóa học hoặc thiết lập trong kênh dành riêng](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Diễn đàn hỏi đáp](https://docs.microsoft.com/answers/)

### Tài liệu liên quan

- [INSTALLATION.md](INSTALLATION.md) - Hướng dẫn thiết lập
- [USAGE.md](USAGE.md) - Cách sử dụng chương trình học
- [CONTRIBUTING.md](CONTRIBUTING.md) - Cách đóng góp
- [README.md](README.md) - Tổng quan dự án

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->