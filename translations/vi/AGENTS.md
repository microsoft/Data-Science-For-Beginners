# AGENTS.md

## Tổng quan dự án

Data Science for Beginners là chương trình học toàn diện kéo dài 10 tuần, gồm 20 bài học, do các Azure Cloud Advocates của Microsoft xây dựng. Kho lưu trữ là tài liệu học tập dạy các khái niệm nền tảng về khoa học dữ liệu thông qua các bài học dựa trên dự án, bao gồm sổ tay Jupyter, câu đố tương tác và bài tập thực hành.

Sử dụng [study_guide.md](study_guide.md) để xem lộ trình học tập,
[INSTALLATION.md](INSTALLATION.md) để biết các môi trường được hỗ trợ,
[VALIDATION.md](VALIDATION.md) để xem các bước kiểm tra nghiệm thu và
[CHANGELOG.md](CHANGELOG.md) để xem lịch sử cập nhật tiếng Anh.

**Công nghệ chính:**

- **Sổ tay Jupyter**: Phương tiện học tập chính, sử dụng Python 3
- **Thư viện Python**: pandas, numpy, matplotlib để phân tích và trực quan hóa dữ liệu
- **Vue.js 3 và Vite**: Ứng dụng câu đố (thư mục quiz-app)
- **Docsify**: Lưu trữ tài liệu cục bộ; các tài nguyên CDN vẫn cần kết nối mạng
- **Node.js/npm**: Quản lý gói cho các thành phần JavaScript
- **Markdown**: Toàn bộ nội dung bài học và tài liệu
- **R và SQL**: Ví dụ R riêng biệt và bài tập dữ liệu quan hệ cục bộ
- **Azure Machine Learning SDK v2**: Học máy cổ điển với dữ liệu dạng bảng; cần môi trường Python riêng và xác thực dịch vụ trực tiếp

**Kiến trúc:**

- Kho lưu trữ giáo dục đa ngôn ngữ với nhiều bản dịch
- Được tổ chức thành các mô-đun bài học (từ 1-Introduction đến 6-Data-Science-In-Wild)
- Mỗi bài học gồm README, sổ tay, bài tập và câu đố
- Ứng dụng câu đố Vue.js độc lập dùng cho bài đánh giá trước/và sau bài học
- Có thể sử dụng GitHub Codespaces sau khi hoàn tất thiết lập theo tài liệu; kho lưu trữ không có cấu hình Dev Container được kiểm soát phiên bản

## Phạm vi và An toàn

Khi làm việc với chương trình tiếng Anh, hãy sửa đổi các tệp nguồn, không sửa các bản dịch được tạo
tự động. `scripts/english-manifest.json` xác định danh mục nguồn.
Tệp này bao gồm `quiz-app/src/assets/translations/en` như một ngoại lệ rõ ràng đối với
quy tắc loại trừ thư mục bản dịch.

- Giữ nguyên mọi cây thư mục bản dịch khác, sổ tay đã bản địa hóa và các khối
  CO-OP TRANSLATOR được tạo trong tài liệu gốc.
- Giữ nguyên thứ tự 20 bài học, mã định danh câu đố và các TODO dành cho người học có chủ ý.
  Không biến bài tập thành lời giải hoàn chỉnh chỉ để đạt kiểm thử xanh.
- Giữ nội dung Azure Machine Learning cổ điển trong các bài 18-19. Các chương trình Foundry hoặc
  AI tạo sinh liên quan là phần mở rộng tùy chọn, không phải nền tảng thay thế.
- Không đưa thông tin xác thực, thiết lập phụ thuộc vào tài khoản, tập dữ liệu do kiểm thử tạo ra,
  bản tải xuống mô hình và đầu ra sổ tay đã chạy vào các commit.
- Chỉ sử dụng tài nguyên Azure được cho phép rõ ràng. Hãy xác định tài khoản,
  gói đăng ký, khu vực và quyền sở hữu tài nguyên trước khi kiểm thử trực tiếp; không
  làm suy yếu xác thực, chính sách hoặc cài đặt tài nguyên dùng chung để kiểm thử thành công.

## Lệnh thiết lập

### Thiết lập kho lưu trữ

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Thiết lập môi trường Python

Cấu hình giảng dạy cục bộ hỗ trợ Python 3.12 và 3.13. CI cũng kiểm tra
mốc CPython 3.13.5 chính xác; đây là mục tiêu tái lập cũ hơn, không phải
khuyến nghị tránh các bản vá bảo mật mới hơn. Không trộn lẫn các hồ sơ phụ thuộc cục bộ và Azure
ML.

Với PowerShell, có thể sử dụng môi trường mà không cần thay đổi chính sách kích hoạt:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Với các shell khác, hãy làm theo hướng dẫn kích hoạt trong `INSTALLATION.md`.
Các lệnh bên dưới giả định môi trường dự kiến đang hoạt động; nếu không, hãy dùng
đường dẫn đầy đủ đến trình thông dịch của môi trường đó. Coi `requirements.in` là đặc tả phụ thuộc trực tiếp và
là hồ sơ đã phân giải. Hãy kiểm thử các thay đổi phụ thuộc `requirements.txt` thay vì thay thế các phiên bản đã ghim bằng các bản cài đặt
không giới hạn. `latest` không giới hạn.

### Thiết lập ứng dụng câu đố

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Sử dụng bản phát hành Node.js đáp ứng trường `engines` của dự án. URL phát triển Vite
thường là `http://localhost:5173`; nếu cổng đang được sử dụng, hãy dùng địa chỉ
do máy chủ in ra.

### Máy chủ tài liệu Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Thiết lập dự án trực quan hóa

Với các dự án trực quan hóa như meaningful-visualizations (bài 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

Bài 13 cố ý sử dụng bản dựng tương thích của Vue cho thành phần đồ thị hiện có.
Hãy giữ nguyên `vue` và `@vue/compat` các phiên bản tương thích với nhau, đồng thời chạy kiểm thử hành vi đồ thị
sau khi thay đổi thành phần hoặc phụ thuộc.

## Quy trình phát triển

### Làm việc với sổ tay Jupyter

1. Khởi chạy Jupyter từ thư mục gốc của kho lưu trữ: `jupyter notebook`
2. Điều hướng đến thư mục bài học mong muốn
3. Mở các tệp `.ipynb` để thực hiện bài tập
4. Tuân theo thư mục làm việc và đường dẫn dữ liệu hỗ trợ được khai báo trong sổ tay
5. Hầu hết sổ tay sử dụng pandas, numpy và matplotlib - hãy đảm bảo đã cài đặt chúng

### Cấu trúc bài học

Mỗi bài học thường bao gồm:

- `README.md` - Nội dung bài học chính với lý thuyết và ví dụ
- `notebook.ipynb` - Bài tập thực hành trên sổ tay Jupyter
- `assignment.ipynb` hoặc `assignment.md` - Bài tập luyện tập
- `solution/` thư mục - Sổ tay lời giải và mã nguồn
- `images/` thư mục - Tài liệu hình ảnh hỗ trợ

### Phát triển ứng dụng câu đố

- Ứng dụng Vue.js 3 với tính năng tải lại nóng của Vite trong quá trình phát triển
- Câu đố được lưu trong `quiz-app/src/assets/translations/`
- Mỗi ngôn ngữ có thư mục bản dịch riêng (en, fr, es, v.v.)
- Số thứ tự câu đố bắt đầu từ 0 và tăng đến 39 (tổng cộng 40 câu đố)

### Thêm bản dịch

- Bản dịch được đặt trong `translations/` thư mục ở thư mục gốc của kho lưu trữ
- Mỗi ngôn ngữ có cấu trúc bài học hoàn chỉnh tương ứng với cấu trúc tiếng Anh
- Cấu hình Co-op Translator được kiểm soát phiên bản nằm trong
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, không phải một quy trình đang hoạt động.
  Xác nhận quy trình dịch thuật của người duy trì trước khi tạo lại nội dung.
- Thay đổi bản dịch là một nhiệm vụ riêng: hãy đọc `AGENTS.md`
  của ngôn ngữ đó và giữ nguyên cấu trúc được tạo. Không đưa chúng vào đợt
  cập nhật chỉ dành cho tiếng Anh.

## Hướng dẫn kiểm thử

### Kiểm thử ứng dụng câu đố

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Kiểm thử sổ tay

- Chạy `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` từ thư mục gốc của kho lưu trữ; thư mục đầu ra phải nằm ngoài bản sao làm việc
- Giữ danh mục tài nguyên tiếng Anh trong `scripts/python-assets.json` trạng thái hiện tại
- Giữ nguyên các TODO dành cho người học có chủ ý và các ngoại lệ giảng dạy được khai báo cụ thể
- Xác minh các tệp dữ liệu có thể truy cập và đầu ra được tạo chính xác
- Kiểm tra hình ảnh trực quan được hiển thị đúng cách
- Chạy `python -m unittest discover -s scripts -p "test_*.py"` cho các ví dụ nhập môn và biện pháp bảo vệ của trình chạy
- Xác thực riêng các quy trình R, bảng tính, trình duyệt và Azure trực tiếp; xem `VALIDATION.md`
- Trình chạy sổ tay cục bộ báo các tài nguyên thuộc hồ sơ riêng là bị chặn thay
  vì thực thi dịch vụ tính phí. Kết quả thành công trong phạm vi cục bộ thông thường không đồng nghĩa với việc
  toàn bộ khóa học đã vượt qua. Chỉ sử dụng `--require-all` khi có đủ tất cả hồ sơ cần thiết
  .

### Kiểm thử bảng tính và cơ sở dữ liệu

Chạy các kiểm thử hồi quy cho tiện ích cơ sở dữ liệu và bảng tính cục bộ từ
thư mục gốc của kho lưu trữ:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Lệnh thứ hai cần LibreOffice Calc và Poppler. Lệnh này tính toán lại
các bản sao sổ làm việc dùng một lần và kết xuất biểu đồ; thiếu công cụ sẽ bị chặn,
không được tính là đã vượt qua. Quy trình tiếng Anh chạy bước kiểm tra này trong một hồ sơ Linux và
giữ lại bằng chứng. Hướng dẫn thao tác trên giao diện Excel là bước kiểm tra riêng.

Việc xác thực Cosmos là tùy chọn và tách biệt với hồ sơ Python cục bộ. Tiện ích này
không cấp phát tài khoản Azure. Trước tiên, hãy xác minh danh tính được chọn và
mục tiêu kiểm thử chuyên dụng, sử dụng quyền truy cập giới hạn tối thiểu và chỉ định rõ
người chịu trách nhiệm dọn dẹp. Không chạy kiểm thử đám mây tính phí hoặc quy trình đăng nhập cổng thông tin từ
các tác vụ pull request thông thường.

Tác vụ SDK ngoại tuyến cài đặt và kiểm tra cả hồ sơ ML lẫn Cosmos, sau đó
chạy kiểm thử hợp đồng và cô lập mà không cần xác thực. Phục vụ ML trực tiếp
sử dụng bộ chuyển đổi chấm điểm của bài học trong môi trường từ xa đã được đánh giá và kiểm soát phiên bản;
hồ sơ SDK cục bộ không phải môi trường chạy phục vụ đó. Ghi lại phản hồi HTTP hợp lệ và
không hợp lệ thực tế trước khi dọn dẹp, không chỉ ghi nhận ngoại lệ phía máy khách.

### Kiểm thử tài liệu

Từ thư mục gốc của kho lưu trữ:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Các bước kiểm tra này sử dụng danh mục tiếng Anh, giữ nguyên các khối bản dịch được tạo
và kiểm tra các mục tiêu cùng neo cục bộ. Kiểm tra Markdown cũng bao gồm tài liệu ở thư mục gốc
`AGENTS.md`. Chúng không chứng minh rằng mọi URL bên ngoài hoặc dịch vụ được lưu trữ đều
khả dụng. Hãy kiểm tra tài liệu hiển thị cho người học sau những thay đổi đáng kể về
bố cục hoặc nội dung.

Sử dụng `npm run test:browser` để kiểm tra trang web thực tế/và luồng câu đố, không chỉ mở một trang
trình duyệt trống. Bài 13 có các kiểm thử trình duyệt đồ thị riêng. Khi thích hợp,
hãy dùng `PUPPETEER_EXECUTABLE_PATH` hoặc
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` để chọn trình duyệt được hỗ trợ đã cài đặt.
Giữ sandbox được bật và chỉ dừng các tiến trình do kiểm thử tạo ra.

### Tự động hóa pull request

`.github/workflows/english-curriculum-validation.yml` là quy trình nghiệm thu chính
xuyên suốt các môi trường chạy. `.github/workflows/curriculum-build-validation.yml`
và `.github/workflows/codeql.yml` cung cấp các bước kiểm tra bản dựng/và bảo mật bổ trợ.
Khi khả thi, hãy mở rộng các tác vụ hiện có thay vì lặp lại những bước kiểm tra tốn kém.

- Đảm bảo các bước kiểm tra pull request thông thường có thể tái lập, không cần đặc quyền và không sử dụng
  thông tin xác thực Azure hoặc việc cấp phát tài nguyên tính phí.
- Ghim các hành động bên thứ ba theo thông lệ hiện có của kho lưu trữ.
  Không thực thi mã pull request bằng `pull_request_target`
  mã thông báo có đặc quyền.
- Tải lên thông tin chẩn đoán lỗi hữu ích nhưng không chứa thông tin xác thực hoặc chi tiết thiết lập riêng tư
  . Môi trường chạy bị bỏ qua hoặc chặn không được tính là đã vượt qua.
- Khi sửa hành vi, hãy bổ sung các kiểm thử hồi quy liên quan trực tiếp. Báo cáo
  chính xác phiên bản đã kiểm thử, môi trường và kết quả lệnh.

### Kiểm tra chất lượng mã

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Hướng dẫn phong cách mã

### Python (Sổ tay Jupyter)

- Tuân theo hướng dẫn phong cách PEP 8 cho mã Python
- Sử dụng tên biến rõ ràng, thể hiện dữ liệu đang được phân tích
- Thêm các ô Markdown giải thích trước các ô mã
- Giữ các ô mã tập trung vào một khái niệm hoặc thao tác duy nhất
- Sử dụng pandas để xử lý dữ liệu, matplotlib để trực quan hóa
- Mẫu import thường dùng:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Tuân theo các mẫu thành phần và thực tiễn tốt nhất hiện có của Vue.js 3
- Cấu hình ESLint trong `quiz-app/eslint.config.js`
- Sử dụng các thành phần Vue dạng tệp đơn (tệp .vue)
- Duy trì kiến trúc dựa trên thành phần
- Chạy `npm run lint` trước khi commit các thay đổi

### Tài liệu Markdown

- Sử dụng hệ thống tiêu đề rõ ràng, có phân cấp (# ## ### v.v.)
- Thêm các khối mã có chỉ định ngôn ngữ
- Thêm văn bản thay thế cho hình ảnh
- Liên kết đến các bài học và tài nguyên liên quan
- Giữ độ dài dòng hợp lý để dễ đọc
- Định nghĩa thuật ngữ kỹ thuật mới, giải thích tầm quan trọng của ví dụ và liên hệ nó
  với khái niệm trước đó. Ưu tiên ngôn ngữ rõ ràng, khích lệ thay vì hứa hẹn
  về độ chính xác hoặc kết quả được đảm bảo.
- Trong hướng dẫn học tập mới, hãy giới thiệu các phần trước danh sách hoặc mã. Phát triển ví dụ mã
  từ nền tảng nhỏ, thêm từng ý tưởng rồi đến một thao tác có thể tái sử dụng; giải thích
  đầu ra và các lỗi thường gặp.
- Giữ các neo tiêu đề hữu ích. Ghi nhãn rõ ràng mã giả và tài liệu lịch sử,
  đồng thời căn chỉnh các hàng trong bảng theo định nghĩa cột.
- Cập nhật `study_guide.md` và `CHANGELOG.md` khi thay đổi ảnh hưởng đến lộ trình học tập
  hoặc trải nghiệm học tập được hỗ trợ.

### Tổ chức tệp

- Nội dung bài học trong các thư mục được đánh số (01-defining-data-science, v.v.)
- Lời giải trong các thư mục con `solution/` riêng
- Bản dịch phản chiếu cấu trúc tiếng Anh trong `translations/` thư mục
- Giữ các tệp dữ liệu trong `data/` hoặc các thư mục dành riêng cho bài học

## Bản dựng và triển khai

### Triển khai ứng dụng câu đố

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Triển khai Azure Static Web Apps

Có thể triển khai quiz-app lên Azure Static Web Apps:

1. Tạo tài nguyên Azure Static Web App
2. Kết nối với kho lưu trữ GitHub
3. Cấu hình thiết lập bản dựng:
   - Vị trí ứng dụng: `quiz-app`
   - Vị trí đầu ra: `dist`
4. Cấu hình riêng quy trình lưu trữ và xác minh liên kết sâu sau khi triển khai

Bản thân các quy trình xác thực không cấu hình dịch vụ lưu trữ production.
Sử dụng `public/staticwebapp.config.json`; `routes.json` không còn được dùng và
không phải cấu hình được hỗ trợ. Tệp `quiz-app/dist` đang được theo dõi hiện có là một
ngoại lệ có chủ ý đối với quy tắc đầu ra được tạo: hãy dựng lại tệp này từ các thay đổi nguồn cuối cùng,
không bao giờ sao chép gói đã băm từ nhánh khác.

### Trang tài liệu

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Kho lưu trữ này không có cấu hình dev container
- Làm theo `INSTALLATION.md` trong môi trường Codespaces hiện có
- Mở kho lưu trữ trong Codespace qua giao diện GitHub
- Cài đặt rõ ràng các phần phụ thuộc Python và JavaScript đã ghim

## Hướng dẫn pull request

### Trước khi gửi

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Định dạng tiêu đề PR

- Sử dụng tiêu đề rõ ràng, mô tả cụ thể
- Định dạng: `[Component] Brief description`
- Ví dụ:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Các bước kiểm tra bắt buộc

- Đảm bảo toàn bộ mã chạy mà không có lỗi
- Xác minh các sổ tay tham khảo và các ô thiết lập bài tập được khai báo có thể chạy;
  giữ nguyên bài tập có chủ ý và các ngoại lệ giảng dạy được khai báo cụ thể
- Xác nhận các ứng dụng Vue.js được dựng thành công
- Kiểm tra các liên kết trong tài liệu
- Kiểm thử ứng dụng câu đố nếu có sửa đổi
- Xác minh các bản dịch được tạo/không liên quan vẫn không thay đổi
- Kiểm tra riêng các bước kiểm tra R, cơ sở dữ liệu, bảng tính, trình duyệt và đám mây có liên quan;
  ghi lại các bước kiểm tra không khả dụng thay vì khẳng định rằng một lần chạy cục bộ thành công
  chứng minh toàn bộ khóa học hoạt động

### Hướng dẫn đóng góp

- Tuân theo phong cách và mẫu mã hiện có
- Thêm chú thích giải thích cho logic phức tạp
- Cập nhật tài liệu liên quan
- Nếu phù hợp, kiểm thử các thay đổi trên nhiều mô-đun bài học khác nhau
- Xem lại tệp CONTRIBUTING.md

## Ghi chú bổ sung

### Các thư viện thường dùng

- **pandas**: Xử lý và phân tích dữ liệu
- **numpy**: Tính toán số
- **matplotlib**: Trực quan hóa dữ liệu và vẽ biểu đồ
- **seaborn**: Trực quan hóa dữ liệu thống kê (một số bài học)
- **scikit-learn**: Học máy (các bài học nâng cao)

### Làm việc với tệp dữ liệu

- Các tệp dữ liệu nằm trong `data/` thư mục hoặc các thư mục riêng của từng bài học
- Hầu hết sổ tay đều mong đợi tệp dữ liệu nằm ở các đường dẫn tương đối
- Tệp CSV là định dạng dữ liệu chính
- Một số bài học sử dụng JSON để minh họa dữ liệu phi quan hệ

### Hỗ trợ đa ngôn ngữ

- Hơn 40 bản dịch ngôn ngữ, với hướng dẫn về Co-op Translator trong kho lưu trữ
- YAML của Co-op Translator là mẫu/tham chiếu trong
  `.github/PULL_REQUEST_TEMPLATE/`; nó không chạy từ thư mục đó
- Các bản dịch trong thư mục `translations/` có mã ngôn ngữ
- Bản dịch câu đố trong thư mục `quiz-app/src/assets/translations/`

### Các tùy chọn môi trường phát triển

1. **Phát triển cục bộ**: Cài đặt Python, Jupyter, Node.js trên máy
2. **GitHub Codespaces**: Môi trường phát triển chạy trên trình duyệt với cấu hình thiết lập khóa học cụ thể
3. **Các vùng chứa tùy chỉnh**: Môi trường do người đóng góp quản lý; không có cấu hình Dev Container được cung cấp
4. **Các nền tảng lưu trữ sổ tay khác**: Các môi trường tùy chọn cần được kiểm tra riêng về phần phụ thuộc và khả năng thực thi

### Hướng dẫn về nội dung bài học

- Mỗi bài học độc lập nhưng xây dựng dựa trên các khái niệm trước đó
- Các câu đố trước bài học kiểm tra kiến thức nền
- Các câu đố sau bài học củng cố kiến thức
- Bài tập mang đến cơ hội thực hành
- Sketchnote cung cấp phần tóm tắt trực quan

### Khắc phục các sự cố thường gặp

**Sự cố với nhân Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Lỗi khi cài đặt npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Lỗi nhập trong sổ tay:**

- Xác minh rằng tất cả thư viện bắt buộc đã được cài đặt
- Sử dụng Python 3.12 hoặc 3.13 cho cấu hình khóa học cục bộ; Azure ML có cấu hình phần phụ thuộc riêng
- Đảm bảo môi trường ảo đã được kích hoạt

**Docsify không tải:**

- Xác minh rằng bạn đang chạy máy chủ từ thư mục gốc của kho lưu trữ
- Kiểm tra xem `index.html` có tồn tại hay không
- Đảm bảo có quyền truy cập mạng phù hợp (cổng 3000)

### Các lưu ý về hiệu năng

- Các tập dữ liệu lớn có thể mất thời gian để tải trong sổ tay
- Việc kết xuất trực quan hóa có thể chậm với các biểu đồ phức tạp
- Máy chủ phát triển Vue.js cho phép tải lại nóng để lặp lại nhanh chóng
- Các bản dựng dành cho môi trường sản xuất được tối ưu hóa và rút gọn

### Lưu ý về bảo mật

- Không đưa dữ liệu nhạy cảm hoặc thông tin xác thực vào kho lưu trữ
- Ưu tiên phương thức xác thực Azure không dùng khóa đã được hướng dẫn. Không đưa
  danh tính tài khoản, thông tin xác thực, nguồn gói riêng tư hoặc chuỗi kết nối
  vào ví dụ, ảnh chụp màn hình, đầu ra sổ tay hoặc báo cáo công khai.
- Các bài học liên quan đến Azure có thể yêu cầu thông tin xác thực tài khoản Azure
- Cập nhật các phần phụ thuộc để nhận bản vá bảo mật

## Đóng góp bản dịch

- Tuân theo quy trình dịch thuật của nhóm duy trì; không kích hoạt hoặc thay đổi
  quy trình tự động hóa dịch thuật trong quá trình cập nhật chỉ dành cho tiếng Anh
- Hoan nghênh các chỉnh sửa thủ công để nâng cao độ chính xác của bản dịch
- Tuân theo cấu trúc thư mục bản dịch hiện có
- Cập nhật liên kết câu đố để thêm tham số ngôn ngữ: `?loc=fr`
- Kiểm tra cách hiển thị của các bài học đã dịch

## Tài nguyên liên quan

- Chương trình học chính: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Trung tâm học viên: https://learn.microsoft.com/training/student-hub/
- Kênh Discord riêng: https://aka.ms/foundry/discord
- Các chương trình học khác của Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Bảo trì dự án

- Cập nhật thường xuyên để nội dung luôn актуально
- Hoan nghênh sự đóng góp của cộng đồng
- Theo dõi sự cố trên GitHub
- Các PR được nhóm duy trì chương trình học xem xét
- Đánh giá và cập nhật nội dung hằng tháng

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->