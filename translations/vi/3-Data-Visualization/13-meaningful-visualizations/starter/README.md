# Dự án trực quan hóa dữ liệu Dangerous Liaisons

Sử dụng phiên bản Node.js được hỗ trợ theo hồ sơ chung của kho lưu trữ trong [INSTALLATION.md](../../../INSTALLATION.md), đồng thời đáp ứng yêu cầu engine của ứng dụng này. npm được đi kèm với Node.js. Chạy các lệnh sau từ `starter` thư mục này.

## Thiết lập dự án

```shell
npm ci
```

### Biên dịch và tự động tải lại khi phát triển

```shell
npm run serve
```

### Biên dịch và thu nhỏ để phát hành

```shell
npm run build
```

### Kiểm tra mã bằng ESLint

```shell
npm run lint
```

### Tùy chỉnh cấu hình

Xem [tài liệu tham khảo về cấu hình Vite](https://vite.dev/config/).
Máy chủ phát triển chỉ lắng nghe trên localhost. Các tệp phát hành được ghi vào `dist`.
Bản dựng tương thích của Vue giúp thành phần `vue-d3-network` trong bài học tiếp tục hoạt động
mà không cần giữ lại chuỗi phụ thuộc Vue CLI đã lỗi thời.

`createLinks()` in `src/components/Nodes.vue` được cố ý để chưa hoàn thiện: bản khởi đầu hiển thị 15 nút ký tự tách biệt cho đến khi bạn triển khai nó. Hãy làm theo [thuật toán bảo toàn danh tính của bài học](../README.md); giải pháp tham khảo có 176 liên kết. Xem [hướng dẫn xác thực giải pháp](../solution/README.md#validate-the-graph) để kiểm tra tập dữ liệu và trình duyệt dùng chung cho cả hai ứng dụng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->