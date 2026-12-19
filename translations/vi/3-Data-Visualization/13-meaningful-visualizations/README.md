# Tạo biểu đồ trực quan có ý nghĩa

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Biểu đồ trực quan có ý nghĩa - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

> “Nếu bạn tra tấn dữ liệu đủ lâu, nó sẽ thú nhận bất cứ điều gì” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Một trong những kỹ năng cơ bản của nhà khoa học dữ liệu là khả năng tạo ra biểu đồ trực quan có ý nghĩa, giúp trả lời những câu hỏi bạn có thể đặt ra. Trước khi trực quan hóa dữ liệu, bạn cần đảm bảo dữ liệu đã được làm sạch và chuẩn bị, như đã thực hiện trong các bài học trước. Sau đó, bạn có thể bắt đầu quyết định cách trình bày dữ liệu phù hợp nhất.

Trong bài học này, bạn sẽ ôn lại:

1. Cách chọn đúng loại biểu đồ
2. Cách tránh biểu đồ gây hiểu lầm
3. Cách làm việc với màu sắc
4. Cách định dạng biểu đồ để dễ đọc
5. Khi nào hoạt ảnh hoặc 3D hữu ích, và khi nào chúng che khuất dữ liệu
6. Cách tạo biểu đồ trực quan sáng tạo

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Chọn đúng loại biểu đồ

Trong các bài học trước, bạn đã thử tạo đủ loại biểu đồ trực quan thú vị bằng Matplotlib và Seaborn để vẽ biểu đồ. Nhìn chung, bạn có thể chọn [loại biểu đồ phù hợp](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) với câu hỏi bạn đang đặt ra bằng bảng này:

| Bạn cần:               | Nên dùng:                 |
| -------------------------- | ------------------------------- |
| Thể hiện xu hướng dữ liệu theo thời gian | Đường                            |
| So sánh các danh mục         | Biểu đồ cột với mốc gốc bằng không        |
| So sánh tổng thể và các phần   | Cột, cột chồng                |
| Thể hiện mối quan hệ         | Phân tán; dùng các ô nhỏ để so sánh nhóm |
| Thể hiện phân phối         | Histogram, hộp, violin          |
| Thể hiện tỷ lệ           | Cột; biểu đồ tròn, donut hoặc waffle khi có ít phần trong một tổng thể |

> ✅ Chuyển văn bản dạng số thành số trước khi vẽ biểu đồ, đồng thời kiểm tra đơn vị và các giá trị bị thiếu. Chỉ dùng đường nối khi việc nối các quan sát có ý nghĩa, chẳng hạn như một chuỗi thời gian; tên danh mục không tự động tạo thành một thang đo liên tục.

## Tránh gây hiểu lầm

Ngay cả khi nhà khoa học dữ liệu cẩn thận chọn đúng biểu đồ cho đúng dữ liệu, vẫn có nhiều cách trình bày dữ liệu nhằm chứng minh một quan điểm, thường phải đánh đổi bằng việc làm sai lệch chính dữ liệu. Có rất nhiều ví dụ về biểu đồ và đồ họa thông tin gây hiểu lầm!

[![How Charts Lie của Alberto Cairo](../../../../translated_images/vi/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Nhấp vào hình phía trên để xem bài nói tại hội nghị về các biểu đồ gây hiểu lầm

Biểu đồ này đảo ngược trục X để thể hiện điều ngược lại sự thật, dựa trên ngày tháng:

![biểu đồ xấu 1](../../../../translated_images/vi/bad-chart-1.93130f495b748bed.webp)

[Biểu đồ này](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) còn gây hiểu lầm hơn, vì mắt người xem bị hướng sang bên phải và đi đến kết luận rằng số ca COVID ở các quận đã giảm theo thời gian. Thực tế, nếu xem kỹ ngày tháng, bạn sẽ thấy chúng đã bị sắp xếp lại để tạo ra xu hướng giảm gây hiểu lầm đó.

![biểu đồ xấu 2](../../../../translated_images/vi/bad-chart-2.c20e36dd4e6f617c.webp)

Ví dụ này dùng màu sắc và đảo ngược trục tung: số người tử vong lớn hơn lại xuất hiện thấp hơn trên trang. Điều đó có thể khiến mức tăng trông như mức giảm. Việc một đạo luật xuất hiện trên biểu đồ không tự nó chứng minh rằng đạo luật đó đã gây ra thay đổi:

![biểu đồ xấu 3](../../../../translated_images/vi/bad-chart-3.6865d0afac4108d7.webp)

Biểu đồ kỳ lạ này cho thấy tỷ lệ có thể bị thao túng như thế nào, tạo ra hiệu ứng hài hước:

![biểu đồ xấu 4](../../../../translated_images/vi/bad-chart-4.68cfdf4011b45447.webp)

Một **mối tương quan giả** là mối liên hệ thống kê có vẻ tồn tại nhưng không chứng minh được mối quan hệ nhân quả có ý nghĩa. [Spurious Correlations](https://tylervigen.com/spurious-correlations) minh họa điều này bằng các chuỗi thời gian không liên quan, chẳng hạn như tỷ lệ ly hôn và mức tiêu thụ bơ thực vật. Một nhóm Reddit cũng sưu tầm các [biểu đồ gây hiểu lầm hoặc khó hiểu](https://www.reddit.com/r/dataisugly/top/?t=all).

Điều quan trọng là phải hiểu mắt người dễ bị đánh lừa bởi các biểu đồ gây hiểu lầm đến mức nào. Ngay cả khi nhà khoa học dữ liệu có ý tốt, việc chọn sai loại biểu đồ, chẳng hạn như biểu đồ tròn có quá nhiều danh mục, cũng có thể gây hiểu lầm.

## Màu sắc

Trong biểu đồ “bạo lực súng đạn ở Florida” phía trên, bạn đã thấy màu sắc có thể bổ sung một lớp ý nghĩa cho biểu đồ như thế nào, đặc biệt là những biểu đồ không được tạo bằng các thư viện như Matplotlib và Seaborn, vốn có nhiều thư viện và bảng màu đã được kiểm chứng. Nếu tự vẽ biểu đồ, hãy dành chút thời gian tìm hiểu [lý thuyết màu sắc](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Đừng chỉ dựa vào màu sắc. Hãy thêm nhãn trực tiếp, hình dạng dấu hoặc kiểu đường dễ phân biệt, độ tương phản phù hợp và phần tóm tắt bằng văn bản hoặc bảng dữ liệu. Chú giải khi rê chuột nên bổ sung, chứ không thay thế thông tin có thể xem được mà không cần rê chuột.

Ý nghĩa của màu sắc thay đổi tùy theo văn hóa và ngữ cảnh; màu đỏ không phải lúc nào cũng có nghĩa là nguy hiểm, cũng như màu xanh lá không phải lúc nào cũng có nghĩa là thành công. Hãy giải thích cách ánh xạ bằng nhãn, thay vì mong người đọc tự suy ra.

Chọn bảng màu phù hợp với loại biến bạn có:

| Biến | Bảng màu | Ví dụ |
| --- | --- | --- |
| Danh mục không có thứ tự | Các màu riêng biệt, không hàm ý thứ hạng | Loài chim |
| Giá trị số có thứ tự | Tuần tự: chuyển sắc rõ ràng từ nhạt đến đậm | Sản lượng từ thấp đến cao |
| Các giá trị xoay quanh một điểm giữa có ý nghĩa | Phân kỳ: hai hướng tách ra từ một tâm trung tính | Mức thay đổi dưới hoặc trên không |

## Định dạng biểu đồ để dễ đọc

Biểu đồ sẽ không có ý nghĩa nếu khó đọc. Hãy chọn kích thước sao cho nhãn dễ nhìn. Nếu biến phân loại có nhiều nhãn dài, chẳng hạn như tên các bang, hãy dùng biểu đồ cột ngang hoặc chia biểu đồ thành các ô nhỏ hơn.

Gắn nhãn cho các trục, thêm chú giải nếu cần và cung cấp chú giải bật lên khi rê chuột để người đọc hiểu dữ liệu tốt hơn.

Nếu nhãn dài, hãy thử ngắt dòng trước khi xoay chúng. [bộ công cụ 3D của Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) có thể vẽ dữ liệu ba chiều, nhưng phối cảnh có thể che khuất các điểm và làm sai lệch việc so sánh. Hãy ưu tiên chế độ xem hai chiều hoặc các ô nhỏ, trừ khi chiều thứ ba giúp trả lời câu hỏi của bạn.

![biểu đồ 3D](../../../../translated_images/vi/3d.0cec12bcc60f0ce7.webp)

## Hiển thị biểu đồ động và 3D

Hoạt ảnh có thể giúp người đọc theo dõi sự chuyển đổi, nhưng cũng có thể gây xao nhãng hoặc khiến việc ghi nhớ và so sánh trở nên khó khăn hơn. Khi thiết kế biểu đồ động, hãy cung cấp nút tạm dừng, tôn trọng tùy chọn giảm chuyển động và đưa ra bản tóm tắt tĩnh.

Một ví dụ lịch sử là bài viết của Guardian *Bussed Out*, kết hợp bản đồ và biểu đồ tương tác với bài viết cuộn để tìm hiểu các chương trình di dời người vô gia cư trên khắp Hoa Kỳ. Hãy xem đây là ví dụ về cách kể chuyện, không phải hướng dẫn thiết lập thư viện hiện hành.

![di chuyển bằng xe buýt](../../../../translated_images/vi/busing.7b9e3b41cd4b981c.webp)

> “Bussed Out: How America Moves its Homeless” của [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Trực quan hóa do Nadieh Bremer và Shirley Wu thực hiện

Bài học này không đủ chuyên sâu để hướng dẫn các thư viện trực quan hóa mạnh mẽ này, nhưng bạn có thể thử dùng D3 trong ứng dụng Vue.js với một thư viện để hiển thị cuốn sách “Dangerous Liaisons” dưới dạng mạng xã hội động.

> *Les Liaisons Dangereuses* (1782), của Choderlos de Laclos, là một **tiểu thuyết thư tín**: — một câu chuyện được kể qua các bức thư. Các nhân vật gồm Vicomte de Valmont và Marquise de Merteuil. Việc ánh xạ người gửi và người nhận cho phép bạn khám phá ai liên lạc với ai, mà không coi đồ thị là bản tường thuật đầy đủ về câu chuyện.

Bạn sẽ hoàn thành một ứng dụng web sử dụng [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 và bản dựng tương thích của Vue. Một **nút** đại diện cho một nhân vật; một **liên kết**, hay cạnh đại diện cho một bức thư. Mô phỏng lực di chuyển các nút để tạo bố cục dễ đọc. Kéo các nút sẽ thay đổi vị trí của chúng, chứ không làm thay đổi dữ liệu thư từ gốc. Khoảng cách là lựa chọn bố cục, không phải thước đo tình bạn hay tầm quan trọng.

Thành phần đồ thị cũ được giữ lại cho bài thực hành này, chứ không được giới thiệu như một bản triển khai Vue 3 gốc. Hãy dùng các phần phụ thuộc của dự án đã được lưu trong kho mã, thay vì thay thế bằng phiên bản từ một hướng dẫn bên ngoài. Chế độ xem động không cung cấp phương án thay thế dễ tiếp cận đầy đủ: khi điều chỉnh cho người khác sử dụng, hãy thêm bảng người gửi–người nhận và phần tóm tắt bằng văn bản.

![liaisons](../../../../translated_images/vi/liaisons.7b440b28f6d07ea4.webp)

## Dự án: Tạo biểu đồ mạng bằng D3.js

> Thư mục bài học này có một `solution` thư mục chứa dự án hoàn chỉnh để bạn tham khảo.

1. Làm theo hướng dẫn trong tệp README.md ở thư mục gốc của thư mục khởi đầu. Đảm bảo bạn đã cài NPM và Node.js trên máy trước khi cài đặt các phần phụ thuộc của dự án.

2. Mở `starter/src` thư mục. Bạn sẽ thấy một `assets` thư mục chứa tệp .json có tất cả thư từ trong tiểu thuyết, được đánh số và có chú thích “to” và “from”.

3. Hoàn thiện mã trong `components/Nodes.vue` để bật tính năng trực quan hóa. Tìm phương thức có tên `createLinks()` và thêm đoạn mã sau.

Tạo bảng tra cứu ánh xạ tên mỗi nhân vật sang ID nút của họ, rồi tạo một liên kết cho mỗi bức thư. Tên phải khớp chính xác: tập dữ liệu luôn dùng `Cécile Volanges`, kể cả thư số 1 (có cách viết nguồn là `Cécile de Volanges`). Kiểm tra cả hai đầu mút trước khi tạo cạnh; không bao giờ thay bằng nút số không hoặc dùng lại các đầu mút của thư trước đó khi không tìm thấy tên.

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

`Map.has` phân biệt tên không xác định với ID hợp lệ `0`. Thay thế `this.links` cũng ngăn tạo cạnh trùng lặp nếu bạn dựng lại đồ thị. Lời giải tham khảo tách thuật toán này thành `src/graph.mjs` để có thể kiểm thử mà không cần trình duyệt. Từ thư mục bài học này, chạy `node --test tests/graph.test.mjs`: cả hai tập dữ liệu phải tạo ra 176 liên kết được nhận diện chính xác giữa 15 nhân vật. Các thư từ lặp lại giữa cùng một cặp nhân vật vẫn là các cạnh riêng biệt.

Để tìm hiểu thêm về mảng JavaScript và sự kiện trình duyệt, hãy xem [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Tài liệu này bổ trợ chứ không thay thế bài thực hành trực quan hóa.

Chạy `npm run serve` từ thư mục khởi đầu và xem xét đồ thị. Đối chiếu một số liên kết với hồ sơ thư từ trước khi diễn giải mạng lưới.

## 🚀 Thử thách

Hãy khám phá internet để tìm các biểu đồ trực quan gây hiểu lầm. Tác giả đánh lừa người xem như thế nào, và điều đó có chủ ý không? Hãy thử chỉnh sửa biểu đồ để thể hiện chúng theo cách phù hợp.

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ôn tập và tự học

Dưới đây là một số bài viết về trực quan hóa dữ liệu gây hiểu lầm:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Khám phá các hình ảnh trực quan về tài sản và hiện vật lịch sử sau:

https://handbook.pubpub.org/

Đọc bài viết này về cách hoạt ảnh có thể cải thiện biểu đồ trực quan của bạn:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Bài tập

[Tạo biểu đồ trực quan tùy chỉnh của riêng bạn](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->