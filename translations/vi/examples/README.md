# Ví dụ khoa học dữ liệu dành cho người mới bắt đầu

Chào mừng bạn đến với thư mục ví dụ! Bộ sưu tập các ví dụ đơn giản, có chú thích rõ ràng này được thiết kế để giúp bạn bắt đầu với khoa học dữ liệu, ngay cả khi bạn hoàn toàn là người mới.

## 📚 Bạn sẽ tìm thấy gì ở đây

Mỗi ví dụ độc lập và bao gồm:

- **Chú thích rõ ràng** giải thích từng bước
- **Mã đơn giản, dễ đọc** minh họa từng khái niệm một
- **Bối cảnh thực tế** giúp bạn hiểu khi nào và vì sao nên sử dụng các kỹ thuật này
- **Kết quả dự kiến** để bạn biết cần xem điều gì

## 🚀 Bắt đầu

### Điều kiện tiên quyết

Trước khi chạy các ví dụ này, hãy đảm bảo bạn có:

- Môi trường theo [Hướng dẫn cài đặt](../INSTALLATION.md): CPython 3.13.5 là phiên bản nền tảng có thể tái lập để giảng dạy; Python 3.12 và các bản vá 3.13 vẫn được duy trì cũng được hỗ trợ. Hãy đọc lưu ý về bảo mật trong hướng dẫn trước khi chọn bản vá cũ có phiên bản chính xác này.
- Hiểu biết cơ bản về cách chạy tập lệnh Python

### Cài đặt các thư viện cần thiết

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Chạy các ví dụ

Các tập lệnh tìm bộ dữ liệu đi kèm dựa trên vị trí tệp của chúng, vì vậy chúng hoạt động cả khi chạy từ thư mục gốc của kho lưu trữ lẫn từ `examples`. Ví dụ:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Ví dụ 05 tạm dừng sau khi giới thiệu các câu hỏi. Hãy dùng `--no-pause` để chạy mà không cần giám sát. Ví dụ 04 và 05 lần lượt tạo bốn biểu đồ mật ong và hai biểu đồ chim; nếu không có `--output-dir`, hình ảnh sẽ được lưu vào thư mục hiện tại. Đừng đưa các biểu đồ đã tạo vào kho lưu trữ. Trên máy không có giao diện đồ họa, hãy đặt `MPLBACKEND=Agg` trong shell trước khi chạy.

Các kết quả cần kiểm tra: ví dụ 01 báo cáo giá trị trung bình là **87.60** và điểm cao nhất của Diana là **95**; ví dụ 02 tải **443 hàng và 13 cột**; ví dụ 03 xác định **ND** với **33.120.000 pound** vào năm 2012. Ví dụ 05 xác định thiên nga trắng là loài chim nặng nhất và đại bàng đầu trắng là loài có sải cánh lớn nhất trong bộ dữ liệu đi kèm. Đây là kết quả từ dữ liệu lịch sử, không phải ước tính hiện tại về số lượng quần thể hay sản lượng.

Chạy `python -m unittest discover -s scripts -p "test_examples.py"` từ thư mục gốc của kho lưu trữ để kiểm tra các tập lệnh, thư mục làm việc, đầu ra được chuyển hướng và các tệp PNG đã tạo.

## 📖 Tổng quan về các ví dụ

### 1. Hello World - Phong cách khoa học dữ liệu

**Tệp:** `01_hello_world_data_science.py`

Chương trình khoa học dữ liệu đầu tiên của bạn! Tìm hiểu cách:

- Tải một bộ dữ liệu đơn giản
- Hiển thị thông tin cơ bản về dữ liệu của bạn
- In kết quả khoa học dữ liệu đầu tiên

Hoàn hảo cho người mới bắt đầu hoàn toàn, muốn tận mắt chứng kiến chương trình khoa học dữ liệu đầu tiên của mình hoạt động.

---

### 2. Tải và khám phá dữ liệu

**Tệp:** `02_loading_data.py`

Tìm hiểu những kiến thức nền tảng về làm việc với dữ liệu:

- Đọc dữ liệu từ tệp CSV
- Xem vài hàng đầu tiên trong bộ dữ liệu
- Lấy thống kê cơ bản về dữ liệu
- Hiểu các kiểu dữ liệu

Đây thường là bước đầu tiên trong bất kỳ dự án khoa học dữ liệu nào!

---

### 3. Phân tích dữ liệu đơn giản

**Tệp:** `03_simple_analysis.py`

Thực hiện phân tích dữ liệu đầu tiên của bạn:

- Tính các thống kê cơ bản (trung bình cộng, trung vị, yếu vị)
- Tìm giá trị lớn nhất và nhỏ nhất
- Đếm số lần xuất hiện của các giá trị
- Lọc dữ liệu theo điều kiện

Tìm hiểu cách trả lời những câu hỏi đơn giản về dữ liệu của bạn.

---

### 4. Kiến thức cơ bản về trực quan hóa dữ liệu

**Tệp:** `04_basic_visualization.py`

Tạo các hình ảnh trực quan đầu tiên:

- Tạo biểu đồ cột đơn giản
- Tạo biểu đồ đường
- Tạo biểu đồ tròn
- Lưu hình ảnh trực quan dưới dạng tệp ảnh

Học cách truyền đạt phát hiện của bạn bằng hình ảnh!

---

### 5. Làm việc với dữ liệu thực tế

**Tệp:** `05_real_world_example.py`

Kết hợp tất cả với một ví dụ hoàn chỉnh:

- Tải dữ liệu thực tế từ kho lưu trữ
- Kiểm tra dữ liệu bị thiếu và giải thích các lựa chọn làm sạch phù hợp
- Thực hiện phân tích
- Tạo hình ảnh trực quan có ý nghĩa
- Rút ra kết luận

Ví dụ này hướng dẫn bạn quy trình làm việc hoàn chỉnh từ đầu đến cuối.

---

## 🎯 Cách sử dụng các ví dụ này

1. **Bắt đầu từ đầu**: Các ví dụ được đánh số theo thứ tự độ khó. Hãy bắt đầu với `01_hello_world_data_science.py` rồi lần lượt thực hiện các ví dụ tiếp theo.

2. **Đọc phần chú thích**: Mỗi tệp có chú thích chi tiết giải thích mã thực hiện điều gì và vì sao. Hãy đọc kỹ!

3. **Thử nghiệm**: Hãy thử sửa đổi mã. Điều gì xảy ra nếu bạn thay đổi một giá trị? Cứ làm hỏng rồi sửa lại — đó là cách bạn học!

4. **Chạy mã**: Chạy từng ví dụ và quan sát kết quả. So sánh với điều bạn mong đợi.

5. **Phát triển thêm**: Khi đã hiểu một ví dụ, hãy thử mở rộng ví dụ đó bằng ý tưởng của riêng bạn.

## 💡 Mẹo dành cho người mới bắt đầu

- **Đừng vội**: Dành thời gian tìm hiểu từng ví dụ trước khi chuyển sang ví dụ tiếp theo
- **Tự gõ mã**: Đừng chỉ sao chép và dán. Tự gõ giúp bạn học và ghi nhớ
- **Tra cứu những khái niệm chưa quen thuộc**: Nếu gặp điều gì chưa hiểu, hãy tìm kiếm trên mạng hoặc trong các bài học chính
- **Đặt câu hỏi**: Tham gia [kênh Discord dành riêng](https://aka.ms/foundry/discord) nếu bạn cần trợ giúp
- **Luyện tập thường xuyên**: Cố gắng viết mã một chút mỗi ngày thay vì học những buổi dài mỗi tuần một lần

## 🔗 Các bước tiếp theo

Sau khi hoàn thành các ví dụ này, bạn đã sẵn sàng để:

- Học các bài trong chương trình học chính
- Thử làm các bài tập trong từng thư mục bài học
- Khám phá các sổ tay Jupyter để tìm hiểu chuyên sâu hơn
- Tạo các dự án khoa học dữ liệu của riêng bạn

## 📚 Tài nguyên bổ sung

- [Chương trình học chính](../README.md) - Khóa học đầy đủ gồm 20 bài
- [Dành cho giáo viên](../for-teachers.md) - Cách sử dụng chương trình học này trong lớp học
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Tài nguyên học tập trực tuyến miễn phí
- [Tài liệu Python](https://docs.python.org/3/) - Tài liệu tham khảo chính thức về Python

## 🤝 Đóng góp

Bạn phát hiện lỗi hoặc có ý tưởng cho ví dụ mới? Chúng tôi luôn hoan nghênh đóng góp! Vui lòng xem [Hướng dẫn đóng góp](../CONTRIBUTING.md).

---

**Chúc bạn học vui! 🎉**

Hãy nhớ: Mọi chuyên gia đều từng là người mới bắt đầu. Hãy tiến từng bước một và đừng ngại mắc lỗi — lỗi sai là một phần của quá trình học tập!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->