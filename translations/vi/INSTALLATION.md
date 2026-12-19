# Hướng dẫn cài đặt

Hướng dẫn này sẽ giúp bạn thiết lập môi trường để học theo chương trình Data Science for Beginners.

## Mục lục

- [Điều kiện tiên quyết](#prerequisites)
- [Các cách bắt đầu nhanh](#quick-start-options)
- [Cài đặt trên máy](#local-installation)
- [Kiểm tra cài đặt](#verify-your-installation)

## Điều kiện tiên quyết

Trước khi bắt đầu, bạn cần có:

- Kiến thức cơ bản về dòng lệnh/terminal
- Tài khoản GitHub (miễn phí)
- Kết nối internet ổn định để thiết lập ban đầu

## Các cách bắt đầu nhanh

### Cách 1: GitHub Codespaces

GitHub Codespaces cung cấp một máy phát triển trong trình duyệt. Kho lưu trữ này không có cấu hình Dev Container tùy chỉnh, vì vậy việc mở một Codespace sẽ **không** cài đặt các gói phụ thuộc của khóa học.

1. Truy cập [kho lưu trữ](https://github.com/microsoft/Data-Science-For-Beginners)
2. Nhấp vào menu thả xuống **Code** để mở menu
3. Chọn thẻ **Codespaces** trong menu
4. Nhấp vào **Create codespace on main**
5. Đợi môi trường khởi tạo, sau đó thực hiện các bước 3–5 bên dưới trong terminal của môi trường đó.

Kiểm tra hạn mức Codespaces của tài khoản và dừng Codespace khi hoàn tất. Phát triển trên trình duyệt rất tiện lợi, nhưng tài nguyên tính toán vượt hạn mức có thể phát sinh phí.

### Cách 2: Phát triển trên máy

Để làm việc trên máy tính của bạn, hãy làm theo hướng dẫn chi tiết bên dưới.

## Cài đặt trên máy

### Bước 1: Cài đặt Git

Cần có Git để sao chép kho lưu trữ và theo dõi các thay đổi của bạn.

**Windows:**

- Tải xuống từ [git-scm.com](https://git-scm.com/download/win)
- Chạy trình cài đặt với các thiết lập mặc định

**macOS:**

- Cài đặt qua Homebrew: `brew install git`
- Hoặc tải xuống từ [git-scm.com](https://git-scm.com/download/mac)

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

### Bước 2: Sao chép kho lưu trữ

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Bước 3: Cài đặt Python và Jupyter

Phiên bản chuẩn dùng trong giảng dạy để có thể tái lập là **CPython 3.13.5**. Bộ gói phụ thuộc của khóa học
cũng hỗ trợ Python 3.12 và các bản bảo trì Python 3.13 hiện hành;
CI kiểm tra các phiên bản này cùng với phiên bản chuẩn chính xác trên Linux và Windows.

**Lưu ý bảo mật:** 3.13.5 là một bản vá cũ, không phải bản phát hành
bảo mật mới nhất. Đừng hạ cấp môi trường hiện có vẫn được bảo trì chỉ để theo
các bài học. Với công việc thường ngày mới, hãy ưu tiên bản vá 3.13 hiện hành được hỗ trợ; sử dụng
môi trường 3.13.5 riêng biệt khi cần tái lập chính xác phiên bản chuẩn dùng trong giảng dạy.
Các trình cài đặt chính thức được cung cấp trên [trang phát hành 3.13.5](https://www.python.org/downloads/release/python-3135/)
của Python.

Không kết hợp các gói phụ thuộc của khóa học với môi trường Python toàn hệ thống đã cũ.
Các bài học Azure Machine Learning có danh sách kiểm tra riêng về môi trường và quyền
trong [bài học 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Tải trình cài đặt Python 3.13 được hỗ trợ từ [python.org](https://www.python.org/downloads/), hoặc sử dụng phiên bản chuẩn chính xác được liên kết ở trên.
2. Trong quá trình cài đặt, chọn "Add Python to PATH"
3. Kiểm tra cài đặt:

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

Nếu phiên bản nằm ngoài phạm vi 3.12/3.13 được hỗ trợ, hãy cài đặt trình thông dịch được hỗ trợ
theo hướng dẫn của bản phân phối hoặc thông qua trình quản lý phiên bản được phê duyệt.
Không thay thế Python riêng của hệ điều hành. Trên macOS/Linux, hãy dùng
lệnh của trình thông dịch đã được kiểm tra (ví dụ `python3.13`) thay vì `python`
để tạo môi trường ảo bên dưới.

### Bước 4: Thiết lập môi trường Python

Bạn nên sử dụng môi trường ảo để tách biệt các gói phụ thuộc.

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

Nếu tổ chức của bạn hạn chế việc kích hoạt PowerShell, đừng thay đổi chính sách đó: hãy dùng `.\venv\Scripts\python.exe` thay vì `python` trong các lệnh tiếp theo.

### Bước 5: Cài đặt các gói Python

Cài đặt bộ gói phụ thuộc có sẵn trong kho lưu trữ vào môi trường ảo của bạn:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` liệt kê các gói phụ thuộc trực tiếp; `requirements.txt` ghi lại các phiên bản đã được xác định. Hãy giữ cấu hình gói của tổ chức bên ngoài kho lưu trữ này. Không sao chép token hoặc địa chỉ registry riêng tư vào các tệp dự án. Các bài học R yêu cầu cài đặt R riêng và các gói được liệt kê trong [hướng dẫn thiết lập](3-Data-Visualization/R/README.md); việc cài đặt các gói Python không cài đặt R.

### Bước 6: Cài đặt Node.js và npm (Cho ứng dụng Quiz)

Sử dụng **Node.js 22.24 hoặc bản LTS mới hơn được hỗ trợ, đáp ứng `engines` yêu cầu của từng ứng dụng**, cùng với npm. Node cần thiết cho ứng dụng quiz, dự án web trực quan hóa và xuất PDF, nhưng không cần cho các tập lệnh Python nhập môn.

**Windows/macOS:**

- Tải xuống từ [nodejs.org](https://nodejs.org/) (khuyến nghị phiên bản LTS)
- Chạy trình cài đặt

**Linux:**
Làm theo [hướng dẫn cài đặt Node.js chính thức](https://nodejs.org/en/download)
cho bản phân phối của bạn hoặc trình quản lý phiên bản được phê duyệt. Kiểm tra để đảm bảo
phiên bản đã chọn đáp ứng yêu cầu `engines` của dự án; gói mặc định của
bản phân phối có thể cũ hơn. Không chuyển trực tiếp nội dung tải xuống chưa được kiểm tra vào shell có đặc quyền.

```bash
# Verify installation
node --version
npm --version
```

### Bước 7: Cài đặt các gói phụ thuộc của ứng dụng Quiz

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Bước 8: Cài đặt Docsify (Tùy chọn)

Để phục vụ tài liệu trên máy:

```bash
npm install -g docsify-cli
```

Lưu trữ trên máy không đồng nghĩa với hoạt động ngoại tuyến: các tài nguyên CDN của Docsify, video, liên kết bên ngoài và dịch vụ đám mây vẫn cần truy cập mạng.

## Kiểm tra cài đặt

### Kiểm tra Python và Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Trình duyệt của bạn sẽ mở giao diện Jupyter. Mở tệp `.ipynb` của một bài học và chọn kernel Python của môi trường ảo. Khởi động lại kernel trước khi **Run All**. Làm theo hướng dẫn về thư mục làm việc của bài học: nhiều notebook tải dữ liệu theo đường dẫn tương đối với thư mục của chúng.

Từ thư mục gốc của kho lưu trữ, hãy kiểm tra các ví dụ nhập môn:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Xem [VALIDATION.md](VALIDATION.md) để biết phạm vi xác thực notebook tiếng Anh, R, web và đám mây. Kiểm tra trên máy thành công không xác thực các thao tác Azure có tính phí.

### Kiểm tra ứng dụng Quiz

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Mở địa chỉ do Vite hiển thị, thường là `http://localhost:5173`. Nếu cổng đó đang được sử dụng, Vite có thể chọn cổng khác.

### Kiểm tra máy chủ tài liệu

```bash
# From the root directory of the repository
docsify serve
```

Tài liệu sẽ có tại `http://localhost:3000`.

## Sử dụng VS Code

Cài đặt các tiện ích Python và Jupyter của VS Code, mở kho lưu trữ và chọn trình thông dịch bên trong `venv`. Bạn có thể dùng các lệnh tương tự như khi cài đặt trên máy ở trên.

Không có cấu hình `.devcontainer` nào được lưu trong kho. Nếu chọn tạo cấu hình, hãy cài đặt cùng bộ gói phụ thuộc và kiểm tra trước khi chia sẻ với lớp học; chỉ dùng “Reopen in Container” không đủ để thiết lập đầy đủ khóa học.

## Các bước tiếp theo

- Khám phá [README.md](README.md) để có cái nhìn tổng quan về chương trình học
- Đọc [USAGE.md](USAGE.md) để tìm hiểu các quy trình và ví dụ thường gặp
- Xem [TROUBLESHOOTING.md](TROUBLESHOOTING.md) nếu bạn gặp sự cố
- Xem [CONTRIBUTING.md](CONTRIBUTING.md) nếu bạn muốn đóng góp

## Nhận trợ giúp

Nếu gặp sự cố:

1. Xem hướng dẫn [TROUBLESHOOTING.md](TROUBLESHOOTING.md) để khắc phục sự cố
2. Tìm kiếm trong các [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Tham gia [cộng đồng Discord](https://aka.ms/ds4beginners/discord)
4. Tạo một issue mới với thông tin chi tiết về vấn đề của bạn

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->