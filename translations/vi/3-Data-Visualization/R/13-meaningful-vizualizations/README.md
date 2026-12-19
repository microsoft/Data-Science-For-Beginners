# Tạo biểu đồ trực quan có ý nghĩa

|![ Bản sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/vi/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Biểu đồ trực quan có ý nghĩa - _Bản sketchnote của [@nitya](https://twitter.com/nitya)_ |

> “Nếu tra tấn dữ liệu đủ lâu, nó sẽ thú nhận bất cứ điều gì” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Một trong những kỹ năng cơ bản của nhà khoa học dữ liệu là khả năng tạo ra một biểu đồ trực quan có ý nghĩa, giúp trả lời những câu hỏi bạn có thể đang đặt ra. Trước khi trực quan hóa dữ liệu, bạn cần đảm bảo dữ liệu đã được làm sạch và chuẩn bị như trong các bài học trước. Sau đó, bạn có thể bắt đầu quyết định cách trình bày dữ liệu phù hợp nhất.

Trong bài học này, bạn sẽ ôn lại:

1. Cách chọn đúng loại biểu đồ
2. Cách tránh biểu đồ gây hiểu lầm
3. Cách làm việc với màu sắc
4. Cách định dạng biểu đồ để dễ đọc
5. Khi nào hoạt ảnh hoặc 3D hữu ích, và khi nào chúng che khuất dữ liệu
6. Cách tạo một hình thức trực quan hóa sáng tạo

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Chọn đúng loại biểu đồ

Trong các bài học trước, bạn đã dùng ggplot2 và base R để tạo biểu đồ. Hãy chọn [loại biểu đồ phù hợp](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) với câu hỏi bạn đang đặt ra bằng bảng này:

| Bạn cần:               | Nên dùng:                 |
| -------------------------- | ------------------------------- |
| Thể hiện xu hướng dữ liệu theo thời gian | Đường                            |
| So sánh các danh mục         | Biểu đồ cột có điểm gốc bằng không        |
| So sánh tổng thể và các phần   | Cột, cột chồng                |
| Thể hiện mối quan hệ         | Biểu đồ phân tán; dùng các ô phân vùng để so sánh nhóm |
| Thể hiện phân phối         | Biểu đồ histogram, hộp, violin          |
| Thể hiện tỷ lệ           | Biểu đồ cột; biểu đồ tròn, vành khuyên hoặc waffle khi toàn thể chỉ có một vài phần |

> ✅ Chuyển văn bản số thành số trước khi vẽ biểu đồ, đồng thời kiểm tra đơn vị và giá trị thiếu. Chỉ dùng đường nối khi việc nối các quan sát có ý nghĩa, chẳng hạn như một chuỗi thời gian; tên danh mục không mặc nhiên tạo thành một thang đo liên tục.

## Tránh gây hiểu lầm

Ngay cả khi nhà khoa học dữ liệu cẩn thận chọn đúng biểu đồ cho đúng dữ liệu, vẫn có nhiều cách trình bày dữ liệu nhằm chứng minh một quan điểm, thường phải đánh đổi bằng việc làm sai lệch chính dữ liệu. Có rất nhiều ví dụ về biểu đồ và đồ họa thông tin gây hiểu lầm!

[![How Charts Lie của Alberto Cairo](../../../../../translated_images/vi/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Nhấp vào hình phía trên để xem bài nói chuyện tại hội nghị về các biểu đồ gây hiểu lầm

Biểu đồ này đảo ngược trục X để thể hiện điều ngược lại với sự thật theo ngày tháng:

![biểu đồ sai 1](../../../../../translated_images/vi/bad-chart-1.596bc93425a8ac30.webp)

[Biểu đồ này](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) còn gây hiểu lầm hơn, vì mắt người xem bị hút về bên phải và đi đến kết luận rằng số ca COVID tại các hạt khác nhau đã giảm theo thời gian. Thực tế, nếu xem kỹ ngày tháng, bạn sẽ thấy chúng đã bị sắp xếp lại để tạo ra xu hướng giảm gây hiểu lầm đó.

![biểu đồ sai 2](../../../../../translated_images/vi/bad-chart-2.62edf4d2f30f4e51.webp)

Ví dụ này dùng màu sắc và đảo ngược trục tung: số người tử vong cao hơn lại xuất hiện thấp hơn trên trang. Điều đó có thể khiến mức tăng trông như mức giảm. Việc ghi thời điểm một đạo luật trên biểu đồ tự nó không chứng minh rằng đạo luật đó gây ra thay đổi:

![biểu đồ sai 3](../../../../../translated_images/vi/bad-chart-3.e201e2e915a230bc.webp)

Biểu đồ kỳ lạ này cho thấy tỷ lệ có thể bị thao túng như thế nào, với hiệu quả hài hước:

![biểu đồ sai 4](../../../../../translated_images/vi/bad-chart-4.8872b2b881ffa96c.webp)

Một **mối tương quan giả** là một mối liên hệ thống kê có vẻ tồn tại nhưng không chứng minh được quan hệ nhân quả có ý nghĩa. [Spurious Correlations](https://tylervigen.com/spurious-correlations) minh họa điều này bằng các chuỗi thời gian không liên quan, chẳng hạn như tỷ lệ ly hôn và mức tiêu thụ bơ thực vật. Một nhóm trên Reddit cũng tập hợp các [biểu đồ gây hiểu lầm hoặc khó hiểu](https://www.reddit.com/r/dataisugly/top/?t=all).

Điều quan trọng là phải hiểu mắt người dễ bị đánh lừa bởi các biểu đồ gây hiểu lầm đến mức nào. Ngay cả khi nhà khoa học dữ liệu có ý định tốt, việc chọn sai loại biểu đồ, chẳng hạn như biểu đồ tròn có quá nhiều danh mục, cũng có thể gây hiểu lầm.

## Màu sắc

Trong biểu đồ “bạo lực súng đạn ở Florida” phía trên, bạn đã thấy màu sắc có thể bổ sung một lớp ý nghĩa cho biểu đồ, đặc biệt là những biểu đồ không được tạo bằng các thư viện như ggplot2 và RColorBrewer vốn có sẵn nhiều thư viện màu và bảng màu đã được kiểm chứng. Nếu tự tạo biểu đồ, hãy tìm hiểu đôi chút về [lý thuyết màu sắc](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Đừng chỉ dựa vào màu sắc. Hãy thêm nhãn trực tiếp, hình dạng điểm đánh dấu hoặc kiểu đường dễ phân biệt, độ tương phản phù hợp và phần tóm tắt bằng văn bản hoặc bảng dữ liệu. Chú giải công cụ nên bổ sung chứ không thay thế thông tin có thể xem được mà không cần rê chuột.

Ý nghĩa của màu sắc thay đổi tùy theo văn hóa và ngữ cảnh; màu đỏ không phải lúc nào cũng có nghĩa là nguy hiểm, cũng như màu xanh lá không phải lúc nào cũng biểu thị thành công. Hãy giải thích cách ánh xạ bằng nhãn, thay vì mong người đọc tự suy ra.

Chọn bảng màu phù hợp với loại biến bạn có:

| Biến | Bảng màu | Ví dụ |
| --- | --- | --- |
| Danh mục không có thứ tự | Các màu riêng biệt, không hàm ý thứ hạng | Các loài chim |
| Giá trị số có thứ tự | Tuần tự: chuyển sắc rõ ràng từ sáng đến tối | Sản lượng từ thấp đến cao |
| Các giá trị xoay quanh một điểm giữa có ý nghĩa | Phân kỳ: hai hướng tách khỏi tâm trung tính | Mức thay đổi thấp hơn hoặc cao hơn số không |

## Định dạng biểu đồ để dễ đọc

Biểu đồ sẽ không có ý nghĩa nếu không đọc được. Hãy chọn kích thước sao cho nhãn dễ nhìn. Nếu biến phân loại có nhiều nhãn dài, chẳng hạn tên các tiểu bang, hãy dùng biểu đồ thanh ngang hoặc chia biểu đồ thành các ô nhỏ hơn.

Ghi nhãn cho các trục, thêm chú giải nếu cần và cung cấp chú giải công cụ để giúp người đọc hiểu dữ liệu hơn.

Nếu nhãn dài, hãy thử ngắt dòng trước khi xoay chúng. Gói [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) không bắt buộc có thể vẽ dữ liệu ba chiều, nhưng góc nhìn phối cảnh có thể che khuất điểm và làm sai lệch việc so sánh. Hãy ưu tiên góc nhìn hai chiều hoặc các ô nhỏ, trừ khi chiều thứ ba giúp trả lời câu hỏi của bạn. Bài học này không yêu cầu cài đặt plot3D.

![biểu đồ 3D](../../../../../translated_images/vi/3d.db1734c151eee87d.webp)

## Hiển thị biểu đồ bằng hoạt ảnh và 3D

Hoạt ảnh có thể giúp người đọc theo dõi một quá trình chuyển đổi, nhưng cũng có thể gây xao nhãng hoặc khiến việc ghi nhớ và so sánh trở nên khó khăn hơn. Khi thiết kế biểu đồ động, hãy cung cấp nút tạm dừng, tôn trọng tùy chọn giảm chuyển động và đưa ra bản tóm tắt tĩnh.

Một ví dụ lịch sử là dự án của Guardian *Bussed Out*, kết hợp bản đồ và biểu đồ tương tác với một bài viết cuộn để tìm hiểu các chương trình di dời người vô gia cư trên khắp Hoa Kỳ. Hãy xem đây là ví dụ về kể chuyện, không phải hướng dẫn thiết lập thư viện hiện hành.

![di dời bằng xe buýt](../../../../../translated_images/vi/busing.8157cf1bc89a3f65.webp)

> “Bussed Out: How America Moves its Homeless” của [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Hình ảnh trực quan hóa do Nadieh Bremer và Shirley Wu thực hiện

Bài học này không đủ dài để hướng dẫn chuyên sâu về các thư viện trực quan hóa mạnh mẽ này, nhưng bạn có thể thử dùng D3 trong ứng dụng Vue.js với một thư viện để hiển thị cuốn sách “Dangerous Liaisons” dưới dạng mạng xã hội động.

> *Les Liaisons Dangereuses* (1782), của Choderlos de Laclos, là một **tiểu thuyết thư tín**: —một câu chuyện được kể qua các bức thư. Các nhân vật gồm Vicomte de Valmont và Marquise de Merteuil. Ánh xạ người gửi và người nhận giúp bạn khám phá ai liên lạc với ai, nhưng đừng xem biểu đồ là bản tường thuật đầy đủ của câu chuyện.

Bạn sẽ hoàn thành một ứng dụng web bằng [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 và bản dựng tương thích của Vue. Một **nút** đại diện cho một nhân vật; một **liên kết**, hay cạnh đại diện cho một bức thư. Mô phỏng lực di chuyển các nút để tạo bố cục dễ đọc. Kéo các nút sẽ thay đổi vị trí của chúng, chứ không làm thay đổi dữ liệu thư từ bên dưới. Khoảng cách là lựa chọn bố cục, không phải phép đo tình bạn hay tầm quan trọng.

Thành phần biểu đồ cũ được giữ lại cho bài tập này, chứ không được giới thiệu như một cách triển khai Vue 3 nguyên bản. Hãy dùng các phần phụ thuộc của dự án đã được đưa vào kho mã, thay vì thay thế bằng phiên bản từ hướng dẫn bên ngoài. Chế độ xem động không cung cấp phương án thay thế dễ tiếp cận đầy đủ: khi điều chỉnh cho người khác sử dụng, hãy bổ sung bảng người gửi–người nhận và phần tóm tắt bằng văn bản.

![liaisons](../../../../../translated_images/vi/liaisons.90ce7360bcf84765.webp)

## Dự án: Tạo biểu đồ mạng bằng D3.js

> Lộ trình R này dùng chung [mã khởi đầu](../../13-meaningful-visualizations/starter/README.md) và [lời giải](../../13-meaningful-visualizations/solution/README.md) với lộ trình Python; không có ứng dụng web riêng để chạy cục bộ.

1. Làm theo hướng dẫn trong README của mã khởi đầu dùng chung được liên kết phía trên. Đảm bảo bạn đã cài npm và phiên bản Node.js được hỗ trợ trước khi cài các phần phụ thuộc của dự án.

2. Mở `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Thư mục này `assets` chứa các bức thư được đánh số, kèm chú thích “to” và “from”.

3. Hoàn thành `createLinks()` trong `components/Nodes.vue` bằng cách dùng bảng tra cứu bên dưới. Tên phải khớp chính xác; cả hai bộ dữ liệu đều nhất quán sử dụng `Cécile Volanges` (kể cả bức thư số 1, vốn ban đầu được viết chính tả là `Cécile de Volanges`).

Tạo bảng tra cứu từ tên nhân vật sang ID nút, rồi tạo một mục trong mảng `links` cho mỗi bức thư. Từ chối các tên không nhận diện được thay vì âm thầm nối bức thư với nhầm nhân vật:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Kiểm tra sự tồn tại bằng `Map.has`: ID nút `0` hợp lệ, nhưng tên không xác định phải gây lỗi thay vì dùng lại các điểm cuối của bức thư trước đó. Tạo lại mảng thay vì thêm các cạnh trùng lặp. Xem [bài học dùng chung](../../13-meaningful-visualizations/README.md) để biết lệnh kiểm tra hồi quy của đồ thị và kết quả mong đợi: 176 liên kết trên 15 nút.

Chạy `npm run serve` từ thư mục mã khởi đầu dùng chung và kiểm tra đồ thị. Đối chiếu một số liên kết với hồ sơ thư trước khi diễn giải mạng lưới.

## 🚀 Thử thách

Khám phá Internet để tìm các hình ảnh trực quan hóa gây hiểu lầm. Tác giả đánh lừa người xem như thế nào, và điều đó có chủ ý không? Hãy thử chỉnh sửa các hình ảnh trực quan hóa để thể hiện cách chúng nên trông như thế nào.

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ôn tập và tự học

Dưới đây là một số bài viết về trực quan hóa dữ liệu gây hiểu lầm:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Khám phá các hình ảnh trực quan hóa về tài sản và hiện vật lịch sử sau:

https://handbook.pubpub.org/

Đọc bài viết này về cách hoạt ảnh có thể nâng cao các hình ảnh trực quan hóa của bạn:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Bài tập

[Tạo hình ảnh trực quan tùy chỉnh của riêng bạn](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->