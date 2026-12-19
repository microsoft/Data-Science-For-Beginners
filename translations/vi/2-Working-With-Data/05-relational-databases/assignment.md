# Hiển thị dữ liệu sân bay

Bạn được cung cấp một [cơ sở dữ liệu](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) được xây dựng trên [SQLite](https://sqlite.org/index.html) chứa thông tin về các sân bay. Lược đồ được hiển thị bên dưới. Bạn sẽ sử dụng [tiện ích mở rộng SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) trong [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) để hiển thị thông tin về sân bay của các thành phố khác nhau.

## Hướng dẫn

Để bắt đầu bài tập, bạn cần thực hiện một vài bước. Bạn sẽ cần cài đặt một số công cụ và tải xuống cơ sở dữ liệu mẫu.

### Thiết lập hệ thống

Bạn có thể sử dụng Visual Studio Code và tiện ích mở rộng SQLite để thao tác với cơ sở dữ liệu.

1. Truy cập [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) và làm theo hướng dẫn để cài đặt Visual Studio Code
1. Cài đặt tiện ích mở rộng [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) theo hướng dẫn trên trang Marketplace

### Tải xuống và mở cơ sở dữ liệu

Tiếp theo, bạn sẽ tải xuống và mở cơ sở dữ liệu.

1. Tải xuống [tệp cơ sở dữ liệu từ GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) và lưu vào một thư mục
1. Mở Visual Studio Code
1. Mở cơ sở dữ liệu trong tiện ích mở rộng SQLite bằng cách chọn **Ctl-Shift-P** (hoặc **Cmd-Shift-P** trên máy Mac) rồi nhập `SQLite: Open database`
1. Chọn **Choose database from file** và mở tệp **airports.db** mà bạn đã tải xuống trước đó
1. Sau khi mở cơ sở dữ liệu (bạn sẽ không thấy màn hình thay đổi), hãy tạo cửa sổ truy vấn mới bằng cách chọn **Ctl-Shift-P** (hoặc **Cmd-Shift-P** trên máy Mac) rồi nhập `SQLite: New query`

Sau khi mở, bạn có thể dùng cửa sổ truy vấn mới để chạy các câu lệnh SQL trên cơ sở dữ liệu. Bạn có thể dùng lệnh **Ctl-Shift-Q** (hoặc **Cmd-Shift-Q** trên máy Mac) để chạy truy vấn trên cơ sở dữ liệu.

> [!NOTE] 
> Để biết thêm thông tin về tiện ích mở rộng SQLite, bạn có thể tham khảo [tài liệu](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Lược đồ cơ sở dữ liệu

Lược đồ cơ sở dữ liệu là thiết kế và cấu trúc bảng. Cơ sở dữ liệu **airports** có hai bảng, `cities`, chứa danh sách các thành phố ở Vương quốc Anh và Ireland, và `airports`, chứa danh sách tất cả sân bay. Vì một số thành phố có thể có nhiều sân bay, hai bảng được tạo để lưu trữ thông tin. Trong bài tập này, bạn sẽ dùng phép nối để hiển thị thông tin về các thành phố khác nhau.

| Thành phố           |
| ---------------- |
| id (PK, số nguyên) |
| city (văn bản)      |
| country (văn bản)   |

| Sân bay                         |
| -------------------------------- |
| id (PK, số nguyên)                 |
| name (văn bản)                      |
| code (văn bản)                      |
| city_id (FK tham chiếu đến id trong **Cities**) |

## Bài tập

Tạo các truy vấn để trả về những thông tin sau:

1. tất cả tên thành phố trong bảng `Cities` bảng
1. tất cả thành phố ở Ireland trong bảng `Cities` bảng
1. tất cả tên sân bay cùng với thành phố và quốc gia tương ứng
1. tất cả sân bay ở London, Vương quốc Anh

## Tiêu chí đánh giá

| Xuất sắc | Đạt yêu cầu | Cần cải thiện |
| --------- | -------- | ----------------- |
| Bốn truy vấn chỉ đọc có thể thực thi, trả về các cột được yêu cầu và các hàng chính xác; giải thích các sân bay không khớp | Có ít nhất ba truy vấn hoạt động, nhưng cần làm rõ phép nối hoặc cách diễn giải | Có ít hơn ba truy vấn chính xác hoặc phép nối không có khóa khớp |

## Truy vấn tham khảo và kiểm tra

Kho lưu trữ đã bao gồm `airports.db`; không cần tải xuống sau khi sao chép kho lưu trữ. Một trình soạn thảo hỗ trợ SQLite hoặc thư viện chuẩn của Python `sqlite3` có thể truy vấn cơ sở dữ liệu cục bộ. Đừng chỉnh sửa cơ sở dữ liệu để làm cho số lượng khớp nhau.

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

Với phiên bản đi kèm, dự kiến có **170**, **16**, **180** và **6** hàng tương ứng. Có 181 sân bay, nhưng một sân bay không có thành phố tương ứng; phép nối trong sẽ loại trừ sân bay đó. Tìm sân bay này bằng một phép nối `LEFT JOIN` và `WHERE cities.id IS NULL`. Phép nối cũng có thể làm tăng số hàng khi các khóa không duy nhất, vì vậy hãy luôn kiểm tra các khóa thay vì cho rằng số lượng hàng trong các bảng bằng nhau.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->