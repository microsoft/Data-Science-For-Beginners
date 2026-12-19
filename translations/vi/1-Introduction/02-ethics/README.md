# Giới thiệu về đạo đức dữ liệu

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Đạo đức trong khoa học dữ liệu - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

---

Tất cả chúng ta đều là công dân dữ liệu, sống trong một thế giới được dữ liệu hóa.

Các thị trường dữ liệu cho phép tổ chức trao đổi tập dữ liệu. Với tư cách là **Nhà phát triển ứng dụng**, chúng ta có thể tích hợp những thông tin chi tiết dựa trên dữ liệu và hoạt động tự động hóa dựa trên thuật toán vào trải nghiệm người dùng, nhưng việc dữ liệu sẵn có không đồng nghĩa với việc được phép sử dụng, dữ liệu có chất lượng hay phù hợp. Chúng ta cũng phải cân nhắc những tác hại tiềm ẩn khi thuật toán được sử dụng ở quy mô lớn.

Đối với **Nhà khoa học dữ liệu**, các bộ sưu tập lớn gồm dữ liệu cá nhân và hành vi cho phép lập hồ sơ chi tiết. Những hồ sơ này có thể ảnh hưởng đến các quyết định mà mọi người không hiểu rõ cách thức. Điều này đặt ra những câu hỏi về quyền riêng tư, quyền tự chủ, sự đồng thuận có hiểu biết và liệu việc thu thập dữ liệu có thực sự cần thiết hay không. Các nguyên tắc ở đây không phụ thuộc vào một dự báo cụ thể về khối lượng dữ liệu toàn cầu.

Đạo đức dữ liệu là _những rào chắn cần thiết_ cho khoa học và kỹ thuật dữ liệu, giúp chúng ta giảm thiểu tác hại tiềm ẩn và những hậu quả ngoài ý muốn. Hình minh họa Gartner năm 2020 dưới đây là ví dụ lịch sử về sự quan tâm của ngành đối với các vấn đề này, không phải dự báo hiện tại.

![Chu kỳ cường điệu về AI của Gartner - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Trong bài học này, chúng ta sẽ khám phá lĩnh vực đạo đức dữ liệu đầy hấp dẫn - từ các khái niệm cốt lõi và thách thức đến nghiên cứu tình huống và các khái niệm AI ứng dụng như quản trị - qua đó giúp hình thành văn hóa đạo đức trong các nhóm và tổ chức làm việc với dữ liệu và AI.




## Mục tiêu học tập và kiến thức tiên quyết

Dựa trên quy trình khoa học dữ liệu ở bài học 01 để xác định những người chịu ảnh hưởng, phân biệt mối quan ngại về đạo đức với kết luận pháp lý và đề xuất các biện pháp bảo vệ thiết thực. Không cần lập trình hay tài khoản. Các ví dụ lịch sử minh họa cho những nguyên tắc, không phải tư vấn pháp lý hiện hành.

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Các định nghĩa cơ bản

Trước tiên, hãy tìm hiểu thuật ngữ cơ bản.

Từ "đạo đức" bắt nguồn từ [từ tiếng Hy Lạp "ethikos"](https://en.wikipedia.org/wiki/Ethics) (và gốc từ "ethos") có nghĩa là _tính cách hoặc bản chất đạo đức_. 

**Đạo đức** liên quan đến các giá trị chung và nguyên tắc đạo đức chi phối hành vi của chúng ta trong xã hội. Đạo đức không dựa trên luật pháp mà dựa trên
các chuẩn mực được chấp nhận rộng rãi về điều gì là "đúng hay sai". Tuy nhiên, những cân nhắc về đạo đức có thể ảnh hưởng đến các sáng kiến quản trị doanh nghiệp và quy định của chính phủ, qua đó tạo thêm động lực để tuân thủ.

**Đạo đức dữ liệu** là một [nhánh đạo đức mới](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) "nghiên cứu và đánh giá các vấn đề đạo đức liên quan đến _dữ liệu, thuật toán và các hoạt động tương ứng_". Ở đây, **"dữ liệu"** tập trung vào các hoạt động liên quan đến tạo sinh, ghi lại, tuyển chọn, xử lý, phổ biến, chia sẻ và sử dụng; **"thuật toán"** tập trung vào AI, tác nhân, học máy và rô-bốt; còn **"các hoạt động"** tập trung vào những chủ đề như đổi mới có trách nhiệm, lập trình, xâm nhập hệ thống và quy tắc đạo đức.

**Đạo đức ứng dụng** là [việc áp dụng các cân nhắc đạo đức vào thực tiễn](https://en.wikipedia.org/wiki/Applied_ethics). Đó là quá trình tìm hiểu các vấn đề đạo đức trong _hành động, sản phẩm và quy trình trong thế giới thực_, rồi thực hiện các biện pháp khắc phục để bảo đảm chúng phù hợp với các giá trị đạo đức của chúng ta.

**Văn hóa đạo đức** liên quan đến việc [_đưa vào thực tiễn_ đạo đức ứng dụng](https://hbr.org/2019/05/how-to-design-an-ethical-organization) để bảo đảm các nguyên tắc và hoạt động đạo đức được áp dụng nhất quán và có thể mở rộng trong toàn tổ chức. Văn hóa đạo đức thành công xác định các nguyên tắc đạo đức áp dụng trên toàn tổ chức, tạo động lực thiết thực để tuân thủ và củng cố các chuẩn mực đạo đức bằng cách khuyến khích và nhân rộng những hành vi mong muốn ở mọi cấp trong tổ chức.


## Các khái niệm về đạo đức

Trong phần này, chúng ta sẽ thảo luận các khái niệm như **giá trị chung** (nguyên tắc) và **thách thức về đạo đức** (các vấn đề) trong đạo đức dữ liệu - đồng thời tìm hiểu **các nghiên cứu tình huống** giúp bạn hiểu những khái niệm này trong bối cảnh thực tế.

### 1. Các nguyên tắc đạo đức

Mọi chiến lược đạo đức dữ liệu đều bắt đầu bằng việc xác định _các nguyên tắc đạo đức_ - những "giá trị chung" mô tả hành vi có thể chấp nhận được và định hướng các hành động tuân thủ trong dự án dữ liệu và AI. Bạn có thể xác định các nguyên tắc này ở cấp cá nhân hoặc nhóm. Tuy nhiên, hầu hết các tổ chức lớn đều nêu rõ chúng trong một _tuyên bố sứ mệnh về AI có đạo đức_ hoặc khuôn khổ được xác định ở cấp công ty và thực thi nhất quán trong mọi nhóm.

**Ví dụ:** Tuyên bố sứ mệnh về [AI có trách nhiệm](https://www.microsoft.com/en-us/ai/responsible-ai) của Microsoft viết: _"Chúng tôi cam kết thúc đẩy AI dựa trên các nguyên tắc đạo đức đặt con người lên hàng đầu"_ - xác định 6 nguyên tắc đạo đức trong khuôn khổ dưới đây:

![AI có trách nhiệm tại Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Hãy cùng tìm hiểu sơ lược các nguyên tắc này. _Tính minh bạch_ và _trách nhiệm giải trình_ là những giá trị nền tảng để xây dựng các nguyên tắc khác - vì vậy hãy bắt đầu từ đây:

* [**Trách nhiệm giải trình**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) khiến người thực hành _chịu trách nhiệm_ về hoạt động dữ liệu và AI của mình, cũng như việc tuân thủ các nguyên tắc đạo đức này.
* [**Tính minh bạch**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) bảo đảm các hoạt động về dữ liệu và AI _dễ hiểu_ (có thể diễn giải) đối với người dùng, giải thích điều gì và tại sao đằng sau các quyết định.
* [**Công bằng**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) - tập trung bảo đảm AI đối xử với _mọi người_ một cách công bằng, giải quyết mọi thiên lệch có tính hệ thống hoặc tiềm ẩn về mặt xã hội-kỹ thuật trong dữ liệu và hệ thống.
* [**Độ tin cậy và an toàn**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) - bảo đảm AI hoạt động _nhất quán_ với các giá trị đã xác định, giảm thiểu tác hại tiềm ẩn hoặc hậu quả ngoài ý muốn.
* [**Quyền riêng tư và bảo mật**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) - liên quan đến việc hiểu nguồn gốc dữ liệu và cung cấp cho người dùng _quyền riêng tư dữ liệu cùng các biện pháp bảo vệ liên quan_ .
* [**Tính bao hàm**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) - liên quan đến việc chủ đích thiết kế các giải pháp AI và điều chỉnh chúng để đáp ứng _nhiều nhu cầu đa dạng của con người_ và năng lực.

> 🚨 Hãy suy nghĩ xem tuyên bố sứ mệnh về đạo đức dữ liệu của bạn có thể là gì. Tìm hiểu các khuôn khổ AI có đạo đức của những tổ chức khác - sau đây là ví dụ từ [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), và [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Họ có những giá trị chung nào? Các nguyên tắc này liên hệ thế nào với sản phẩm AI hoặc ngành mà họ hoạt động?

### 2. Các thách thức về đạo đức

Sau khi xác định các nguyên tắc đạo đức, bước tiếp theo là đánh giá các hoạt động dữ liệu và AI để xem chúng có phù hợp với những giá trị chung đó hay không. Hãy xem xét hoạt động của bạn trong hai nhóm: _thu thập dữ liệu_ và _thiết kế thuật toán_. 

Trong hoạt động thu thập dữ liệu, nhiều khả năng chúng ta sẽ xử lý **dữ liệu cá nhân** hoặc thông tin nhận dạng cá nhân (PII) của những cá nhân còn sống có thể được nhận dạng. Phạm vi này bao gồm [nhiều loại dữ liệu không mang tính cá nhân](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) mà _khi kết hợp lại_ có thể nhận dạng một cá nhân. Các thách thức về đạo đức có thể liên quan đến _quyền riêng tư dữ liệu_, _quyền sở hữu dữ liệu_, và các chủ đề liên quan như _sự đồng thuận có hiểu biết_ và _quyền sở hữu trí tuệ_ của người dùng.

Trong thiết kế thuật toán, các hoạt động sẽ bao gồm thu thập và tuyển chọn **tập dữ liệu**, rồi sử dụng chúng để huấn luyện và triển khai **mô hình dữ liệu** nhằm dự đoán kết quả hoặc tự động hóa quyết định trong bối cảnh thực tế. Các thách thức về đạo đức có thể phát sinh từ _thiên lệch trong tập dữ liệu_, _chất lượng dữ liệu_ và các vấn đề _thiếu công bằng_ cũng như _sự trình bày sai lệch_ trong thuật toán - bao gồm một số vấn đề có tính hệ thống.

Trong cả hai trường hợp, các thách thức về đạo đức làm nổi bật những lĩnh vực mà hành động của chúng ta có thể mâu thuẫn với các giá trị chung. Để phát hiện, giảm thiểu hoặc loại bỏ những quan ngại này, chúng ta cần đặt ra các câu hỏi đạo đức dạng "có/hay không" liên quan đến hành động của mình, rồi thực hiện biện pháp khắc phục nếu cần. Hãy cùng xem một số thách thức về đạo đức và các câu hỏi đạo đức mà chúng đặt ra:


#### 2.1 Quyền sở hữu dữ liệu

Việc thu thập dữ liệu thường liên quan đến dữ liệu cá nhân có thể nhận dạng chủ thể dữ liệu. [Quyền sở hữu dữ liệu](https://permission.io/blog/data-ownership) liên quan đến _quyền kiểm soát_ và [_quyền của người dùng_](https://permission.io/blog/data-ownership) liên quan đến việc tạo lập, xử lý và phổ biến dữ liệu. 

Các câu hỏi đạo đức cần đặt ra là: 

 * Ai sở hữu dữ liệu? (người dùng hay tổ chức)
 * Chủ thể dữ liệu có những quyền gì? (ví dụ: truy cập, xóa, chuyển đổi)
 * Tổ chức có những quyền gì? (ví dụ: đính chính các đánh giá ác ý của người dùng)

#### 2.2 Sự đồng thuận có hiểu biết

[Sự đồng thuận có hiểu biết](https://legaldictionary.net/informed-consent/) là việc người dùng đồng ý với một hành động (chẳng hạn như thu thập dữ liệu) với _sự hiểu biết đầy đủ_ về các thông tin liên quan, bao gồm mục đích, rủi ro tiềm ẩn và các lựa chọn thay thế. 

Các câu hỏi cần tìm hiểu ở đây là:

 * Người dùng (chủ thể dữ liệu) có cho phép thu thập và sử dụng dữ liệu không?
 * Người dùng có hiểu mục đích thu thập dữ liệu đó không?
 * Người dùng có hiểu những rủi ro tiềm ẩn khi tham gia không?

#### 2.3 Sở hữu trí tuệ

[Sở hữu trí tuệ](https://en.wikipedia.org/wiki/Intellectual_property) chỉ những sáng tạo vô hình do con người tạo ra, có thể _mang giá trị kinh tế_ đối với cá nhân hoặc doanh nghiệp. 

Các câu hỏi cần tìm hiểu ở đây là:

 * Dữ liệu được thu thập có giá trị kinh tế đối với người dùng hoặc doanh nghiệp không?
 * Người **dùng** có quyền sở hữu trí tuệ đối với dữ liệu này không?
 * Tổ **chức** có quyền sở hữu trí tuệ đối với dữ liệu này không?
 * Nếu tồn tại những quyền này, chúng ta bảo vệ chúng bằng cách nào?

#### 2.4 Quyền riêng tư dữ liệu

[Quyền riêng tư dữ liệu](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) hay quyền riêng tư thông tin là việc bảo toàn quyền riêng tư của người dùng và bảo vệ danh tính của họ liên quan đến thông tin nhận dạng cá nhân. 

Các câu hỏi cần tìm hiểu ở đây là:

 * Dữ liệu (cá nhân) của người dùng có được bảo vệ khỏi các vụ xâm nhập và rò rỉ không?
 * Chỉ người dùng và bối cảnh được phép mới có thể truy cập dữ liệu của người dùng không?
 * Tính ẩn danh của người dùng có được bảo toàn khi dữ liệu được chia sẻ hoặc phổ biến không?
 * Có ai đó có thể được tái nhận dạng bằng cách liên kết tập dữ liệu này với thông tin khác không?


#### 2.5 Quyền được lãng quên

Quyền [được lãng quên](https://en.wikipedia.org/wiki/Right_to_be_forgotten) hay [quyền xóa dữ liệu](https://www.gdpreu.org/right-to-be-forgotten/) cung cấp thêm biện pháp bảo vệ dữ liệu cá nhân cho người dùng. Cụ thể, quyền này cho phép người dùng yêu cầu xóa hoặc gỡ dữ liệu cá nhân khỏi các kết quả tìm kiếm trên Internet và những nơi khác, _trong những trường hợp cụ thể_ - giúp họ có một khởi đầu mới trên mạng mà không bị những hành động trong quá khứ gây bất lợi.

Các câu hỏi cần tìm hiểu ở đây là:

 * Hệ thống có cho phép chủ thể dữ liệu yêu cầu xóa dữ liệu không?
 * Việc người dùng rút lại sự đồng thuận có nên tự động kích hoạt xóa dữ liệu không?
 * Dữ liệu có được thu thập mà không có sự đồng thuận hoặc bằng phương thức bất hợp pháp không?
 * Chúng ta có tuân thủ các quy định của chính phủ về quyền riêng tư dữ liệu không?


#### 2.6 Thiên lệch trong tập dữ liệu

Thiên lệch trong tập dữ liệu hay [thiên lệch trong thu thập](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) liên quan đến việc chọn một _tập dữ liệu không đại diện_ để phát triển thuật toán, có thể dẫn đến kết quả thiếu công bằng đối với các nhóm khác nhau. Các loại thiên lệch gồm thiên lệch chọn mẫu hoặc lấy mẫu, thiên lệch tình nguyện và thiên lệch công cụ đo lường. 

Các câu hỏi cần tìm hiểu ở đây là:

 * Chúng ta đã tuyển chọn một nhóm chủ thể dữ liệu có tính đại diện chưa?
 * Chúng ta đã kiểm tra tập dữ liệu thu thập hoặc tuyển chọn để phát hiện các dạng thiên lệch khác nhau chưa?
 * Chúng ta có thể giảm thiểu hoặc loại bỏ những thiên lệch đã phát hiện không?

#### 2.7 Chất lượng dữ liệu

[Chất lượng dữ liệu](https://lakefs.io/data-quality-testing/) xem xét tính hợp lệ của tập dữ liệu đã tuyển chọn dùng để phát triển thuật toán, kiểm tra xem các đặc trưng và bản ghi có đáp ứng yêu cầu về mức độ chính xác và nhất quán cần thiết cho mục đích AI của chúng ta hay không.

Các câu hỏi cần tìm hiểu ở đây là:

 * Chúng ta có thu thập được các _đặc trưng_ hợp lệ cho trường hợp sử dụng của mình không?
 * Dữ liệu có được thu thập _nhất quán_ từ nhiều nguồn dữ liệu khác nhau không?
 * Tập dữ liệu có _đầy đủ_ trong các điều kiện hoặc tình huống đa dạng không?
 * Thông tin có được thu thập _chính xác_ và phản ánh đúng thực tế không?

#### 2.8 Tính công bằng của thuật toán

[Tính công bằng của thuật toán](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) kiểm tra xem thiết kế thuật toán có phân biệt đối xử một cách có hệ thống với các nhóm chủ thể dữ liệu cụ thể, dẫn đến [tác hại tiềm ẩn](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) trong việc _phân bổ_ (khi nhóm đó bị từ chối hoặc không được cung cấp tài nguyên) và _chất lượng dịch vụ_ (khi AI không chính xác với một số nhóm bằng các nhóm khác). 

Các câu hỏi cần tìm hiểu ở đây là:

 * Chúng ta đã đánh giá độ chính xác của mô hình trên các nhóm và điều kiện đa dạng chưa?
 * Chúng ta đã xem xét kỹ hệ thống để tìm tác hại tiềm ẩn chưa (ví dụ: định kiến rập khuôn)?
 * Chúng ta có thể điều chỉnh dữ liệu hoặc huấn luyện lại mô hình để giảm thiểu tác hại đã xác định không?

Hãy tìm hiểu các tài liệu như [danh sách kiểm tra tính công bằng của AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) để biết thêm.

#### 2.9 Trình bày sai lệch

[Trình bày sai lệch dữ liệu](https://www.sciencedirect.com/topics/computer-science/misrepresentation) là việc xem xét liệu chúng ta có đang truyền đạt thông tin chi tiết từ dữ liệu được báo cáo trung thực theo cách gây hiểu lầm nhằm củng cố một câu chuyện mong muốn hay không. 

Các câu hỏi cần tìm hiểu ở đây là:

 * Chúng ta có đang báo cáo dữ liệu không đầy đủ hoặc không chính xác không?
 * Chúng ta có trực quan hóa dữ liệu theo cách dẫn đến kết luận sai lệch không?
 * Chúng ta có đang dùng các kỹ thuật thống kê có chọn lọc để thao túng kết quả không?
 * Có cách giải thích nào khác có thể dẫn đến một kết luận khác không?

#### 2.10 Quyền tự do lựa chọn

Ảo tưởng về [quyền tự do lựa chọn](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) xảy ra khi các "kiến trúc lựa chọn" của hệ thống sử dụng thuật toán ra quyết định để thúc đẩy mọi người hướng đến một kết quả được ưu tiên, trong khi vẫn có vẻ như trao cho họ các lựa chọn và quyền kiểm soát. Những [mẫu thiết kế thao túng](https://www.darkpatterns.org/) này có thể gây tổn hại về mặt xã hội và kinh tế cho người dùng. Vì quyết định của người dùng ảnh hưởng đến hồ sơ hành vi, những hành động này có khả năng định hướng các lựa chọn trong tương lai, làm khuếch đại hoặc kéo dài tác động của những tổn hại này.

Các câu hỏi cần tìm hiểu ở đây là:

 * Người dùng có hiểu hệ quả của việc đưa ra lựa chọn đó không?
 * Người dùng có biết về các lựa chọn (thay thế) cùng ưu và nhược điểm của từng lựa chọn không?
 * Người dùng có thể đảo ngược một lựa chọn tự động hoặc chịu ảnh hưởng sau này không?

### 3. Nghiên cứu tình huống

Để đặt những thách thức đạo đức này vào bối cảnh thực tế, việc xem xét các nghiên cứu tình huống nêu bật những tác hại và hậu quả tiềm ẩn đối với cá nhân và xã hội khi các vi phạm đạo đức như vậy bị bỏ qua sẽ rất hữu ích. 

Dưới đây là một vài ví dụ:

| Thách thức đạo đức | Nghiên cứu tình huống  | 
|--- |--- |
| **Sự đồng thuận có hiểu biết** | 1972 - [Nghiên cứu giang mai Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Những người đàn ông Mỹ gốc Phi tham gia nghiên cứu được hứa sẽ được chăm sóc y tế miễn phí _nhưng bị lừa dối_ bởi các nhà nghiên cứu không thông báo cho đối tượng về chẩn đoán hoặc việc có thể điều trị. Nhiều người đã tử vong và bạn đời hoặc con cái của họ cũng bị ảnh hưởng; nghiên cứu kéo dài 40 năm. | 
| **Quyền riêng tư dữ liệu** |  2007 - [Giải thưởng dữ liệu Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) cung cấp cho các nhà nghiên cứu _10 triệu lượt xếp hạng phim đã ẩn danh từ 50.000 khách hàng_ để giúp cải thiện thuật toán đề xuất. Tuy nhiên, các nhà nghiên cứu có thể đối chiếu dữ liệu đã ẩn danh với dữ liệu nhận dạng cá nhân trong _các tập dữ liệu bên ngoài_ (ví dụ: bình luận trên IMDb) - trên thực tế đã “khử ẩn danh” một số người đăng ký Netflix.|
| **Thiên lệch trong thu thập dữ liệu**  | 2013 - Thành phố Boston [đã phát triển Street Bump](https://www.boston.gov/transportation/street-bump), một ứng dụng cho phép người dân báo cáo ổ gà, giúp thành phố có dữ liệu đường sá tốt hơn để xác định và sửa chữa các vấn đề. Tuy nhiên, [những người thuộc nhóm thu nhập thấp có ít cơ hội sử dụng ô tô và điện thoại hơn](https://hbr.org/2013/04/the-hidden-biases-in-big-data), khiến các vấn đề về đường sá tại nơi họ sống không được ứng dụng ghi nhận. Các nhà phát triển đã làm việc với giới học thuật để giải quyết vấn đề _công bằng trong tiếp cận và khoảng cách số_ nhằm bảo đảm tính công bằng. |
| **Công bằng thuật toán** | 2018 - Nghiên cứu [Gender Shades](http://gendershades.org/overview.html) đo lường sự khác biệt về tỷ lệ lỗi giữa các nhóm tông màu da và giới tính nhị phân được đánh giá trong các hệ thống phân loại thương mại. Các khiếu nại riêng biệt vào năm 2019 về Apple Card nêu lên những lo ngại về tính công bằng; [cuộc điều tra năm 2021 của cơ quan quản lý New York](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) đã **không** tìm thấy bằng chứng về hành vi phân biệt đối xử trái pháp luật, nhưng xác định có thiếu sót về tính minh bạch và dịch vụ khách hàng. Hãy phân biệt giữa cáo buộc, chênh lệch được đo lường và kết luận pháp lý. |
| **Trình bày sai lệch dữ liệu** | 2020 - [Sở Y tế Công cộng Georgia công bố các biểu đồ COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) có vẻ gây hiểu lầm cho người dân về xu hướng số ca mắc được xác nhận do các mốc trên trục x không được sắp xếp theo trình tự thời gian. Đây là ví dụ về việc trình bày sai lệch thông qua thủ thuật trực quan hóa. |
| **Ảo tưởng về quyền tự do lựa chọn** | 2020 - Ứng dụng học tập [ABCmouse trả $10 triệu đô la để dàn xếp khiếu nại của FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) vì phụ huynh bị buộc phải trả tiền thuê bao mà họ không thể hủy. Đây là ví dụ về các mẫu thiết kế thao túng trong kiến trúc lựa chọn, khiến người dùng có xu hướng đưa ra những lựa chọn có thể gây hại. |
| **Quyền riêng tư dữ liệu và quyền của người dùng** | 2021 - Các bài đưa tin về việc [dữ liệu Facebook của hơn 530 triệu người dùng bị lộ](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) đã làm dấy lên câu hỏi về việc thông báo và tính minh bạch. Sự việc này không phải nguyên nhân dẫn đến khoản dàn xếp riêng biệt trị giá [2019 $5 tỷ đô la với FTC về quyền riêng tư](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Hãy phân biệt các sự kiện đã được ghi nhận, kết luận pháp lý và đánh giá đạo đức của bạn. |

Muốn tìm hiểu thêm các nghiên cứu tình huống? Hãy xem những tài liệu sau:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - các tình huống tiến thoái lưỡng nan về đạo đức trong nhiều ngành nghề khác nhau. 
* [Khóa học Đạo đức trong Khoa học Dữ liệu](https://www.coursera.org/learn/data-science-ethics#syllabus) - tìm hiểu các nghiên cứu tình huống tiêu biểu.
* [Những sự cố đã xảy ra](https://deon.drivendata.org/examples/) - danh sách kiểm tra deon kèm ví dụ

> 🚨 Hãy nghĩ về những nghiên cứu tình huống bạn đã xem - bạn từng gặp phải hoặc bị ảnh hưởng bởi một thách thức đạo đức tương tự trong cuộc sống chưa? Bạn có thể nghĩ ra ít nhất một nghiên cứu tình huống khác minh họa cho một trong những thách thức đạo đức đã thảo luận trong phần này không?

## Đạo đức ứng dụng

Chúng ta đã thảo luận về các khái niệm, thách thức và nghiên cứu tình huống đạo đức trong bối cảnh thực tế. Nhưng làm thế nào để bắt đầu _áp dụng_ các nguyên tắc và thực hành đạo đức vào dự án của mình? Và làm thế nào để _đưa vào vận hành_ những thực hành này nhằm cải thiện công tác quản trị? Hãy cùng tìm hiểu một số giải pháp thực tế: 

### 1. Bộ quy tắc nghề nghiệp

Bộ quy tắc nghề nghiệp là một lựa chọn để các tổ chức “khuyến khích” thành viên ủng hộ các nguyên tắc đạo đức và tuyên bố sứ mệnh của tổ chức. Các bộ quy tắc là _những hướng dẫn đạo đức_ cho hành vi nghề nghiệp, giúp nhân viên hoặc thành viên đưa ra quyết định phù hợp với các nguyên tắc của tổ chức. Hiệu quả của chúng chỉ tương đương với mức độ tự nguyện tuân thủ của thành viên; tuy nhiên, nhiều tổ chức đưa ra các phần thưởng và hình phạt bổ sung để thúc đẩy thành viên tuân thủ.

Ví dụ gồm:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Bộ quy tắc đạo đức
 * [Hiệp hội Khoa học Dữ liệu](http://datascienceassn.org/code-of-conduct.html) Quy tắc ứng xử (được lập năm 2013)
 * [Bộ quy tắc đạo đức và ứng xử nghề nghiệp của ACM](https://www.acm.org/code-of-ethics) (từ năm 1993)

> 🚨 Bạn có tham gia tổ chức nghề nghiệp về kỹ thuật hoặc khoa học dữ liệu nào không? Hãy xem trang web của tổ chức đó để biết họ có quy định bộ quy tắc đạo đức nghề nghiệp hay không. Điều này cho thấy gì về các nguyên tắc đạo đức của họ? Họ “khuyến khích” thành viên tuân theo bộ quy tắc như thế nào?

### 2. Danh sách kiểm tra đạo đức

Trong khi bộ quy tắc nghề nghiệp xác định _hành vi đạo đức_ bắt buộc đối với người hành nghề, chúng [có những hạn chế đã biết](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) trong việc thực thi, đặc biệt là ở các dự án quy mô lớn. Thay vào đó, nhiều chuyên gia khoa học dữ liệu [ủng hộ việc sử dụng danh sách kiểm tra](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), vốn có thể **kết nối nguyên tắc với thực hành** theo những cách cụ thể và có thể hành động hơn. 

Danh sách kiểm tra chuyển các câu hỏi thành những mục cần thực hiện dạng “có//không”, có thể đưa vào vận hành và theo dõi như một phần trong quy trình phát hành sản phẩm tiêu chuẩn. 

Ví dụ gồm:

 * [Deon](https://deon.drivendata.org/) - danh sách kiểm tra đạo đức dữ liệu đa mục đích được xây dựng dựa trên [các khuyến nghị trong ngành](https://deon.drivendata.org/#checklist-citations) cùng công cụ dòng lệnh để dễ dàng tích hợp.
 * [Danh sách kiểm tra kiểm toán quyền riêng tư](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - đưa ra hướng dẫn chung về các thực hành xử lý thông tin xét từ góc độ rủi ro pháp lý và xã hội.
 * [Danh sách kiểm tra tính công bằng của AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - do các chuyên gia AI xây dựng nhằm hỗ trợ việc áp dụng và tích hợp các bước kiểm tra tính công bằng vào chu kỳ phát triển AI.
 * [22 câu hỏi về đạo đức trong dữ liệu và AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - khuôn khổ mở hơn, được cấu trúc để bước đầu tìm hiểu các vấn đề đạo đức trong thiết kế, triển khai và bối cảnh tổ chức.

### 3. Quy định về đạo đức

Đạo đức là xác định các giá trị chung và tự nguyện làm điều đúng đắn _một cách tự nguyện_. **Tuân thủ** là _chấp hành pháp luật_ nếu và ở nơi luật pháp có quy định. **Quản trị** bao quát mọi cách thức tổ chức vận hành để thực thi các nguyên tắc đạo đức và tuân thủ luật pháp hiện hành.

Ngày nay, quản trị trong các tổ chức có hai hình thức. Thứ nhất, đó là xác định các **nguyên tắc AI có đạo đức** và thiết lập các thực hành để đưa việc áp dụng vào vận hành trong tất cả dự án liên quan đến AI của tổ chức. Thứ hai, đó là tuân thủ mọi **quy định về bảo vệ dữ liệu** do chính phủ ban hành tại các khu vực tổ chức hoạt động.

Ví dụ về các quy định bảo vệ dữ liệu và quyền riêng tư:

 * `1974`, [Đạo luật Quyền riêng tư Hoa Kỳ](https://www.justice.gov/opcl/privacy-act-1974) - quy định việc _chính phủ liên bang._ thu thập, sử dụng và tiết lộ thông tin cá nhân.
 * `1996`, [Đạo luật về trách nhiệm giải trình và khả năng chuyển đổi bảo hiểm y tế Hoa Kỳ (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - bảo vệ dữ liệu sức khỏe cá nhân.
 * `1998`, [Đạo luật Bảo vệ quyền riêng tư trực tuyến của trẻ em Hoa Kỳ (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - bảo vệ quyền riêng tư dữ liệu của trẻ em dưới 13 tuổi.
 * `2018`, [Quy định chung về bảo vệ dữ liệu (GDPR)](https://gdpr-info.eu/) - quy định các quyền của người dùng, bảo vệ dữ liệu và quyền riêng tư.
 * `2018`, [Đạo luật Quyền riêng tư Người tiêu dùng California (CCPA)](https://www.oag.ca.gov/privacy/ccpa) trao cho người tiêu dùng nhiều _quyền_ hơn đối với (dữ liệu) cá nhân của họ.
 * `2021`, Luật [Bảo vệ thông tin cá nhân](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) của Trung Quốc được thông qua và có hiệu lực vào ngày 1 tháng 11 năm 2021. Đây là một dấu mốc lịch sử, không phải bản tóm tắt toàn bộ nghĩa vụ hiện hành. Hãy kiểm tra luật và hướng dẫn của cơ quan quản lý áp dụng theo khu vực pháp lý và thời điểm của bạn.

> 🚨 Liên minh châu Âu đã ban hành GDPR (Quy định chung về bảo vệ dữ liệu) vẫn là một trong những quy định về quyền riêng tư dữ liệu có ảnh hưởng lớn nhất hiện nay. Bạn có biết quy định này cũng xác định [8 quyền của người dùng](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) nhằm bảo vệ quyền riêng tư kỹ thuật số và dữ liệu cá nhân của người dân không? Hãy tìm hiểu những quyền đó là gì và vì sao chúng quan trọng.


### 4. Văn hóa đạo đức

Lưu ý rằng vẫn tồn tại một khoảng cách khó nhận thấy giữa _việc tuân thủ_ (tức là làm đủ để đáp ứng “câu chữ của luật”) và giải quyết [các vấn đề mang tính hệ thống](https://www.coursera.org/learn/data-science-ethics/home/week/4) (như sự trì trệ, bất cân xứng thông tin và bất công trong phân phối) vốn có thể đẩy nhanh việc biến AI thành vũ khí. 

Điều sau đòi hỏi [các phương thức hợp tác để xây dựng văn hóa đạo đức](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) tạo dựng sự gắn kết cảm xúc và các giá trị chung nhất quán _trong toàn tổ chức_ và toàn ngành. Điều này đòi hỏi nhiều hơn các [văn hóa đạo đức dữ liệu được chính thức hóa](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) trong tổ chức - cho phép _bất kỳ ai_ có thể [kéo dây Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (để nêu lên các lo ngại về đạo đức ngay từ đầu quy trình) và biến _đánh giá đạo đức_ (ví dụ như trong tuyển dụng) thành tiêu chí cốt lõi khi lập nhóm cho các dự án AI.

---

## [Bài trắc nghiệm sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Ôn tập và tự học 

Các khóa học và sách giúp hiểu những khái niệm và thách thức đạo đức cốt lõi, trong khi các nghiên cứu tình huống và công cụ hỗ trợ áp dụng thực hành đạo đức vào bối cảnh thực tế. Dưới đây là một số tài liệu để bạn bắt đầu.

* [Học máy cho người mới bắt đầu](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - bài học về tính công bằng của Microsoft.
* [Các nguyên tắc về AI có trách nhiệm](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - lộ trình học miễn phí từ Microsoft Learn.
* [Đạo đức và khoa học dữ liệu](https://resources.oreilly.com/examples/0636920203964) - sách điện tử của O'Reilly (M. Loukides, H. Mason và cộng sự)
* [Đạo đức trong khoa học dữ liệu](https://www.coursera.org/learn/data-science-ethics#syllabus) - khóa học trực tuyến của Đại học Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - các nghiên cứu tình huống từ Đại học Texas.

## Bài tập

[Viết một nghiên cứu tình huống về đạo đức dữ liệu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->