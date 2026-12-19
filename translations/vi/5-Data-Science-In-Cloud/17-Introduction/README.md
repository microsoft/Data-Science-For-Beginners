# Giới thiệu về Khoa học dữ liệu trên đám mây

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Khoa học dữ liệu trên đám mây: Giới thiệu - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |


Trong bài học này, bạn sẽ tìm hiểu các nguyên tắc cơ bản của Điện toán đám mây, sau đó tìm hiểu vì sao việc sử dụng các dịch vụ đám mây để chạy dự án khoa học dữ liệu có thể hữu ích với bạn, đồng thời xem một số ví dụ về các dự án khoa học dữ liệu được thực hiện trên đám mây. 


## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Đám mây là gì?

Đám mây, hay Điện toán đám mây, là việc cung cấp nhiều loại dịch vụ điện toán theo hình thức trả tiền theo mức sử dụng, được lưu trữ trên cơ sở hạ tầng qua internet. Các dịch vụ này bao gồm những giải pháp như lưu trữ, cơ sở dữ liệu, mạng, phần mềm, phân tích và các dịch vụ thông minh. 

Thông thường, chúng ta phân biệt đám mây công cộng, riêng tư và lai như sau: 

* Đám mây công cộng: thuộc sở hữu và được vận hành bởi nhà cung cấp dịch vụ đám mây bên thứ ba, đơn vị cung cấp tài nguyên điện toán qua Internet cho công chúng. 
* Đám mây riêng tư: chỉ các tài nguyên điện toán đám mây được một doanh nghiệp hoặc tổ chức duy nhất sử dụng, với các dịch vụ và cơ sở hạ tầng được duy trì trên mạng riêng. 
* Đám mây lai: kết nối cơ sở hạ tầng đám mây riêng tư hoặc tại chỗ với các dịch vụ đám mây công cộng, cho phép tổ chức lựa chọn nơi lưu trữ các khối lượng công việc và dữ liệu khác nhau.

Hầu hết dịch vụ điện toán đám mây thuộc một trong ba loại: Cơ sở hạ tầng dưới dạng dịch vụ (IaaS), Nền tảng dưới dạng dịch vụ (PaaS) và Phần mềm dưới dạng dịch vụ (SaaS).

* Cơ sở hạ tầng dưới dạng dịch vụ (IaaS): người dùng thuê cơ sở hạ tầng CNTT như máy chủ và máy ảo (VM), bộ nhớ, mạng, hệ điều hành 
* Nền tảng dưới dạng dịch vụ (PaaS): người dùng thuê một môi trường để phát triển, kiểm thử, phân phối và quản lý ứng dụng phần mềm. Người dùng không cần lo về việc thiết lập hoặc quản lý cơ sở hạ tầng nền tảng gồm máy chủ, bộ nhớ, mạng và cơ sở dữ liệu cần thiết cho quá trình phát triển. 
* Phần mềm dưới dạng dịch vụ (SaaS): người dùng có thể truy cập các ứng dụng phần mềm qua Internet theo yêu cầu và thường theo hình thức đăng ký. Người dùng không cần lo về việc lưu trữ và quản lý ứng dụng phần mềm, cơ sở hạ tầng nền tảng hoặc công tác bảo trì như nâng cấp phần mềm và cập nhật bản vá bảo mật. 

Một số nhà cung cấp dịch vụ đám mây lớn nhất là Amazon Web Services, Google Cloud Platform và Microsoft Azure.

Trách nhiệm được chia sẻ: ngay cả khi nhà cung cấp quản lý máy chủ và các bản cập nhật phần mềm
bạn vẫn cần thiết lập quyền dữ liệu, quyền truy cập
cấu hình và thời hạn lưu giữ phù hợp. Trả tiền theo mức sử dụng không đồng nghĩa với giới hạn chi tiêu.
Bộ nhớ lưu trữ và điểm cuối suy luận đã cấp phát vẫn có thể phát sinh phí ngay cả khi không có tác vụ huấn luyện
đang chạy.

## Vì sao nên chọn đám mây cho khoa học dữ liệu? 

Các nhà phát triển và chuyên gia CNTT chọn làm việc với đám mây vì nhiều lý do, bao gồm:

* Đổi mới: bạn có thể nâng cao ứng dụng bằng cách tích hợp trực tiếp vào ứng dụng các dịch vụ đổi mới do nhà cung cấp đám mây tạo ra.
* Tính linh hoạt: bạn chỉ trả tiền cho những dịch vụ mình cần và có thể chọn trong nhiều dịch vụ khác nhau. Thông thường, bạn trả tiền theo mức sử dụng và điều chỉnh dịch vụ theo nhu cầu thay đổi của mình. 
* Ngân sách: bạn không cần đầu tư ban đầu để mua phần cứng và phần mềm, thiết lập và vận hành trung tâm dữ liệu tại chỗ; bạn chỉ cần trả tiền cho những gì mình sử dụng. 
* Khả năng mở rộng: tài nguyên có thể được mở rộng theo nhu cầu của dự án, nghĩa là ứng dụng có thể sử dụng nhiều hoặc ít năng lực điện toán, bộ nhớ và băng thông hơn bằng cách thích ứng với các yếu tố bên ngoài vào bất kỳ thời điểm nào. 
* Năng suất: bạn có thể tập trung vào hoạt động kinh doanh thay vì dành thời gian cho những việc người khác có thể quản lý, chẳng hạn như quản lý trung tâm dữ liệu. 
* Độ tin cậy: Điện toán đám mây cung cấp nhiều cách để liên tục sao lưu dữ liệu, đồng thời bạn có thể thiết lập kế hoạch khôi phục sau thảm họa để duy trì hoạt động kinh doanh và dịch vụ, ngay cả trong thời kỳ khủng hoảng.
* Bảo mật: bạn có thể tận dụng các chính sách, công nghệ và biện pháp kiểm soát giúp tăng cường bảo mật cho dự án. 

 Đây là một số lý do phổ biến nhất khiến mọi người chọn sử dụng dịch vụ đám mây. Giờ đây, khi đã hiểu rõ hơn đám mây là gì và những lợi ích chính của nó, hãy cùng tìm hiểu cụ thể hơn về công việc của các nhà khoa học dữ liệu và nhà phát triển làm việc với dữ liệu, cũng như cách đám mây có thể giúp họ giải quyết một số thách thức có thể gặp phải: 

* Lưu trữ lượng lớn dữ liệu: thay vì mua, quản lý và bảo vệ các máy chủ lớn, bạn có thể lưu trữ dữ liệu trực tiếp trên đám mây bằng các giải pháp như Azure Cosmos DB, Azure SQL Database và Azure Data Lake Storage.
* Thực hiện tích hợp dữ liệu: tích hợp dữ liệu là một phần thiết yếu của khoa học dữ liệu, giúp bạn chuyển từ thu thập dữ liệu sang hành động. Với các dịch vụ tích hợp dữ liệu trên đám mây, bạn có thể thu thập, chuyển đổi và tích hợp dữ liệu từ nhiều nguồn vào một kho dữ liệu duy nhất bằng Data Factory. 
* Xử lý dữ liệu: xử lý lượng dữ liệu khổng lồ đòi hỏi năng lực điện toán lớn, mà không phải ai cũng có máy đủ mạnh. Vì vậy, nhiều người chọn tận dụng trực tiếp năng lực điện toán dồi dào của đám mây để chạy và triển khai giải pháp của mình. 
* Sử dụng dịch vụ phân tích dữ liệu: các dịch vụ đám mây như Azure Synapse Analytics, Azure Stream Analytics và Azure Databricks giúp bạn biến dữ liệu thành thông tin chuyên sâu có thể hành động. 
* Sử dụng dịch vụ học máy và trí tuệ dữ liệu: thay vì bắt đầu từ con số không, bạn có thể sử dụng các thuật toán học máy do nhà cung cấp đám mây cung cấp thông qua các dịch vụ như AzureML. Bạn cũng có thể dùng các dịch vụ nhận thức như chuyển giọng nói thành văn bản, chuyển văn bản thành giọng nói, thị giác máy tính và nhiều dịch vụ khác.

## Mục tiêu học tập và kiến thức tiên quyết

Dựa trên vòng đời dữ liệu để giải thích khi nào tài nguyên điện toán từ xa/và lưu trữ là hữu ích,
so sánh trách nhiệm và chi phí của các dịch vụ đám mây, đồng thời xác định khi nào phân tích cục bộ
là đủ. Đây là bài học đọc và/nghiên cứu: không cần tài khoản, triển khai
hay tài nguyên trả phí. Hai bài học tiếp theo tập trung vào Azure Machine
Learning dành cho học máy cổ điển trên dữ liệu dạng bảng.

## Ví dụ về khoa học dữ liệu trên đám mây 

Hãy cùng tìm hiểu một vài tình huống để hình dung cụ thể hơn. 
 
### Phân tích cảm xúc mạng xã hội theo thời gian thực

Đây là hình minh họa kiến trúc mang tính lịch sử, không phải bài tập có thể chạy được. Tính đến thời điểm
rà soát khóa học này (ngày 11 tháng 12 năm 2026), dữ liệu X trực tiếp/Twitter cần có quyền truy cập API được xác minh riêng, đồng thời phải xem xét điều khoản, quyền riêng tư
các quyết định về sự đồng ý và giá cả. Tài nguyên phát trực tuyến của Azure/cũng có thể phát sinh chi phí. Đừng cấp phát chúng cho bài tập nghiên cứu của bài học này
; hãy dùng một mẫu tĩnh được cấp phép phù hợp để thảo luận về thiết kế.
Chúng ta sẽ bắt đầu với một tình huống thường được những người mới tìm hiểu học máy nghiên cứu: phân tích cảm xúc mạng xã hội theo thời gian thực.

Giả sử bạn điều hành một trang tin tức và muốn tận dụng dữ liệu trực tiếp để hiểu độc giả có thể quan tâm đến nội dung nào. Để tìm hiểu điều đó, bạn có thể xây dựng một chương trình phân tích cảm xúc theo thời gian thực từ các bài đăng trên Twitter về những chủ đề liên quan đến độc giả. 

Các chỉ số chính bạn sẽ xem xét là số lượng tweet về những chủ đề cụ thể 

hashtag (và cảm xúc, được xác định bằng các công cụ phân tích cảm xúc xung quanh những chủ đề đã chọn.) Các bước cần thực hiện để tạo dự án này như sau: 

Tạo một event hub để nhận dữ liệu đầu vào phát trực tuyến, thu thập dữ liệu từ Twitter 

* Cấu hình và khởi chạy ứng dụng máy khách Twitter để gọi Twitter Streaming APIs 
* Tạo một công việc Stream Analytics 
* Chỉ định dữ liệu đầu vào và truy vấn cho công việc 
* Tạo một đích đầu ra và chỉ định đầu ra của công việc 
* Khởi chạy công việc 
* Để xem toàn bộ quy trình, hãy tham khảo 

tài liệu [Phân tích bài báo khoa học](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Hãy xem một ví dụ khác về dự án do

Dmitry Soshnikov [tạo ra; ông là một trong những tác giả của chương trình học này.](http://soshnikov.com)Dmitry đã tạo một công cụ phân tích các bài báo về COVID. Khi xem xét dự án này, bạn sẽ thấy cách tạo một công cụ trích xuất kiến thức từ các bài báo khoa học, thu thập thông tin chuyên sâu và giúp nhà nghiên cứu duyệt qua những bộ sưu tập lớn các bài báo một cách hiệu quả. 

Hãy cùng xem các bước được sử dụng:

Trích xuất và tiền xử lý thông tin bằng 

* Text Analytics for Health [Sử dụng](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Azure ML [để xử lý song song](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) Lưu trữ và truy vấn thông tin bằng
* Cosmos DB [Tạo bảng điều khiển tương tác để khám phá và trực quan hóa dữ liệu bằng Power BI](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Để xem toàn bộ quy trình, hãy truy cập

blog của Dmitry [Như bạn thấy, chúng ta có thể tận dụng dịch vụ đám mây theo nhiều cách để thực hiện khoa học dữ liệu.](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Chú thích cuối trang 

## Nguồn:

Bài kiểm tra sau bài học

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Bài kiểm tra sau bài học

## [Bài tập](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Nghiên cứu thị trường

[Nghiên cứu thị trường](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->