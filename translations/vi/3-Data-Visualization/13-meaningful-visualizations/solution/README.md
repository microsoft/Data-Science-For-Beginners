# Dự án trực quan hóa dữ liệu Dangerous Liaisons

Sử dụng bản phát hành Node.js được hỗ trợ theo hồ sơ áp dụng trên toàn kho lưu trữ trong [INSTALLATION.md](../../../INSTALLATION.md), đồng thời đáp ứng yêu cầu engine của ứng dụng này. npm được đóng gói cùng Node.js. Chạy các lệnh sau từ `solution` thư mục này.

## Thiết lập dự án

```shell
npm ci
```

### Biên dịch và tự động tải lại khi phát triển

```shell
npm run serve
```

### Biên dịch và thu nhỏ để đưa vào môi trường sản xuất

```shell
npm run build
```

### Kiểm tra mã bằng ESLint

```shell
npm run lint
```

### Tùy chỉnh cấu hình

Xem [tài liệu tham khảo cấu hình Vite](https://vite.dev/config/).
Máy chủ phát triển chỉ lắng nghe trên localhost. Các tệp sản xuất được ghi vào `dist`.
Bản dựng tương thích của Vue giúp thành phần `vue-d3-network` của bài học tiếp tục hoạt động
mà không cần giữ lại chuỗi phụ thuộc Vue CLI đã lỗi thời.

### Xác thực đồ thị

Chạy `npm test` tại đây để kiểm tra danh tính trên cả hai tập dữ liệu (176 chữ cái và 15 ký tự, bao gồm chữ cái 1) và từ chối các tên không xác định. Phần `createLinks()` trong mã khung vẫn là một bài tập. Bộ điều hợp D3 sao chép các nút và liên kết vào trạng thái mô phỏng không phản ứng để các cập nhật tọa độ của D3 không liên tục kích hoạt các trình theo dõi đầu vào của Vue; lệnh gọi lại tick làm mới đồ thị được kết xuất và khi gỡ thành phần, mô phỏng sẽ dừng.

Để kiểm tra trên trình duyệt, hãy chuẩn bị Playwright Chromium bằng quy trình cài đặt trình duyệt đã được phê duyệt. Bạn có thể trỏ `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` đến một tệp thực thi Chromium hiện có thay vì tải xuống. Từ thư mục gốc của kho lưu trữ, hãy build cả hai ứng dụng bên ngoài các thư mục đầu ra của mã nguồn, sau đó chạy:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Bài kiểm thử khởi chạy một máy chủ chỉ lắng nghe trên loopback, chặn các yêu cầu từ trình duyệt ra bên ngoài, kiểm tra các nút/liên kết, hoạt ảnh, thay đổi kích thước và quá trình dọn dẹp, lưu ảnh chụp màn hình vào thư mục `3-Data-Visualization/artifacts`, rồi đóng trình duyệt và máy chủ. Hãy cài đặt các phần phụ thuộc trong cả hai thư mục ứng dụng trước khi xây dựng; Playwright chỉ là phần phụ thuộc phát triển của solution.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->