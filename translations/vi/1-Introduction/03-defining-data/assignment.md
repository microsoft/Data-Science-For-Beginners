# Phân loại tập dữ liệu

## Hướng dẫn

Hãy làm theo các câu hỏi gợi ý trong bài tập này để xác định và phân loại dữ liệu theo từng loại sau:

**Loại cấu trúc**: Có cấu trúc, bán cấu trúc hoặc phi cấu trúc

**Loại giá trị**: Định tính hoặc định lượng 

**Loại nguồn**: Sơ cấp hoặc thứ cấp

Nêu rõ bạn đang xét từ góc nhìn của ai và phân loại những trường nào. Với mỗi lựa chọn, hãy đưa ra lý do trong một câu; các trường hỗn hợp và những phương án thay thế có cơ sở đều được chấp nhận. Chỉ riêng phần mở rộng tệp không quyết định được câu trả lời.

1. Một công ty đã được mua lại và hiện có công ty mẹ. Các nhà khoa học dữ liệu nhận được bảng tính gồm số điện thoại khách hàng từ công ty mẹ. 

Loại cấu trúc:

Loại giá trị: 

Loại nguồn: 

---

2. Một đồng hồ thông minh đã thu thập dữ liệu nhịp tim của người đeo, và dữ liệu thô ở định dạng JSON.

Loại cấu trúc:

Loại giá trị: 

Loại nguồn: 

---

3. Một cuộc khảo sát tại nơi làm việc về tinh thần của nhân viên, được lưu trong tệp CSV. 

Loại cấu trúc:

Loại giá trị: 

Loại nguồn: 

---

4. Các nhà vật lý thiên văn đang truy cập cơ sở dữ liệu về các thiên hà do một tàu thăm dò không gian thu thập. Dữ liệu có chứa số lượng hành tinh trong mỗi thiên hà.

Loại cấu trúc:

Loại giá trị: 

Loại nguồn: 

---

5. Một ứng dụng tài chính cá nhân sử dụng API để kết nối với các tài khoản tài chính của người dùng nhằm tính tài sản ròng của họ. Người dùng có thể xem tất cả giao dịch ở định dạng hàng và cột, trông giống như một bảng tính.

Loại cấu trúc:

Loại giá trị: 

Loại nguồn: 

## Thang đánh giá

Xuất sắc | Đạt yêu cầu | Cần cải thiện
--- | --- | -- |
Phân loại cả năm tình huống, giải thích loại trường dữ liệu và góc nhìn của người nghiên cứu, đồng thời nêu lý do cho những điểm còn mơ hồ | Đưa ra các phân loại có cơ sở và lý do cho ít nhất ba tình huống | Đưa ra các nhãn không có căn cứ hoặc đề cập đến ít hơn ba tình huống |

## Lập luận tham khảo

1. **Số điện thoại khách hàng**: Bảng tính có cấu trúc; mã định danh định tính; là dữ liệu thứ cấp đối với các nhà phân tích tiếp nhận. Không có ý nghĩa khi thực hiện phép tính số học trên số điện thoại.
2. **Số liệu từ đồng hồ**: JSON bán cấu trúc (hoặc có cấu trúc nếu áp dụng một lược đồ cố định); nhịp tim định lượng cùng dấu thời gian; là dữ liệu sơ cấp đối với người đeo khi thu thập số liệu cho nghiên cứu này, và là dữ liệu thứ cấp đối với nhà nghiên cứu sử dụng lại chúng.
3. **Khảo sát về tinh thần**: CSV có cấu trúc; các mức xếp hạng là danh mục có thứ bậc, còn câu trả lời tự do là định tính. Việc chấm điểm cần có phương pháp phân tích hợp lý, thay vì mặc định rằng khoảng cách giữa các mức là bằng nhau. Là dữ liệu sơ cấp đối với nhóm thực hiện khảo sát; là dữ liệu thứ cấp khi được sử dụng lại.
4. **Cơ sở dữ liệu thiên hà**: Bảng có cấu trúc; số lượng là dữ liệu định lượng, cùng với mã định danh thiên hà mang tính phân loại; là dữ liệu sơ cấp đối với nghiên cứu của sứ mệnh thu thập dữ liệu, và là dữ liệu thứ cấp đối với các nhà phân tích khác. Việc các phép đo có thực sự hỗ trợ những số lượng hành tinh đã nêu hay không là một vấn đề riêng về chất lượng dữ liệu.
5. **Ứng dụng tài chính**: Bảng giao dịch có cấu trúc, gồm số tiền định lượng, mã định danh tài khoản định tính và ngày tháng mang tính thời gian. Thông thường, đây là dữ liệu thứ cấp cho phân tích của ứng dụng vì ngân hàng là bên thu thập giao dịch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->