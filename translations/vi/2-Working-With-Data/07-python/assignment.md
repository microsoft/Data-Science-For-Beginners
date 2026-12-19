# Bài tập về Xử lý dữ liệu bằng Python

Trong bài tập này, chúng ta sẽ yêu cầu bạn phát triển thêm phần mã mà chúng ta đã bắt đầu xây dựng trong các thử thách. Bài tập gồm hai phần:

## Mô hình hóa sự lây lan của COVID-19

 - [ ] Vẽ biểu đồ tỷ lệ tăng số ca bệnh được báo cáo trong bốn ngày của 5–6 quốc gia ở các khoảng thời gian tương ứng; ghi rõ đây là chỉ số thay thế, không phải ước tính Rₜ đã được xác thực
 - [ ] Xem số ca tử vong và hồi phục tương quan như thế nào với số ca nhiễm.
 - [ ] So sánh các đường cong ca bệnh đã dịch chuyển/và tử vong, đồng thời thảo luận về độ trễ và điểm bất thường trong báo cáo. Giải thích vì sao các đường cong tổng hợp không thể xác định thời gian mắc bệnh của một cá nhân.
 - [ ] Tính tỷ lệ mô tả giữa số ca tử vong được báo cáo/và số ca bệnh được báo cáo, có xử lý rõ ràng các giá trị bằng không/và bị thiếu. Giải thích vì sao đây không phải là tỷ lệ tử vong trên số ca nhiễm và việc phát hiện ca bệnh cũng như theo dõi không đầy đủ ảnh hưởng đến tỷ lệ này như thế nào.

## Phân tích các bài báo về COVID-19

- [ ] Tạo ma trận đồng xuất hiện của các loại thuốc khác nhau và xem những thuốc nào thường xuất hiện cùng nhau (tức là được nhắc đến trong cùng một bản tóm tắt). Bạn có thể sửa đổi mã để tạo ma trận đồng xuất hiện của thuốc và chẩn đoán.
- [ ] Trực quan hóa ma trận này bằng biểu đồ nhiệt.
- [ ] Nếu muốn thử thách thêm, hãy trực quan hóa sự đồng xuất hiện của các loại thuốc bằng [biểu đồ dây cung](https://en.wikipedia.org/wiki/Chord_diagram). [Thư viện này](https://pypi.org/project/chord/) có thể giúp bạn vẽ biểu đồ dây cung.
- [ ] Nếu muốn thử thách thêm lần nữa, hãy trích xuất liều lượng của các loại thuốc khác nhau (chẳng hạn như **400mg** trong cụm từ *uống 400mg chloroquine mỗi ngày*) bằng cách sử dụng biểu thức chính quy, rồi tạo dataframe thể hiện các liều lượng khác nhau của từng loại thuốc. **Lưu ý**: hãy xem xét các giá trị số nằm gần tên thuốc trong văn bản.

## Thang đánh giá

Xuất sắc | Đạt yêu cầu | Cần cải thiện
--- | --- | -- |
Hoàn thành bốn nhiệm vụ về chuỗi thời gian và biểu đồ nhiệt đồng xuất hiện của thuốc/; nêu nguồn gốc và hạn chế của dữ liệu đầu vào, đồng thời kiểm tra các bất biến có ý nghĩa | Hoàn thành ít nhất bốn nhiệm vụ cốt lõi với biểu đồ dễ đọc và nêu một số hạn chế | Hoàn thành dưới bốn nhiệm vụ cốt lõi hoặc đưa ra kết luận y khoa/về quan hệ nhân quả không được dữ liệu này hỗ trợ |

Các mục tiêu nâng cao là tùy chọn và không cần thiết để đạt điểm tối đa. Hãy sử dụng các bản tóm tắt tổng hợp mặc định hoặc một bản phát hành CORD-19 thực tế được xác định rõ; không bao giờ trình bày kết quả tổng hợp như phát hiện y sinh.

## Các kiểm tra tham chiếu

Đối với thuốc/đồng xuất hiện của thuốc, hãy tạo ma trận hiện diện nhị phân `present = df[medications].gt(0).to_numpy(dtype=int)` và tính `present.T @ present`. Kết quả có kích thước 11 × 11, đối xứng, không âm và các phần tử trên đường chéo bằng số bản tóm tắt có nhắc đến từng loại thuốc. Các lần nhắc lặp lại trong cùng một bản tóm tắt chỉ được tính một lần.

Đối với COVID, mỗi quốc gia/tổng hợp theo ngày phải bằng tổng các hàng của từng tỉnh. Hãy để thiếu các khoảng thời gian có tỷ lệ tăng trưởng nếu mẫu số bằng không hoặc số liệu điều chỉnh giảm là số âm. Nêu ngày của ảnh chụp dữ liệu thực tế và phân biệt số liệu lịch sử được báo cáo với tình hình hiện tại. Giải thích tốt về độ bất định quan trọng hơn một đường cong trông mượt mà.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->