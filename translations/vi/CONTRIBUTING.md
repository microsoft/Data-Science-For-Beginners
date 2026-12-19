# Đóng góp cho Data Science for Beginners

Cảm ơn bạn đã quan tâm đến chương trình học Data Science for Beginners! Chúng tôi hoan nghênh sự đóng góp của cộng đồng.

## Mục lục

- [Quy tắc ứng xử](#code-of-conduct)
- [Tôi có thể đóng góp như thế nào?](#how-can-i-contribute)
- [Bắt đầu](#getting-started)
- [Hướng dẫn đóng góp](#contribution-guidelines)
- [Quy trình tạo pull request](#pull-request-process)
- [Hướng dẫn về phong cách](#style-guidelines)
- [Thỏa thuận cấp phép cho người đóng góp](#contributor-license-agreement)

## Quy tắc ứng xử

Dự án này đã áp dụng [Quy tắc ứng xử dành cho mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/).
Để biết thêm thông tin, hãy xem [Câu hỏi thường gặp về Quy tắc ứng xử](https://opensource.microsoft.com/codeofconduct/faq/)
hoặc liên hệ [opencode@microsoft.com](mailto:opencode@microsoft.com) nếu bạn có thêm câu hỏi hoặc nhận xét.

## Tôi có thể đóng góp như thế nào?

### Báo cáo lỗi

Đối với câu hỏi về khóa học hoặc thiết lập, hãy hỏi trong
[kênh Discord chuyên dụng](https://aka.ms/foundry/discord).
Đối với lỗi có thể tái hiện trong bài học hoặc ví dụ mẫu, hãy kiểm tra các
[vấn đề](https://github.com/microsoft/Data-Science-For-Beginners/issues) hiện có để tránh trùng lặp.
Nếu không chắc vấn đề đó có phải là lỗi hay không, hãy hỏi trên Discord và chia sẻ những gì bạn đã thử.
Khi tạo báo cáo lỗi, hãy cung cấp càng nhiều chi tiết càng tốt:

- **Dùng tiêu đề rõ ràng và mô tả cụ thể**
- **Mô tả chính xác các bước để tái hiện vấn đề**
- **Cung cấp các ví dụ cụ thể** (đoạn mã, ảnh chụp màn hình)
- **Mô tả hành vi bạn quan sát được và điều bạn mong đợi**
- **Cung cấp thông tin chi tiết về môi trường của bạn** (Hệ điều hành, phiên bản Python, trình duyệt)

Không đưa thông tin đăng nhập hoặc dữ liệu riêng tư vào báo cáo hay ảnh chụp màn hình. Hãy báo cáo các lỗ hổng bảo mật bị nghi ngờ
một cách riêng tư như mô tả trong [SECURITY.md](SECURITY.md).

### Đề xuất cải tiến

Chúng tôi hoan nghênh các đề xuất cải tiến! Khi đề xuất cải tiến:

- **Dùng tiêu đề rõ ràng và mô tả cụ thể**
- **Mô tả chi tiết cải tiến được đề xuất**
- **Giải thích vì sao cải tiến này hữu ích**
- **Liệt kê các tính năng tương tự trong dự án khác, nếu có**

### Đóng góp cho tài liệu

Chúng tôi luôn trân trọng những cải tiến cho tài liệu:

- **Sửa lỗi chính tả và ngữ pháp**
- **Diễn giải rõ ràng hơn**
- **Bổ sung tài liệu còn thiếu**
- **Cập nhật thông tin lỗi thời**
- **Bổ sung ví dụ hoặc trường hợp sử dụng**

### Đóng góp mã nguồn

Chúng tôi hoan nghênh các đóng góp mã nguồn, bao gồm:

- **Bài học hoặc bài tập mới**
- **Sửa lỗi**
- **Cải tiến các notebook hiện có**
- **Bộ dữ liệu hoặc ví dụ mới**
- **Cải tiến ứng dụng câu đố**

## Bắt đầu

### Điều kiện tiên quyết

Trước khi đóng góp, hãy đảm bảo bạn có:

1. Tài khoản GitHub
2. Git đã được cài đặt trên hệ thống
3. Python 3.12 hoặc 3.13 và `requirements.txt` môi trường gốc dành cho các bài học Python chạy cục bộ
4. Node.js và npm (để đóng góp cho ứng dụng câu đố)
5. Hiểu biết về cấu trúc chương trình học

Xem [INSTALLATION.md](INSTALLATION.md) để biết hướng dẫn thiết lập chi tiết.

### Tạo bản fork và sao chép kho lưu trữ

1. **Fork kho lưu trữ** trên GitHub
2. **Sao chép bản fork của bạn** về máy:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Thêm remote upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Tạo nhánh

Tạo nhánh mới cho phần việc của bạn:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Quy ước đặt tên nhánh:

- `feature/` - Tính năng hoặc bài học mới
- `fix/` - Sửa lỗi
- `docs/` - Thay đổi tài liệu
- `refactor/` - Tái cấu trúc mã

## Hướng dẫn đóng góp

### Đối với nội dung bài học

Khi đóng góp bài học hoặc chỉnh sửa bài học hiện có:

1. **Tuân theo cấu trúc hiện có**:
   - README.md với nội dung bài học
   - Notebook Jupyter có bài tập
   - Bài tập (nếu có)
   - Liên kết đến bài kiểm tra trước và sau khóa học

2. **Bao gồm các thành phần sau**:
   - Mục tiêu học tập rõ ràng
   - Giải thích từng bước
   - Ví dụ mã có chú thích
   - Bài tập thực hành
   - Liên kết đến tài nguyên bổ sung

3. **Đảm bảo khả năng tiếp cận**:
   - Dùng ngôn ngữ rõ ràng, đơn giản
   - Thêm văn bản thay thế cho hình ảnh
   - Thêm chú thích cho mã
   - Cân nhắc các phong cách học tập khác nhau

### Đối với Jupyter Notebook

1. **Xóa toàn bộ kết quả đầu ra** trước khi commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Bao gồm các ô Markdown** có phần giải thích

3. **Dùng định dạng nhất quán**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Kiểm thử notebook** đầy đủ trước khi gửi

### Đối với mã Python

Tuân theo [PEP 8](https://www.python.org/dev/peps/pep-0008/) về hướng dẫn phong cách:

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Đối với đóng góp cho ứng dụng câu đố

Khi chỉnh sửa ứng dụng câu đố:

1. **Kiểm thử trên máy cục bộ**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Chạy trình kiểm tra mã**:
   ```bash
   npm run lint
   ```

3. **Đảm bảo quá trình build thành công**:
   ```bash
   npm run build
   ```

4. **Tuân theo hướng dẫn phong cách Vue.js** và các quy ước hiện có

### Đối với bản dịch

Khi thêm hoặc cập nhật bản dịch:

1. Tuân theo cấu trúc trong `translations/` thư mục
2. Dùng mã ngôn ngữ làm tên thư mục (ví dụ: `fr` cho tiếng Pháp)
3. Duy trì cấu trúc tệp giống với phiên bản tiếng Anh
4. Cập nhật liên kết câu đố để bao gồm tham số ngôn ngữ: `?loc=fr`
5. Kiểm tra tất cả liên kết và định dạng

## Quy trình tạo pull request

### Trước khi gửi

1. **Cập nhật nhánh của bạn** với các thay đổi mới nhất:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Kiểm thử các thay đổi**:
   - Chạy tất cả notebook đã chỉnh sửa
   - Kiểm thử ứng dụng câu đố nếu có chỉnh sửa
   - Xác minh tất cả liên kết đều hoạt động
   - Kiểm tra lỗi chính tả và ngữ pháp

3. **Commit các thay đổi**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Viết thông điệp commit rõ ràng:
   - Dùng thì hiện tại ("Add feature" thay vì "Added feature")
   - Dùng thể mệnh lệnh ("Move cursor to..." thay vì "Moves cursor to...")
   - Giới hạn dòng đầu tiên ở 72 ký tự
   - Tham chiếu các vấn đề và pull request khi phù hợp

4. **Đẩy lên bản fork của bạn**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Tạo pull request

1. Truy cập [kho lưu trữ](https://github.com/microsoft/Data-Science-For-Beginners)
2. Nhấp vào "Pull requests" → "New pull request"
3. Nhấp vào "compare across forks"
4. Chọn bản fork và nhánh của bạn
5. Nhấp vào "Create pull request"

### Định dạng tiêu đề PR

Dùng tiêu đề rõ ràng, mô tả cụ thể theo định dạng sau:

```text
[Component] Brief description
```

Ví dụ:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Mô tả PR

Bao gồm những nội dung sau trong mô tả PR:

- **Nội dung**: Bạn đã thực hiện những thay đổi nào?
- **Lý do**: Vì sao cần những thay đổi này?
- **Cách thực hiện**: Bạn đã triển khai các thay đổi như thế nào?
- **Kiểm thử**: Bạn đã kiểm thử các thay đổi như thế nào?
- **Ảnh chụp màn hình**: Đính kèm ảnh chụp màn hình cho các thay đổi về giao diện
- **Vấn đề liên quan**: Liên kết đến các vấn đề liên quan (ví dụ: "Sửa #123")

### Quy trình đánh giá

1. **Các bước kiểm tra tự động** sẽ chạy trên PR của bạn
2. **Người duy trì sẽ xem xét** đóng góp của bạn
3. **Xử lý phản hồi** bằng cách tạo thêm commit
4. Sau khi được phê duyệt, một **người duy trì sẽ gộp** PR của bạn

### Sau khi PR được gộp

1. Xóa nhánh của bạn:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Cập nhật bản fork của bạn:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Hướng dẫn về phong cách

### Markdown

- Dùng cấp tiêu đề nhất quán
- Chèn dòng trống giữa các phần
- Dùng khối mã có chỉ định ngôn ngữ:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Thêm văn bản thay thế cho hình ảnh: `![Alt text](image.png)`
- Giữ độ dài dòng ở mức hợp lý (khoảng 80-100 ký tự)

### Python

- Tuân theo hướng dẫn phong cách PEP 8
- Dùng tên biến có ý nghĩa
- Thêm docstring cho các hàm
- Bổ sung gợi ý kiểu khi phù hợp:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Tuân theo các quy ước về component Vue.js 3 hiện có
- Dùng cấu hình ESLint được cung cấp
- Viết các component theo mô-đun, có thể tái sử dụng
- Thêm chú thích cho logic phức tạp

### Tổ chức tệp

- Đặt các tệp liên quan cạnh nhau
- Dùng tên tệp mô tả rõ nội dung
- Tuân theo cấu trúc thư mục hiện có
- Không commit các tệp không cần thiết (.DS_Store, .pyc, node_modules, v.v.)

## Thỏa thuận cấp phép cho người đóng góp

Dự án này hoan nghênh các đóng góp và đề xuất. Hầu hết các đóng góp đều yêu cầu bạn
đồng ý với Thỏa thuận cấp phép cho người đóng góp (CLA) xác nhận rằng bạn có quyền
và thực sự cấp cho chúng tôi các quyền sử dụng đóng góp của bạn. Để biết chi tiết, hãy truy cập
https://cla.microsoft.com.

Khi bạn gửi pull request, bot CLA sẽ tự động xác định liệu bạn có cần
cung cấp CLA hay không và thêm thông tin phù hợp vào PR (ví dụ: nhãn, bình luận). Chỉ cần làm theo
hướng dẫn do bot cung cấp. Bạn chỉ cần thực hiện việc này một lần cho tất cả các kho lưu trữ sử dụng CLA của chúng tôi.

## Câu hỏi?

Để được trợ giúp về khóa học hoặc thiết lập, hãy hỏi trong
[kênh Discord chuyên dụng](https://aka.ms/foundry/discord).
Xem [SUPPORT.md](SUPPORT.md) để biết hướng dẫn thiết lập và
hướng dẫn báo cáo lỗi có thể tái hiện hoặc yêu cầu tính năng.

## Cảm ơn bạn!

Những đóng góp của bạn giúp chương trình học này tốt hơn cho mọi người. Cảm ơn bạn đã dành thời gian đóng góp!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->