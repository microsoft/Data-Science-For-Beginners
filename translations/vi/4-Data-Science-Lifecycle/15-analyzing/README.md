# Vòng đời khoa học dữ liệu: Phân tích

|![ Bản phác thảo của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Vòng đời khoa học dữ liệu: Phân tích - _Bản phác thảo của [@nitya](https://twitter.com/nitya)_ |

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Mục tiêu học tập và kiến thức tiên quyết

Sử dụng môi trường Python của khóa học và mở sổ tay trong thư mục
của bài học này. Dựa trên bài học 7 và bài học 14, bạn sẽ tóm tắt, lấy mẫu và
truy vấn dữ liệu; xác định những điểm không nhất quán; đồng thời giải thích vì sao các kiểu mẫu tự thân không chứng minh được quan hệ nhân quả
hay tính đại diện.

Phân tích trong vòng đời dữ liệu nhằm tìm hiểu liệu dữ liệu hiện có có thể giúp trả lời một câu hỏi hay không. Quá trình này có thể cho thấy cần thêm hoặc cần loại bằng chứng khác. Bước này cũng có thể đánh giá liệu một mô hình có giải quyết đúng vấn đề dự kiến hay không. Bài học này tập trung vào Phân tích dữ liệu khám phá (EDA): các kỹ thuật khám phá đặc điểm, mối quan hệ và hạn chế trước khi lập mô hình.

 Chúng ta sẽ sử dụng một tập dữ liệu mẫu từ [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) để minh họa cách áp dụng điều này bằng Python và thư viện Pandas. Tập dữ liệu này chứa số lần xuất hiện của một số từ phổ biến trong email; nguồn của những email này không được tiết lộ. Hãy dùng [sổ tay](notebook.ipynb) trong thư mục này để làm theo.

## Phân tích dữ liệu khám phá

Giai đoạn thu thập trong vòng đời là lúc dữ liệu được lấy về, đồng thời xác định các vấn đề và câu hỏi cần giải quyết. Nhưng làm sao biết dữ liệu có thể giúp đạt được kết quả cuối cùng? 
Hãy nhớ rằng nhà khoa học dữ liệu có thể đặt những câu hỏi sau khi thu thập dữ liệu:

-   Tôi có đủ dữ liệu để giải quyết vấn đề này không?
-   Chất lượng dữ liệu có chấp nhận được đối với vấn đề này không?
-   Nếu phát hiện thêm thông tin qua dữ liệu này, chúng ta có nên cân nhắc thay đổi hoặc xác định lại các mục tiêu không?
Phân tích dữ liệu khám phá là quá trình tìm hiểu dữ liệu và có thể được dùng để trả lời những câu hỏi này, cũng như xác định các thách thức khi làm việc với tập dữ liệu. Hãy cùng tìm hiểu một số kỹ thuật được sử dụng để thực hiện việc này.

## Lập hồ sơ dữ liệu, thống kê mô tả và Pandas

Làm thế nào để đánh giá liệu chúng ta có đủ dữ liệu để giải quyết vấn đề này không? Lập hồ sơ dữ liệu có thể tóm tắt và thu thập một số thông tin tổng quan về tập dữ liệu bằng các kỹ thuật thống kê mô tả. Việc lập hồ sơ dữ liệu giúp chúng ta hiểu những gì đang có, còn thống kê mô tả giúp chúng ta hiểu có bao nhiêu dữ liệu. 

Trong các bài học trước, chúng ta đã dùng [`describe()` phương thức](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) để tóm tắt các cột số. Phương thức này báo cáo số lượng giá trị không bị thiếu, giá trị nhỏ nhất và lớn nhất, giá trị trung bình, độ lệch chuẩn và các phân vị. Những bản tóm tắt này giúp bạn kiểm tra độ bao phủ và các giá trị bất thường, nhưng tự thân chúng không chứng minh rằng dữ liệu là đủ hoặc có tính đại diện.

## Lấy mẫu và truy vấn

Việc khám phá toàn bộ một tập dữ liệu lớn có thể tốn nhiều thời gian. Mẫu là một tập hợp nhỏ hơn giúp chúng ta kiểm tra dữ liệu. Một mẫu lớn hơn và được thiết kế tốt có thể giảm sự bất định ngẫu nhiên, nhưng chỉ tăng kích thước không thể khắc phục sai lệch trong cách chọn mẫu. Muốn khái quát hóa cho một tổng thể, cần hiểu các quan sát đã được chọn như thế nào. Sổ tay sử dụng `random_state=42` để việc kiểm tra mười hàng có thể lặp lại; điều này không khiến nguồn email cơ sở trở nên có tính đại diện.
Pandas có [`sample()` hàm trong thư viện](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) cho phép bạn truyền vào số lượng mẫu ngẫu nhiên muốn lấy để sử dụng. 

Truy vấn dữ liệu nói chung có thể giúp bạn trả lời một số câu hỏi và kiểm chứng các giả thuyết tổng quát. Khác với lấy mẫu, truy vấn cho phép bạn kiểm soát và tập trung vào những phần cụ thể của dữ liệu mà bạn muốn tìm hiểu. 
Phương thức [`query()` phương thức](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) lọc **các hàng** bằng một điều kiện. Trong sổ tay, `email_df.query("the < to")` lọc các email có số lần xuất hiện của “to” nhiều hơn “the”. Chọn cột là một thao tác riêng, chẳng hạn như `email_df[["the", "to"]]`.

## Khám phá bằng trực quan hóa

Bạn không cần chờ đến khi dữ liệu được làm sạch và phân tích kỹ lưỡng mới bắt đầu tạo trực quan hóa. Trên thực tế, việc có hình ảnh trực quan trong lúc khám phá có thể giúp xác định các kiểu mẫu, mối quan hệ và vấn đề trong dữ liệu. Hơn nữa, trực quan hóa là phương tiện giao tiếp với những người không tham gia quản lý dữ liệu, đồng thời tạo cơ hội chia sẻ và làm rõ thêm những câu hỏi chưa được đề cập ở giai đoạn thu thập. Tham khảo [phần về Trực quan hóa](../../3-Data-Visualization/README.md) để tìm hiểu thêm một số cách khám phá dữ liệu bằng hình ảnh phổ biến.

## Khám phá để xác định những điểm không nhất quán

Tất cả các chủ đề trong bài học này đều có thể giúp xác định các giá trị bị thiếu hoặc không nhất quán, nhưng pandas cũng cung cấp các hàm để kiểm tra một số trường hợp này. [isna() hoặc isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) có thể kiểm tra các giá trị bị thiếu. Một điều quan trọng khi tìm hiểu những giá trị này trong dữ liệu là tìm hiểu vì sao ngay từ đầu chúng lại có trạng thái như vậy. Điều này có thể giúp bạn quyết định [các biện pháp cần thực hiện để xử lý chúng](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Bài tập

[Khám phá để tìm câu trả lời](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->