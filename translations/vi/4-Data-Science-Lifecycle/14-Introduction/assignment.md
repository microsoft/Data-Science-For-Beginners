# Đánh giá một tập dữ liệu

Một khách hàng đã liên hệ với nhóm của bạn để nhờ tìm hiểu thói quen chi tiêu theo mùa của khách đi taxi ở Thành phố New York.

Họ muốn biết: **Hành khách đi taxi vàng ở Thành phố New York boa cho tài xế nhiều hơn vào mùa đông hay mùa hè?**

Nhóm của bạn đang ở giai đoạn [Thu thập](README.md#capturing) của Vòng đời Khoa học Dữ liệu và bạn phụ trách xử lý tập dữ liệu. Bạn được cung cấp một sổ tay và [dữ liệu](../../../../data/taxi.csv) để khám phá.

Trong thư mục này có một [sổ tay](notebook.ipynb) dùng Python để tải dữ liệu chuyến đi taxi vàng từ [Ủy ban Taxi và Xe Limousine NYC](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Bạn cũng có thể mở tệp dữ liệu taxi bằng trình soạn thảo văn bản hoặc phần mềm bảng tính như Excel.

## Hướng dẫn

- Đánh giá xem dữ liệu trong tập dữ liệu này có thể giúp trả lời câu hỏi hay không.
- Khám phá [danh mục NYC Open Data](https://data.cityofnewyork.us/browse). Xác định một tập dữ liệu bổ sung có khả năng giúp trả lời câu hỏi của khách hàng.
- Viết ba câu hỏi bạn sẽ hỏi khách hàng để làm rõ vấn đề.

Tham khảo [từ điển dữ liệu](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) và [hướng dẫn sử dụng](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) để biết thêm thông tin.

## Bảng tiêu chí đánh giá

| Tiêu chí | Xuất sắc | Đạt yêu cầu | Cần cải thiện |
| --- | --- | --- | --- |
| Mức độ phù hợp của dữ liệu | Kiểm tra ngày tháng, đơn vị, giá trị bị thiếu và mẫu gồm 200 dòng; phân biệt mẫu này với toàn bộ các chuyến đi ở NYC. Giải thích rằng tiền boa được ghi nhận không bao gồm tiền boa trả bằng tiền mặt. | Kiểm tra ngày tháng và các cột liên quan; nêu ít nhất một hạn chế. | Cho rằng mẫu đại diện cho tất cả các chuyến đi mà không kiểm tra. |
| Bằng chứng bổ sung | Dẫn nguồn một tập dữ liệu bổ sung và giải thích các khóa dùng để kết hợp, phạm vi dữ liệu và cách dữ liệu đó giúp trả lời câu hỏi. | Xác định một tập dữ liệu phù hợp và mục đích sử dụng của nó. | Không đưa ra nguồn hoặc không nêu mối liên hệ với câu hỏi. |
| Câu hỏi dành cho các bên liên quan | Đặt ba câu hỏi riêng biệt về ý nghĩa của “nhiều hơn” ((số tiền hoặc tỷ lệ phần trăm)), dân số/giai đoạn thời gian và quyết định dự kiến. | Đặt ba câu hỏi phù hợp nhưng có phần trùng lặp. | Đặt ít hơn ba câu hỏi phù hợp. |
| Kết luận | Giải thích liệu có cần thêm bằng chứng hay không mà không khẳng định tác động nhân quả theo mùa. | Đưa ra kết luận kèm một hạn chế. | Khẳng định mùa nào có tiền boa cao hơn mà không có căn cứ. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->