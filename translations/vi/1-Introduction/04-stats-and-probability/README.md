# Giới thiệu ngắn về Thống kê và Xác suất

|![ Bản sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Thống kê và Xác suất - _Bản sketchnote của [@nitya](https://twitter.com/nitya)_ |

Lý thuyết Thống kê và Xác suất là hai lĩnh vực Toán học có liên quan mật thiết và rất hữu ích trong Khoa học Dữ liệu. Ta có thể làm việc với dữ liệu mà không cần kiến thức toán học chuyên sâu, nhưng vẫn nên biết ít nhất một số khái niệm cơ bản. Ở đây, chúng tôi sẽ giới thiệu ngắn gọn để giúp bạn bắt đầu.

[![Video giới thiệu](../../../../translated_images/vi/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Mục tiêu học tập và kiến thức tiên quyết

Sử dụng các giá trị trung bình và biểu đồ để tóm tắt dữ liệu, diễn giải cẩn thận khoảng tin cậy và giá trị p, đồng thời phân biệt tương quan tuyến tính với quan hệ nhân quả. Chỉ cần quen thuộc với bài 03 và phép tính số học cơ bản là đủ để đọc bài này. Để thực hành Python, hãy làm theo [hướng dẫn cài đặt](../../INSTALLATION.md) và chạy sổ tay chính từ thư mục này (bài tập tham khảo từ `solution`).

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Xác suất và Biến ngẫu nhiên

**Xác suất** là một số nằm trong khoảng từ 0 đến 1, biểu thị mức độ có khả năng xảy ra của một **biến cố** . Xác suất được định nghĩa là số kết quả thuận lợi (dẫn đến biến cố đó), chia cho tổng số kết quả, với giả định mọi kết quả đều có khả năng xảy ra như nhau. Ví dụ, khi gieo xúc xắc, xác suất ra số chẵn là 3/6 = 0.5.

Khi nói về các biến cố, chúng ta sử dụng **biến ngẫu nhiên**. Ví dụ, biến ngẫu nhiên biểu thị số nhận được khi gieo xúc xắc có thể nhận các giá trị từ 1 đến 6. Tập hợp các số từ 1 đến 6 được gọi là **không gian mẫu**. Ta có thể nói về xác suất để một biến ngẫu nhiên nhận một giá trị nhất định, chẳng hạn P(X=3)=1/6.

Biến ngẫu nhiên trong ví dụ trước được gọi là biến **rời rạc**, vì nó có không gian mẫu đếm được, tức là có các giá trị riêng biệt có thể liệt kê. Có những trường hợp không gian mẫu là một khoảng số thực, hoặc toàn bộ tập hợp số thực. Những biến như vậy được gọi là **liên tục**. Một ví dụ điển hình là thời điểm xe buýt đến.

## Phân phối xác suất

Đối với biến ngẫu nhiên rời rạc, ta dễ dàng mô tả xác suất của mỗi biến cố bằng hàm P(X). Với mỗi giá trị *s* thuộc không gian mẫu *S* , hàm sẽ cho một số từ 0 đến 1, sao cho tổng tất cả các giá trị của P(X=s) trên mọi biến cố bằng 1.

Phân phối rời rạc nổi tiếng nhất là **phân phối đều**, trong đó không gian mẫu có N phần tử, mỗi phần tử có xác suất bằng nhau là 1/N. 

Khó mô tả hơn là phân phối xác suất của một biến liên tục, có các giá trị được lấy từ một khoảng nào đó [a,b], hoặc từ toàn bộ tập hợp số thực &Ropf;. Hãy xét thời điểm xe buýt đến. Thực tế, với mỗi thời điểm đến chính xác *t*, , xác suất xe buýt đến đúng vào thời điểm đó bằng 0!

> Giờ bạn đã biết rằng các biến cố có xác suất bằng 0 vẫn xảy ra, và điều này xảy ra rất thường xuyên! Ít nhất là mỗi lần xe buýt đến!

Ta chỉ có thể nói về xác suất một biến rơi vào một khoảng giá trị nhất định, ví dụ P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Trong trường hợp này, phân phối xác suất được mô tả bằng một **hàm mật độ xác suất** p(x), sao cho

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/vi/probability-density.a8aad29f17a14afb.webp)
  
Một dạng tương tự liên tục của phân phối đều được gọi là **phân phối đều liên tục**, , được xác định trên một khoảng hữu hạn. Xác suất để giá trị X rơi vào một khoảng có độ dài l tỷ lệ thuận với l và tăng dần cho đến 1.

Một phân phối quan trọng khác là **phân phối chuẩn**, mà chúng ta sẽ tìm hiểu chi tiết hơn bên dưới.

## Trung bình, Phương sai và Độ lệch chuẩn

Giả sử ta quan sát n giá trị của biến ngẫu nhiên X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. **Trung bình** (hay **trung bình cộng**) của chúng (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/là n. Trung bình của tổng thể còn được gọi là **kỳ vọng**, , ký hiệu là **E**(X). Với các giả định lấy mẫu phù hợp, trung bình mẫu tiến gần đến kỳ vọng này khi cỡ mẫu tăng; chúng ta sẽ quay lại các giả định đó trong luật số lớn.

> Có thể chứng minh rằng với mọi phân phối rời rạc có các giá trị {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} và các xác suất tương ứng p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, kỳ vọng sẽ bằng E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Để xác định các giá trị phân tán xa đến mức nào, ta có thể tính phương sai &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, trong đó &mu; là trung bình của dãy số. Giá trị &sigma; được gọi là **độ lệch chuẩn**, và &sigma;<sup>2</sup> được gọi là **phương sai**.

Công thức đó mô tả phương sai của các giá trị đã quan sát (mặc định của NumPy). Khi ước tính phương sai tổng thể từ một mẫu, hãy dùng phương sai mẫu với mẫu số `n - 1`; pandas `var()` và `std()` mặc định sử dụng quy ước này. Phương sai có đơn vị bình phương; độ lệch chuẩn có cùng đơn vị với dữ liệu gốc.

## Mode, Trung vị và Tứ phân vị

Đôi khi giá trị trung bình không thể hiện đầy đủ một giá trị “điển hình”: một vài quan sát cực đoan có thể làm thay đổi nó đáng kể. Giá trị **trung vị** là giá trị ở giữa sau khi sắp xếp; nếu số lượng quan sát là chẵn, ta thường lấy trung bình của hai giá trị ở giữa. Ít nhất một nửa số quan sát nằm bằng hoặc dưới giá trị này, và ít nhất một nửa nằm bằng hoặc trên giá trị này, kể cả khi có các giá trị trùng nhau.

Để hiểu rõ hơn về phân phối dữ liệu, ta nên tìm hiểu về **các tứ phân vị**:

* Tứ phân vị thứ nhất, hay Q1, là giá trị sao cho 25% dữ liệu nằm dưới giá trị đó
* Tứ phân vị thứ ba, hay Q3, là giá trị sao cho 75% dữ liệu nằm dưới giá trị đó

Ta có thể biểu diễn mối quan hệ giữa trung vị và các tứ phân vị bằng đồ thị có tên là **biểu đồ hộp**:

<img src="../../../../translated_images/vi/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Ở đây ta cũng tính **khoảng tứ phân vị** IQR=Q3-Q1, và các giá trị được gọi là **ngoại lệ** — các giá trị nằm ngoài các ngưỡng [Q1-1.5*IQR,Q3+1.5*IQR].

Mode **giá trị xuất hiện thường xuyên nhất** và hữu ích với dữ liệu phân loại, chẳng hạn như màu sắc yêu thích. Nếu mã hóa màu đỏ là 1 và màu xanh là 2, thì trung bình của các mã đó không biểu thị màu yêu thích có ý nghĩa nào; các mã này chỉ là nhãn tùy ý. Mode là màu phổ biến nhất. Nếu có từ hai màu trở lên cùng đạt số lượng cao nhất, sẽ có nhiều mode.

## Dữ liệu thực tế

Khi phân tích dữ liệu ngoài đời thực, chúng thường không phải là các biến ngẫu nhiên theo đúng nghĩa, tức là ta không tiến hành thí nghiệm với kết quả chưa biết. Chẳng hạn, hãy xét một đội bóng chày và dữ liệu cơ thể của các cầu thủ như chiều cao, cân nặng và tuổi. Những con số này không hẳn là ngẫu nhiên, nhưng ta vẫn có thể áp dụng các khái niệm toán học tương tự. Ví dụ, có thể xem dãy cân nặng của mọi người là một dãy giá trị được lấy từ một biến ngẫu nhiên nào đó. Dưới đây là dãy cân nặng của các cầu thủ bóng chày thực tế thuộc [Giải bóng chày Major League](http://mlb.mlb.com/index.jsp), lấy từ [tập dữ liệu này](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (để tiện theo dõi, chỉ hiển thị 20 giá trị đầu tiên):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Lưu ý**: Để xem ví dụ làm việc với tập dữ liệu này, hãy xem [sổ tay đi kèm](notebook.ipynb). Bài học này cũng có một số thử thách; bạn có thể hoàn thành chúng bằng cách thêm mã vào sổ tay đó. Nếu chưa biết cách thao tác với dữ liệu, đừng lo — sau này chúng ta sẽ quay lại việc xử lý dữ liệu bằng Python. Nếu bạn chưa biết cách chạy mã trong Jupyter Notebook, hãy xem [bài viết này](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Dưới đây là biểu đồ hộp thể hiện trung bình, trung vị và các tứ phân vị của dữ liệu:

![Biểu đồ hộp về cân nặng](../../../../translated_images/vi/weight-boxplot.1dbab1c03af26f8a.webp)

Vì dữ liệu của chúng ta có thông tin về các **vị trí**, khác nhau của cầu thủ, ta cũng có thể vẽ biểu đồ hộp theo từng vị trí — cách này giúp hình dung các giá trị tham số khác nhau như thế nào giữa các vị trí. Lần này, ta sẽ xét chiều cao:

![Biểu đồ hộp theo vị trí](../../../../translated_images/vi/boxplot_byrole.036b27a1c3f52d42.webp)

Biểu đồ này gợi ý rằng trong mẫu này, các cầu thủ chơi ở vị trí chốt gôn một có chiều cao trung bình lớn hơn các cầu thủ chơi ở vị trí chốt gôn hai. Sau này, chúng ta sẽ kiểm định sự khác biệt này chặt chẽ hơn, đồng thời nêu rõ các giả định và giới hạn của phép so sánh đó.

> Mô hình xác suất có thể giúp ta suy luận về các quan sát, nhưng cần xem xét cách thu thập dữ liệu. Các bản ghi có thể phụ thuộc lẫn nhau hoặc không mang tính đại diện. Việc áp dụng một phương pháp thống kê tự nó không khiến dự đoán trở nên đáng tin cậy.

Để xem dữ liệu của chúng ta có phân phối như thế nào, ta có thể vẽ một biểu đồ có tên là **biểu đồ tần suất**. Trục X sẽ chứa các khoảng cân nặng khác nhau (được gọi là **các khoảng lớp**), còn trục dọc thể hiện số lần mẫu của biến ngẫu nhiên rơi vào một khoảng nhất định. 

![Biểu đồ tần suất của dữ liệu thực tế](../../../../translated_images/vi/weight-histogram.bfd00caf7fc30b14.webp)

Từ biểu đồ này, bạn có thể thấy rằng mọi giá trị tập trung quanh một mức cân nặng trung bình nhất định, và càng đi xa mức cân nặng đó thì càng ít gặp các giá trị như vậy. Nói cách khác, cân nặng của một cầu thủ bóng chày rất khác với mức trung bình là điều rất khó xảy ra. Phương sai cân nặng cho thấy mức độ cân nặng có khả năng khác với giá trị trung bình.

> Một tổng thể khác, chẳng hạn sinh viên đại học, có thể có giá trị trung bình, phương sai **và hình dạng phân phối khác**. Mô hình được huấn luyện trên các cầu thủ bóng chày không tự động phù hợp với tổng thể đó. Đây là một lý do để xem xét những ai được đại diện trong tập dữ liệu.
>
## Phân phối chuẩn

Phân phối cân nặng mà ta đã thấy ở trên rất điển hình; nhiều phép đo trong thực tế cũng tuân theo cùng dạng phân phối, nhưng có giá trị trung bình và phương sai khác nhau. Phân phối này được gọi là **phân phối chuẩn**, và đóng vai trò rất quan trọng trong thống kê.

Phân phối chuẩn là một phép xấp xỉ hữu ích cho một số phép đo, chứ không phải quy luật mà mọi phép đo đều tuân theo. Sau khi kiểm tra mức độ phù hợp của phép xấp xỉ đó, ta có thể mô phỏng cân nặng bằng trung bình và độ lệch chuẩn quan sát được:

```python
samples = np.random.normal(mean,std,1000)
``` 

Nếu vẽ biểu đồ tần suất của các mẫu được tạo ra, ta sẽ thấy hình ảnh rất giống hình bên trên. Nếu tăng số lượng mẫu và số khoảng lớp, ta có thể tạo ra hình phân phối chuẩn gần với dạng lý tưởng hơn:

![Phân phối chuẩn với trung bình=0 và độ lệch chuẩn=1](../../../../translated_images/vi/normal-histogram.dfae0d67c202137d.webp)

*Phân phối chuẩn với trung bình=0 và độ lệch chuẩn=1*

## Khoảng tin cậy

Khi nói về cân nặng của các cầu thủ bóng chày, ta giả định có một **biến ngẫu nhiên W** tương ứng với phân phối xác suất lý tưởng về cân nặng của tất cả cầu thủ bóng chày (được gọi là **tổng thể**). Dãy cân nặng của chúng ta tương ứng với một tập con của tất cả cầu thủ bóng chày, mà ta gọi là **mẫu**. Một câu hỏi thú vị là: liệu ta có thể biết các tham số của phân phối W, tức là trung bình và phương sai của tổng thể, hay không?

Cách trả lời đơn giản nhất là tính trung bình và phương sai của mẫu. Tuy nhiên, mẫu ngẫu nhiên của ta có thể không đại diện chính xác cho toàn bộ tổng thể. Vì vậy, sẽ hợp lý hơn nếu nói về **khoảng tin cậy**.

> Một **khoảng tin cậy 95%** được tạo ra bằng một quy trình mà, theo các giả định của nó, sẽ bao gồm giá trị trung bình tổng thể cố định trong khoảng 95% các mẫu độc lập lặp lại. Đây không phải là tuyên bố rằng 95% cầu thủ nằm trong khoảng đó, cũng không có nghĩa là một khoảng đã tính có xác suất 95% chứa giá trị trung bình.

Qua các mẫu lặp lại, trung bình mẫu và các đầu mút của khoảng sẽ thay đổi; giá trị trung bình tổng thể &mu; thì không. Ta cần một quy trình lấy mẫu có tính đại diện và các giả định độc lập phù hợp. Khoảng hẹp không thể khắc phục việc lấy mẫu thiên lệch.

Sổ tay sử dụng **khoảng t của Student**. Với các quan sát độc lập có phân phối chuẩn, trung bình mẫu đã chuẩn hóa bằng độ lệch chuẩn ước tính tuân theo phân phối t của Student. Với các tổng thể khác, đây có thể chỉ là một phép xấp xỉ; hãy xem xét cỡ mẫu, độ lệch và sự phụ thuộc giữa các quan sát.

> **Sự thật thú vị**: Phân phối Student được đặt theo tên nhà toán học William Sealy Gosset, người đã công bố bài báo của mình dưới bút danh “Student”. Ông làm việc tại nhà máy bia Guinness và, theo một phiên bản câu chuyện, chủ lao động không muốn công chúng biết họ sử dụng các kiểm định thống kê để xác định chất lượng nguyên liệu thô.

Với mức tin cậy p, lấy phân vị dương `(1+p)/2` A của phân phối t Student với `n-1` bậc tự do. Khoảng là X&pm;A*D/&radic;n, trong đó X là trung bình mẫu và D là độ lệch chuẩn mẫu.

> **Lưu ý**: Chúng tôi cũng lược bỏ phần thảo luận về một khái niệm quan trọng là [bậc tự do](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), khái niệm này rất quan trọng khi nói đến phân phối Student. Bạn có thể tham khảo các sách thống kê đầy đủ hơn để hiểu sâu hơn về khái niệm này.

Ví dụ về cách tính khoảng tin cậy cho cân nặng và chiều cao được trình bày trong [các sổ tay đi kèm](notebook.ipynb).

| p | Trung bình cân nặng |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Cân nặng được tính bằng pound và chiều cao bằng inch. Tệp TSV đi kèm lưu **chiều cao trước cân nặng**. Chúng tôi bỏ qua cân nặng bị thiếu thay vì tự đặt ra một giá trị dựa trên cầu thủ đứng trước; 1.033 giá trị cân nặng quan sát được được dùng để tính các khoảng này.

Lưu ý rằng xác suất tin cậy càng cao thì khoảng tin cậy càng rộng. 

## Kiểm định giả thuyết 

Trong tập dữ liệu về cầu thủ bóng chày, có nhiều vị trí thi đấu khác nhau, được tóm tắt dưới đây (hãy xem [sổ tay đi kèm](notebook.ipynb) để biết cách tính bảng này):

| Vị trí | Chiều cao | Cân nặng | Số lượng |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Ta có thể nhận thấy chiều cao trung bình của các cầu thủ chơi ở vị trí chốt một cao hơn so với các cầu thủ chơi ở vị trí chốt hai. Vì vậy, ta có thể muốn kết luận rằng **các cầu thủ chơi ở vị trí chốt một cao hơn các cầu thủ chơi ở vị trí chốt hai**.

> Phát biểu này được gọi là **một giả thuyết**, vì ta không biết liệu điều đó có thực sự đúng hay không.

Tuy nhiên, không phải lúc nào cũng rõ liệu ta có thể đưa ra kết luận này hay không. Từ phần thảo luận ở trên, ta biết rằng mỗi giá trị trung bình đều có một khoảng tin cậy tương ứng, nên khác biệt này có thể chỉ là sai số thống kê. Ta cần một cách thức chính thức hơn để kiểm định giả thuyết.

Hãy tính riêng các khoảng tin cậy cho chiều cao của cầu thủ chơi ở vị trí chốt một và chốt hai:

| Mức tin cậy | Chốt một | Chốt hai |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Các khoảng được trình bày không chồng lấp, gợi ý rằng có sự khác biệt. So sánh các khoảng riêng biệt không giống với việc kiểm định sự khác biệt, và không cách nào trong số đó chứng minh được một khẳng định về mọi cầu thủ hay toàn bộ tổng thể.

Nói chính thức hơn, bài toán ta đang giải là xem liệu **hai phân phối xác suất có giống nhau hay không**, hoặc ít nhất có cùng các tham số hay không. Tùy vào phân phối, ta cần dùng các kiểm định khác nhau. Nếu biết rằng các phân phối của mình là phân phối chuẩn, ta có thể áp dụng **[kiểm định t Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Ở đây, ta dùng **kiểm định t hai mẫu Welch**, vốn không giả định phương sai của hai tổng thể bằng nhau. Giả thuyết không là chiều cao trung bình của hai tổng thể bằng nhau. Thống kê t biểu thị độ chênh lệch trung bình quan sát được so với sai số chuẩn ước tính của nó.

Hàm của SciPy `ttest_ind(..., equal_var=False)` trả về thống kê t và giá trị p hai phía. Giá trị p là xác suất, **với giả thuyết không và các giả định của kiểm định**, đúng, thu được kết quả cực đoan ít nhất bằng kết quả quan sát được. Đây không phải là xác suất giả thuyết không đúng. Hãy chọn mức ý nghĩa trước khi kiểm định và báo cáo cả độ chênh lệch tính bằng inch lẫn giá trị p.

Ví dụ, phép so sánh chiều cao giữa các cầu thủ chơi ở vị trí chốt một và chốt hai cho kết quả sau: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Giá trị p nhỏ là bằng chứng chống lại giả thuyết chiều cao trung bình bằng nhau, theo các giả định của kiểm định. Trong mẫu này, chiều cao trung bình của các cầu thủ chơi ở vị trí chốt một cao hơn khoảng 2,64 inch. Phép so sánh quan sát này không chứng minh rằng việc chơi ở một vị trí gây ra khác biệt về chiều cao.

Còn có nhiều loại giả thuyết khác mà ta có thể muốn kiểm định, chẳng hạn:

* Đánh giá xem dữ liệu quan sát có phù hợp với một phân phối xác định hay không; không bác bỏ giả thuyết không không chứng minh rằng phân phối đó đúng.
* Kiểm định trung bình tổng thể so với một giá trị xác định
* So sánh trung bình của một số mẫu (ví dụ: mức độ hạnh phúc khác nhau thế nào giữa các nhóm tuổi)

## Luật số lớn và Định lý giới hạn trung tâm

Định lý **giới hạn trung tâm** giải thích vì sao các phép xấp xỉ chuẩn xuất hiện khi xét trung bình. Với các quan sát độc lập, phân phối đồng nhất, có trung bình hữu hạn &mu; và phương sai hữu hạn dương &sigma;<sup>2</sup>, trung bình mẫu sau khi chuẩn hóa sẽ tiến gần đến phân phối chuẩn khi N tăng. Khi N đủ lớn, trung bình mẫu `(X₁ + ... + Xₙ)/N` xấp xỉ phân phối chuẩn với trung bình &mu; và phương sai &sigma;<sup>2</sup>/N.

> Điều này nói về phân phối của các trung bình mẫu lặp lại, chứ không phải phân phối của các quan sát ban đầu. Định lý không áp dụng cho các quan sát phụ thuộc tùy ý hoặc các phân phối có phương sai vô hạn nếu không có thêm điều kiện.

Luật **số lớn** là một kết quả riêng biệt: theo các giả định thích hợp, trung bình mẫu tiến gần tùy ý đến &mu; khi cỡ mẫu tăng. Định lý này không đảm bảo trung bình mẫu sẽ bằng chính xác giá trị đó trong một mẫu hữu hạn.

## Hiệp phương sai và Tương quan

Một trong những việc Khoa học dữ liệu thực hiện là tìm mối quan hệ giữa dữ liệu. Ta nói hai chuỗi **tương quan** khi chúng thể hiện hành vi tương tự vào cùng thời điểm, tức là chúng cùng tăng/hoặc cùng giảm, hoặc một chuỗi tăng khi chuỗi kia giảm và ngược lại. Nói cách khác, dường như có mối quan hệ giữa hai chuỗi.

> Chỉ riêng tương quan không chứng minh được mối quan hệ nhân quả. Các biến gây nhiễu, hiệu ứng chọn mẫu và yếu tố ngẫu nhiên đều có thể tạo ra mối liên hệ. Hãy vẽ biểu đồ dữ liệu và tìm hiểu cách thu thập dữ liệu trước khi diễn giải tương quan.

 Về mặt toán học, khái niệm chính thể hiện mối quan hệ giữa hai biến ngẫu nhiên là **hiệp phương sai**, được tính như sau: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Ta tính độ lệch của mỗi biến so với giá trị trung bình của nó, rồi nhân hai độ lệch đó với nhau. Nếu cả hai biến cùng lệch theo một hướng, tích luôn là số dương, cộng lại sẽ cho hiệp phương sai dương. Nếu hai biến lệch không đồng bộ (tức là một biến thấp hơn mức trung bình trong khi biến kia cao hơn mức trung bình), ta luôn nhận được các số âm, cộng lại sẽ cho hiệp phương sai âm. Nếu các độ lệch không phụ thuộc lẫn nhau, tổng của chúng sẽ xấp xỉ bằng không.

Hiệp phương sai phụ thuộc vào đơn vị đo. Chia cho độ lệch chuẩn của cả hai biến sẽ cho **hệ số tương quan Pearson**, nằm trong khoảng từ -1 đến 1 khi cả hai biến có phương sai khác không. Các giá trị 1 và -1 biểu thị mối quan hệ tuyến tính dương và âm hoàn hảo; 0 có nghĩa là không có mối quan hệ tuyến tính, **chứ không phải là độc lập**. Ví dụ, X và X² có thể có tương quan bằng không đối với một phân phối đối xứng của X, nhưng vẫn phụ thuộc lẫn nhau.

**Ví dụ**: Ta có thể tính tương quan giữa cân nặng và chiều cao của các cầu thủ bóng chày từ tập dữ liệu đã đề cập ở trên:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Kết quả là ta thu được **ma trận tương quan** như sau:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Trong ma trận tương quan C, C<sub>ij</sub> là tương quan giữa các biến S<sub>i</sub> và S<sub>j</sub>. Các phần tử trên đường chéo bằng 1 khi biến có phương sai khác không và có đủ số lượng quan sát hợp lệ. Các cột có giá trị không đổi hoặc không đủ số quan sát có thể cho ra các (`NaN`) phần tử không xác định thay thế.

Trong trường hợp của chúng ta, giá trị 0,53 cho thấy có một mức độ tương quan nhất định giữa cân nặng và chiều cao của một người. Ta cũng có thể vẽ biểu đồ phân tán của giá trị này theo giá trị kia để quan sát trực quan mối quan hệ:

![Mối quan hệ giữa cân nặng và chiều cao](../../../../translated_images/vi/weight-height-relationship.3f06bde4ca2aba99.webp)

> Có thể tìm thêm ví dụ về tương quan và hiệp phương sai trong [sổ tay đi kèm](notebook.ipynb).

## Kết luận

Trong phần này, chúng ta đã tìm hiểu:

* các đặc tính thống kê cơ bản của dữ liệu, chẳng hạn như trung bình, phương sai, mốt và các tứ phân vị
* các phân phối khác nhau của biến ngẫu nhiên, bao gồm phân phối chuẩn
* cách tìm tương quan giữa các thuộc tính khác nhau
* cách dùng các kiểm định thống kê để đánh giá bằng chứng cho giả thuyết mà không khẳng định đó là bằng chứng chứng minh,
* cách tính khoảng tin cậy cho biến ngẫu nhiên dựa trên mẫu dữ liệu

Đây chắc chắn chưa phải là danh sách đầy đủ các chủ đề thuộc xác suất và thống kê, nhưng sẽ giúp bạn có khởi đầu thuận lợi cho khóa học này.

## 🚀 Thử thách

Dùng mã mẫu trong sổ tay để kiểm định các giả thuyết khác rằng: 

1. Các cầu thủ chơi ở vị trí chốt một lớn tuổi hơn các cầu thủ chơi ở vị trí chốt hai
2. Các cầu thủ chơi ở vị trí chốt một cao hơn các cầu thủ chơi ở vị trí chốt ba
3. Các cầu thủ chơi ở vị trí shortstop cao hơn các cầu thủ chơi ở vị trí chốt hai

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Ôn tập và Tự học

Xác suất và thống kê là một chủ đề rộng đến mức xứng đáng có một khóa học riêng. Nếu muốn tìm hiểu sâu hơn về lý thuyết, bạn có thể đọc tiếp một số cuốn sách sau:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) tại Đại học New York có các ghi chú bài giảng rất hay [Xác suất và Thống kê cho Khoa học Dữ liệu](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (có sẵn trực tuyến)
1. [Peter và Andrew Bruce. Thống kê thực hành cho các nhà khoa học dữ liệu.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[mã mẫu bằng R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Thống kê cho Khoa học Dữ liệu](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[mã mẫu bằng R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Bài tập

[Nghiên cứu nhỏ về bệnh tiểu đường](assignment.md)

## Ghi nhận

Bài học này được biên soạn với ♥️ bởi [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->