# Nghiên cứu nhỏ về bệnh tiểu đường

Trong bài tập này, chúng ta sẽ làm việc với một tập dữ liệu nhỏ về bệnh nhân tiểu đường lấy từ [đây](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | TUỔI | GIỚI TÍNH | BMI | HUYẾT ÁP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Hướng dẫn

* Mở [sổ tay bài tập](assignment.ipynb) trong môi trường Jupyter Notebook
* Hoàn thành tất cả các nhiệm vụ được liệt kê trong sổ tay, cụ thể là:
   * [ ] Tính giá trị trung bình và phương sai của tất cả các biến
   * [ ] Vẽ biểu đồ hộp cho BMI, BP và Y theo nhóm SEX được ghi nhận; không suy luận về bản dạng giới từ mã này
   * [ ] Phân phối của các biến Age, Sex, BMI và Y như thế nào?
   * [ ] Kiểm tra mối tương quan giữa các biến khác nhau và mức độ tiến triển của bệnh (Y)
   * [ ] Dùng kiểm định Welch hai phía để so sánh giá trị trung bình của Y giữa hai nhóm SEX được ghi nhận; báo cáo thống kê kiểm định, giá trị p và các hạn chế

Chạy từ thư mục bài học này bằng môi trường Python gốc. Tập dữ liệu đi kèm có **442 hàng và 11 cột**. Y là thước đo định lượng về mức độ tiến triển của bệnh sau một năm. SEX là biến phân loại dù được mã hóa bằng số, vì vậy giá trị trung bình số học của nó không có ý nghĩa như một đại lượng vật lý. S5 là logarit của triglyceride huyết thanh và S6 là lượng đường trong máu.

## Kết quả tham chiếu

Sổ tay [lời giải](solution/assignment.ipynb) chạy từ `solution` BMI và S5 có tương quan dương lớn nhất với Y trong số các đặc trưng. Kiểm định Welch cho kết quả xấp xỉ `p = 0.3674`: với ngưỡng 0,05 được xác định trước, đây là bằng chứng chưa đủ để kết luận giá trị trung bình Y khác nhau, chứ không chứng minh rằng các giá trị trung bình bằng nhau hoặc cho thấy có quan hệ nhân quả. Chỉ riêng biểu đồ histogram không chứng minh được một họ phân phối. Bài tập quan sát mang tính lịch sử này không phải là lời khuyên y tế.
   
## Thang đánh giá

Xuất sắc | Đạt yêu cầu | Cần cải thiện
--- | --- | -- |
Tất cả nhiệm vụ bắt buộc đều được hoàn thành, minh họa bằng đồ thị và giải thích | Hầu hết các nhiệm vụ đã hoàn thành; phần giải thích hoặc nhận xét rút ra từ biểu đồ và/hoặc các giá trị thu được còn thiếu | Chỉ hoàn thành các nhiệm vụ cơ bản như tính giá trị trung bình,/phương sai và vẽ các biểu đồ cơ bản; không đưa ra kết luận nào từ dữ liệu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->