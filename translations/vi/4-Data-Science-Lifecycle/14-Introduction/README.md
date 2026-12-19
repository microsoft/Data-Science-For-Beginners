# Giới thiệu về vòng đời khoa học dữ liệu

|![ Bản sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Giới thiệu về vòng đời khoa học dữ liệu - _Bản sketchnote của [@nitya](https://twitter.com/nitya)_ |

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Mục tiêu học tập và kiến thức tiên quyết

Xây dựng dựa trên các bài học 1–8: phân biệt các quyết định về thu thập, xử lý và
bảo trì; đặt câu hỏi có thể đo lường được cho các bên liên quan; và đánh giá xem tập dữ liệu có đáp ứng
được những yêu cầu đó hay không. Bài tập sử dụng tệp CSV taxi đi kèm và kiến thức pandas cơ bản từ bài học 7
(hoặc trình xem bảng tính). Bạn không cần tài khoản đám mây.

Đến đây, có lẽ bạn đã nhận ra rằng khoa học dữ liệu là một quy trình. Quy trình này có thể được chia thành 5 giai đoạn:

- Thu thập
- Xử lý
- Phân tích
- Truyền đạt
- Bảo trì


Bài học này tập trung vào 3 phần của vòng đời: thu thập, xử lý và bảo trì.

![Sơ đồ vòng đời khoa học dữ liệu](../../../../translated_images/vi/data-science-lifecycle.a1e362637503c4fb.webp)
> Ảnh của [Trường Thông tin Berkeley](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Thu thập

Trước khi bắt đầu bài tập, hãy sử dụng môi trường Python của khóa học và mở
`notebook.ipynb` với thư mục bài học này làm thư mục làm việc. Không cần tài khoản Azure
: mẫu dữ liệu taxi đã có sẵn trong kho lưu trữ.

Giai đoạn đầu tiên của vòng đời rất quan trọng vì các giai đoạn tiếp theo phụ thuộc vào nó. Trên thực tế, giai đoạn này kết hợp hai bước thành một: thu thập dữ liệu và xác định mục đích cũng như các vấn đề cần giải quyết. 
Việc xác định mục tiêu của dự án đòi hỏi phải hiểu sâu hơn về vấn đề hoặc câu hỏi. Trước tiên, chúng ta cần xác định và tìm đến những người cần giải quyết vấn đề. Đó có thể là các bên liên quan trong doanh nghiệp hoặc nhà tài trợ dự án, những người có thể giúp xác định ai hoặc điều gì sẽ hưởng lợi từ dự án này, cũng như họ cần gì và vì sao. Mục tiêu được xác định rõ ràng cần có thể đo lường và định lượng để xác định kết quả chấp nhận được. 

Các câu hỏi mà một nhà khoa học dữ liệu có thể đặt ra:

-	Vấn đề này đã từng được giải quyết chưa? Đã phát hiện ra điều gì?
-	Mọi người tham gia đều hiểu mục đích và mục tiêu chứ?
-	Có điểm nào mơ hồ không và làm thế nào để giảm bớt?
-	Những giới hạn là gì?
-	Kết quả cuối cùng có thể sẽ như thế nào?
-	Có bao nhiêu nguồn lực ((thời gian, nhân lực, năng lực tính toán)) sẵn có?

Tiếp theo là xác định, thu thập, rồi khám phá dữ liệu cần thiết để đạt được các mục tiêu đã xác định. Ở bước thu thập này, các nhà khoa học dữ liệu cũng phải đánh giá số lượng và chất lượng dữ liệu. Việc này đòi hỏi phải khám phá dữ liệu để xác nhận rằng dữ liệu thu thập được sẽ hỗ trợ đạt được kết quả mong muốn.  

Các câu hỏi mà một nhà khoa học dữ liệu có thể đặt ra về dữ liệu:

-	Tôi đã có những dữ liệu nào?
-	Ai sở hữu dữ liệu này?
-	Có những mối lo ngại nào về quyền riêng tư? 
-	Tôi có đủ dữ liệu để giải quyết vấn đề này không?
-	Chất lượng dữ liệu có chấp nhận được đối với vấn đề này không?
-	Nếu phát hiện thêm thông tin từ dữ liệu này, chúng ta có nên cân nhắc thay đổi hoặc xác định lại mục tiêu không?

## Xử lý

Giai đoạn xử lý trong vòng đời tập trung vào việc khám phá các mẫu trong dữ liệu cũng như xây dựng mô hình. Một số kỹ thuật được sử dụng trong giai đoạn xử lý cần đến các phương pháp thống kê để phát hiện các mẫu. Thông thường, con người sẽ mất rất nhiều công sức để thực hiện việc này với một tập dữ liệu lớn, vì vậy máy tính sẽ đảm nhận phần việc nặng nhọc nhằm đẩy nhanh quy trình. Đây cũng là giai đoạn khoa học dữ liệu và học máy giao thoa. Như bạn đã học trong bài đầu tiên, học máy là quá trình xây dựng mô hình để hiểu dữ liệu. Mô hình thể hiện mối quan hệ giữa các biến trong dữ liệu, giúp dự đoán kết quả.

Các kỹ thuật phổ biến được sử dụng trong giai đoạn này được đề cập trong chương trình ML for Beginners. Hãy theo các liên kết để tìm hiểu thêm:

- [Phân loại](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Sắp xếp dữ liệu thành các danh mục để sử dụng hiệu quả hơn.
- [Phân cụm](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Nhóm dữ liệu thành các nhóm tương tự nhau.
- [Hồi quy](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Xác định mối quan hệ giữa các biến để dự đoán hoặc ước tính giá trị.

## Bảo trì

Trong sơ đồ vòng đời, có thể bạn đã nhận thấy rằng việc bảo trì nằm giữa thu thập và xử lý. Bảo trì là một quy trình liên tục để quản lý, lưu trữ và bảo mật dữ liệu trong suốt quá trình thực hiện dự án, và cần được cân nhắc trong toàn bộ dự án. 

### Lưu trữ dữ liệu

Việc cân nhắc cách thức và nơi lưu trữ dữ liệu có thể ảnh hưởng đến chi phí lưu trữ cũng như tốc độ truy cập dữ liệu. Những quyết định như vậy thường không do riêng nhà khoa học dữ liệu đưa ra, nhưng họ có thể phải lựa chọn cách làm việc với dữ liệu dựa trên cách dữ liệu được lưu trữ.

Dưới đây là một số khía cạnh của các hệ thống lưu trữ dữ liệu hiện đại có thể ảnh hưởng đến những lựa chọn này: 

**Tại chỗ so với ngoài cơ sở so với đám mây công cộng hoặc riêng tư**

**Tại chỗ** nghĩa là lưu trữ và quản lý dữ liệu trên cơ sở hạ tầng tại địa điểm của tổ chức bạn; **ngoài cơ sở** nghĩa là lưu trữ dữ liệu ở nơi khác. Các nhà cung cấp đám mây công cộng dùng chung cơ sở hạ tầng nền tảng giữa các khách hàng, đồng thời tách biệt tài nguyên của họ một cách hợp lý. Bạn vẫn cần chọn khu vực phù hợp, quyền kiểm soát truy cập, cài đặt lưu giữ và các biện pháp bảo vệ dữ liệu; sử dụng đám mây không làm mất đi những trách nhiệm đó. Đám mây riêng phục vụ một tổ chức và có thể được lưu trữ tại chỗ hoặc ngoài cơ sở. Bạn sẽ tìm hiểu những lựa chọn này trong [các bài học về đám mây](../../5-Data-Science-In-Cloud/README.md).

**Dữ liệu lạnh so với dữ liệu nóng**

Khi huấn luyện mô hình, bạn có thể cần thêm dữ liệu huấn luyện. Nếu hài lòng với mô hình của mình, bạn sẽ có thêm dữ liệu để mô hình thực hiện đúng mục đích. Dù thế nào, chi phí lưu trữ và truy cập dữ liệu sẽ tăng khi bạn tích lũy thêm dữ liệu. Tách dữ liệu ít được sử dụng, gọi là dữ liệu lạnh, khỏi dữ liệu thường xuyên được truy cập, gọi là dữ liệu nóng, có thể là một lựa chọn lưu trữ dữ liệu tiết kiệm hơn thông qua các dịch vụ phần cứng hoặc phần mềm. Nếu cần truy cập dữ liệu lạnh, thời gian truy xuất có thể lâu hơn một chút so với dữ liệu nóng.

### Quản lý dữ liệu

Khi làm việc với dữ liệu, bạn có thể phát hiện một số dữ liệu cần được làm sạch bằng các kỹ thuật được đề cập trong bài học về [chuẩn bị dữ liệu](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) để xây dựng mô hình chính xác. Khi có dữ liệu mới, cần áp dụng một số quy trình tương tự để duy trì chất lượng nhất quán. Một số dự án sẽ sử dụng công cụ tự động để làm sạch, tổng hợp và nén dữ liệu trước khi chuyển dữ liệu đến vị trí cuối cùng. Azure Data Factory là một ví dụ về những công cụ này.

### Bảo mật dữ liệu

Một trong những mục tiêu chính của việc bảo mật dữ liệu là đảm bảo những người làm việc với dữ liệu có quyền kiểm soát đối với dữ liệu được thu thập và ngữ cảnh sử dụng dữ liệu. Giữ an toàn cho dữ liệu bao gồm việc chỉ cấp quyền truy cập cho những người cần, tuân thủ luật pháp và quy định tại địa phương, cũng như duy trì các tiêu chuẩn đạo đức như đã đề cập trong [bài học về đạo đức](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Dưới đây là một số việc mà nhóm có thể làm để chú trọng đến bảo mật:

- Xác nhận rằng toàn bộ dữ liệu đều được mã hóa
- Cung cấp cho khách hàng thông tin về cách dữ liệu của họ được sử dụng
- Thu hồi quyền truy cập dữ liệu của những người đã rời khỏi dự án 
- Chỉ cho phép một số thành viên nhất định trong dự án chỉnh sửa dữ liệu


## 🚀 Thử thách

Có nhiều phiên bản khác nhau của Vòng đời Khoa học Dữ liệu; mỗi bước có thể có tên gọi và số lượng giai đoạn khác nhau nhưng đều bao gồm các quy trình được đề cập trong bài học này.

Tìm hiểu về [vòng đời Quy trình Khoa học Dữ liệu của Nhóm](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) và [quy trình chuẩn xuyên ngành dành cho khai phá dữ liệu](https://www.datascience-pm.com/crisp-dm-2/). Hãy nêu 3 điểm tương đồng và khác biệt giữa hai quy trình.

|Quy trình Khoa học Dữ liệu của Nhóm (TDSP)|Quy trình chuẩn xuyên ngành dành cho khai phá dữ liệu (CRISP-DM)|
|--|--|
|![Vòng đời Khoa học Dữ liệu của Nhóm](../../../../translated_images/vi/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Hình ảnh của Data Science Process Alliance](../../../../translated_images/vi/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Hình ảnh của [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Hình ảnh của [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Ôn tập và tự học

Việc áp dụng Vòng đời Khoa học Dữ liệu bao gồm nhiều vai trò và nhiệm vụ; một số vai trò có thể tập trung vào những phần cụ thể của từng giai đoạn. Quy trình Khoa học Dữ liệu của Nhóm cung cấp một số tài liệu giải thích các loại vai trò và nhiệm vụ mà một người có thể đảm nhận trong dự án.

* [Các vai trò và nhiệm vụ trong Quy trình Khoa học Dữ liệu của Nhóm](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Thực hiện các nhiệm vụ khoa học dữ liệu: khám phá, xây dựng mô hình và triển khai](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Bài tập

[Đánh giá một tập dữ liệu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->