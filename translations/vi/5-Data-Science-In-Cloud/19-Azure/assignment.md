# Một thử nghiệm Azure ML SDK v2 có thể tái lập

## Hướng dẫn

Sử dụng dữ liệu về suy tim của bài học hoặc đề xuất một bộ dữ liệu dạng bảng khác đã được cấp phép
để phân loại, có nhãn mục tiêu và thời điểm dự đoán rõ ràng. Không sử dụng
hồ sơ bệnh nhân riêng tư. Chuẩn bị từ điển dữ liệu, nguồn/cấp phép/checksum,
tập huấn luyện/tập kiểm tra và lý do loại trừ rò rỉ dữ liệu.

Chạy các bài kiểm tra tải trọng/lược đồ cục bộ và tạo một tác vụ AutoML SDK v2 với
phiên bản dữ liệu, chỉ số xác thực và giới hạn thời gian/tính toán được chỉ định rõ ràng.
Giải thích cách bạn sẽ so sánh với một mô hình cơ sở đơn giản. Không dùng tập kiểm tra cuối cùng
để lựa chọn mô hình.

Chỉ khi có không gian làm việc được phê duyệt, quyền, hạn ngạch và ngân sách, hãy chạy huấn luyện và
đăng ký mô hình được chọn. Ghi lại mã băm của nguồn/và phân tách, phiên bản dữ liệu, ID tác vụ
cha và con, phiên bản môi trường đã phân giải, chỉ số và phiên bản mô hình.
Triển khai HTTPS được quản lý là tùy chọn và cần phê duyệt ngân sách riêng, kiểm tra
yêu cầu/và phản hồi hợp lệ cùng bằng chứng dọn dẹp có phạm vi giới hạn. Giải thích các hạn chế của mô hình;
không tuyên bố đây là hệ thống dự đoán lâm sàng hoặc nhãn được đảm bảo.

Nếu không có quyền truy cập, hãy nộp bằng chứng cục bộ và đánh dấu từng bước trực tiếp là **bị chặn**.
Bài nộp ngoại tuyến trung thực vẫn có thể đáp ứng tiêu chí chấm điểm học tập; đó không phải là
chấp thuận trên đám mây. Hãy so sánh bài làm của bạn với [bài tham khảo](solution/notebook.ipynb).

## Thang đánh giá

| Tiêu chí | Xuất sắc | Đạt yêu cầu | Cần cải thiện |
| --- | --- | --- | --- |
| Thiết kế/đánh giá dữ liệu | Nêu giấy phép và checksum; giải thích cơ sở cho các đặc trưng, thời điểm dự đoán, cách phân tách, chỉ số và mô hình cơ sở. | Xác định nhãn mục tiêu và cách phân tách, đồng thời nêu một số hạn chế. | Làm rò rỉ nhãn mục tiêu/thông tin tương lai hoặc thiếu nguồn gốc dữ liệu. |
| Khả năng tái lập/SDK | Dùng SDK v2, phiên bản được chỉ định rõ và vượt qua các bước kiểm tra lược đồ/API ngoại tuyến; ghi lại dòng dõi trực tiếp hoặc nêu rõ các bước bị chặn. | Tạo tác vụ hợp lệ và ghi lại hầu hết đầu vào. | Dùng API lỗi thời hoặc tuyên bố các bước chưa thực thi đã thành công. |
| Diễn giải | Giải thích độ bất định, mất cân bằng lớp và cách sử dụng tập giữ lại mà không đảm bảo kết quả. | Báo cáo kết quả kèm một hạn chế. | Xem các chỉ số xếp hạng là bằng chứng về giá trị lâm sàng hoặc quan hệ nhân quả. |
| Vận hành/chi phí | Dùng huấn luyện không tốn phí, giới hạn tìm kiếm, tùy chọn cung cấp dịch vụ và biên nhận dọn dẹp có phạm vi giới hạn (hoặc kế hoạch dọn dẹp rõ ràng cho các bước chưa thực hiện). | Mô tả việc tính toán và dọn dẹp nhưng bỏ sót chi phí còn lại. | Không tính đến tài nguyên tính phí còn tồn tại hoặc đề xuất xóa trên diện rộng. |

## Tìm hiểu thêm (không bắt buộc)

Khóa học của Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
cung cấp một lộ trình riêng để xây dựng ứng dụng. Trong một bài đọc không chấm điểm,
hãy so sánh các câu hỏi đánh giá của khóa học với các chỉ số của tác vụ phân loại này và
tập kiểm tra giữ lại. Không thay thế quy trình Azure ML SDK v2 hoặc triển khai
thêm tài nguyên cho phần so sánh này.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->