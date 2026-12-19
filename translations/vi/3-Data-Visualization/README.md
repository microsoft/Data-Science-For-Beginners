# Trực quan hóa

![một con ong trên bông hoa oải hương](../../../translated_images/vi/bee.0aa1d91132b12e3a.webp)
> Ảnh của <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> trên <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Trực quan hóa dữ liệu là một trong những nhiệm vụ quan trọng nhất của nhà khoa học dữ liệu. Một hình ảnh có giá trị bằng 1000 từ, và biểu đồ trực quan có thể giúp bạn xác định đủ loại đặc điểm thú vị trong dữ liệu, chẳng hạn như đột biến, giá trị ngoại lệ, nhóm, xu hướng và nhiều điều khác, giúp bạn hiểu câu chuyện mà dữ liệu muốn kể.

Trong năm bài học này, bạn sẽ khám phá dữ liệu lấy từ thiên nhiên và tạo ra những hình ảnh trực quan thú vị, đẹp mắt bằng nhiều kỹ thuật khác nhau.

Thiết lập [môi trường Python dùng chung](../INSTALLATION.md) trước khi mở các sổ tay (pandas, NumPy, Matplotlib, Seaborn và PyWaffle). Chạy mỗi sổ tay với thư mục riêng của nó làm thư mục làm việc: các ví dụ README trong bài học sử dụng `../../data`, trong khi các sổ tay tham khảo trong `solution` sử dụng `../../../data`. Các sổ tay khởi đầu chỉ có tiêu đề cố ý để phần phân tích cho bạn tự thực hiện. Đối với các gói R, thư mục làm việc và việc kiểm tra thực thi, hãy làm theo [hướng dẫn thiết lập R](R/README.md).

Chạy các bài kiểm tra Python chuyên biệt từ thư mục gốc của kho lưu trữ bằng `python -m unittest discover -s 3-Data-Visualization/tests -v`. Các bài kiểm tra này chạy bốn sổ tay tham khảo, sổ tay tương quan và các khối mã Python tiếng Anh trong bài học, lưu biểu đồ đã kết xuất vào `artifacts`(thư mục bị bỏ qua trong Git) và kiểm tra kết quả số liệu. Để thực hành thêm về dự đoán cổ điển, chương trình [Học máy cho người mới bắt đầu](https://github.com/microsoft/ML-For-Beginners) của Microsoft phát triển dựa trên các kỹ năng khám phá dữ liệu này.

| Số thứ tự chủ đề | Chủ đề | Bài học được liên kết | Tác giả |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Trực quan hóa số lượng | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Trực quan hóa phân phối | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Trực quan hóa tỷ lệ | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Trực quan hóa mối quan hệ | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Tạo biểu đồ trực quan có ý nghĩa | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Ghi công

Các bài học về trực quan hóa này được viết với 🌸 bởi [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) và [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Dữ liệu về sản lượng mật ong của Hoa Kỳ được lấy từ dự án của Jessica Li trên [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Dữ liệu](https://usda.library.cornell.edu/concern/publications/rn301137d) được lấy từ [Bộ Nông nghiệp Hoa Kỳ](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Dữ liệu về nấm Agaricus/và Lepiota được lấy từ [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), do Hatteras Dunton chỉnh sửa. Dữ liệu mô tả các mẫu giả định thuộc 23 loài nấm có phiến, dựa trên *Cẩm nang thực địa về nấm Bắc Mỹ của Hiệp hội Audubon* (1981). Bộ dữ liệu gốc được tặng cho Kho lưu trữ Học máy UCI vào năm 1987. Đây là bài tập phân tích, không phải hướng dẫn nhận dạng nấm ăn được.

🦆 Dữ liệu về chim Minnesota lấy từ [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) được thu thập từ [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) bởi Hannah Collins.

Tất cả các bộ dữ liệu này được cấp phép theo [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->