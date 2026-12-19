# Bài kiểm tra

Đây là các bài kiểm tra trước và sau bài giảng trong chương trình khoa học dữ liệu tại https://aka.ms/datascience-beginners

## Thêm bộ bài kiểm tra đã dịch

Thêm bản dịch câu đố bằng cách tạo các cấu trúc câu đố tương ứng trong các `src/assets/translations` thư mục. Các câu đố chuẩn nằm trong `src/assets/translations/en`. Các câu đố được chia thành nhiều nhóm. Hãy đảm bảo số thứ tự khớp với phần câu đố tương ứng. Chương trình học này có tổng cộng 40 câu đố, số đếm bắt đầu từ 0.

Sau khi chỉnh sửa các bản dịch, hãy chỉnh sửa tệp index.js trong thư mục bản dịch để nhập tất cả các tệp theo quy ước trong `en`.

Chỉnh sửa `index.js` tệp trong `src/assets/translations` để nhập các tệp đã dịch mới.

Sau đó, chỉnh sửa danh sách thả xuống trong `App.vue` của ứng dụng này để thêm ngôn ngữ của bạn. Đảm bảo viết tắt đã bản địa hóa khớp với tên thư mục cho ngôn ngữ của bạn.

Cuối cùng, chỉnh sửa tất cả liên kết bài kiểm tra trong các bài học đã dịch, nếu có, để thêm mã bản địa hóa này dưới dạng tham số truy vấn: ví dụ như `?loc=fr`.



## Thiết lập dự án

Sử dụng Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), hoặc 26+ và npm.
Các kiểm tra phân phối dùng chung đã được chạy bằng Node.js 22.24.0.
Chạy các lệnh này từ `quiz-app`:

```sh
npm ci
```

### Biên dịch và tự động tải lại khi phát triển

```sh
npm run serve
```

Mở địa chỉ do Vite cung cấp, thường là `http://localhost:5173`.

### Biên dịch và rút gọn để đưa vào môi trường sản xuất

```sh
npm run build
```

### Kiểm tra lỗi các tệp

```sh
npm run lint
```

Để tự động sửa lỗi, hãy chạy `npm run lint -- --fix`.

### Chạy kiểm thử hồi quy

```sh
npm test
npm audit
```

Các bài kiểm thử xác thực đủ 40 ID bài trắc nghiệm tiếng Anh và đáp án, cũng như mọi câu hỏi về
trả lời sai/thử lại/hành vi khi hoàn tất, khôi phục khi ID không hợp lệ, lựa chọn ngôn ngữ,
Câu hỏi được chuyển tiếp dựa trên dữ liệu của từng bài trắc nghiệm, chứ không theo số lượng câu hỏi được mã hóa cố định.
Khi hoàn tất, các nút trả lời sẽ bị ẩn.

### Tùy chỉnh cấu hình

Ứng dụng sử dụng Vue 3, Vue Router 4, vue-i18n 11 và Vite. Xem
[tài liệu tham khảo về cấu hình Vite](https://vite.dev/config/). Vue CLI và Babel
không còn cần thiết. Dữ liệu bài kiểm tra vẫn nằm trong `src/assets/translations`; nội dung được hiển thị
dưới dạng văn bản thuần, không được biên dịch thành mẫu thông điệp vue-i18n.

Cơ sở công khai mặc định là `/`. Khi triển khai dưới đường dẫn con, hãy chạy
`npm run build -- --base=/quizzes/` (hoặc `npm run serve -- --base=/quizzes/`
để phát triển cục bộ). Lịch sử bộ định tuyến và URL tài nguyên sử dụng cùng cơ sở đó.
Cấu hình máy chủ để phục vụ `index.html` cho các tuyến lịch sử như `/quiz/0`;
khi triển khai dưới đường dẫn con, hãy giới hạn cấu hình dự phòng đó trong đường dẫn con.
`public/staticwebapp.config.json` cung cấp cấu hình dự phòng lịch sử cho bản triển khai gốc trên Azure Static
Web Apps; các tài nguyên không nằm trong quy tắc này, vì vậy tệp bị thiếu sẽ trả về 404.
Với triển khai dưới đường dẫn con, hãy đổi cấu hình dự phòng của máy chủ thành `/quizzes/index.html`.
Cấu hình `routes.json` đã lỗi thời và không được sử dụng.
Triển khai `dist`, chứ không phải thư mục mã nguồn. Các tệp được theo dõi `dist` được tạo lại
với `npm run build`; hãy xây dựng lại sau khi thay đổi các phần phụ thuộc hoặc mã nguồn.

`?loc=en`, `?loc=es`, và bản dịch một phần hiện có `?loc=fr` vẫn được
hỗ trợ. Các tham số locale không xác định hoặc lặp lại sẽ chuyển về tiếng Anh.
Các liên kết Trang chủ và bài kiểm tra giữ nguyên locale đã chọn.
ID bài kiểm tra không hợp lệ sẽ hiển thị liên kết để khôi phục thay vì thẻ bài kiểm tra trống.

Từ thư mục gốc của kho lưu trữ, `npm run test:browser` tạo các bản sao production biệt lập
dành cho `/` và `/quizzes/`, kiểm thử việc tải trực tiếp và tải lại trong Chromium, sau đó
kiểm tra thanh bên Docsify và hình ảnh cục bộ. Nó xóa các bản sao bản dựng của mình và
dừng máy chủ cục bộ ngay cả khi xảy ra lỗi; nó không bao giờ thay thế các mục được theo dõi `dist` tệp.
Phần Docsify yêu cầu quyền truy cập vào các tài nguyên CDN được ghim trong `index.html`.

Lời cảm ơn: Xin cảm ơn phiên bản gốc của ứng dụng bài kiểm tra này: https://github.com/arpan45/simple-quiz-vue

## Triển khai lên Azure

Việc triển khai trên Azure là tùy chọn; chương trình học và các bài kiểm tra cục bộ không yêu cầu một
tài nguyên đám mây trả phí. Trước tiên, hãy xem xét gói đã chọn, quyền và chi phí.

Làm theo hướng dẫn hiện tại [hướng dẫn bắt đầu nhanh Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
để kết nối với kho lưu trữ mà bạn kiểm soát. Sử dụng các cài đặt bản dựng sau cho ứng dụng này:

| Cài đặt | Giá trị |
| --- | --- |
| Vị trí ứng dụng | `quiz-app` |
| Vị trí API | Để trống; ứng dụng trắc nghiệm này không có API |
| Vị trí đầu ra | `dist` |
| Lệnh dựng | `npm run build` |

Hãy xem lại quy trình làm việc được tạo cho bản triển khai của bạn thay vì sao chép một
mẫu quy trình làm việc cũ. Hãy lưu thông tin xác thực triển khai trong secrets của GitHub Actions, tuyệt đối không
trong các tệp mã nguồn hoặc đầu ra sổ ghi chép. Hãy sử dụng phiên bản Node.js được hỗ trợ như mô tả
ở trên và cài đặt các phần phụ thuộc bằng `npm ci`.

Bản dựng sao chép `public/staticwebapp.config.json` vào `dist`. Xem tài liệu hiện tại về
[tham khảo cấu hình](https://learn.microsoft.com/azure/static-web-apps/configuration)
để biết về phương án dự phòng điều hướng và triển khai trên đường dẫn con. Sau khi triển khai, hãy mở và
tải lại một URL bài trắc nghiệm trực tiếp như `/quiz/0?loc=en`; xác nhận rằng các URL tài nguyên bị thiếu
trả về 404 thay vì trang HTML đầu vào.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->