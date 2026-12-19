# Đánh giá dữ liệu từ biểu mẫu

Một khách hàng đã thử nghiệm [một biểu mẫu nhỏ](../../../../2-Working-With-Data/08-data-preparation/index.html) để thu thập một số dữ liệu cơ bản về tập khách hàng của họ. Họ đã mang những phát hiện đến cho bạn để xác thực dữ liệu đã thu thập. Bạn có thể mở `index.html` trang trong trình duyệt để xem biểu mẫu.

Bạn được cung cấp một [tập dữ liệu gồm các bản ghi CSV](../../../../data/form.csv) chứa các mục nhập từ biểu mẫu cũng như một số hình ảnh trực quan cơ bản. Khách hàng cho biết một số hình ảnh trực quan trông không chính xác nhưng họ không chắc cách khắc phục. Bạn có thể khám phá tập dữ liệu trong [sổ tay bài tập](assignment.ipynb).

## Hướng dẫn

Hãy dùng các kỹ thuật trong bài học này để đưa ra đề xuất về biểu mẫu nhằm thu thập thông tin chính xác và nhất quán. 

## Tiêu chí đánh giá

Xuất sắc | Đạt yêu cầu | Cần cải thiện
--- | --- | -- |
Xác định các bang không nhất quán,/các tháng và vấn đề xác thực biểu mẫu, đề xuất những cách khắc phục dễ tiếp cận, giữ nguyên các giá trị thô và giải thích các mục bị thiếu hoặc/mơ hồ | Tìm ra ít nhất hai vấn đề và đề xuất cách khắc phục hợp lý, nhưng thiếu bằng chứng hoặc không xử lý sự mơ hồ | Coi mỗi cách viết khác nhau là một danh mục mới hoặc âm thầm xóa các/giá trị phỏng đoán |

## Phương pháp tham khảo

HTML là một **mẫu được cố ý tạo lỗi**, không phải biểu mẫu để triển khai trong môi trường thực tế. Chạy sổ tay bài tập từ thư mục này bằng môi trường Python gốc; sổ tay tải 10 hàng và 3 cột từ `data/form.csv`.

Kiểm tra các giá trị duy nhất `state` và `birth_month` trước khi làm sạch. Ánh xạ các chữ viết tắt đã xác minh và tên bang đầy đủ về một giá trị chuẩn duy nhất, chuẩn hóa khoảng trắng/và chữ hoa/thường, đồng thời xác thực tháng bằng một danh sách đã biết. Giữ nguyên các cột thô, đánh dấu các giá trị chưa được giải quyết và so sánh số lượng trước/và sau khi đếm; tổng số lượng của các danh mục cộng với các mục bị thiếu vẫn phải tính đủ cả mười hàng. Đừng tự bịa bang hoặc tháng sinh của một người.

Đề xuất nhãn trường rõ ràng, định dạng minh bạch, các điều khiển chọn phù hợp, khả năng truy cập bằng bàn phím và thông báo lỗi hữu ích. Việc xác thực trong trình duyệt giúp phản hồi tốt hơn nhưng trong một ứng dụng thực tế, cần lặp lại bước này trên máy chủ. Chỉ thu thập thông tin cần thiết cho một mục đích đã nêu. Nộp bản ánh xạ, các biểu đồ đã chỉnh sửa và ba đề xuất có lý do xác đáng về biểu mẫu; không nộp dữ liệu khách hàng thực.

## Tham khảo thử thách trong sổ tay chính

Với mục TODO cuối cùng riêng biệt trong `notebook.ipynb`, hàng 13 nên giữ lại `customer_id=13` và `purchase_amount=150.00`chuẩn hóa tên thành `Diana Prince`ánh xạ `U.S.A.` thành `USA`và đánh dấu tuổi 250 là bị thiếu trong khi chờ làm rõ. Thêm mục đó bằng `pd.concat` và đánh dấu cả hai bản ghi khớp tên đã chuẩn hóa để xem xét; đừng loại bỏ giao dịch mua mới hoặc cho rằng hai bản ghi là của cùng một người. Câu trả lời đầy đủ giải thích từng phép biến đổi và giữ lại cả 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->