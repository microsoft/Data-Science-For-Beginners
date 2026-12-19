# Khoa học dữ liệu trên đám mây

![hình ảnh đám mây](../../../translated_images/vi/cloud-picture.f5526de3c6c6387b.webp)

> Ảnh của [Jelleke Vanooteghem](https://unsplash.com/@ilumire) trên [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Khi dữ liệu hoặc khối lượng công việc huấn luyện vượt quá khả năng của máy tính xách tay, tài nguyên đám mây có thể giúp ích.
Ba bài học này giới thiệu về đám mây, sau đó tìm hiểu về phân loại dữ liệu dạng bảng cổ điển
bằng Azure Machine Learning Studio và Python SDK v2 được hỗ trợ
v2 (`azure-ai-ml`). Bộ dữ liệu suy tim lịch sử ghi lại **tử vong trong
thời gian theo dõi ở bệnh nhân suy tim**, không phải nhồi máu cơ tim hay sự khởi phát của
suy tim. Đây là ví dụ phục vụ mục đích giáo dục, không phải công cụ hỗ trợ quyết định lâm sàng.

Cả hai hướng đều dùng chung một hợp đồng dữ liệu/lược đồ và tùy chọn triển khai HTTPS được quản lý.
Việc chuẩn bị cục bộ và kiểm tra đối tượng SDK không cần tài khoản Azure. Việc huấn luyện trực tiếp
và triển khai đòi hỏi phải có không gian làm việc, quyền, hạn mức và ngân sách được
phê duyệt rõ ràng; các bước này vẫn **chưa** được kiểm chứng bằng các bước kiểm tra ngoại tuyến.

![lược đồ dự án](../../../translated_images/vi/project-schema.420e56d495624541.webp)

## Chủ đề

1. [Tại sao nên dùng đám mây cho khoa học dữ liệu?](17-Introduction/README.md)
2. [Khoa học dữ liệu trên đám mây: cách "ít mã/không mã" ](18-Low-Code/README.md)
3. [Khoa học dữ liệu trên đám mây: cách dùng "Azure ML SDK" ](19-Azure/README.md)

## Tìm hiểu thêm (không bắt buộc)

Khóa học của Microsoft [AI tạo sinh cho người mới bắt đầu](https://github.com/microsoft/generative-ai-for-beginners)
tìm hiểu cách xây dựng các ứng dụng AI tạo sinh. Đây là một lộ trình học tập riêng biệt, không bắt buộc
và không thay thế lộ trình đó, cũng không phải điều kiện tiên quyết cho nội dung học máy dạng bảng cổ điển của mô-đun này
bằng Azure Machine Learning Studio và SDK v2.

## Lời cảm ơn

Các bài học này được viết với ☁️ và 💕 bởi [Maud Levy](https://twitter.com/maudstweets) và [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Các ví dụ về đám mây sử dụng [Bộ dữ liệu hồ sơ lâm sàng về suy tim của UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
được cấp phép theo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Bài học 19 nêu rõ tệp nguồn chính xác và mã kiểm tra được cả hai bài học về đám mây sử dụng.
Bộ dữ liệu này cũng có một bản sao trên [Kaggle do Larxel chia sẻ](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
đừng âm thầm thay thế dữ liệu trong bản nguồn đã được kiểm tra bằng dữ liệu từ bản sao.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->