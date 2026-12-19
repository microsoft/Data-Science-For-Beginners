# Trực quan hóa tỷ lệ

|![ Ghi chú phác họa của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/vi/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Trực quan hóa tỷ lệ - _Ghi chú phác họa của [@nitya](https://twitter.com/nitya)_ |

Trong bài học này, bạn sẽ trực quan hóa **các tỷ lệ**: số lượng của từng danh mục chia cho tổng số quan sát. Bộ dữ liệu nấm Agaricus/Lepiota chứa 8.124 mẫu giả định với 23 cột. Số hàng không phải là số loài riêng biệt hay ước tính về độ phổ biến của chúng trong tự nhiên.

Các mẫu này dùng để học phân tích dữ liệu, không phải để quyết định một cây nấm ngoài thực tế có an toàn để ăn hay không. Bạn sẽ so sánh ba cách hiển thị các phần của một tổng thể:

- Biểu đồ tròn 🥧
- Biểu đồ vành khuyên 🍩
- Biểu đồ waffle 🧇

> 💡 Hãy dùng các ví dụ ggplot2 trong bài học này để khám phá bộ dữ liệu nấm. Kho lưu trữ [Charticulator của Microsoft](https://github.com/microsoft/charticulator) đã được lưu trữ; các hướng dẫn trước đây trong đó không phải là lộ trình học bắt buộc hay còn được duy trì.

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Tìm hiểu về các loại nấm 🍄

Khởi động R trong thư mục bài học này bằng `ggplot2` và `dplyr` đã được cài đặt; xem [hướng dẫn thiết lập và xác thực R](../README.md). Các mẫu nấm giả định này giúp học phân tích, không giúp nhận dạng nấm an toàn hay xác định khả năng ăn được. Hãy nhập dữ liệu:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Một bảng được in ra với một số dữ liệu tuyệt vời để phân tích:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Các cột mô tả các danh mục bằng văn bản. Để vẽ biểu đồ tỷ lệ, hãy đếm số hàng trong từng danh mục; bạn không cần gán các con số tùy ý cho tên danh mục. `names()` liệt kê tên các cột, chứ không phải kiểu dữ liệu của chúng. Theo mặc định, `read.csv()` đổi dấu gạch nối trong tên cột thành dấu chấm, đó là lý do mã sử dụng `cap.color` thay vì `cap-color`:

```r
names(mushrooms)
```

Kết quả là:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Nhóm các hàng theo cột `class` , sau đó dùng `n()` để đếm số mẫu trong từng nhóm:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


In bản tóm tắt mới `grouped`; các hàng ban đầu trong `mushrooms` vẫn được giữ lại:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Nếu làm theo thứ tự trong bảng này để tạo nhãn danh mục lớp, bạn có thể dựng biểu đồ tròn. 

## Biểu đồ tròn!

Một **biểu đồ tròn** chia hình tròn thành các lát có kích thước tỷ lệ với số lượng. Hai lớp tạo thành một tổng thể gồm 8.124 mẫu: 51,8% ăn được và 48,2% có độc. Hãy đặt bảng bên cạnh biểu đồ để người đọc không phải ước lượng giá trị dựa trên góc của các lát.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, một biểu đồ tròn thể hiện tỷ lệ của dữ liệu này theo hai lớp nấm. Việc sắp xếp nhãn cho đúng là rất quan trọng, đặc biệt là ở đây, vì vậy hãy nhớ kiểm tra thứ tự mà mảng nhãn được tạo ra!!

![biểu đồ tròn](../../../../../translated_images/vi/pie1-wb.685df063673751f4.webp)

## Biểu đồ vành khuyên!

Một biểu đồ tròn có phần giữa rỗng, còn gọi là biểu đồ vành khuyên, trông thú vị hơn đôi chút. Hãy xem dữ liệu của chúng ta bằng phương pháp này.

Hãy xem các môi trường sống khác nhau nơi nấm mọc:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Kết quả là:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Ở đây, bạn đang nhóm dữ liệu theo môi trường sống. Có 7 môi trường được liệt kê, vì vậy hãy dùng chúng làm nhãn cho biểu đồ vành khuyên:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![biểu đồ vành khuyên](../../../../../translated_images/vi/donut-wb.34e6fb275da9d834.webp)

Mã này chỉ dùng ggplot2: một cột xếp chồng trở thành vòng tròn khi dùng tọa độ cực. Nhãn được lấy từ cùng cột habitat với số lượng.

Với bảy danh mục, biểu đồ thanh ngang có nhãn thường giúp so sánh dễ hơn so với các lát. Hãy đặt bảng số lượng theo môi trường sống bên cạnh một trong hai biểu đồ để người xem vẫn có thể tra cứu giá trị mà không cần dựa vào màu sắc.

Giờ đây khi đã biết cách nhóm dữ liệu rồi hiển thị dưới dạng biểu đồ tròn hoặc vành khuyên, bạn có thể khám phá các loại biểu đồ khác. Hãy thử biểu đồ waffle, một cách khác để khám phá số lượng.

## Biểu đồ waffle!

Biểu đồ waffle thể hiện tỷ lệ dưới dạng một lưới hình vuông. Ta có thể tạo biểu đồ này bằng ggplot2 đã được tải, mà không cần cài thêm gói trong quá trình phân tích.

Chọn một phần dữ liệu để nhóm:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Tạo biểu đồ waffle bằng cách tạo nhãn rồi nhóm dữ liệu:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Phương pháp phần dư lớn nhất bắt đầu bằng các ô nguyên, sau đó phân bổ số ô còn lại cho các phần có giá trị thập phân lớn nhất. Tổng 1.000 ô tương ứng 100%; mỗi danh mục lệch ít hơn một ô so với tỷ lệ chính xác. Tên màu được gắn với các danh mục, không dựa trên một thứ tự sắp xếp giả định.

![biểu đồ waffle](../../../../../translated_images/vi/waffle.aaa75c5337735a6e.webp)

Bạn đã thực hành ba cách thể hiện các phần của một tổng thể. Trước khi chọn một cách, hãy kiểm tra để đảm bảo các danh mục không chồng lấn và tổng số lượng của chúng bằng tổng số đã nêu. Hãy giữ lại số lượng chính xác và dùng biểu đồ thanh khi việc so sánh chính xác quan trọng hơn góc nhìn về các phần trong tổng thể.

## 🚀 Thử thách

Dùng ggplot2 để so sánh số lượng của cùng các danh mục bằng biểu đồ tròn và biểu đồ thanh. Giữ nhãn danh mục và màu sắc nhất quán, đồng thời giải thích biểu đồ nào giúp so sánh các chênh lệch nhỏ dễ hơn.

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ôn tập & Tự học

Đôi khi không dễ nhận ra nên dùng biểu đồ tròn, vành khuyên hay waffle. Dưới đây là một số bài viết về chủ đề này:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Hãy tìm hiểu thêm để biết thêm thông tin về lựa chọn khó khăn này.

## Bài tập

[Hãy thử trong Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->