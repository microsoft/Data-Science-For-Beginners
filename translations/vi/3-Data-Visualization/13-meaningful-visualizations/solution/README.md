# Dự án trực quan hóa dữ liệu Dangerous Liaisons

Để bắt đầu, hãy cài đặt npm và Node.js **20.19+ hoặc 22.12+**. Cài đặt các phần phụ thuộc (`npm ci`), sau đó chạy dự án trên máy cục bộ (`npm run serve`).

## Thiết lập dự án
```
npm ci
```

### Biên dịch và tự động tải lại khi phát triển
```
npm run serve
```

### Biên dịch và thu nhỏ để đưa vào môi trường sản xuất
```
npm run build
```

### Kiểm tra mã bằng ESLint
```
npm run lint
```

### Tùy chỉnh cấu hình
Xem [tài liệu tham khảo cấu hình Vite](https://vite.dev/config/).
Máy chủ phát triển chỉ lắng nghe trên localhost. Các tệp sản xuất được ghi vào `dist`.
Bản dựng tương thích của Vue giúp thành phần `vue-d3-network` của bài học tiếp tục hoạt động
mà không cần giữ lại chuỗi phụ thuộc Vue CLI đã lỗi thời.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->