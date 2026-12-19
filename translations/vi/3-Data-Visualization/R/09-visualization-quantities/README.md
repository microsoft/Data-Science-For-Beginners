# Trực quan hóa các đại lượng

|![Bản ghi chú hình ảnh tóm tắt các cách trực quan hóa các đại lượng](../../../../../translated_images/vi/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Trực quan hóa các đại lượng - _Bản ghi chú hình ảnh của [@nitya](https://twitter.com/nitya)_ |

Trong bài học này, bạn sẽ dùng R để so sánh các phép đo và đếm các nhóm trong bộ dữ liệu về các loài chim ở Minnesota. Mỗi trong số 443 hàng mô tả một loài, không phải một cá thể chim hay một cuộc khảo sát quần thể. Bạn cũng sẽ tìm hiểu các phép đo đáng ngờ thay vì cho rằng bộ dữ liệu đã chuẩn bị sẵn là không có lỗi.

## [Bài trắc nghiệm trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Quan sát sải cánh bằng ggplot2

Một thư viện tuyệt vời để tạo cả biểu đồ đơn giản lẫn phức tạp thuộc nhiều loại khác nhau là [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Nói chung, quy trình vẽ dữ liệu bằng các thư viện này bao gồm xác định những phần trong dataframe mà bạn muốn nhắm đến, thực hiện mọi phép biến đổi cần thiết trên dữ liệu đó, gán giá trị cho trục x và y, quyết định loại biểu đồ sẽ hiển thị, rồi hiển thị biểu đồ.

`ggplot2` tuân theo [Ngữ pháp đồ họa](https://en.wikipedia.org/wiki/Ggplot2): một cách mô tả biểu đồ dưới dạng dữ liệu, ánh xạ trực quan và các lớp. Một **ánh xạ thẩm mỹ** liên kết một cột với một thuộc tính trực quan, chẳng hạn như vị trí ngang hoặc màu sắc. Một **hình học** xác định các dấu cần vẽ, chẳng hạn như điểm, đường hoặc cột.

> ✅ Biểu đồ = Dữ liệu + Thẩm mỹ + Hình học
>
> - Dữ liệu là bộ dữ liệu
> - Thẩm mỹ biểu thị các biến cần nghiên cứu (các biến x và y)
> - Hình học là loại biểu đồ (biểu đồ đường, biểu đồ cột, v.v.)

Chọn hình học phù hợp nhất (loại biểu đồ) dựa trên dữ liệu và câu chuyện bạn muốn kể bằng biểu đồ. 

> - Phân tích xu hướng theo thời gian: đường
> - So sánh giá trị giữa các nhóm: cột dọc hoặc ngang
> - Thể hiện mối quan hệ giữa các phần với tổng thể: tròn
> - Thể hiện phân bố số: histogram hoặc biểu đồ hộp
> - Thể hiện mối quan hệ giữa hai phép đo: biểu đồ phân tán

✅ Bạn cũng có thể xem qua [tờ hướng dẫn nhanh](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) mô tả này về ggplot2.

## Tạo biểu đồ đường về giá trị sải cánh của chim

Mở bảng điều khiển R với thư mục bài học này làm thư mục làm việc và nhập bộ dữ liệu. Trước khi bắt đầu, hãy chuẩn bị R với `ggplot2` và `dplyr` bằng nguồn gói đã được tổ chức của bạn phê duyệt. Không có ví dụ nào cài đặt gói; hãy xem [hướng dẫn xác thực R](../README.md).
> Lưu ý: Bộ dữ liệu được lưu ở thư mục gốc của kho lưu trữ này trong thư mục `/data` .

Hãy nhập bộ dữ liệu và xem các hàng đầu tiên. Lệnh `head()` của R hiển thị sáu hàng theo mặc định; bảng bên dưới là trích đoạn gồm năm hàng.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Phần đầu dữ liệu có cả văn bản và số:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Hãy vẽ biểu đồ các giá trị sải cánh tối đa. Chiều dài và sải cánh được tính bằng centimet (cm), còn khối lượng cơ thể tính bằng gam (g), như bên dưới sẽ tìm hiểu các giá trị đáng ngờ.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Ở đây, bạn tải gói đã được cài đặt sẵn `ggplot2` bằng `library("ggplot2")`. `ggplot()` chỉ định bộ dữ liệu và các biến trục; `geom_line()` thêm một đường. Tên chim không phải là chuỗi thời gian, vì vậy đường đầu tiên này là sự khảo sát các giá trị, không phải bằng chứng về xu hướng.

![Biểu đồ đường sải cánh tối đa](../../../../../translated_images/vi/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Bạn nhận thấy điều gì ngay lập tức? Có vẻ có ít nhất một giá trị ngoại lệ — sải cánh đó thật đáng kinh ngạc! Sải cánh hơn 2000 centimet tương đương hơn 20 mét — liệu có thằn lằn bay Pterodactyl đang lang thang ở Minnesota không? Hãy tìm hiểu.

Bạn có thể sắp xếp các phép đo trong Excel để xác định những giá trị bất thường này. Ở đây, hãy tiếp tục tìm hiểu chúng trực tiếp trên biểu đồ; đừng chỉnh sửa chúng khi chưa kiểm tra nguồn và đơn vị.

Thêm nhãn vào trục x để cho biết đang nói đến loại chim nào:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Chúng ta chỉ định góc trong `theme` và chỉ định nhãn trục x và y trong `xlab()` và `ylab()` tương ứng. Lệnh `ggtitle()` đặt tên cho biểu đồ/biểu đồ.

![Biểu đồ đường sải cánh tối đa đã cải tiến](../../../../../translated_images/vi/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Ngay cả khi xoay nhãn 45 độ, vẫn có quá nhiều nhãn để đọc. Hãy thử một cách khác: chỉ gắn nhãn cho các giá trị ngoại lệ và đặt nhãn bên trong biểu đồ. Bạn có thể dùng biểu đồ phân tán để có thêm chỗ đặt nhãn:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Điều gì đang xảy ra ở đây? Bạn đã dùng hàm `geom_point()` để vẽ các điểm phân tán. Bằng cách này, bạn đã thêm nhãn cho những con chim có `MaxWingspan > 500` và đồng thời ẩn các nhãn trên trục x để biểu đồ bớt rối. 

Bạn phát hiện ra điều gì?

![Biểu đồ phân tán sải cánh tối đa](../../../../../translated_images/vi/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Lọc dữ liệu

Đại bàng đầu trắng và chim ưng đồng cỏ có số đo sải cánh được ghi nhận lớn bất thường. Một **giá trị ngoại lệ** là giá trị cách xa phần lớn các giá trị khác; nguyên nhân có thể là sự không khớp đơn vị, lỗi ghi chép hoặc một quan sát có thật. Chỉ nhìn biểu đồ thì không thể biết được điều nào đúng. Tạo một dataframe riêng với sải cánh dưới 500 cm để so sánh các giá trị còn lại:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Chúng ta đã tạo một dataframe riêng `birds_filtered` cho phần minh họa về sải cánh này. Hãy giữ lại dữ liệu `birds` ban đầu để đếm và xem các phép đo khác: một số đo sải cánh đáng ngờ không làm mất hiệu lực nhóm hay khối lượng của loài chim đó. Hãy đối chiếu đơn vị với nguồn trước khi chỉnh sửa hoặc loại bỏ một quan sát.

![Biểu đồ phân tán sải cánh tối đa đã cải tiến](../../../../../translated_images/vi/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Giờ đây, khi các sải cánh còn lại dễ so sánh hơn, hãy quay lại bộ dữ liệu đầy đủ để trả lời những câu hỏi khác.

Biểu đồ đường và biểu đồ phân tán có thể hiển thị thông tin về các giá trị dữ liệu và phân bố của chúng, nhưng ta cũng muốn suy nghĩ về những giá trị vốn có trong bộ dữ liệu này. Bạn có thể tạo biểu đồ để trả lời những câu hỏi sau về số lượng:

> - Có bao nhiêu loài được liệt kê thuộc mỗi nhóm chim?
> - Có bao nhiêu loài được liệt kê có từng tình trạng bảo tồn được ghi nhận?
> - Có bao nhiêu loài được liệt kê thuộc mỗi chi hoặc bộ (các nhóm phân loại sinh học)?

## Khám phá biểu đồ cột

Biểu đồ cột rất hữu ích khi bạn cần thể hiện các nhóm dữ liệu. Hãy khám phá các nhóm chim có trong bộ dữ liệu này để xem nhóm nào phổ biến nhất xét theo số lượng.
Hãy đếm số loài trong bộ dữ liệu ban đầu. Đừng cộng gộp chiều dài, khối lượng và sải cánh: không thể cộng các đại lượng có đơn vị khác nhau một cách có ý nghĩa.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Hàm [dplyr `count()` trả về một hàng cho mỗi nhóm.](https://dplyr.tidyverse.org/reference/count.html) trả về một hàng cho mỗi nhóm. `geom_col()` dùng các số đếm này làm chiều cao của các cột. Tổng của chúng bằng 443 loài.

Tên các nhóm chen chúc trên trục ngang. Ta có thể giúp chúng dễ đọc hơn mà không thay đổi số đếm.

Vì có nhiều nhóm, hãy đặt nhãn trên trục dọc và dùng các cột ngang:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` đếm số hàng của từng nhóm, còn `sort = TRUE` sắp xếp số đếm từ lớn nhất đến nhỏ nhất. Việc thiết lập các mức của factor giúp giữ nguyên thứ tự nhóm này trong biểu đồ. `coord_flip()` đổi chỗ các trục để tạo các cột ngang.

![độ dài theo nhóm](../../../../../translated_images/vi/category-length.7e34c296690e85d6.webp)

Nhóm Vịt/Ngỗng/Nhóm chim nước có nhiều loài được liệt kê nhất: 45. Điều này không có nghĩa nhóm đó có nhiều cá thể chim nhất ở Minnesota; bộ dữ liệu không đo độ phong phú. Hãy thêm `birds_count` dưới dạng bảng bên cạnh biểu đồ để người đọc có thể tra cứu các giá trị chính xác mà không phải dựa vào hình ảnh.

✅ Hãy thử đếm một số loại khác trong bộ dữ liệu này. Có điều gì khiến bạn ngạc nhiên không?

## So sánh dữ liệu

Bạn có thể thử các cách so sánh dữ liệu theo nhóm khác nhau bằng cách tạo các trục mới. Hãy so sánh MaxLength của chim dựa trên nhóm:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Chúng ta tóm tắt dữ liệu `birds` ban đầu theo `Category`: chiều dài tối đa lớn nhất và chiều dài tối thiểu nhỏ nhất trong mỗi nhóm, tính bằng centimet. Hai giá trị cực trị này có thể thuộc về hai loài khác nhau; chúng không phải là khoảng chiều dài của cùng một con chim.

![so sánh dữ liệu](../../../../../translated_images/vi/comparingdata.f486a450d61c7ca5.webp)

Hãy so sánh các giá trị với điều bạn dự đoán về những loài chim này, nhưng kiểm tra bảng trước khi chấp nhận kết quả. Một biểu đồ trông có vẻ hợp lý không chứng minh được các phép đo nền tảng là chính xác.

Bạn có thể tạo biểu đồ cột thú vị hơn bằng cách chồng dữ liệu lên nhau. Hãy chồng chiều dài tối thiểu và tối đa trong một nhóm chim:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![các giá trị chồng lên nhau](../../../../../translated_images/vi/superimposed-values.5363f0705a1da416.webp)

Cột màu xanh lam biểu thị chiều dài tối đa được ghi nhận dài nhất của nhóm; màu cam biểu thị chiều dài tối thiểu ngắn nhất. Các cột được phủ lên nhau, không phải cộng lại. Hãy trình bày các giá trị này trong một bảng và giải thích màu sắc để người đọc không phải đoán ý nghĩa của hai cột.

## 🚀 Thử thách

Bộ dữ liệu về chim này cung cấp vô vàn thông tin về các loại chim khác nhau trong một hệ sinh thái cụ thể. Hãy tìm kiếm trên Internet xem bạn có thể tìm thấy những bộ dữ liệu khác về chim hay không. Thực hành xây dựng biểu đồ về những loài chim này để khám phá các sự thật mà bạn chưa từng biết.

## [Bài trắc nghiệm sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ôn tập và tự học

Bạn đã dùng `ggplot2` để trực quan hóa các đại lượng. Để tự luyện tập thêm, hãy khám phá một thư viện trực quan hóa khác, chẳng hạn như [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) hoặc [Plotly](https://github.com/plotly/plotly.R#readme), rồi so sánh cách thư viện đó trình bày cùng một dữ liệu.

## Bài tập

[Đường, điểm phân tán và cột](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->