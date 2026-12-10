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
Một vấn đề quan trọng cần xem xét là <b>cách lưu trữ</b> dữ liệu, tức là cách cấu trúc dữ liệu để có thể xử lý nhanh hơn. Có nhiều loại cơ sở dữ liệu lưu trữ dữ liệu có cấu trúc và phi cấu trúc, <a href="../../2-Working-With-Data/README.md">mà chúng ta sẽ tìm hiểu trong khóa học</a>.
</dd>
<dt>Dữ liệu lớn</dt>
<dd>
Chúng ta thường cần lưu trữ và xử lý lượng dữ liệu rất lớn có cấu trúc tương đối đơn giản. Có những phương pháp và công cụ chuyên biệt để lưu trữ dữ liệu đó theo cách phân tán trên một cụm máy tính và xử lý hiệu quả.
</dd>
<dt>Học máy</dt>
<dd>
Một cách để hiểu dữ liệu là <b>xây dựng một mô hình</b> có khả năng dự đoán kết quả mong muốn. Việc phát triển mô hình từ dữ liệu được gọi là <b>học máy</b>. Bạn có thể tham khảo giáo trình <a href="https://aka.ms/ml-beginners">Học máy cho người mới bắt đầu</a> của chúng tôi để tìm hiểu thêm về lĩnh vực này.
</dd>
<dt>Trí tuệ nhân tạo</dt>
<dd>
Trí tuệ nhân tạo (AI) cũng dựa vào dữ liệu và bao gồm việc xây dựng các mô hình có độ phức tạp cao mô phỏng quá trình tư duy của con người. Học máy là một lĩnh vực của AI. Các phương pháp AI thường cho phép chúng ta biến dữ liệu phi cấu trúc (ví dụ: ngôn ngữ tự nhiên) thành những hiểu biết có cấu trúc.
</dd>
<dt>Trực quan hóa</dt>
<dd>
Con người khó có thể hiểu được lượng dữ liệu khổng lồ, nhưng khi tạo ra các hình ảnh trực quan hữu ích từ dữ liệu đó, chúng ta có thể hiểu dữ liệu rõ hơn và rút ra một số kết luận. Do đó, điều quan trọng là biết nhiều cách trực quan hóa thông tin, nội dung mà chúng ta sẽ đề cập trong <a href="../../3-Data-Visualization/README.md">Phần 3</a> của khóa học. Các lĩnh vực liên quan cũng bao gồm <b>đồ họa thông tin</b>và <b>tương tác người - máy tính</b> nói chung. 
</dd>
</dl>

## Các loại dữ liệu

Như đã đề cập, dữ liệu có ở khắp mọi nơi. Chúng ta chỉ cần thu thập dữ liệu đúng cách!  Việc phân biệt dữ liệu **có cấu trúc** và **phi cấu trúc** rất hữu ích. Loại thứ nhất thường được biểu diễn dưới dạng có cấu trúc rõ ràng, thường là một hoặc nhiều bảng, trong khi loại thứ hai chỉ là một tập hợp tệp. Đôi khi chúng ta cũng nói đến dữ liệu **bán cấu trúc** , có một dạng cấu trúc nào đó nhưng cấu trúc này có thể rất khác nhau.

| Có cấu trúc                                                                   | Bán cấu trúc                                                                                | Phi cấu trúc                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Danh sách người cùng số điện thoại của họ                                      | Các trang Wikipedia có liên kết                                                                     | Văn bản của Encyclopedia Britannica        |
| Nhiệt độ trong tất cả các phòng của một tòa nhà tại mỗi phút trong 20 năm qua | Tập hợp các bài báo khoa học ở định dạng JSON, kèm tác giả, ngày xuất bản và phần tóm tắt | Kho chia sẻ tệp chứa tài liệu doanh nghiệp     |
| Dữ liệu về tuổi và giới tính của tất cả những người vào tòa nhà                  | Các trang Internet                                                                                 | Luồng video thô từ camera giám sát |

## Lấy dữ liệu ở đâu

Có rất nhiều nguồn dữ liệu và không thể liệt kê tất cả! Tuy nhiên, hãy đề cập đến một số nguồn dữ liệu điển hình:

* **Có cấu trúc**
  - **Internet vạn vật** (IoT), bao gồm dữ liệu từ nhiều cảm biến khác nhau như cảm biến nhiệt độ hoặc áp suất, cung cấp rất nhiều dữ liệu hữu ích. Ví dụ, nếu một tòa nhà văn phòng được trang bị cảm biến IoT, chúng ta có thể tự động điều khiển hệ thống sưởi và chiếu sáng để giảm thiểu chi phí. 
  - **Khảo sát** mà chúng ta yêu cầu người dùng hoàn thành sau khi mua hàng hoặc truy cập một trang web.
  - **Phân tích hành vi** có thể giúp chúng ta hiểu, chẳng hạn, người dùng tương tác sâu đến mức nào với một trang web và lý do thường gặp khiến họ rời đi.
* **Phi cấu trúc**
  - **Văn bản** có thể là nguồn thông tin phong phú, chẳng hạn để xác định **điểm cảm xúc**, tổng thể hoặc trích xuất từ khóa và ý nghĩa ngữ nghĩa.
  - **Hình ảnh** hoặc **video**. Video từ camera giám sát có thể được dùng để ước tính lưu lượng trên đường và thông báo cho mọi người về khả năng xảy ra ùn tắc.
  - Các **nhật ký** của máy chủ web có thể được dùng để tìm hiểu những trang nào trên trang web của chúng ta được truy cập thường xuyên nhất và trong bao lâu.
* Bán cấu trúc
  - **Mạng xã hội** với các đồ thị có thể là nguồn dữ liệu rất tốt về tính cách người dùng và hiệu quả tiềm năng trong việc lan truyền thông tin.
  - Khi có một tập ảnh từ một bữa tiệc, chúng ta có thể thử trích xuất dữ liệu về **động lực nhóm** bằng cách xây dựng đồ thị của những người chụp ảnh cùng nhau.

Khi biết các nguồn dữ liệu có thể có, bạn có thể nghĩ đến những tình huống khác nhau mà các kỹ thuật khoa học dữ liệu có thể được áp dụng để hiểu rõ tình hình hơn và cải thiện quy trình kinh doanh. 

## Bạn có thể làm gì với dữ liệu

Trong Khoa học dữ liệu, chúng ta tập trung vào các bước sau trong hành trình của dữ liệu:

<dl>
<dt>1) Thu thập dữ liệu</dt>
<dd>
Bước đầu tiên là thu thập dữ liệu. Trong nhiều trường hợp, đây có thể là một quá trình đơn giản, chẳng hạn như dữ liệu được chuyển vào cơ sở dữ liệu từ một ứng dụng web, nhưng đôi khi chúng ta cần sử dụng các kỹ thuật đặc biệt. Ví dụ, dữ liệu từ cảm biến IoT có thể có khối lượng quá lớn; một cách làm tốt là sử dụng các điểm cuối có bộ đệm như IoT Hub để thu thập toàn bộ dữ liệu trước khi xử lý tiếp.
</dd>
<dt>2) Lưu trữ dữ liệu</dt>
<dd>
Việc lưu trữ dữ liệu có thể là một thách thức, đặc biệt khi nói đến dữ liệu lớn. Khi quyết định cách lưu trữ dữ liệu, bạn nên dự kiến cách mình muốn truy vấn dữ liệu trong tương lai. Có một số cách lưu trữ dữ liệu:
<ul>
<li>Cơ sở dữ liệu quan hệ lưu trữ một tập hợp các bảng và sử dụng một ngôn ngữ đặc biệt gọi là SQL để truy vấn chúng. Thông thường, các bảng được tổ chức thành những nhóm khác nhau gọi là lược đồ. Trong nhiều trường hợp, chúng ta cần chuyển đổi dữ liệu từ dạng ban đầu để phù hợp với lược đồ.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Cơ sở dữ liệu NoSQL</a> , chẳng hạn như <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, không áp đặt lược đồ lên dữ liệu và cho phép lưu trữ dữ liệu phức tạp hơn, chẳng hạn như tài liệu JSON phân cấp hoặc đồ thị. Tuy nhiên, cơ sở dữ liệu NoSQL không có khả năng truy vấn phong phú như SQL và không thể áp đặt tính toàn vẹn tham chiếu, tức là các quy tắc về cách dữ liệu được cấu trúc trong các bảng và quản lý mối quan hệ giữa các bảng.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Hồ dữ liệu</a> được dùng để lưu trữ các tập dữ liệu lớn ở dạng thô, phi cấu trúc. Hồ dữ liệu thường được sử dụng với dữ liệu lớn, khi toàn bộ dữ liệu không thể chứa trên một máy và phải được lưu trữ, xử lý bởi một cụm máy chủ. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> là định dạng dữ liệu thường được sử dụng cùng với dữ liệu lớn.</li> 
</ul>
</dd>
<dt>3) Xử lý dữ liệu</dt>
<dd>
Đây là phần thú vị nhất trong hành trình của dữ liệu, bao gồm việc chuyển đổi dữ liệu từ dạng ban đầu sang dạng có thể dùng để trực quan hóa/huấn luyện mô hình. Khi xử lý dữ liệu phi cấu trúc như văn bản hoặc hình ảnh, chúng ta có thể cần sử dụng một số kỹ thuật AI để trích xuất <b>đặc trưng</b> từ dữ liệu, qua đó chuyển dữ liệu sang dạng có cấu trúc.
</dd>
<dt>4) Trực quan hóa / Hiểu biết của con người</dt>
<dd>
Thông thường, để hiểu dữ liệu, chúng ta cần trực quan hóa dữ liệu. Với nhiều kỹ thuật trực quan hóa khác nhau trong bộ công cụ, chúng ta có thể tìm được cách nhìn phù hợp để rút ra hiểu biết. Một nhà khoa học dữ liệu thường cần «chơi với dữ liệu», trực quan hóa dữ liệu nhiều lần và tìm kiếm các mối quan hệ. Chúng ta cũng có thể sử dụng các kỹ thuật thống kê để kiểm định giả thuyết hoặc chứng minh mối tương quan giữa các phần dữ liệu khác nhau.   
</dd>
<dt>5) Huấn luyện mô hình dự đoán</dt>
<dd>
Vì mục tiêu cuối cùng của khoa học dữ liệu là có thể đưa ra quyết định dựa trên dữ liệu, chúng ta có thể muốn sử dụng các kỹ thuật <a href="http://github.com/microsoft/ml-for-beginners">học máy</a> để xây dựng mô hình dự đoán. Sau đó, chúng ta có thể dùng mô hình này để đưa ra dự đoán với các tập dữ liệu mới có cấu trúc tương tự.
</dd>
</dl>

Tất nhiên, tùy vào dữ liệu thực tế, một số bước có thể không cần thiết (ví dụ: khi chúng ta đã có dữ liệu trong cơ sở dữ liệu hoặc không cần huấn luyện mô hình), hoặc một số bước có thể được lặp lại nhiều lần (chẳng hạn như xử lý dữ liệu).

## Số hóa và chuyển đổi số

Trong thập kỷ qua, nhiều doanh nghiệp bắt đầu hiểu được tầm quan trọng của dữ liệu khi đưa ra quyết định kinh doanh. Để áp dụng các nguyên tắc khoa học dữ liệu vào việc điều hành doanh nghiệp, trước tiên cần thu thập dữ liệu, tức là chuyển các quy trình kinh doanh sang dạng số. Việc này được gọi là **số hóa**.  Việc áp dụng các kỹ thuật khoa học dữ liệu vào dữ liệu này để định hướng quyết định có thể giúp tăng năng suất đáng kể (hoặc thậm chí thay đổi hướng kinh doanh), được gọi là **chuyển đổi số**.

Hãy xét một ví dụ. Giả sử chúng ta có một khóa học khoa học dữ liệu (như khóa học này) được giảng dạy trực tuyến cho học viên, và chúng ta muốn sử dụng khoa học dữ liệu để cải thiện khóa học. Chúng ta có thể làm điều đó như thế nào?

Chúng ta có thể bắt đầu bằng câu hỏi «Có thể số hóa điều gì?». Cách đơn giản nhất là đo thời gian mỗi học viên hoàn thành từng mô-đun và đánh giá kiến thức thu được bằng một bài kiểm tra trắc nghiệm ở cuối mỗi mô-đun. Bằng cách tính thời gian hoàn thành trung bình của tất cả học viên, chúng ta có thể tìm ra những mô-đun gây khó khăn nhất cho học viên và tìm cách đơn giản hóa chúng.

> Bạn có thể cho rằng cách tiếp cận này không lý tưởng vì các mô-đun có thể có độ dài khác nhau. Có lẽ sẽ công bằng hơn nếu chia thời gian cho độ dài của mô-đun (tính bằng số ký tự)rồi so sánh các giá trị đó.

Khi bắt đầu phân tích kết quả của các bài kiểm tra trắc nghiệm, chúng ta có thể thử xác định những khái niệm nào học sinh gặp khó khăn khi tìm hiểu, rồi dùng thông tin đó để cải thiện nội dung. Để làm vậy, chúng ta cần thiết kế bài kiểm tra sao cho mỗi câu hỏi tương ứng với một khái niệm hoặc một phần kiến thức nhất định.

Nếu muốn phân tích phức tạp hơn nữa, chúng ta có thể vẽ biểu đồ thời gian dành cho mỗi mô-đun theo nhóm tuổi của học sinh. Chúng ta có thể phát hiện ra rằng ở một số nhóm tuổi, học sinh mất quá nhiều thời gian để hoàn thành mô-đun, hoặc bỏ dở trước khi hoàn thành. Điều này có thể giúp chúng ta đưa ra khuyến nghị về độ tuổi phù hợp cho mô-đun, đồng thời giảm thiểu sự không hài lòng của mọi người do kỳ vọng không đúng.

## 🚀 Thử thách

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