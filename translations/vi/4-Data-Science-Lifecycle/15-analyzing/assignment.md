# Tìm hiểu để tìm câu trả lời

Đây là phần tiếp nối của [bài tập](../14-Introduction/assignment.md), trong đó chúng ta đã xem qua bộ dữ liệu. Giờ đây, chúng ta sẽ tìm hiểu dữ liệu sâu hơn.

Một lần nữa, câu hỏi khách hàng muốn biết là: **Hành khách taxi màu vàng ở Thành phố New York có boa cho tài xế nhiều hơn vào mùa đông hay mùa hè?**

Nhóm của bạn đang ở giai đoạn [Phân tích](README.md) trong Vòng đời Khoa học Dữ liệu, chịu trách nhiệm phân tích khám phá dữ liệu trên bộ dữ liệu. Bạn đã được cung cấp một notebook và bộ dữ liệu gồm 200 chuyến taxi vào tháng 1 và tháng 7 năm 2019.

## Hướng dẫn

Trong thư mục này có một [notebook](assignment.ipynb) và dữ liệu từ [Ủy ban Taxi & Limousine](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Hãy tham khảo [từ điển của bộ dữ liệu](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) và [hướng dẫn sử dụng](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) để biết thêm thông tin về dữ liệu.


Hãy sử dụng một số kỹ thuật trong bài học này để tự phân tích khám phá dữ liệu (EDA) trong notebook (nếu muốn, bạn có thể thêm ô) và trả lời các câu hỏi sau:

- Những yếu tố nào khác trong dữ liệu có thể ảnh hưởng đến số tiền boa?
- Những cột nào có lẽ không cần thiết để trả lời câu hỏi của khách hàng?
- Dựa trên những gì đã cung cấp cho đến nay, dữ liệu có vẻ đưa ra bằng chứng nào về hành vi boa theo mùa không?


## Tiêu chí đánh giá

| Tiêu chí | Xuất sắc | Đạt yêu cầu | Cần cải thiện |
| --- | --- | --- | --- |
| Phân tích có thể tái lập | Notebook chạy được từ thư mục này; kiểm tra 200 hàng, ngày tháng, giá trị thiếu và đơn vị, đồng thời ghi lại mọi bước lọc dữ liệu. | Mã chạy được và có các thống kê tóm tắt cơ bản. | Không thể tái lập kết quả hoặc không giải thích các bước lọc dữ liệu. |
| So sánh | So sánh tháng 1 và tháng 7 bằng các thống kê tóm tắt và biểu đồ có nhãn; phân biệt số tiền boa với tỷ lệ boa và xử lý rõ ràng các chuyến có giá cước bằng không. | Đưa ra so sánh có nhãn bằng một thống kê tóm tắt phù hợp. | So sánh các đại lượng không tương thích hoặc không làm rõ đơn vị. |
| Sai lệch và yếu tố gây nhiễu | Thảo luận về hình thức thanh toán (tiền boa bằng tiền mặt không được ghi nhận), giá cước/độ dài chuyến đi và mẫu nhỏ, không đại diện. | Giải thích ít nhất một yếu tố gây nhiễu hoặc hạn chế lấy mẫu có liên quan. | Coi mối tương quan là bằng chứng cho thấy mùa gây ra việc boa. |
| Câu trả lời | Trả lời cả ba câu hỏi bằng bằng chứng và nêu rõ mức độ không chắc chắn; chấp nhận câu trả lời “không đủ bằng chứng”. | Trả lời các câu hỏi với một số bằng chứng. | Ép buộc đưa ra kết luận mùa đông/hoặc mùa hè mà không có căn cứ. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->