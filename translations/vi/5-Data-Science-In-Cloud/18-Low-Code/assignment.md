# Lập kế hoạch và đánh giá một thử nghiệm phân loại low-code

## Hướng dẫn

Sử dụng tập dữ liệu của bài học hoặc đề xuất một tập dữ liệu dạng bảng được cấp phép và không chứa dữ liệu riêng tư.
Mô tả mục tiêu, thời điểm dự đoán, nguồn/và giấy phép, các kiểu cột cũng như
rủi ro rò rỉ dữ liệu. Chuẩn bị dữ liệu huấn luyện và dữ liệu kiểm tra cuối cùng riêng biệt, đồng thời giải thích lý do chọn
chỉ số đánh giá và mô hình cơ sở đơn giản.

Cấu hình (hoặc, nếu không có quyền truy cập, hãy ghi lại) một tác vụ AutoML có giới hạn trong Azure ML Studio:
dữ liệu được quản lý phiên bản, số nút huấn luyện tối thiểu là/không, tối đa một nút huấn luyện, một thử nghiệm đồng thời và
giới hạn rõ ràng về thời gian/và số lần thử. Việc thực thi trực tiếp cần có workspace, vai trò, hạn ngạch và ngân sách được phê duyệt. Ghi lại ID tác vụ và chỉ số thực tế của dữ liệu, mô hình và môi trường
chỉ/mô hình/môi trường/và ID tác vụ nếu
bạn đã chạy tác vụ; nếu không, hãy đánh dấu các bước đó là **bị chặn**.

Triển khai HTTPS được quản lý là tùy chọn và có ngân sách riêng. Nếu thực hiện,
hãy kiểm tra hình dạng phản hồi của yêu cầu đã xác thực/và cách xử lý đầu vào không đúng định dạng, đánh giá
tập dữ liệu giữ lại cuối cùng mà không tinh chỉnh lại, đồng thời xác minh việc dọn dẹp trong phạm vi được cấp. Giải thích vì sao
mô hình không phải là công cụ lâm sàng. Không khẳng định một thuật toán hoặc nhãn cụ thể nào được
đảm bảo.

## Thang đánh giá

| Tiêu chí | Xuất sắc | Đạt yêu cầu | Cần cải thiện |
| --- | --- | --- | --- |
| Hợp đồng dữ liệu | Trích dẫn giấy phép/và nguồn, kiểm tra lược đồ và phiên bản, giải thích thời điểm dự đoán và các trường hợp rò rỉ dữ liệu bị loại trừ. | Xác định mục tiêu và kiểm tra hầu hết các cột. | Thiếu thông tin nguồn gốc hoặc có/rò rỉ mục tiêu từ dữ liệu tương lai. |
| Thử nghiệm | Thiết lập có giới hạn và có thể tái lập; giải thích hợp lý việc xác thực,/tập dữ liệu giữ lại và mô hình cơ sở; ghi lại bằng chứng thực thi trực tiếp hoặc các yếu tố cản trở rõ ràng. | Mô tả các thiết lập cốt lõi nhưng bỏ sót một số giới hạn hoặc bằng chứng. | Sử dụng thiết lập mặc định không kiểm soát hoặc bịa đặt việc thực thi thành công. |
| Diễn giải | Giải thích chỉ số, sự mất cân bằng, độ bất định và các cách giải thích không mang tính nhân quả. | Báo cáo kết quả kèm một hạn chế. | Coi mô hình đứng đầu bảng xếp hạng là bằng chứng cho thấy an toàn trong thực tế. |
| Vận hành | Việc triển khai dịch vụ tùy chọn được cấp phép; ghi lại việc dọn dẹp trong phạm vi được cấp và chi phí còn lại, hoặc trung thực nêu kế hoạch nhưng chưa thực hiện. | Có đề cập việc dọn dẹp nhưng bỏ sót một số tài nguyên. | Không tính đến các tài nguyên đang chạy hoặc đề xuất xóa trên diện rộng. |

## Tìm hiểu thêm (tùy chọn)

Đọc tài liệu của Microsoft về [AI tạo sinh cho người mới bắt đầu](https://github.com/microsoft/generative-ai-for-beginners)
để so sánh việc tạo nội dung với việc dự đoán một mục tiêu phân loại dạng bảng.
Chủ đề riêng này không được chấm điểm ở đây và không yêu cầu triển khai thêm;
hãy tập trung bài tập này vào Azure ML Studio cổ điển.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->