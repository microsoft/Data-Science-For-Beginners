# Trực quan hóa các mối quan hệ: Tất tần tật về mật ong 🍯

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/vi/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Trực quan hóa các mối quan hệ - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

Tiếp tục với các ví dụ tập trung vào thiên nhiên, hãy khám phá mối quan hệ giữa sản lượng mật ong, số lượng đàn ong, năng suất và giá cả bằng một bộ dữ liệu được xây dựng từ [Bộ Nông nghiệp Hoa Kỳ](https://www.nass.usda.gov/About_NASS/index.php). Các hàng mô tả các tiểu bang và năm, chứ không phải các giống mật ong.

Bộ dữ liệu gồm 626 quan sát theo tiểu bang báo cáo/và năm trong giai đoạn 1998–2012. Các cột ghi lại số lượng đàn ong, năng suất mỗi đàn, tổng sản lượng, lượng tồn kho, giá mỗi pound và giá trị sản xuất. Không phải tiểu bang nào cũng xuất hiện trong mọi năm.

Bạn có thể tìm hiểu sản lượng và giá cả thay đổi ra sao trong một tiểu bang, hoặc so sánh năng suất mỗi đàn giữa các tiểu bang. Giai đoạn này trùng với các báo cáo về [hội chứng sụp đổ đàn ong](https://npic.orst.edu/envir/ccd.html), nhưng bộ dữ liệu này không có số đo trực tiếp về hội chứng đó, bệnh tật hay sức khỏe của từng con ong.

## [Bài kiểm tra trước buổi học](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Dùng `geom_point()` và `geom_line()` của ggplot2 để khám phá [các mối quan hệ thống kê](https://ggplot2.tidyverse.org/). Bắt đầu với từng quan sát riêng lẻ, sau đó tính tổng hợp rõ ràng các giá trị cần thiết cho đường biểu diễn theo năm.

## Biểu đồ phân tán

Dùng biểu đồ phân tán để thể hiện giá mật ong thay đổi như thế nào qua từng năm ở mỗi tiểu bang. ggplot2, với `ggplot` và `geom_point`, thuận tiện nhóm dữ liệu theo tiểu bang và hiển thị điểm dữ liệu cho cả dữ liệu phân loại lẫn dữ liệu số. 

Hãy bắt đầu bằng cách nhập dữ liệu:

Khởi động R trong thư mục bài học này, với `ggplot2` đã được cài đặt; xem [hướng dẫn thiết lập và xác thực R](../README.md). 626 quan sát bao gồm 44 tiểu bang báo cáo trong giai đoạn 1998–2012, với mức độ bao phủ thay đổi theo từng năm. Sản lượng được tính bằng pound, năng suất bằng pound mỗi đàn và giá bằng USD danh nghĩa mỗi pound (chưa điều chỉnh theo lạm phát). Bộ dữ liệu lịch sử này không thể xác định nguyên nhân gây ra những thay đổi về sức khỏe đàn ong hoặc mô tả tình trạng hiện nay.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Bạn sẽ thấy dữ liệu mật ong có một số cột thú vị, bao gồm năm và giá mỗi pound. Hãy khám phá dữ liệu này, nhóm theo tiểu bang của Hoa Kỳ:

| tiểu bang | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | năm |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Tạo biểu đồ phân tán cơ bản để thể hiện mối quan hệ giữa giá mỗi pound mật ong và tiểu bang xuất xứ ở Hoa Kỳ. Đặt `y` trục đủ cao để hiển thị tất cả các tiểu bang:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![biểu đồ phân tán 1](../../../../../translated_images/vi/scatter1.86b8900674d88b26.webp)

Giờ hãy ánh xạ năm sang thang màu liên tục để thể hiện thời điểm ghi nhận từng quan sát:

> ✅ Tìm hiểu về các thang màu [viridis đồng nhất về cảm nhận](https://ggplot2.tidyverse.org/reference/scale_viridis.html), được thiết kế để vẫn hữu ích với các dạng khiếm khuyết thị giác màu phổ biến.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![biểu đồ phân tán 2](../../../../../translated_images/vi/scatter2.4d1cbc693bad20e2.webp)

Hãy kiểm tra các giá trị thực tế của một tiểu bang thay vì chỉ dựa vào màu sắc. Giá danh nghĩa ở Arizona vào cuối giai đoạn cao hơn lúc đầu, nhưng không tăng mỗi năm. Hãy giữ bảng bên cạnh biểu đồ để có thể tra cứu chính xác các giá trị:

| tiểu bang | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | năm |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Một cách khác để mã hóa năm là dùng kích thước điểm. Điểm lớn hơn biểu thị năm muộn hơn, không phải giá cao hơn; vị trí ngang vẫn thể hiện giá. Giữ chú giải kích thước để phân biệt các cách mã hóa này.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Bạn có thể thấy kích thước các điểm tăng dần.

![biểu đồ phân tán 3](../../../../../translated_images/vi/scatter3.722d21e6f20b3ea2.webp)

Liệu những thay đổi trong sản lượng có thể giúp lý giải các xu hướng giá không? Đây là câu hỏi cần tìm hiểu, không phải kết luận. Chỉ riêng các bản ghi này không thể phân biệt ảnh hưởng của cung, cầu, lạm phát, thay đổi trong báo cáo hay tác động môi trường. Hãy bắt đầu bằng cách so sánh các số liệu tổng hợp theo năm.

## Biểu đồ đường

Câu hỏi: Giá mật ong mỗi pound có tăng rõ rệt qua từng năm không? Cách dễ nhất để tìm hiểu là tạo một biểu đồ đường duy nhất:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` là giá trung bình không trọng số của các tiểu bang báo cáo, không phải giá quốc gia có trọng số. `totalprod` và `numcol` là tổng số liệu của các tiểu bang báo cáo; `yieldpercol` là tổng sản lượng chia cho tổng số đàn ong. `geom_line()` nối các số liệu tổng hợp theo năm đã được tính toán rõ ràng này, không làm trơn hay thêm dải tin cậy. Khoảng quanh giá trung bình của các tiểu bang không đo lường độ bất định của tổng số liệu toàn quốc.

Giá trung bình của các tiểu bang nhìn chung tăng trong toàn bộ giai đoạn, nhưng không phải năm nào cũng tăng. Chẳng hạn, giá tăng từ khoảng $1.37/mỗi pound năm 2002 lên $1.49/mỗi pound năm 2003, rồi giảm xuống $1.28/mỗi pound năm 2004. Số tiểu bang báo cáo cũng thay đổi từ 44 xuống 41 vào năm 2004.

![biểu đồ đường 1](../../../../../translated_images/vi/line1.299b576fbb2a59e6.webp)

Sản lượng mật ong của các tiểu bang báo cáo tăng hay giảm từ năm 2002 đến 2003? Hãy so sánh tổng số liệu theo năm:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![biểu đồ đường 2](../../../../../translated_images/vi/line2.3b18fcda7176ceba.webp)

Sản lượng tăng từ 171.265.000 lb năm 2002 lên 181.372.000 lb năm 2003, với 44 tiểu bang báo cáo trong cả hai năm. Trong khoảng thời gian đó, cả sản lượng lẫn giá trung bình của các tiểu bang đều tăng; lời giải thích đơn giản kiểu “sản lượng giảm thì giá tăng” không mô tả được sự so sánh này.

Sự so sánh này không xác định nguyên nhân của thay đổi về giá. Tiếp theo, hãy xem các quan sát ở cấp tiểu bang để tìm hiểu những xu hướng bị che khuất bởi tổng số liệu theo năm.

## Lưới biểu đồ phân ô

Một **lưới biểu đồ phân ô** lặp lại cùng một biểu đồ trong các ô riêng biệt cho từng nhóm quan sát (ở đây, mỗi ô tương ứng với một năm). Dùng cùng các biến và thang đo trên trục để dễ so sánh. ggplot2 vẽ mỗi quan sát/năm của tiểu bang thành một điểm; đừng nối các tiểu bang khác nhau bằng đường, vì chúng không có thứ tự tự nhiên trên trục này.

Tạo lưới biểu đồ phân ô bằng cách dùng `facet_wrap` theo khuyến nghị trong [tài liệu ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Trong hình trực quan này, bạn có thể so sánh năng suất mỗi đàn và số lượng đàn ong qua từng năm, đặt cạnh nhau với số cột được điều chỉnh thành 3:

![lưới biểu đồ phân ô](../../../../../translated_images/vi/facet.491ad90d61c2a7cc.webp)

Hãy tìm các tiểu bang có số lượng đàn ong hoặc năng suất cao bất thường, rồi đối chiếu điểm đáng chú ý với bảng. Các ô trông tương tự nhau không chứng minh rằng điều kiện không thay đổi.

## Biểu đồ hai đường

Một biểu đồ **đường hai trục** dùng chung một trục ngang nhưng mỗi chuỗi dữ liệu có một thang đo dọc riêng. Các hàm `par()` và `plot()` của R cho phép bạn so sánh tổng số đàn ong với năng suất mỗi đàn, vốn có đơn vị khác nhau. Hãy đọc mỗi đường theo trục được gắn nhãn tương ứng:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![các biểu đồ chồng lên nhau](../../../../../translated_images/vi/dual-line.fc4665f360a54018.webp)

Hai trục dùng các thang đo được chọn độc lập; giao điểm của chúng không hàm ý các giá trị bằng nhau hay có quan hệ nhân quả. Hãy thử dùng các biểu đồ riêng được căn thẳng hàng theo chiều dọc. Các hình lịch sử ở trên có trước phần tổng hợp rõ ràng và các biểu đồ phân tán theo ô: hãy diễn giải mã hiện tại, giai đoạn 1998–2012 và mức độ bao phủ thay đổi của các tiểu bang báo cáo, chứ không phải sức khỏe đàn ong ngày nay.

Tiến lên nào, các chú ong!

🐝❤️

## 🚀 Thử thách

Trong bài học này, bạn đã tìm hiểu thêm một chút về các cách sử dụng biểu đồ phân tán và lưới biểu đồ đường, bao gồm lưới biểu đồ phân ô. Hãy thử tạo một lưới biểu đồ phân ô bằng một bộ dữ liệu khác, có thể là bộ dữ liệu bạn đã dùng trước các bài học này. Hãy để ý xem cần bao lâu để tạo và cần cẩn thận thế nào về số lượng lưới phải vẽ khi dùng những kỹ thuật này.

## [Bài kiểm tra sau buổi học](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ôn tập & Tự học

Biểu đồ đường có thể đơn giản hoặc khá phức tạp. Hãy đọc thêm một chút trong [tài liệu ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) về những cách khác nhau để tạo chúng. Hãy thử cải thiện các biểu đồ đường đã tạo trong bài học này bằng những phương pháp khác được liệt kê trong tài liệu.

## Bài tập

[Khám phá tổ ong](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->