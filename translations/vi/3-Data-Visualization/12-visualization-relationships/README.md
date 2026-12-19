# Trực quan hóa các mối quan hệ: Tất tần tật về mật ong 🍯

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Trực quan hóa các mối quan hệ - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

Tiếp tục với các ví dụ tập trung vào thiên nhiên, hãy khám phá mối quan hệ giữa sản lượng mật ong, số lượng đàn ong, năng suất và giá cả bằng bộ dữ liệu lấy từ [Bộ Nông nghiệp Hoa Kỳ](https://www.nass.usda.gov/About_NASS/index.php). Các hàng mô tả các bang và năm, không phải các loại mật ong.

Bộ dữ liệu lịch sử này có 626 quan sát tại 44 bang của Hoa Kỳ trong giai đoạn 1998–2012, mỗi hàng tương ứng với một bang báo cáo trong một/năm. Mức độ bao phủ thay đổi theo năm. Giá là USD danh nghĩa trên mỗi pound (không điều chỉnh theo lạm phát); sản lượng được tính bằng pound và năng suất bằng pound trên mỗi đàn ong. Những quan sát này có thể cho thấy các mối liên hệ, nhưng không thể xác định nguyên nhân gây ra những thay đổi về sức khỏe của ong hoặc mô tả tình hình hiện nay.

Bạn có thể tìm hiểu sản lượng và giá cả thay đổi ra sao trong một bang, hoặc so sánh năng suất trên mỗi đàn ong giữa các bang. Giai đoạn này trùng với thời điểm có các báo cáo về [hội chứng sụp đổ đàn ong](https://npic.orst.edu/envir/ccd.html), nhưng bộ dữ liệu này không có số liệu trực tiếp về hội chứng đó, bệnh tật hay sức khỏe của từng con ong.

## [Câu hỏi ôn tập trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Trong bài học này, bạn có thể sử dụng Seaborn, thư viện bạn đã dùng trước đây, để trực quan hóa mối quan hệ giữa các biến. Đặc biệt thú vị là việc sử dụng `relplot` hàm cho phép nhanh chóng tạo biểu đồ phân tán và biểu đồ đường để trực quan hóa “[các mối quan hệ thống kê](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, giúp nhà khoa học dữ liệu hiểu rõ hơn cách các biến liên hệ với nhau.

## Biểu đồ phân tán

Dùng biểu đồ phân tán để thể hiện giá mật ong thay đổi như thế nào qua từng năm ở mỗi bang. Seaborn, với `relplot`, sẽ thuận tiện nhóm dữ liệu theo bang và hiển thị các điểm dữ liệu cho cả dữ liệu phân loại lẫn dữ liệu số. 

Hãy bắt đầu bằng cách nhập dữ liệu và Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Bạn sẽ thấy dữ liệu mật ong có một số cột thú vị, bao gồm năm và giá trên mỗi pound. Hãy khám phá dữ liệu này, nhóm theo bang của Hoa Kỳ:

| bang | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Tạo một biểu đồ phân tán cơ bản để thể hiện mối quan hệ giữa giá mật ong trên mỗi pound và bang xuất xứ tại Hoa Kỳ. Điều chỉnh `y` trục đủ cao để hiển thị tất cả các bang:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![biểu đồ phân tán 1](../../../../translated_images/vi/scatter1.5e1aa5fd6706c5d1.webp)

Giờ hãy hiển thị cùng dữ liệu bằng bảng màu mật ong để cho thấy giá thay đổi qua các năm như thế nào. Bạn có thể làm vậy bằng cách thêm tham số 'hue' để thể hiện sự thay đổi theo từng năm:

> ✅ Với các giá trị có thứ tự như năm, hãy chọn bảng màu tuần tự có chuyển sắc rõ ràng từ nhạt sang đậm. Xem [hướng dẫn bảng màu của Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Hãy giữ chú giải và cung cấp thêm cách trình bày dạng bảng; màu sắc đơn thuần không dễ tiếp cận với mọi độc giả.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![biểu đồ phân tán 2](../../../../translated_images/vi/scatter2.c0041a58621ca702.webp)

Hãy kiểm tra các giá trị thực tế của một bang thay vì chỉ dựa vào màu sắc. Giá danh nghĩa ở Arizona vào cuối giai đoạn cao hơn lúc đầu, nhưng không tăng qua từng năm:

| bang | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Một cách khác để mã hóa năm là dùng kích thước chấm thay vì màu sắc. Chấm lớn hơn biểu thị năm muộn hơn, không phải giá cao hơn; vị trí theo chiều ngang vẫn thể hiện giá. Chú giải kích thước giúp độc giả phân biệt hai cách mã hóa:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Bạn có thể thấy kích thước các chấm tăng dần.

![biểu đồ phân tán 3](../../../../translated_images/vi/scatter3.3c160a3d1dcb36b3.webp)

Liệu những thay đổi trong sản lượng có thể giúp lý giải các kiểu biến động giá không? Đây là câu hỏi cần tìm hiểu, không phải kết luận. Chỉ riêng các ghi nhận này không thể tách biệt ảnh hưởng của cung, cầu, lạm phát, thay đổi trong cách báo cáo hay tác động môi trường. Trước tiên, hãy so sánh các thống kê tổng hợp theo năm.

## Biểu đồ đường

Câu hỏi: Giá mật ong trên mỗi pound có tăng đều qua từng năm không? Cách dễ nhất để tìm hiểu là tạo một biểu đồ đường duy nhất:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Giá trung bình của các bang nhìn chung tăng trong toàn giai đoạn, nhưng không phải năm nào cũng tăng. Chẳng hạn, giá tăng từ khoảng $1.37/lb vào năm 2002 lên $1.49/lb vào năm 2003, rồi giảm xuống còn $1.28/lb vào năm 2004. Số bang báo cáo cũng thay đổi từ 44 xuống 41 vào năm 2004.

![biểu đồ đường 1](../../../../translated_images/vi/line1.f36eb465229a3b1f.webp)

✅ Chúng ta tổng hợp dữ liệu một cách rõ ràng trước khi vẽ: `mean_price` là giá trung bình không trọng số của các bang báo cáo, không phải giá trung bình toàn quốc có trọng số theo sản lượng. `totalprod` và `numcol` là tổng của các bang báo cáo. `yieldpercol` là tổng sản lượng chia cho tổng số đàn ong (năng suất có trọng số theo số đàn). `estimator=None, errorbar=None` tránh việc tổng hợp lần thứ hai hoặc tạo dải tin cậy bootstrap. Khoảng quanh giá trị trung bình của các bang không thể hiện mức độ bất định của tổng số liệu toàn quốc. Xem [hướng dẫn về biểu đồ quan hệ của Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

Sản lượng mật ong của các bang báo cáo tăng hay giảm từ năm 2002 đến năm 2003? Hãy so sánh tổng sản lượng theo năm:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![biểu đồ đường 2](../../../../translated_images/vi/line2.a5b3493dc01058af.webp)

Sản lượng tăng từ 171.265.000 lb năm 2002 lên 181.372.000 lb năm 2003, với 44 bang báo cáo trong cả hai năm. Trong khoảng thời gian đó, cả sản lượng lẫn giá trung bình của các bang đều tăng; cách giải thích đơn giản rằng “sản lượng giảm thì giá tăng” không mô tả được trường hợp này.

So sánh này không xác định được nguyên nhân thay đổi giá. Tiếp theo, hãy xem xét các quan sát ở cấp bang để nhận ra những kiểu biến động bị che khuất bởi tổng số liệu theo năm.

## Lưới biểu đồ con

Một **lưới biểu đồ con** lặp lại cùng một biểu đồ trong các khung riêng biệt cho từng nhóm quan sát. Ở đây, mỗi khung thể hiện một năm với cùng biến và thang đo trên các trục, giúp so sánh dễ dàng hơn. Mười lăm khung theo năm đã là khá nhiều: tránh phân nhóm đồng thời theo cả bang lẫn năm, trừ khi độc giả vẫn có thể theo dõi kết quả.

Tạo lưới biểu đồ con bằng cách tiếp tục sử dụng `relplot` theo khuyến nghị của [tài liệu Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Mỗi điểm là một quan sát bang/năm. Đừng nối các bang khác nhau bằng đường thẳng: chúng không có thứ tự tự nhiên dọc theo trục này. Hãy so sánh năng suất và số đàn ong trong từng năm, với ba biểu đồ con trên mỗi hàng:

![lưới biểu đồ con](../../../../translated_images/vi/facet.6a34851dcd540050.webp)

Hãy tìm những bang có số đàn ong hoặc năng suất cao bất thường, rồi đối chiếu mọi điểm đáng chú ý với bảng. Các biểu đồ con trông giống nhau không chứng minh rằng các điều kiện không thay đổi.

## Biểu đồ đường hai trục

Một **biểu đồ đường hai trục** dùng chung một trục ngang nhưng mỗi chuỗi dữ liệu có thang đo dọc riêng. Mô-đun Matplotlib [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) cho phép bạn so sánh tổng số đàn ong với năng suất trên mỗi đàn, vốn có đơn vị khác nhau. Hãy đọc mỗi đường theo trục được ghi nhãn tương ứng:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![các biểu đồ chồng lên nhau](../../../../translated_images/vi/dual-line.a4c28ce659603fab.webp)

Hai trục có thang đo được chọn độc lập: các đường giao nhau không có nghĩa là giá trị bằng nhau hay có quan hệ nhân quả. Hãy thử dùng các biểu đồ riêng xếp thẳng hàng theo chiều dọc để giảm sự mơ hồ. Các hình ảnh lịch sử phía trên minh họa những phiên bản cũ; các ví dụ có thể chạy hiện nay thể hiện rõ tổng số liệu của các bang báo cáo, năng suất có trọng số và biểu đồ phân tán theo ô. Chỉ diễn giải giai đoạn 1998–2012 và kiểm tra `annual['states']` những thay đổi về mức độ bao phủ.

Tiến lên nào, các chú ong!

🐝❤️

## 🚀 Thử thách

Trong bài học này, bạn đã tìm hiểu thêm về một số cách sử dụng biểu đồ phân tán và lưới biểu đồ đường, bao gồm cả lưới biểu đồ con. Hãy thử tạo một lưới biểu đồ con bằng bộ dữ liệu khác, có thể là bộ dữ liệu bạn đã dùng trước các bài học này. Để ý xem mất bao lâu để tạo chúng và cần cẩn thận thế nào với số lượng biểu đồ con cần vẽ bằng các kỹ thuật này.

## [Câu hỏi ôn tập sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ôn tập và tự học

Biểu đồ đường có thể đơn giản hoặc khá phức tạp. Hãy đọc thêm một chút trong [tài liệu Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) về những cách khác nhau để tạo biểu đồ. Thử cải thiện các biểu đồ đường bạn đã tạo trong bài học này bằng những phương pháp khác được liệt kê trong tài liệu.

## Bài tập

[Khám phá tổ ong](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->