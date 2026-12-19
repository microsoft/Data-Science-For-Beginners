# Định nghĩa Khoa học dữ liệu

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Định nghĩa Khoa học dữ liệu - _Ghi chú bằng hình vẽ của [@nitya](https://twitter.com/nitya)_               |

---

[![Video định nghĩa Khoa học dữ liệu](../../../../translated_images/vi/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Dữ liệu là gì?

Trong cuộc sống hằng ngày, chúng ta luôn được bao quanh bởi dữ liệu. Văn bản bạn đang đọc là dữ liệu. Danh sách số điện thoại của bạn bè trong điện thoại thông minh cũng là dữ liệu, cũng như thời gian hiện tại hiển thị trên đồng hồ của bạn. Là con người, chúng ta sử dụng dữ liệu một cách tự nhiên khi đếm số tiền mình có hoặc viết thư cho bạn bè.

Tuy nhiên, dữ liệu trở nên quan trọng hơn nhiều khi máy tính ra đời. Vai trò chính của máy tính là thực hiện tính toán, nhưng chúng cần dữ liệu để xử lý. Vì vậy, chúng ta cần hiểu cách máy tính lưu trữ và xử lý dữ liệu.

Với sự xuất hiện của Internet, vai trò của máy tính như thiết bị xử lý dữ liệu ngày càng tăng. Nếu để ý, ngày nay chúng ta sử dụng máy tính ngày càng nhiều để xử lý dữ liệu và giao tiếp, thay vì thực hiện các phép tính. Khi viết email cho bạn bè hoặc tìm kiếm thông tin trên Internet, về cơ bản chúng ta đang tạo, lưu trữ, truyền và thao tác với dữ liệu.
> Bạn có nhớ lần gần nhất mình dùng máy tính để thực sự tính toán điều gì đó không? 

## Khoa học dữ liệu là gì?

Trên [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **Khoa học dữ liệu** được định nghĩa là *một lĩnh vực khoa học sử dụng các phương pháp khoa học để trích xuất tri thức và những hiểu biết sâu sắc từ dữ liệu có cấu trúc và phi cấu trúc, đồng thời áp dụng tri thức và những hiểu biết có thể đưa vào hành động từ dữ liệu trong nhiều lĩnh vực ứng dụng*. 

Định nghĩa này nêu bật những khía cạnh quan trọng sau của khoa học dữ liệu:

* Mục tiêu chính của khoa học dữ liệu là **trích xuất tri thức** từ dữ liệu, nói cách khác là **hiểu** dữ liệu, tìm ra các mối quan hệ tiềm ẩn và xây dựng một **mô hình**.
* Khoa học dữ liệu sử dụng **các phương pháp khoa học**, như xác suất và thống kê. Trên thực tế, khi thuật ngữ *khoa học dữ liệu* mới được đưa ra, một số người cho rằng khoa học dữ liệu chỉ là một cái tên mới hoa mỹ cho thống kê. Ngày nay, rõ ràng lĩnh vực này rộng hơn nhiều.    
* Tri thức thu được cần được áp dụng để tạo ra những **hiểu biết có thể đưa vào hành động**, tức là những hiểu biết thực tế có thể áp dụng vào các tình huống kinh doanh cụ thể.
* Chúng ta cần có khả năng xử lý cả dữ liệu **có cấu trúc** và **phi cấu trúc** . Chúng ta sẽ trở lại thảo luận về các loại dữ liệu khác nhau ở phần sau của khóa học.
* **Lĩnh vực ứng dụng** là một khái niệm quan trọng, và các nhà khoa học dữ liệu thường cần có ít nhất một mức độ chuyên môn nhất định trong lĩnh vực của vấn đề, chẳng hạn như tài chính, y học, tiếp thị, v.v.

> Một khía cạnh quan trọng khác của Khoa học dữ liệu là nghiên cứu cách thu thập, lưu trữ và xử lý dữ liệu bằng máy tính. Trong khi thống kê cung cấp nền tảng toán học, khoa học dữ liệu áp dụng các khái niệm toán học để thực sự rút ra hiểu biết từ dữ liệu.

Một trong những cách (được cho là của [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) để nhìn nhận khoa học dữ liệu là xem nó như một mô hình khoa học riêng biệt:

* **Thực nghiệm**, trong đó chúng ta chủ yếu dựa vào quan sát và kết quả thí nghiệm
* **Lý thuyết**, trong đó các khái niệm mới xuất hiện từ tri thức khoa học hiện có
* **Tính toán**, trong đó chúng ta khám phá các nguyên lý mới dựa trên những thí nghiệm tính toán
* **Dựa trên dữ liệu**, dựa trên việc khám phá các mối quan hệ và quy luật trong dữ liệu  

## Các lĩnh vực liên quan khác

Vì dữ liệu hiện diện khắp nơi, bản thân khoa học dữ liệu cũng là một lĩnh vực rộng lớn, liên quan đến nhiều ngành khác.

<dl>
<dt>Cơ sở dữ liệu</dt>
<dd>
Một yếu tố quan trọng cần cân nhắc là <b>cách lưu trữ</b> dữ liệu, tức là cách tổ chức dữ liệu sao cho xử lý nhanh hơn. Có nhiều loại cơ sở dữ liệu khác nhau để lưu trữ dữ liệu có cấu trúc và phi cấu trúc, mà <a href="../../2-Working-With-Data/README.md">chúng ta sẽ tìm hiểu trong khóa học này</a>.
</dd>
<dt>Dữ liệu lớn</dt>
<dd>
Chúng ta thường cần lưu trữ và xử lý lượng dữ liệu rất lớn có cấu trúc tương đối đơn giản. Có những phương pháp và công cụ chuyên biệt để lưu trữ dữ liệu đó theo cách phân tán trên một cụm máy tính và xử lý dữ liệu hiệu quả.
</dd>
<dt>Học máy</dt>
<dd>
Một cách để hiểu dữ liệu là <b>xây dựng một mô hình</b> có thể dự đoán kết quả mong muốn. Việc phát triển mô hình từ dữ liệu được gọi là <b>học máy</b>. <a href="https://aka.ms/ml-beginners">Chương trình Học máy cho Người mới bắt đầu</a> để tìm hiểu thêm về lĩnh vực này.
</dd>
<dt>Trí tuệ nhân tạo</dt>
<dd>
Trí tuệ nhân tạo (AI) phát triển các hệ thống thực hiện những nhiệm vụ như suy luận, nhận thức và xử lý ngôn ngữ. Một số phương pháp sử dụng các mô hình được huấn luyện; những phương pháp khác sử dụng các quy tắc tường minh. Học máy là một lĩnh vực của AI. Các hệ thống này có thể giúp trích xuất thông tin có cấu trúc từ văn bản hoặc hình ảnh, nhưng những dự đoán của chúng không thể hiện sự thấu hiểu như con người.
</dd>
<dt>Trực quan hóa</dt>
<dd>
Con người không thể hiểu nổi lượng dữ liệu khổng lồ, nhưng khi tạo ra những hình ảnh trực quan hữu ích từ dữ liệu đó, chúng ta có thể hiểu dữ liệu rõ hơn và rút ra một số kết luận. Vì vậy, điều quan trọng là phải biết nhiều cách trực quan hóa thông tin — nội dung mà chúng ta sẽ đề cập trong <a href="../../3-Data-Visualization/README.md">Phần 3</a> của khóa học. Các lĩnh vực liên quan còn bao gồm <b>đồ họa thông tin</b>, và <b>Tương tác người-máy</b> nói chung. 
</dd>
</dl>

## Các loại dữ liệu

Như chúng ta đã đề cập, dữ liệu ở khắp mọi nơi. Việc phân biệt giữa **có cấu trúc** và **phi cấu trúc** các dạng biểu diễn. Dữ liệu có cấu trúc tuân theo một lược đồ được xác định rõ, thường là một bảng hoặc tập hợp các bảng. Nội dung phi cấu trúc, chẳng hạn như văn xuôi hoặc hình ảnh, không trực tiếp tuân theo lược đồ dạng bảng. **bán cấu trúc** dữ liệu sử dụng các đặc điểm như trường có tên hoặc thẻ mà không nhất thiết phải dùng chung một bố cục bảng cố định. Một tệp có thể chứa bất kỳ dạng biểu diễn nào trong số này.

| Có cấu trúc                                                                   | Bán cấu trúc                                                                                | Phi cấu trúc                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Danh sách người cùng số điện thoại của họ                                      | Các trang Wikipedia có liên kết                                                                     | Văn bản của Encyclopaedia Britannica        |
| Nhiệt độ trong tất cả các phòng của một tòa nhà, được ghi lại mỗi phút trong 20 năm qua | Tập hợp các bài báo khoa học ở định dạng JSON, gồm tác giả, ngày xuất bản và tóm tắt | Thư mục chia sẻ chứa tài liệu của công ty     |
| Số lượt khách vào một tòa nhà theo giờ                              | Các trang trên Internet                                                                                 | Hình ảnh được sử dụng với sự cho phép             |

## Lấy dữ liệu ở đâu

Có rất nhiều nguồn dữ liệu và không thể liệt kê tất cả! Tuy nhiên, hãy đề cập đến một số nguồn dữ liệu điển hình:

* **Có cấu trúc**
  - **Internet vạn vật** (IoT), bao gồm dữ liệu từ các cảm biến khác nhau, chẳng hạn như cảm biến nhiệt độ hoặc áp suất, cung cấp rất nhiều dữ liệu hữu ích. Ví dụ: nếu một tòa nhà văn phòng được trang bị cảm biến IoT, chúng ta có thể tự động điều khiển hệ thống sưởi và chiếu sáng để giảm thiểu chi phí. 
  - **Khảo sát** mà chúng tôi yêu cầu người dùng hoàn thành sau khi mua hàng hoặc sau khi truy cập một trang web.
  - **Phân tích hành vi** chẳng hạn có thể giúp chúng ta hiểu người dùng đi sâu vào một trang web đến mức nào và lý do thường gặp khiến họ rời khỏi trang web là gì.
* **Phi cấu trúc**
  - **Văn bản** có thể là nguồn thông tin chuyên sâu phong phú, chẳng hạn như **điểm số cảm xúc tổng thể**, hoặc trích xuất từ khóa và ý nghĩa ngữ nghĩa.
  - **Hình ảnh** hoặc **video**. Video từ camera giám sát có thể được dùng để ước tính lưu lượng giao thông trên đường và thông báo cho mọi người về khả năng xảy ra ùn tắc.
* **Bán cấu trúc**
  - Máy chủ web ghi **nhật ký**, chẳng hạn như các bản ghi JSON, có thể giúp đếm số yêu cầu đến các trang khác nhau. Chỉ riêng dấu thời gian của một yêu cầu không cho chúng ta biết ai đó đã đọc một trang trong bao lâu.
  - **Các bản ghi mạng xã hội** có thể mô tả các mối liên hệ và tương tác. Chúng không xác định tính cách hay ý định của một người. Chỉ thu thập và phân tích dữ liệu cá nhân khi có mục đích phù hợp và được cho phép.

Khi biết các nguồn dữ liệu có thể có, bạn có thể nghĩ đến những tình huống khác nhau mà các kỹ thuật khoa học dữ liệu có thể được áp dụng để hiểu rõ tình hình hơn và cải thiện quy trình kinh doanh. 

## Bạn có thể làm gì với dữ liệu

Trong Khoa học dữ liệu, chúng ta tập trung vào các bước sau trong hành trình của dữ liệu:

<dl>
<dt>1) Thu thập dữ liệu</dt>
<dd>
Bước đầu tiên là thu thập dữ liệu. Trong nhiều trường hợp, đây có thể là một quy trình đơn giản, chẳng hạn như dữ liệu được gửi từ ứng dụng web đến cơ sở dữ liệu; nhưng đôi khi chúng ta cần sử dụng các kỹ thuật đặc biệt. Ví dụ, lượng dữ liệu từ cảm biến IoT có thể rất lớn, vì vậy nên sử dụng các điểm cuối đệm như IoT Hub để thu thập toàn bộ dữ liệu trước khi xử lý thêm.
</dd>
<dt>2) Lưu trữ dữ liệu</dt>
<dd>
Việc lưu trữ dữ liệu có thể là một thách thức, đặc biệt khi nói đến dữ liệu lớn. Khi quyết định cách lưu trữ dữ liệu, bạn nên dự đoán cách mình muốn truy vấn dữ liệu trong tương lai. Có một số cách lưu trữ dữ liệu:
<ul>
<li>Cơ sở dữ liệu quan hệ lưu trữ một tập hợp các bảng và sử dụng một ngôn ngữ đặc biệt gọi là SQL để truy vấn chúng. Thông thường, các bảng được sắp xếp thành những nhóm khác nhau gọi là lược đồ. Trong nhiều trường hợp, chúng ta cần chuyển đổi dữ liệu từ dạng ban đầu để phù hợp với lược đồ.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> hệ thống có thể lưu trữ tài liệu, cặp khóa-giá trị, đồ thị hoặc các mô hình khác. Ví dụ, Azure Cosmos DB for NoSQL lưu trữ tài liệu JSON và hỗ trợ các truy vấn tương tự SQL. Việc xác thực lược đồ, phép nối và các ràng buộc quan hệ khác nhau tùy theo sản phẩm; lược đồ linh hoạt không loại bỏ nhu cầu xác thực dữ liệu.</li>
<li>Một <a href="https://en.wikipedia.org/wiki/Data_lake">hồ dữ liệu</a> có thể chứa dữ liệu có cấu trúc, bán cấu trúc và phi cấu trúc ở dạng ban đầu hoặc đã xử lý. Các tập hợp dữ liệu lớn có thể cần đến xử lý phân tán. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, chẳng hạn, là một định dạng hướng cột dành cho dữ liệu dạng bảng có cấu trúc, thường được lưu trữ trong hồ dữ liệu.</li>
</ul>
</dd>
<dt>3) Xử lý dữ liệu</dt>
<dd>
Đây là phần thú vị nhất trong hành trình dữ liệu, bao gồm việc chuyển đổi dữ liệu từ dạng ban đầu sang dạng có thể dùng để trực quan hóa/huấn luyện mô hình. Khi xử lý dữ liệu phi cấu trúc như văn bản hoặc hình ảnh, chúng ta có thể cần dùng một số kỹ thuật AI để trích xuất <b>đặc trưng</b> từ dữ liệu, qua đó chuyển đổi dữ liệu thành dạng có cấu trúc.
</dd>
<dt>4) Trực quan hóa / Nhận định của con người</dt>
<dd>
Thông thường, để hiểu dữ liệu, chúng ta cần trực quan hóa dữ liệu đó. Các cách trực quan hóa khác nhau có thể làm lộ ra những mẫu hình, khoảng trống hoặc giá trị bất ngờ. Các kỹ thuật thống kê giúp đánh giá giả thuyết và định lượng mối liên hệ, nhưng mối tương quan quan sát được không chứng minh quan hệ nhân quả.
</dd>
<dt>5) Huấn luyện mô hình dự đoán</dt>
<dd>
Vì mục tiêu cuối cùng của khoa học dữ liệu là có thể đưa ra quyết định dựa trên dữ liệu, chúng ta có thể muốn sử dụng các kỹ thuật <a href="http://github.com/microsoft/ml-for-beginners">Học máy</a> để xây dựng một mô hình dự đoán. Sau đó, chúng ta có thể dùng mô hình này để đưa ra dự đoán bằng các tập dữ liệu mới có cấu trúc tương tự.
</dd>
</dl>

Tất nhiên, tùy vào dữ liệu thực tế, một số bước có thể không cần thiết (ví dụ: khi chúng ta đã có dữ liệu trong cơ sở dữ liệu hoặc không cần huấn luyện mô hình), hoặc một số bước có thể được lặp lại nhiều lần (chẳng hạn như xử lý dữ liệu).

## Số hóa và chuyển đổi số

Trong thập kỷ qua, nhiều doanh nghiệp bắt đầu hiểu được tầm quan trọng của dữ liệu khi đưa ra quyết định kinh doanh. Để áp dụng các nguyên tắc khoa học dữ liệu vào việc điều hành doanh nghiệp, trước tiên cần thu thập dữ liệu, tức là chuyển các quy trình kinh doanh sang dạng số. Việc này được gọi là **số hóa**.  Việc áp dụng các kỹ thuật khoa học dữ liệu vào dữ liệu này để định hướng quyết định có thể giúp tăng năng suất đáng kể (hoặc thậm chí thay đổi hướng kinh doanh), được gọi là **chuyển đổi số**.

Hãy xét một ví dụ. Giả sử chúng ta có một khóa học khoa học dữ liệu (như khóa học này) được giảng dạy trực tuyến cho học viên, và chúng ta muốn sử dụng khoa học dữ liệu để cải thiện khóa học. Chúng ta có thể làm điều đó như thế nào?

Chúng ta có thể bắt đầu bằng câu hỏi «Có thể số hóa điều gì?». Cách đơn giản nhất là đo thời gian mỗi học viên hoàn thành từng mô-đun và đánh giá kiến thức thu được bằng một bài kiểm tra trắc nghiệm ở cuối mỗi mô-đun. Bằng cách tính thời gian hoàn thành trung bình của tất cả học viên, chúng ta có thể tìm ra những mô-đun gây khó khăn nhất cho học viên và tìm cách đơn giản hóa chúng.

> Bạn có thể cho rằng cách tiếp cận này không lý tưởng vì các mô-đun có thể có độ dài khác nhau. Có lẽ sẽ công bằng hơn nếu chia thời gian cho độ dài của mô-đun (tính bằng số ký tự)rồi so sánh các giá trị đó.

Khi bắt đầu phân tích kết quả của các bài kiểm tra trắc nghiệm, chúng ta có thể thử xác định những khái niệm nào học sinh gặp khó khăn khi tìm hiểu, rồi dùng thông tin đó để cải thiện nội dung. Để làm vậy, chúng ta cần thiết kế bài kiểm tra sao cho mỗi câu hỏi tương ứng với một khái niệm hoặc một phần kiến thức nhất định.

Chúng ta cũng có thể so sánh các kiểu hoàn thành giữa những điều kiện học tập, chẳng hạn như loại thiết bị hoặc khả năng tiếp cận không gian học tập yên tĩnh, khi có thể thu thập thông tin đó một cách phù hợp. Chỉ riêng thời gian hoàn thành không phản ánh năng lực: kinh nghiệm trước đó, khả năng tiếp cận, các gián đoạn và kết nối mạng đều có thể ảnh hưởng đến thời gian này. Hãy kết hợp các phép đo với phản hồi tự nguyện của người học trước khi điều chỉnh khóa học, thay vì loại trừ người học dựa trên độ tuổi hoặc một nhóm nhân khẩu học khác.

## Mục tiêu học tập và kiến thức tiên quyết

Bạn sẽ mô tả quy trình khoa học dữ liệu, phân biệt một quan sát với một kết luận có căn cứ, và theo dõi một ví dụ văn bản từ khâu thu thập đến khâu trực quan hóa. Không yêu cầu kiến thức thống kê trước đó; biết Python cơ bản sẽ hữu ích khi sử dụng sổ tay tùy chọn. Hãy sử dụng phiên bản gốc của [hướng dẫn cài đặt](../../INSTALLATION.md).

Trước khi thu thập dữ liệu, hãy xác định mục đích, quyền truy cập và thời gian lưu giữ. Một phân tích hữu ích có thể dừng lại ở việc tạo ra một hình ảnh trực quan rõ ràng hoặc đưa ra quyết định; không phải lúc nào cũng cần huấn luyện mô hình dự đoán.

## 🚀 Thử thách

### Thiết lập và kết quả mong đợi

Làm theo hướng dẫn gốc về [cài đặt](../../INSTALLATION.md) và cài đặt các yêu cầu của hướng dẫn đó trước khi chọn kernel cho notebook. Chạy từng notebook từ thư mục riêng của nó. Theo mặc định, cần có quyền truy cập Wikipedia trực tiếp; notebook giải thích cách cung cấp một bài viết HTML đã lưu với `WIKIPEDIA_HTML` khi ngoại tuyến. Bài viết không truy cập được đồng nghĩa với bước thu thập dữ liệu bị chặn, chứ không phải một phân tích thành công nhưng cho kết quả rỗng.

Sổ tay tạo ra văn bản bài viết không rỗng, điểm số từ khóa, biểu đồ cột và đám mây từ trong `outputs` (hoặc `COURSE_OUTPUT_DIR`). Sổ tay không bao giờ ghi đè hình minh họa được theo dõi. [sổ tay tham khảo](solution/notebook.ipynb) phân tích Machine Learning; thứ hạng phụ thuộc vào bài viết được truy xuất. Hãy so sánh ít nhất ba cụm từ và giải thích vì sao điểm số từ khóa không phải là kết luận khoa học.

Trong thử thách này, chúng ta sẽ tìm các khái niệm liên quan đến lĩnh vực Khoa học Dữ liệu bằng cách xem xét văn bản. Chúng ta sẽ tải xuống và xử lý văn bản từ một bài viết Wikipedia về Khoa học Dữ liệu, sau đó tạo một đám mây từ như sau:

![Đám mây từ về Khoa học Dữ liệu](../../../../translated_images/vi/ds_wordcloud.664a7c07dca57de0.webp)

Truy cập [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') để xem qua mã. Bạn cũng có thể chạy mã và xem cách mã thực hiện mọi phép biến đổi dữ liệu trong thời gian thực. 

> Nếu bạn chưa biết cách chạy mã trong Jupyter Notebook, hãy xem [bài viết này](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Bài tập

* **Nhiệm vụ 1**: Chỉnh sửa mã ở trên để tìm các khái niệm liên quan đến lĩnh vực **Dữ liệu lớn** và **Học máy**
* **Nhiệm vụ 2**: [Suy nghĩ về các tình huống trong Khoa học Dữ liệu](assignment.md)

## Lời cảm ơn

Bài học này được biên soạn với ♥️ bởi [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->