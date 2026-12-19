# Trực quan hóa phân bố

|![Sketchnote tóm tắt các phân bố và biểu đồ tần suất](../../../../../translated_images/vi/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Trực quan hóa phân bố - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

Trong bài học trước, bạn đã điều tra các giá trị sải cánh đáng ngờ và so sánh các nhóm chim theo chiều dài. Ở đây, bạn sẽ khám phá cách các phép đo phân bố giữa những loài được liệt kê. Một giá trị đáng ngờ cần được điều tra; một giá trị ngoại lệ không tự động là lỗi.

## [Câu đố trước bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Khám phá tập dữ liệu chim

Một cách khác để đào sâu dữ liệu là xem xét phân bố của nó, tức cách dữ liệu được sắp xếp dọc theo một trục. Chẳng hạn, có thể bạn muốn tìm hiểu phân bố tổng thể của sải cánh tối đa hoặc khối lượng cơ thể tối đa của các loài chim ở Minnesota trong tập dữ liệu này. 

Khởi động R trong thư mục bài học này bằng `ggplot2` đã được cài đặt (xem [hướng dẫn thiết lập và xác thực R](../README.md)). Giữ lại tất cả các loài chim khi tạo biểu đồ tần suất khối lượng cơ thể: bộ lọc chỉ giữ các giá trị sải cánh của bài 09 không áp dụng cho khối lượng.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Tên                         | Tên khoa học         | Nhóm              | Bộ        | Họ   | Chi       | Tình trạng bảo tồn | Chiều dài tối thiểu | Chiều dài tối đa | Khối lượng cơ thể tối thiểu | Khối lượng cơ thể tối đa | Sải cánh tối thiểu | Sải cánh tối đa |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Vịt huýt bụng đen | Dendrocygna autumnalis | Vịt/Ngỗng/Thủy cầm | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Vịt huýt vàng nâu       | Dendrocygna bicolor    | Vịt/Ngỗng/Thủy cầm | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ngỗng tuyết                   | Anser caerulescens     | Vịt/Ngỗng/Thủy cầm | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ngỗng Ross                 | Anser rossii           | Vịt/Ngỗng/Thủy cầm | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ngỗng trán trắng lớn  | Anser albifrons        | Vịt/Ngỗng/Thủy cầm | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Nhìn chung, bạn có thể nhanh chóng quan sát cách dữ liệu phân bố bằng biểu đồ phân tán, như đã làm trong bài học trước:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![chiều dài tối đa theo bộ](../../../../../translated_images/vi/max-length-per-order.e5b283d952c78c12.webp)

Mỗi điểm biểu thị chiều dài tối đa tính bằng centimet của một loài, được nhóm theo bộ sinh học. Để xem có bao nhiêu loài nằm trong mỗi khoảng của một phép đo, hãy dùng biểu đồ tần suất.

## Làm việc với biểu đồ tần suất

Một **biểu đồ tần suất** chia các giá trị số thành những khoảng được gọi là **khoảng lớp**, rồi đếm số quan sát trong mỗi khoảng. Không giống biểu đồ cột về các nhóm có tên, trục ngang của biểu đồ này tuân theo thang số. Trong ggplot2, `geom_histogram()` vẽ các cột này. Ở đây, mỗi hàng đếm một loài, không phải một cá thể chim.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![phân bố trên toàn bộ tập dữ liệu](../../../../../translated_images/vi/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Phần lớn các loài được liệt kê có khối lượng cơ thể tối đa dưới 2.000 g. Thử dùng 30 khoảng lớp thay vì 10 để xem chi tiết hơn. Việc chọn khoảng lớp làm thay đổi cách hiển thị, chứ không làm thay đổi các quan sát gốc:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![phân bố với 30 khoảng lớp](../../../../../translated_images/vi/distribution-30bins.6a3921ea7a421bf7.webp)

Toàn bộ phân bố **lệch phải**: phần lớn quan sát nằm ở phía giá trị thấp, với phần đuôi dài hướng về khối lượng lớn hơn. Để nghiên cứu các loài nhỏ hơn, hãy chọn một tập con—nhưng mô tả bộ lọc rõ ràng, vì biểu đồ mới không còn đại diện cho tất cả các loài.

Lọc dữ liệu để chỉ lấy những loài chim có khối lượng cơ thể tối đa lớn hơn 1 và nhỏ hơn 60 gam, rồi hiển thị 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![biểu đồ tần suất đã lọc](../../../../../translated_images/vi/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Để quay lại toàn bộ 443 loài, hãy dùng `data=birds` thay vì `data=birds_filtered_1`. Giữ nguyên `aes(x=MaxBodyMass)` để chọn cùng một phép đo.

Bạn cũng có thể thử thêm một số cải tiến về màu sắc và nhãn cho biểu đồ tần suất:

Biểu đồ tần suất **2D** chia hai trục số thành các khoảng lớp hình chữ nhật. Màu của mỗi hình chữ nhật cho biết số lượng quan sát nằm trong cặp khoảng đó. So sánh khối lượng cơ thể tối đa tính bằng gam với chiều dài tối đa tính bằng centimet:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Thang màu biểu thị số lượng loài, không phải độ mạnh của mối tương quan. Hãy xem các quan sát tập trung ở đâu, rồi kiểm tra xem mối quan hệ có vẻ tồn tại đó có còn đúng với các cách chọn khoảng lớp khác nhau hay không.

![biểu đồ 2D](../../../../../translated_images/vi/2d-plot.c504786f439bd7eb.webp)

Biểu đồ tần suất thường hoạt động tốt với dữ liệu số. Nhưng nếu cần xem phân bố theo dữ liệu dạng văn bản thì sao? 

## Khám phá phân bố bằng dữ liệu dạng văn bản trong tập dữ liệu 

Tập dữ liệu này cũng có thông tin hữu ích về nhóm chim, chi, loài, họ và tình trạng bảo tồn. Hãy tìm hiểu sâu hơn về thông tin bảo tồn này. Các loài chim phân bố ra sao theo tình trạng bảo tồn?

> ✅ Trong tập dữ liệu, một số từ viết tắt được dùng để mô tả tình trạng bảo tồn. Các từ viết tắt này lấy từ [Các hạng mục trong Sách đỏ IUCN](https://www.iucnredlist.org/), một tổ chức lập danh mục tình trạng của các loài.
> 
> - CR: Cực kỳ nguy cấp
> - EN: Nguy cấp
> - EX: Tuyệt chủng
> - LC: Ít quan tâm
> - NT: Sắp bị đe dọa
> - VU: Sẽ nguy cấp

Nhóm các sải cánh tối thiểu theo tình trạng bảo tồn, dùng chung các ranh giới khoảng lớp. Biểu đồ tần suất xếp chồng cộng số lượng theo chiều dọc; biểu đồ phủ chồng vẽ các cột trong suốt chồng lên nhau mà không cộng chiều cao. Giữ nguyên mã tình trạng gốc và ánh xạ nhãn theo tên, không theo thứ tự ngẫu nhiên của chúng.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![sải cánh và tình trạng bảo tồn](../../../../../translated_images/vi/wingspan-conservation-collation.4024e9aa6910866a.webp)

Tập con gồm 193 loài có LC=179, NT=10, VU=3 và EN=1. Số lượng thô chủ yếu phản ánh nhóm LC; chúng không chứng minh rằng sải cánh dự đoán tình trạng bảo tồn. Các hình ảnh lịch sử cho thấy những phiên bản trước; hãy dùng nhãn và tổng số theo khoảng lớp chung trong mã hiện tại.

## Biểu đồ mật độ

Một **ước lượng mật độ hạt nhân (KDE)** vẽ một ước lượng trơn của phân bố số. Trục dọc là mật độ xác suất, không phải số lượng: diện tích dưới đường cong đã chuẩn hóa bằng 1. Điều này không liên quan đến mật độ quần thể chim, vốn cần số lượng cá thể chim trên một đơn vị diện tích.

Dùng `geom_density()` để ước lượng phân bố sải cánh tối thiểu:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![biểu đồ mật độ](../../../../../translated_images/vi/density-plot.675ccf865b76c690.webp)

Đường cong tóm tắt cùng các quan sát sải cánh tối thiểu như biểu đồ tần suất, nhưng chiều cao của nó không thể so sánh trực tiếp với số lượng trên cột. Việc làm trơn có thể che khuất cấu trúc hoặc kéo dài vượt quá giới hạn đo hợp lệ. Bây giờ hãy ước lượng phân bố khối lượng cơ thể tối đa từ các quan sát:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![mật độ khối lượng cơ thể](../../../../../translated_images/vi/bodymass-smooth.d31ce526d82b0a1f.webp)

Độ rộng băng **thông số** kiểm soát mức độ làm trơn. Giá trị nhỏ hơn `adjust` cho thấy nhiều biến thiên cục bộ hơn; giá trị lớn hơn làm trơn nhiều hơn. Không thiết lập nào mặc nhiên chính xác hơn:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![khối lượng cơ thể ít được làm trơn hơn](../../../../../translated_images/vi/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Đọc về các tham số có sẵn cho loại biểu đồ này và thử nghiệm!

So sánh phân bố khối lượng cơ thể theo bộ sinh học. Đường cong của mỗi nhóm có diện tích bằng 1, vì vậy bạn đang so sánh hình dạng chứ không phải quy mô nhóm. Hãy đặt một bảng đếm cạnh biểu đồ để cho biết mỗi đường cong dựa trên lượng dữ liệu bao nhiêu:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Chỉ những nhóm có ít nhất năm quan sát khác nhau mới có đường cong mật độ. Biện pháp bảo vệ trong bài học này giúp tránh khớp đường cong trơn với một quan sát duy nhất; đây không phải là bảo đảm thống kê. Hãy kiểm tra các nhóm nhỏ bằng biểu đồ điểm.
![khối lượng cơ thể theo bộ](../../../../../translated_images/vi/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Thử thách

Tìm ví dụ về biểu đồ tần suất được dùng trong một lĩnh vực khác. Phép đo nào được biểu diễn, mỗi khoảng lớp đếm gì và độ rộng khoảng lớp ảnh hưởng thế nào đến cách diễn giải? Biểu đồ phức tạp hơn không tự động hữu ích hơn.

## [Câu đố sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ôn tập và tự học

Bạn đã dùng `ggplot2` để so sánh các phân bố số. Để luyện tập thêm, hãy khám phá `geom_density_2d()`, công cụ vẽ các đường đồng mức của mật độ ước lượng cho hai biến số. Đọc [tài liệu hướng dẫn](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) và so sánh các đường đồng mức với biểu đồ phân tán của cùng các quan sát.

## Bài tập

[Vận dụng kỹ năng của bạn](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->