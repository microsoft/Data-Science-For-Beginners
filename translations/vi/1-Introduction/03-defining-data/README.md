# Định nghĩa Dữ liệu

|![ Sketchnote bởi [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Định nghĩa Dữ liệu - _Sketchnote bởi [@nitya](https://twitter.com/nitya)_ |

Dữ liệu bao gồm các sự kiện, quan sát và phép đo được dùng để tìm hiểu các câu hỏi và hỗ trợ đưa ra quyết định sáng suốt. Một **điểm dữ liệu** là một quan sát hoặc giá trị đơn lẻ trong một **tập dữ liệu**, , một tập hợp dữ liệu có liên quan. Các tập dữ liệu có định dạng và cấu trúc khác nhau tùy theo nguồn và mục đích sử dụng. Ví dụ, thu nhập hằng tháng có thể được lưu trong bảng tính, trong khi đồng hồ thông minh có thể ghi lại các phép đo nhịp tim bằng JavaScript Object Notation (**JSON**), một định dạng văn bản dành cho các giá trị có tên và các đối tượng lồng nhau. Một tập dữ liệu có thể chứa nhiều loại dữ liệu.

Bài học này tập trung vào việc nhận diện và phân loại dữ liệu dựa trên đặc điểm và nguồn gốc của nó.

## Mục tiêu học tập và điều kiện tiên quyết

Sau các bài học nhập môn, bạn sẽ phân loại các cách biểu diễn, phân biệt đại lượng với mã danh mục và giải thích dữ liệu sơ cấp so với dữ liệu thứ cấp từ góc nhìn của người nghiên cứu. Không yêu cầu lập trình. Hãy luyện tập giải thích lý do cho một phân loại thay vì học thuộc các phần mở rộng tệp.

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Cách Mô tả Dữ liệu

### Dữ liệu thô

Dữ liệu thô là dữ liệu được lưu giữ ở dạng ban đầu như khi được thu thập, trước khi áp dụng các phép biến đổi dùng cho một phân tích. Dữ liệu này vẫn có thể có cấu trúc: tệp CSV xuất trực tiếp từ cảm biến vẫn là dữ liệu thô. Hãy kiểm tra định dạng nguồn, đơn vị và các giá trị bị thiếu trước khi thay đổi dữ liệu, đồng thời giữ lại một bản gốc. Có cấu trúc, bán cấu trúc và phi cấu trúc mô tả cách tổ chức dữ liệu, chứ không cho biết dữ liệu đã được phân tích hay chưa.

### Dữ liệu định lượng

Dữ liệu định lượng là những quan sát dạng số trong một bộ dữ liệu và thường có thể được phân tích, đo lường và sử dụng về mặt toán học. Một số ví dụ về dữ liệu định lượng là: dân số của một quốc gia, chiều cao của một người hoặc thu nhập hàng quý của một công ty. Với một số phân tích thêm, dữ liệu định lượng có thể được dùng để phát hiện các xu hướng theo mùa của Chỉ số Chất lượng Không khí (AQI) hoặc ước tính xác suất tắc đường giờ cao điểm trong một ngày làm việc bình thường.

### Dữ liệu định tính

Dữ liệu định tính mô tả các danh mục hoặc đặc tính, thay vì số lượng. Các danh mục có thể được ghi nhận một cách khách quan (mẫu xe) hoặc mang tính chủ quan (ý kiến của một người). Số điện thoại là mã định danh, không phải đại lượng: việc tính trung bình các số điện thoại không có ý nghĩa hữu ích. Lưu mã định danh dưới dạng chuỗi để giữ nguyên các số 0 ở đầu và tiền tố quốc tế. Dấu thời gian là dữ liệu thời gian: chênh lệch giữa các dấu thời gian có thể dùng để đo khoảng thời gian. Nhận xét dạng văn bản tự do là nội dung định tính, nhưng không nhất thiết thuộc một tập hợp danh mục cố định.

### Dữ liệu có cấu trúc

Dữ liệu có cấu trúc tuân theo một lược đồ xác định, thường gồm các hàng và cột. Mỗi cột có ý nghĩa được đặt tên và kiểu dữ liệu dự kiến. Các quy tắc xác thực giúp đảm bảo giá trị hữu ích: một trường số điện thoại có thể yêu cầu mã gọi quốc tế và số chữ số phù hợp, đồng thời lưu giá trị dưới dạng văn bản để giữ nguyên `+` và các số 0 ở đầu. Quy tắc cần phù hợp với mục đích sử dụng và những người được thể hiện trong dữ liệu, thay vì cho rằng định dạng của mọi quốc gia đều giống nhau.

Một lợi ích của dữ liệu có cấu trúc là có thể được tổ chức sao cho liên quan đến các dữ liệu có cấu trúc khác. Tuy nhiên, vì dữ liệu được thiết kế để tổ chức theo một cách cụ thể, việc thay đổi cấu trúc tổng thể có thể tốn nhiều công sức. Ví dụ, thêm một cột email vào bảng khách hàng mà không được để trống thì bạn sẽ phải tìm cách thêm giá trị đó cho các hàng khách hàng hiện có trong bộ dữ liệu.

Ví dụ về dữ liệu có cấu trúc: bảng tính được trình bày nhất quán theo dạng bảng, bảng trong cơ sở dữ liệu quan hệ hoặc các giao dịch ngân hàng được xuất theo một lược đồ cố định. Số điện thoại là giá trị của một trường, không phải cấu trúc của tập dữ liệu; sao kê ngân hàng được quét là hình ảnh chứ không phải bảng cho đến khi nội dung được trích xuất.

### Dữ liệu không có cấu trúc

Nội dung phi cấu trúc không trực tiếp phù hợp với một bảng trường cố định. Ví dụ gồm phần văn xuôi trong nhận xét của khách hàng, bản ghi âm hoặc ảnh chụp. Những tệp này vẫn có định dạng kỹ thuật và quy tắc mã hóa; “phi cấu trúc” không có nghĩa là “không có cấu trúc nào cả”.

Để phân tích nội dung này dưới dạng bảng, trước tiên bạn có thể trích xuất các đặc trưng như số từ hoặc kích thước hình ảnh. Hãy giữ nguyên nội dung gốc và ghi lại cách xác định các đặc trưng đó. Bản ghi cảm biến có các trường nhiệt độ và áp suất được đặt tên thường là dữ liệu có cấu trúc hoặc bán cấu trúc, ngay cả khi một số giá trị bị thiếu hoặc không hợp lệ.

Ví dụ về dữ liệu không có cấu trúc: tập tin văn bản, tin nhắn văn bản, tập tin video

### Dữ liệu bán cấu trúc

Dữ liệu bán cấu trúc có các đặc điểm làm cho nó là sự kết hợp giữa dữ liệu có cấu trúc và không có cấu trúc. Nó thường không tuân theo định dạng hàng và cột nhưng được tổ chức theo cách được coi là có cấu trúc và có thể theo một định dạng cố định hoặc bộ quy tắc. Cấu trúc sẽ khác nhau giữa các nguồn, như một hệ thống phân cấp rõ ràng đến một thứ linh hoạt hơn cho phép tích hợp thông tin mới dễ dàng. Metadata là các chỉ báo giúp xác định cách dữ liệu được tổ chức và lưu trữ và sẽ có nhiều tên gọi khác nhau dựa trên loại dữ liệu. Một số tên phổ biến cho metadata là thẻ (tags), phần tử (elements), thực thể (entities) và thuộc tính (attributes). Ví dụ, một email điển hình sẽ có chủ đề, nội dung và danh sách người nhận, và có thể được tổ chức theo người gửi hoặc thời điểm gửi.

Ví dụ về dữ liệu bán cấu trúc: HTML và JavaScript Object Notation lồng nhau (JSON). Một tệp CSV có các cột nhất quán thường là dữ liệu dạng bảng có cấu trúc; một tài liệu JSON cũng có thể tuân theo một lược đồ nghiêm ngặt. Hãy phân loại biểu diễn và các trường thực tế, không chỉ dựa vào phần mở rộng tên tệp. Một tập dữ liệu có thể đồng thời chứa các giá trị định lượng, mã định danh phân loại và bình luận phi cấu trúc.

## Nguồn Dữ liệu

Nguồn dữ liệu là nơi dữ liệu được tạo ra hoặc thu thập. **Dữ liệu sơ cấp** được thu thập trực tiếp cho nghiên cứu hiện tại của nhà nghiên cứu; **dữ liệu thứ cấp** đã được thu thập trước đó hoặc bởi người khác và được tái sử dụng. Sự khác biệt phụ thuộc vào việc ai đặt câu hỏi và dữ liệu được thu thập vì mục đích gì, chứ không phải dữ liệu được tiếp nhận qua API hay dưới dạng tệp. Các quan sát về rừng mưa có thể là dữ liệu sơ cấp đối với nhóm nghiên cứu thực địa và là dữ liệu thứ cấp đối với một nhóm khác tái sử dụng chúng.

Cơ sở dữ liệu là nguồn phổ biến và dựa trên hệ thống quản lý cơ sở dữ liệu để lưu trữ và duy trì dữ liệu, người dùng sử dụng các lệnh gọi là truy vấn để khám phá dữ liệu. Tập tin là nguồn dữ liệu có thể là tập tin âm thanh, hình ảnh, video cũng như bảng tính như Excel. Nguồn Internet là nơi phổ biến để lưu trữ dữ liệu, nơi có thể tìm thấy cả cơ sở dữ liệu và tập tin. Giao diện lập trình ứng dụng, còn được gọi là API, cho phép lập trình viên tạo cách chia sẻ dữ liệu với người dùng bên ngoài qua Internet, trong khi quy trình lấy dữ liệu từ trang web (web scraping) trích xuất dữ liệu từ một trang web. Các [bài học trong phần Làm việc với Dữ liệu](../../../../../../../../../2-Working-With-Data) tập trung vào cách sử dụng các nguồn dữ liệu khác nhau.

## Kết luận

Trong bài học này chúng ta đã học:

- Dữ liệu là gì
- Cách mô tả dữ liệu
- Cách phân loại và nhóm dữ liệu
- Nơi có thể tìm thấy dữ liệu

## 🚀 Thử thách

Hãy dùng công cụ [tìm kiếm bộ dữ liệu của Kaggle](https://www.kaggle.com/datasets) để tìm 3–5 bộ dữ liệu. Kiểm tra giấy phép và yêu cầu truy cập của từng bộ dữ liệu, sau đó phân loại nội dung thực tế của chúng:

- Những trường dữ liệu nào là định lượng, định tính hoặc thời gian? Một tập dữ liệu có thể bao gồm cả ba loại.
- Dữ liệu có cấu trúc, phi cấu trúc hay bán cấu trúc?

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Ôn tập & Tự học

- Đơn vị Microsoft Learn này, có tiêu đề [Xác định định dạng dữ liệu](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) có phần phân tích chi tiết về dữ liệu có cấu trúc, bán cấu trúc và không có cấu trúc.

## Bài tập

[Phân loại Bộ dữ liệu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->