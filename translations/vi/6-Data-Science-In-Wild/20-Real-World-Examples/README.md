# Khoa học dữ liệu trong thế giới thực

| ![ Bản phác thảo do [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Khoa học dữ liệu trong thế giới thực - _Bản phác thảo do [@nitya](https://twitter.com/nitya)_               |

Chúng ta sắp kết thúc hành trình học tập này!

Chúng ta đã bắt đầu với các định nghĩa về khoa học dữ liệu và đạo đức, khám phá nhiều công cụ và kỹ thuật phân tích, trực quan hóa dữ liệu, xem xét vòng đời khoa học dữ liệu, rồi tìm hiểu cách mở rộng quy mô và tự động hóa quy trình khoa học dữ liệu bằng các dịch vụ điện toán đám mây. Hẳn bạn đang tự hỏi: _"Làm thế nào để áp dụng chính xác tất cả những điều đã học vào bối cảnh thực tế?"_

Trong bài học này, chúng ta sẽ khám phá các ứng dụng thực tế của khoa học dữ liệu trong nhiều ngành và tìm hiểu những ví dụ cụ thể về nghiên cứu, nhân văn số và phát triển bền vững. Chúng ta sẽ xem xét các cơ hội làm dự án cho học viên và kết thúc bằng những tài nguyên hữu ích giúp bạn tiếp tục hành trình học tập!

## Bài kiểm tra trước bài học

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Khoa học dữ liệu + Công nghiệp

Nhờ AI ngày càng phổ cập, các nhà phát triển hiện thấy việc thiết kế và tích hợp khả năng ra quyết định dựa trên AI cùng những thông tin chuyên sâu dựa trên dữ liệu vào trải nghiệm người dùng và quy trình phát triển trở nên dễ dàng hơn. Dưới đây là một vài ví dụ về cách khoa học dữ liệu được “áp dụng” trong thực tế ở nhiều ngành:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) đã sử dụng khoa học dữ liệu để tìm mối tương quan giữa các cụm từ tìm kiếm và xu hướng cúm. Dù cách tiếp cận này có những hạn chế, nó đã nâng cao nhận thức về các tiềm năng (và thách thức) của dự đoán chăm sóc sức khỏe dựa trên dữ liệu.

 * [Dự đoán tuyến đường của UPS](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) - giải thích cách UPS dùng khoa học dữ liệu và học máy để dự đoán các tuyến giao hàng tối ưu, có xét đến điều kiện thời tiết, tình hình giao thông, thời hạn giao hàng và nhiều yếu tố khác.

 * [Trực quan hóa tuyến đường taxi ở NYC](http://chriswhong.github.io/nyctaxi/) - dữ liệu được thu thập theo [Luật Tự do Thông tin](https://chriswhong.com/open-data/foil_nyc_taxi/) đã giúp trực quan hóa một ngày hoạt động của taxi ở NYC, giúp chúng ta hiểu cách họ di chuyển trong thành phố đông đúc, số tiền họ kiếm được và thời lượng các chuyến đi trong mỗi khoảng thời gian 24 giờ.

 * [Bàn làm việc Khoa học dữ liệu của Uber](https://eng.uber.com/dsw/) - sử dụng dữ liệu (về địa điểm đón và trả khách, thời lượng chuyến đi, các tuyến đường thường chọn, v.v.) được thu thập từ hàng triệu chuyến đi của Uber *mỗi ngày* để xây dựng một công cụ phân tích dữ liệu hỗ trợ các quyết định về định giá, an toàn, phát hiện gian lận và điều hướng.

 * [Phân tích thể thao](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) - tập trung vào _phân tích dự đoán_ (phân tích đội bóng và cầu thủ - hãy nghĩ đến [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) - và quản lý người hâm mộ) cùng _trực quan hóa dữ liệu_ (bảng điều khiển cho đội bóng và người hâm mộ, các trận đấu, v.v.) với những ứng dụng như tuyển trạch tài năng, cá cược thể thao và quản lý hàng tồn kho/quản lý địa điểm thi đấu.

 * [Khoa học dữ liệu trong ngành ngân hàng](https://data-flair.training/blogs/data-science-in-banking/) - nêu bật giá trị của khoa học dữ liệu trong ngành tài chính, với các ứng dụng từ mô hình hóa rủi ro và phát hiện gian lận đến phân khúc khách hàng, dự đoán theo thời gian thực và hệ thống gợi ý. Phân tích dự đoán cũng hỗ trợ các chỉ số quan trọng như [điểm tín dụng](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Khoa học dữ liệu trong chăm sóc sức khỏe](https://data-flair.training/blogs/data-science-in-healthcare/) - nêu bật các ứng dụng như chẩn đoán hình ảnh y tế (ví dụ: MRI, X-quang, CT), hệ gen học (giải trình tự DNA), phát triển thuốc (đánh giá rủi ro, dự đoán khả năng thành công), phân tích dự đoán (chăm sóc bệnh nhân và hậu cần vật tư), theo dõi và phòng ngừa bệnh tật, v.v.

![Các ứng dụng khoa học dữ liệu trong thế giới thực](../../../../translated_images/vi/data-science-applications.4e5019cd8790ebac.webp) Nguồn hình ảnh: [Data Flair: 6 ứng dụng khoa học dữ liệu tuyệt vời ](https://data-flair.training/blogs/data-science-applications/)

Hình minh họa cho thấy các lĩnh vực và ví dụ khác về việc áp dụng kỹ thuật khoa học dữ liệu. Muốn khám phá các ứng dụng khác? Hãy xem phần [Ôn tập và tự học](?id=review-amp-self-study) bên dưới.

## Khoa học dữ liệu + Nghiên cứu

| ![ Bản phác thảo do [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Khoa học dữ liệu và nghiên cứu - _Bản phác thảo do [@nitya](https://twitter.com/nitya)_              |

Trong khi các ứng dụng thực tế thường tập trung vào những trường hợp sử dụng quy mô lớn trong ngành công nghiệp, thì các ứng dụng và dự án _nghiên cứu_ có thể hữu ích từ hai góc độ:

* _cơ hội đổi mới_ - khám phá việc tạo nguyên mẫu nhanh cho các khái niệm tiên tiến và thử nghiệm trải nghiệm người dùng cho các ứng dụng thế hệ tiếp theo.
* _thách thức triển khai_ - nghiên cứu những tác hại tiềm ẩn hoặc hậu quả ngoài ý muốn của công nghệ khoa học dữ liệu trong bối cảnh thực tế.

Đối với học viên, các dự án nghiên cứu này vừa tạo cơ hội học tập và hợp tác, giúp nâng cao hiểu biết về chủ đề, vừa mở rộng nhận thức và sự gắn kết với những người hoặc nhóm phù hợp đang làm việc trong lĩnh vực mà họ quan tâm. Vậy các dự án nghiên cứu trông như thế nào và chúng có thể tạo ra tác động ra sao?

Hãy xem một ví dụ - nghiên cứu [MIT Gender Shades Study](http://gendershades.org/overview.html) của Joy Buolamwini (MIT Media Labs) cùng với một [bài báo nghiên cứu tiêu biểu](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) đồng tác giả với Timnit Gebru (khi đó đang làm việc tại Microsoft Research) tập trung vào 

 * **Nội dung:** Mục tiêu của dự án nghiên cứu là _đánh giá độ thiên lệch trong các thuật toán và tập dữ liệu phân tích khuôn mặt tự động_ dựa trên giới tính và màu da. 
 * **Lý do:** Phân tích khuôn mặt được sử dụng trong các lĩnh vực như thực thi pháp luật, an ninh sân bay, hệ thống tuyển dụng và nhiều lĩnh vực khác - những bối cảnh mà việc phân loại sai (ví dụ do thiên lệch) có thể gây ra tổn hại kinh tế và xã hội cho các cá nhân hoặc nhóm bị ảnh hưởng. Việc tìm hiểu (và loại bỏ hoặc giảm thiểu) thiên lệch là yếu tố then chốt để đảm bảo tính công bằng trong sử dụng.
 * **Cách thực hiện:** Các nhà nghiên cứu nhận thấy rằng những bộ dữ liệu chuẩn hiện có chủ yếu sử dụng người có làn da sáng, nên đã tuyển chọn một bộ dữ liệu mới gồm (hơn 1.000 hình ảnh) được _cân bằng hơn_ theo giới tính và màu da. Bộ dữ liệu này được dùng để đánh giá độ chính xác của ba sản phẩm phân loại giới tính (của Microsoft, IBM và Face++). 

Kết quả cho thấy dù độ chính xác phân loại tổng thể khá tốt, tỷ lệ lỗi giữa các nhóm nhỏ khác nhau đáng kể - trong đó tình trạng **gán sai giới tính** xảy ra nhiều hơn với phụ nữ hoặc người có màu da sẫm hơn, cho thấy có sự thiên lệch.

**Kết quả chính:** Nâng cao nhận thức rằng khoa học dữ liệu cần có nhiều hơn các _tập dữ liệu đại diện_ (nhóm nhỏ cân bằng) và nhiều hơn nữa các _nhóm làm việc toàn diện_ (có xuất thân đa dạng) để nhận diện và loại bỏ hoặc giảm thiểu những thiên lệch này sớm hơn trong các giải pháp AI. Những nỗ lực nghiên cứu như vậy cũng đóng vai trò thiết yếu giúp nhiều tổ chức xác định các nguyên tắc và thông lệ về _AI có trách nhiệm_ nhằm cải thiện tính công bằng trong các sản phẩm và quy trình AI của họ.


**Bạn muốn tìm hiểu về các nỗ lực nghiên cứu liên quan tại Microsoft??** 

* Hãy xem [Các dự án nghiên cứu của Microsoft](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) về trí tuệ nhân tạo.
* Khám phá các dự án dành cho học viên của [Trường hè Khoa học dữ liệu của Microsoft Research](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Hãy xem dự án [Fairlearn](https://fairlearn.org/) và các sáng kiến về [AI có trách nhiệm](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) .



## Khoa học dữ liệu + Nhân văn

| ![ Bản phác thảo do [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Khoa học dữ liệu và nhân văn số - _Bản phác thảo do [@nitya](https://twitter.com/nitya)_              |


Nhân văn số [được định nghĩa](https://digitalhumanities.stanford.edu/about-dh-stanford) là “tập hợp các phương pháp thực hành và cách tiếp cận kết hợp phương pháp tính toán với nghiên cứu nhân văn”. [Các dự án của Stanford](https://digitalhumanities.stanford.edu/projects) như _"khởi động lại lịch sử"_ và _"tư duy thi ca"_ minh họa mối liên hệ giữa [Nhân văn số và Khoa học dữ liệu](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) - nhấn mạnh các kỹ thuật như phân tích mạng, trực quan hóa thông tin, phân tích không gian và văn bản, giúp chúng ta xem xét lại các tập dữ liệu lịch sử và văn học để rút ra những hiểu biết và góc nhìn mới.

*Bạn muốn khám phá và phát triển thêm một dự án trong lĩnh vực này?*

Hãy xem [“Emily Dickinson và nhịp điệu tâm trạng”](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), một chuyến khám phá lịch sử do [Jen Looper](https://twitter.com/jenlooper)thực hiện. Dự án tìm hiểu cách phân tích văn bản giúp chúng ta đặt ra câu hỏi mới về những bài thơ quen thuộc, chẳng hạn điểm cảm xúc có thay đổi giữa các bài thơ gắn với những mùa khác nhau hay không. Điểm cảm xúc mô tả cách mô hình diễn giải văn bản: nó không xác định trạng thái tinh thần của tác giả, cũng không cho thấy một mùa nào đó gây ra thay đổi về giọng điệu.

Hãy dùng hướng dẫn này để thảo luận về các giai đoạn trong vòng đời, thay vì xem cách thiết lập dịch vụ cũ là hướng dẫn triển khai hiện hành:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) - để thu thập một tập dữ liệu phù hợp cho việc phân tích. Có thể dùng API ( ví dụ: [Poetry DB API](https://poetrydb.org/index.html)) hoặc thu thập dữ liệu từ các trang web  (ví dụ: [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) bằng các công cụ như [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) - giải thích cách định dạng, làm sạch và đơn giản hóa văn bản bằng các công cụ cơ bản như Visual Studio Code và Microsoft Excel.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) - giải thích cách nhập tập dữ liệu vào “Notebooks” để phân tích bằng các gói Python (như pandas, numpy và matplotlib) nhằm sắp xếp và trực quan hóa dữ liệu.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) - minh họa một tích hợp Text Analytics mang tính lịch sử. Hãy so sánh kết quả với cách con người đọc thơ và cân nhắc ảnh hưởng của ngôn ngữ hình tượng, bối cảnh lịch sử và thiên lệch trong lựa chọn đến việc diễn giải.

Phân tích cảm xúc và khai thác ý kiến Azure Language sẽ [ngừng hoạt động vào ngày 31 tháng 3 năm 2029](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). Hướng dẫn dịch vụ chỉ định Microsoft Foundry cho các dự án mới. Nếu muốn tìm hiểu riêng về chủ đề đó, hãy xem [AI tạo sinh dành cho người mới bắt đầu](https://github.com/microsoft/generative-ai-for-beginners); các bài học về đám mây trong khóa học này vẫn sử dụng Azure Machine Learning cổ điển.

Hãy dùng các kỹ thuật phân tích và trực quan hóa cục bộ đã học ở các bài trước để so sánh mẫu hình văn bản, ghi lại những điểm chưa chắc chắn và đề xuất một câu hỏi khác. Phần thảo luận này không yêu cầu triển khai lên đám mây.

> Bạn có thể sử dụng một số công cụ trong [bộ công cụ Nhân văn số](https://github.com/Digital-Humanities-Toolkit) để theo đuổi những hướng tìm hiểu này


## Khoa học dữ liệu + Phát triển bền vững

Trong hoạt động này, hãy vận dụng các bài học về vòng đời và trực quan hóa để đánh giá
một ví dụ địa không gian công khai. Bạn sẽ ghi lại một truy vấn có phạm vi giới hạn, diễn giải một
hình ảnh trực quan hóa và giải thích những hạn chế của nó. Chỉ cần dùng trình duyệt; bài tập
cũng có phương án phê bình ngoại tuyến nếu không thể sử dụng dịch vụ công khai.

| ![ Bản phác thảo do [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Khoa học dữ liệu và phát triển bền vững - _Bản phác thảo do [@nitya](https://twitter.com/nitya)_              |

Chương trình nghị sự [2030 vì sự phát triển bền vững](https://sdgs.un.org/2030agenda) - được tất cả các quốc gia thành viên Liên Hợp Quốc thông qua vào năm 2015 - xác định 17 mục tiêu, trong đó có những mục tiêu tập trung vào **Bảo vệ hành tinh** khỏi tình trạng suy thoái và tác động của biến đổi khí hậu. Sáng kiến [Microsoft Sustainability](https://www.microsoft.com/en-us/sustainability) hỗ trợ các mục tiêu này bằng cách tìm hiểu cách các giải pháp công nghệ có thể góp phần xây dựng một tương lai bền vững hơn, với [trọng tâm là 4 mục tiêu](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) - âm carbon, dương nước, không rác thải và đa dạng sinh học vào năm 2030.

Giải quyết những thách thức này đòi hỏi phải cân nhắc kỹ quy mô và bằng chứng.
Bắt đầu với [Danh mục Planetary Computer](https://planetarycomputer.microsoft.com/catalog)
và [Explorer](https://planetarycomputer.microsoft.com/explore), không cần môi trường điện toán trả phí. API
API [STAC](https://planetarycomputer.microsoft.com/docs/reference/stac/)
cho phép tìm kiếm siêu dữ liệu theo vị trí và ngày tháng. STAC là viết tắt của SpatioTemporal Asset
Catalog (Danh mục tài sản không-thời gian): một cách tiêu chuẩn để mô tả vị trí và thời điểm tồn tại của các quan sát địa không gian.

Để xem một ví dụ có phạm vi giới hạn, hãy kiểm tra
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
chọn một khu vực nhỏ quanh Seattle và khoảng thời gian trong tháng 7 năm 2023, rồi kết xuất một
cảnh. Ghi lại bộ sưu tập/ID mục, khu vực, ngày tháng, các băng tần và tùy chọn kết xuất.
Độ che phủ của mây, độ phân giải cảm biến, mùa và thang màu được chọn đều có thể ảnh hưởng đến
những gì bạn có thể suy luận. Một hình ảnh đơn lẻ không thể chứng minh xu hướng khí hậu.

Bài [tập](assignment.md) bao gồm một truy vấn siêu dữ liệu công khai cho một mục và một phương án minh họa cục bộ dự phòng. Không phương án nào yêu cầu đăng ký Azure hoặc tài khoản
Hub. Hãy đọc giấy phép của từng bộ sưu tập và ghi công nhà cung cấp trước khi sao chép
tài sản; quyền truy cập công khai không có nghĩa là mọi tập dữ liệu đều có cùng điều khoản sử dụng lại.
Việc tải xuống, xử lý và truyền tải các raster dung lượng lớn vẫn có thể tốn phí.
Các thao tác tải xuống raster dung lượng lớn, xử lý và truyền dữ liệu ra ngoài vẫn có thể tốn phí.

Vào ngày 11 tháng 12 năm 2026, API danh mục công khai trả về siêu dữ liệu của ví dụ có phạm vi giới hạn
và tệp `rendered_preview` PNG đã được tải xuống và kiểm tra bằng mắt.
Điều đó xác nhận quy trình xem trước cảnh đơn lẻ qua API công khai/chứ không xác nhận mọi bộ sưu tập hay
giao diện Explorer tương tác. Các trang Explorer của danh mục/chỉ trả về phần khung ứng dụng JavaScript; riêng điều đó không
thể **xác nhận** khả năng tương tác trên trình duyệt. Dịch vụ
[Planetary Computer Hub đã ngừng hoạt động vào ngày 6 tháng 6 năm 2024](https://github.com/microsoft/PlanetaryComputer/discussions/347);
thông báo ngừng hoạt động phân biệt dịch vụ điện toán được lưu trữ đó với dữ liệu và API công khai. Các hướng dẫn Hub cũ không phải là điều kiện tiên quyết cho bài học này.
Hướng dẫn Hub lịch sử không phải là điều kiện tiên quyết cho bài học này.
  
Hãy nghĩ xem bạn có thể sử dụng trực quan hóa dữ liệu như thế nào để làm nổi bật hoặc khuếch đại những hiểu biết hữu ích về các vấn đề như biến đổi khí hậu và nạn phá rừng. Hoặc hãy nghĩ xem những hiểu biết đó có thể được dùng để tạo ra trải nghiệm người dùng mới, khuyến khích thay đổi hành vi nhằm hướng đến lối sống bền vững hơn như thế nào. 

## Khoa học dữ liệu + Sinh viên

Chúng ta đã thảo luận về các ứng dụng thực tế trong công nghiệp và nghiên cứu, đồng thời tìm hiểu các ví dụ ứng dụng khoa học dữ liệu trong nhân văn số và phát triển bền vững. Vậy những người mới bắt đầu học khoa học dữ liệu có thể trau dồi kỹ năng và chia sẻ chuyên môn của mình như thế nào?

Dưới đây là một số ví dụ về dự án khoa học dữ liệu của sinh viên để truyền cảm hứng cho bạn.

 * [Trường hè Khoa học dữ liệu MSR](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) cùng với GitHub [dự án](https://github.com/msr-ds3) khám phá các chủ đề như:
    - [Thiên kiến chủng tộc trong việc cảnh sát sử dụng vũ lực](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [Github](https://github.com/msr-ds3/stop-question-frisk)
    - [Độ tin cậy của hệ thống tàu điện ngầm NYC](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [Github](https://github.com/msr-ds3/nyctransit)
 * [Số hóa văn hóa vật chất: Khám phá phân bố kinh tế - xã hội ở Sirkap](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)– của [Ornella Altunyan](https://twitter.com/ornelladotcom) và nhóm tại Claremont, sử dụng [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Thử thách

Hãy tìm các bài viết đề xuất những dự án khoa học dữ liệu phù hợp cho người mới bắt đầu, chẳng hạn như [50 lĩnh vực chủ đề này](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) hoặc [21 ý tưởng dự án này](https://www.intellspot.com/data-science-project-ideas) hoặc [16 dự án này có mã nguồn](https://data-flair.training/blogs/data-science-project-ideas/) để bạn có thể phân tích và biến tấu. Và đừng quên viết blog về hành trình học tập của mình, rồi chia sẻ những hiểu biết của bạn với tất cả chúng tôi.

## Bài kiểm tra sau bài giảng

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Ôn tập & Tự học

Bạn muốn tìm hiểu thêm các trường hợp ứng dụng? Dưới đây là một vài bài viết liên quan:

 * [17 ứng dụng và ví dụ về khoa học dữ liệu](https://builtin.com/data-science/data-science-applications-examples) – Tháng 7 năm 2021
 * [11 ứng dụng khoa học dữ liệu ngoạn mục trong thực tế](https://myblindbird.com/data-science-applications-real-world/) – Tháng 5 năm 2021
 * [Khoa học dữ liệu trong thực tế](https://towardsdatascience.com/data-science-in-the-real-world/home) – Tuyển tập bài viết
 * [12 ứng dụng khoa học dữ liệu trong thực tế kèm ví dụ](https://www.scaler.com/blog/data-science-applications/) – Tháng 5 năm 2024
 * Khoa học dữ liệu trong: [Giáo dục](https://data-flair.training/blogs/data-science-in-education/), [Nông nghiệp](https://data-flair.training/blogs/data-science-in-agriculture/), [Tài chính](https://data-flair.training/blogs/data-science-in-finance/), [Phim ảnh](https://data-flair.training/blogs/data-science-at-movies/), [Chăm sóc sức khỏe](https://onlinedegrees.sandiego.edu/data-science-health-care/) và nhiều lĩnh vực khác.

## Bài tập

[Khám phá tập dữ liệu của Máy tính Hành tinh](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->