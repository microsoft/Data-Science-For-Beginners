# Làm việc với Dữ liệu: Python và Thư viện Pandas

| ![ Sketchnote bởi [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Làm việc Với Python - _Sketchnote bởi [@nitya](https://twitter.com/nitya)_                 |

[![Video Giới thiệu](../../../../translated_images/vi/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Trong khi các cơ sở dữ liệu cung cấp các cách rất hiệu quả để lưu trữ dữ liệu và truy vấn chúng bằng ngôn ngữ truy vấn, cách linh hoạt nhất để xử lý dữ liệu là viết chương trình của riêng bạn để thao tác dữ liệu. Trong nhiều trường hợp, thực hiện truy vấn cơ sở dữ liệu sẽ là cách hiệu quả hơn. Tuy nhiên trong một số trường hợp khi cần xử lý dữ liệu phức tạp hơn, điều đó không thể thực hiện dễ dàng bằng SQL.
Việc xử lý dữ liệu có thể được lập trình bằng bất kỳ ngôn ngữ lập trình nào, nhưng có những ngôn ngữ cấp cao hơn đối với làm việc với dữ liệu. Các nhà khoa học dữ liệu thường ưu tiên một trong các ngôn ngữ sau:

* **[Python](https://www.python.org/)**, là ngôn ngữ lập trình đa dụng, thường được xem là một trong những lựa chọn tốt nhất cho người mới bắt đầu nhờ tính đơn giản. Python có nhiều thư viện bổ sung giúp bạn giải quyết nhiều vấn đề thực tế, chẳng hạn như trích xuất dữ liệu từ kho lưu trữ ZIP hoặc chuyển ảnh sang thang độ xám. Ngoài khoa học dữ liệu, Python cũng thường được dùng để phát triển web. 
* **[R](https://www.r-project.org/)** là ngôn ngữ lập trình và môi trường được thiết kế cho tính toán thống kê và đồ họa. Kho gói CRAN cung cấp nhiều công cụ phân tích.
* **[Julia](https://julialang.org/)** là ngôn ngữ đa dụng được thiết kế để tính toán số hiệu năng cao. Hiệu năng phụ thuộc vào cách triển khai và khối lượng công việc, chứ không chỉ vào ngôn ngữ.

Trong bài học này, chúng ta sẽ tập trung vào việc sử dụng Python để xử lý dữ liệu đơn giản. Chúng ta sẽ giả định bạn đã biết các kiến thức cơ bản về ngôn ngữ này. Nếu bạn muốn một chuyến khám phá sâu hơn về Python, bạn có thể tham khảo một trong các tài nguyên sau:

* [Học Python một cách vui nhộn với Turtle Graphics và Fractals](https://github.com/shwars/pycourse) - Khóa học nhanh nhập môn Python trên GitHub
* [Những bước đầu tiên với Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Lộ trình học trên [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Dữ liệu có thể có nhiều dạng khác nhau. Trong bài học này, chúng ta sẽ xem xét ba dạng dữ liệu - **dữ liệu bảng**, **văn bản** và **hình ảnh**.

Chúng ta sẽ tập trung vào một vài ví dụ về xử lý dữ liệu, thay vì đưa ra tổng quan đầy đủ về tất cả các thư viện liên quan. Điều này sẽ giúp bạn nắm được ý tưởng chính của những gì có thể làm được, và để bạn hiểu được nơi tìm giải pháp cho các vấn đề của mình khi cần.

> **Lời khuyên hữu ích nhất**. Khi bạn cần thực hiện một thao tác nào đó với dữ liệu mà bạn không biết làm thế nào, hãy thử tìm kiếm trên internet. [Stackoverflow](https://stackoverflow.com/) thường chứa rất nhiều mẫu mã hữu ích bằng Python cho nhiều nhiệm vụ điển hình.



## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Mục tiêu học tập và kiến thức tiên quyết

Bạn sẽ căn chỉnh Series theo chỉ mục, lọc và nhóm DataFrames, xử lý số lượng được lập chỉ mục theo thời gian và trích xuất các cặp đồng xuất hiện đơn giản của thuật ngữ. Kiến thức Python cơ bản và các requirements ở thư mục gốc là điều kiện tiên quyết. Hãy chạy notebook từ thư mục bài học này; sử dụng dữ liệu đầu vào tổng hợp lịch sử cục bộ/trước khi thử dùng dữ liệu bên ngoài tùy chọn.

## Dữ liệu Bảng và Dataframes

Bạn đã từng gặp dữ liệu bảng khi chúng ta nói về cơ sở dữ liệu quan hệ. Khi bạn có nhiều dữ liệu, và nó nằm trong nhiều bảng liên kết khác nhau, thì chắc chắn việc sử dụng SQL để làm việc với nó là hợp lý. Tuy nhiên, có nhiều trường hợp khi chúng ta có một bảng dữ liệu, và cần thu thập một số **hiểu biết** hoặc **cái nhìn sâu sắc** về dữ liệu này, chẳng hạn như phân bố, mối tương quan giữa các giá trị, v.v. Trong khoa học dữ liệu, có rất nhiều trường hợp cần thực hiện một số biến đổi dữ liệu gốc, sau đó là trực quan hóa. Cả hai bước này đều có thể dễ dàng thực hiện bằng Python.

Có hai thư viện hữu ích nhất trong Python có thể giúp bạn xử lý dữ liệu bảng:

* **[Pandas](https://pandas.pydata.org/)** cho phép bạn thao tác với cái gọi là **Dataframes**, tương tự bảng quan hệ. Bạn có thể có các cột được đặt tên, và thực hiện các thao tác khác nhau trên hàng, cột và dataframe nói chung.
* **[Numpy](https://numpy.org/)** là thư viện để làm việc với **tensors**, tức là các **mảng** đa chiều. Mảng có các giá trị cùng kiểu dữ liệu cơ bản, và đơn giản hơn dataframe, nhưng nó cung cấp nhiều phép toán toán học hơn và tạo ra ít chi phí overhead hơn.

Cũng có một vài thư viện khác bạn nên biết đến:

* **[Matplotlib](https://matplotlib.org/)** là thư viện dùng cho trực quan hóa dữ liệu và vẽ biểu đồ
* **[SciPy](https://www.scipy.org/)** là thư viện chứa một số hàm khoa học bổ sung. Chúng ta đã từng gặp thư viện này khi nói về xác suất và thống kê

Dưới đây là đoạn mã bạn thường dùng để nhập các thư viện này ở đầu chương trình Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas xoay quanh một vài khái niệm cơ bản.

### Series

**Series** là một chuỗi các giá trị, tương tự như một danh sách hoặc mảng numpy. Sự khác biệt chính là series còn có **chỉ số (index)**, và khi bạn thao tác trên series (ví dụ, cộng chúng), chỉ số được tính đến. Chỉ số có thể đơn giản như số hàng kiểu số nguyên (đây là chỉ số mặc định khi tạo series từ danh sách hoặc mảng), hoặc có cấu trúc phức tạp hơn như khoảng thời gian ngày tháng.

> **Lưu ý**: Có một số code Pandas giới thiệu trong sổ tay kèm theo [`notebook.ipynb`](notebook.ipynb). Chúng tôi chỉ phác thảo vài ví dụ ở đây, và bạn chắc chắn có thể xem sổ tay đầy đủ.

Xem ví dụ: chúng ta muốn phân tích doanh số bán hàng của quán kem. Hãy tạo một dãy số doanh số (số món bán được mỗi ngày) trong một khoảng thời gian nhất định:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Biểu đồ chuỗi thời gian](../../../../translated_images/vi/timeseries-1.80de678ab1cf727e.webp)

Giả sử mỗi tuần chúng ta tổ chức một bữa tiệc cho bạn bè và mang thêm 10 hộp kem nữa. Chúng ta có thể tạo một series khác, được đánh chỉ số theo tuần, để biểu diễn điều đó:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Khi cộng hai series lại với nhau, chúng ta được tổng số:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Biểu đồ chuỗi thời gian](../../../../translated_images/vi/timeseries-2.aae51d575c55181c.webp)

> **Lưu ý** rằng `items_sold + additional_items` sẽ tạo ra `NaN` (*Không phải là số*) vào những ngày không có trong `additional_items`. pandas căn chỉnh hai Series theo nhãn ngày của chúng. Ở đây `fill_value=0` là phù hợp vì không có mục ghi theo tuần nghĩa là không có gói bổ sung nào, chứ không phải là số lượng bán hàng chưa rõ.

Với chuỗi thời gian, ta cũng có thể **lấy mẫu lại (resample)** theo các khoảng thời gian khác nhau. Ví dụ, giả sử ta muốn tính giá trị trung bình doanh số theo tháng. Ta dùng đoạn mã sau:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Trung bình chuỗi thời gian theo tháng](../../../../translated_images/vi/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame về cơ bản là tập hợp các series có cùng chỉ số. Ta có thể kết hợp nhiều series lại thành một DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Điều này sẽ tạo ra một bảng ngang như sau:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Chúng ta cũng có thể sử dụng Series làm cột, và chỉ định tên cột bằng từ điển:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Điều này tạo ra bảng như sau:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Lưu ý** rằng chúng ta cũng có thể có được bố cục bảng này bằng cách chuyển vị bảng trước đó, ví dụ viết 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Ở đây `.T` có nghĩa là thao tác chuyển vị DataFrame, tức là đổi hàng và cột, và thao tác `rename` cho phép đổi tên các cột cho phù hợp với ví dụ trước.

Đây là một vài thao tác quan trọng nhất mà ta có thể thực hiện trên DataFrame:

**Chọn cột**. Ta có thể chọn từng cột bằng cách viết `df['A']` - thao tác này trả về một Series. Ta cũng có thể chọn một tập con các cột vào DataFrame khác bằng cách viết `df[['B','A']]` - điều này trả về một DataFrame khác.

**Lọc** chỉ một số hàng dựa trên tiêu chí. Ví dụ, để giữ lại chỉ những hàng có giá trị cột `A` lớn hơn 5, ta viết `df[df['A']>5]`.

> **Lưu ý**: Cách lọc hoạt động như sau. Biểu thức `df['A']<5` trả về một series boolean, biểu thị giá trị đúng hay sai cho mỗi phần tử của series gốc `df['A']`. Khi series boolean được dùng làm chỉ số, nó trả về tập hợp con các hàng trong DataFrame. Do đó, không thể dùng biểu thức boolean Python tùy ý, ví dụ viết `df[df['A']>5 and df['A']<7]` sẽ sai. Thay vào đó, bạn nên dùng phép toán `&` trên các series boolean, viết `df[(df['A']>5) & (df['A']<7)]` (*dấu ngoặc rất quan trọng*).

**Tạo các cột mới có thể tính toán**. Ta có thể dễ dàng tạo cột tính toán mới cho DataFrame bằng biểu thức trực quan như sau:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Ví dụ này tính độ lệch của A khỏi giá trị trung bình của nó. Thực tế là chúng ta tính toán một series rồi gán nó cho bên trái, tạo ra một cột khác. Do đó, không thể dùng các thao tác không tương thích với series, ví dụ code dưới đây là sai:

```python
# Mã sai -> df['ADescr'] = "Low" nếu df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- Kết quả sai
``` 

Ví dụ sau, mặc dù đúng cú pháp, cho kết quả sai vì nó gán độ dài của series `B` cho tất cả các giá trị trong cột, chứ không phải độ dài từng phần tử như mong muốn.

Nếu cần tính toán biểu thức phức tạp như vậy, ta có thể dùng hàm `apply`. Ví dụ cuối cùng có thể viết lại như sau:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# hoặc
df['LenB'] = df['B'].apply(len)
```

Sau các thao tác trên, ta sẽ có DataFrame như sau:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Chọn hàng dựa trên số thứ tự** có thể dùng cấu trúc `iloc`. Ví dụ, chọn 5 hàng đầu tiên từ DataFrame:

```python
df.iloc[:5]
```

**Nhóm dữ liệu** thường dùng để lấy kết quả tương tự như *bảng tổng hợp (pivot tables)* trong Excel. Giả sử ta muốn tính giá trị trung bình của cột `A` ứng với từng giá trị `LenB`. Ta có thể nhóm DataFrame theo `LenB` rồi gọi hàm `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Nếu cần tính cả trung bình và số phần tử trong nhóm thì có thể dùng hàm `aggregate` phức tạp hơn:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Điều này cho ta bảng kết quả sau:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Lấy dữ liệu

Chúng ta đã tìm hiểu cách tạo Series và DataFrame từ các đối tượng Python. Dữ liệu cũng có thể được lấy từ một tệp CSV. Khi đang ở thư mục của bài học này, hãy tải tập dữ liệu mật ong đi kèm bằng lệnh:

```python
df = pd.read_csv('../../data/honey.csv')
```

Chúng ta sẽ xem thêm các ví dụ về tải dữ liệu, bao gồm lấy dữ liệu từ các trang web bên ngoài, trong phần "Thử thách"


### In ra và Vẽ biểu đồ

Một Nhà Khoa học Dữ liệu thường phải khám phá dữ liệu, vì vậy việc có thể trực quan hóa dữ liệu là rất quan trọng. Khi DataFrame lớn, nhiều khi chúng ta chỉ muốn chắc chắn rằng mọi việc đang được thực hiện đúng bằng cách in ra vài hàng đầu tiên. Việc này có thể làm bằng cách gọi `df.head()`. Nếu bạn chạy trong Jupyter Notebook, nó sẽ in DataFrame dưới dạng bảng rất đẹp.

Chúng ta cũng đã thấy cách sử dụng hàm `plot` để trực quan hóa một số cột. Mặc dù `plot` rất hữu ích cho nhiều nhiệm vụ, và hỗ trợ nhiều kiểu đồ thị khác nhau thông qua tham số `kind=`, bạn luôn có thể sử dụng thư viện `matplotlib` thô để vẽ các đồ thị phức tạp hơn. Chúng ta sẽ đi sâu vào trực quan dữ liệu cụ thể trong các bài học riêng biệt.

Bài tổng quan này bao gồm các khái niệm quan trọng nhất của Pandas, tuy nhiên, thư viện rất phong phú, và không có giới hạn với những gì bạn có thể làm với nó! Giờ hãy áp dụng kiến thức này để giải quyết một vấn đề cụ thể.

## 🚀 Thử thách 1: Phân tích sự lan truyền của COVID

Trước tiên, hãy khám phá **các ca COVID-19 được báo cáo trong lịch sử**, bằng cách sử dụng bản chụp dữ liệu Johns Hopkins CSSE đi kèm, bao phủ **22 tháng 1–15 tháng 6 năm 2020**. Kho lưu trữ [thượng nguồn](https://github.com/CSSEGISandData/COVID-19) đã ngừng cập nhật hằng ngày vào ngày 10 tháng 3 năm 2023. Đây là số ca được báo cáo, không phải toàn bộ ca nhiễm hoặc dữ liệu giám sát hiện tại. Notebook in ra phạm vi ngày và đọc bảng tra cứu dân số cục bộ, vì vậy phân tích mặc định hoạt động ngoại tuyến.

Vì chúng ta muốn minh họa cách xử lý dữ liệu, bạn hãy mở [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) và đọc từ trên xuống dưới. Bạn cũng có thể thực thi các ô và làm một số thử thách mà chúng tôi để lại cho bạn ở cuối.

![COVID Spread](../../../../translated_images/vi/covidspread.f3d131c4f1d260ab.webp)

> Nếu bạn chưa biết cách chạy code trong Jupyter Notebook, hãy xem [bài viết này](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Làm việc với dữ liệu không có cấu trúc

Mặc dù dữ liệu thường có dạng bảng, trong một số trường hợp chúng ta phải xử lý dữ liệu ít cấu trúc hơn, ví dụ như văn bản hoặc hình ảnh. Trong trường hợp này, để áp dụng các kỹ thuật xử lý dữ liệu mà chúng ta đã thấy ở trên, ta cần phải **trích xuất** dữ liệu có cấu trúc. Dưới đây là một vài ví dụ:

* Trích xuất từ khóa từ văn bản và xem các từ khóa đó xuất hiện thường xuyên như thế nào
* Sử dụng mạng nơ-ron để trích xuất thông tin về các đối tượng trong ảnh
* Trích xuất kích thước ảnh hoặc nhãn đối tượng, đồng thời kiểm tra quyền và mức độ không chắc chắn

## 🚀 Thử thách 2: Phân tích các bài báo về COVID

Thực hành xử lý văn bản bằng tám **bản tóm tắt hư cấu** được nhúng trong sổ tay. Bộ dữ liệu mẫu nhỏ này được cấp phép theo giấy phép của kho lưu trữ, giúp bài thực hành mặc định có thể tái lập mà không cần tải xuống lượng dữ liệu lớn. Đây không phải là bộ dữ liệu y sinh thực và không thể hỗ trợ các khuyến nghị điều trị.

Đường dẫn dữ liệu thực tế tùy chọn sử dụng bộ dữ liệu lịch sử [bộ dữ liệu CORD-19](https://github.com/allenai/cord19). Bản phát hành cuối cùng là **ngày 2 tháng 6 năm 2022**, với hơn một triệu bài báo được lập chỉ mục theo đơn vị duy trì bộ dữ liệu. Tải xuống `metadata.csv` theo hướng dẫn phát hành chính thức hoặc từ Kaggle (có thể cần đăng ký), xem xét giấy phép của bộ dữ liệu và từng bài báo, rồi đặt `CORD19_METADATA` thành đường dẫn tệp CSV cục bộ. Ghi lại URL nguồn, ngày phát hành, kích thước tính bằng byte và mã băm SHA-256. Kho lưu trữ hoàn chỉnh cuối cùng được liệt kê có dung lượng **18,7 GB**; tránh tải xuống toàn bộ văn bản chỉ để lấy siêu dữ liệu. Không tự động diễn ra lượt tải xuống bên ngoài nào.

Cả hai đường dẫn đều yêu cầu `abstract` và `publish_time` các cột. Các phần tóm tắt bị thiếu được thay bằng văn bản rỗng; các ngày không thể phân tích cú pháp sẽ được báo cáo và loại khỏi các phân tích có ngày, chứ không bị loại khỏi mọi lượt đếm thuật ngữ. Sổ tay đếm các lượt đề cập nguyên từ và tạo ra một **ma trận đồng xuất hiện không âm kích thước 11 × 7**. Việc cùng được nhắc đến không phải là bằng chứng cho thấy một loại thuốc điều trị một bệnh lý; phủ định, thiên lệch xuất bản và khối lượng xuất bản thay đổi đều là những yếu tố cần lưu ý. Không xóa các lượt đếm của tháng Một chỉ để biểu đồ trông mượt hơn.

Mở [`notebook-papers.ipynb`](notebook-papers.ipynb) và đọc từ trên xuống dưới. Bạn cũng có thể chạy các ô và làm một số thử thách mà chúng tôi để lại cho bạn ở cuối.

![Điều trị Y tế COVID](../../../../translated_images/vi/covidtreat.b2ba59f57ca45fbc.webp)

## Xử lý dữ liệu hình ảnh

Gần đây, nhiều mô hình AI rất mạnh mẽ đã được phát triển giúp chúng ta hiểu được hình ảnh. Có nhiều nhiệm vụ có thể giải quyết thông qua các mạng neural đã được huấn luyện sẵn hoặc dịch vụ đám mây. Một số ví dụ bao gồm:

* **Phân loại hình ảnh** gán hình ảnh vào một danh mục được xác định trước.
* **Phát hiện đối tượng** xác định vị trí các đối tượng và dự đoán danh mục của chúng.
* **Phát hiện khuôn mặt** xác định vị trí khuôn mặt; việc này khác với nhận dạng một người và không xác định cảm xúc, bản dạng giới hoặc độ tuổi của họ.

Đây là các khái niệm tùy chọn, không phải yêu cầu phải cấp phát dịch vụ đám mây. Các [bài học về thị giác máy tính của AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) cung cấp một lộ trình khái niệm bổ trợ. Khóa học này vẫn giữ khoa học dữ liệu cổ điển và Azure Machine Learning cho các bài tập đám mây ở phần sau.

**Ghi chú dịch vụ (được xem xét vào tháng 12 năm 2026):** của Face API [tài liệu về thuộc tính](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) cho biết các tính năng về cảm xúc và giới tính đã ngừng hoạt động, còn các tính năng liên quan đến độ tuổi bị giới hạn. Đừng làm theo các hội thảo cũ hứa hẹn khả năng suy luận không hạn chế. Hãy xem [tổng quan hiện tại](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) và [chính sách quyền truy cập hạn chế](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) trước khi cân nhắc sử dụng dịch vụ sinh trắc học. Các tính năng nhận dạng có yêu cầu về điều kiện sử dụng và phê duyệt. Hãy xin sự đồng ý phù hợp, giảm thiểu thời gian lưu trữ và tránh suy đoán trạng thái nội tâm của mọi người dựa trên ngoại hình.

## Kết luận

Cho dù bạn đã có dữ liệu có cấu trúc hay không có cấu trúc, sử dụng Python bạn có thể thực hiện tất cả các bước liên quan đến xử lý và hiểu dữ liệu. Đây có lẽ là cách xử lý dữ liệu linh hoạt nhất, và đó là lý do phần lớn các nhà khoa học dữ liệu sử dụng Python như công cụ chính của họ. Học Python sâu sắc có lẽ là một ý tưởng tốt nếu bạn nghiêm túc với hành trình khoa học dữ liệu của mình!

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Ôn tập & Tự học

**Sách**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Tài nguyên trực tuyến**

* Chính thức [10 phút làm quen với Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) hướng dẫn
* [Tài liệu về trực quan hóa Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML dành cho người mới bắt đầu: chuẩn bị dữ liệu cho hồi quy](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) kết nối các bảng và biểu đồ này với dự đoán cổ điển; đây là tài liệu bổ trợ, không thay thế bài học này.

### Thiết lập và kết quả tham chiếu

Sử dụng thư mục gốc [hướng dẫn cài đặt](../../INSTALLATION.md) và requirements, sau đó chạy các sổ tay Python từ thư mục bài học này. Không sổ tay nào cài đặt gói. Ví dụ nhóm cơ bản chọn tường minh các cột số `A` và `DivA` một cách tường minh; tổng số nhóm là chín. `ME` là tần suất lấy mẫu lại vào cuối tháng. Các đường dẫn COVID và synthetic-papers không cần kết nối mạng.

Tùy chọn [sổ tay R](R/notebook.ipynb) sử dụng kernel R và `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, và `repr` gói. Chạy nó từ `R`; nó sử dụng dữ liệu được tạo và không được xác thực bằng một lần chạy Python. Cài đặt các phần phụ thuộc R bên ngoài sổ tay theo hướng dẫn dành cho môi trường R của bạn.

Với `Rscript` và sáu gói đó đã có sẵn, hãy chạy bước kiểm tra xác thực không cần cài đặt từ thư mục gốc kho lưu trữ:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Trình chạy chỉ sử dụng thư viện chuẩn của Python để trích xuất nguyên vẹn mọi ô mã R, sau đó gọi `Rscript --vanilla` với `R` thư mục của sổ ghi chép này làm thư mục làm việc. Trình chạy kiểm tra ngày năm nhuận, 52 lần cộng thêm Chủ nhật, cách xử lý giá trị thiếu, trung bình tháng, trung bình nhóm/số lượng và năm biểu đồ PDF, mỗi biểu đồ một trang. Các biểu thức ggplot hiển thị được in tường minh, khớp với cách hiển thị của sổ ghi chép. Trình chạy không điền bài tập, cài đặt gói hay chỉnh sửa sổ ghi chép.

Các tạo phẩm được lưu trong một thư mục riêng bên dưới `2-Working-With-Data/tests/artifacts`; dùng `--output-dir <directory>` để chọn một thư mục gốc khác cho tạo phẩm. Việc thiếu R hoặc các gói sẽ được báo cáo là **BLOCKED** với trạng thái khác 0, không phải là đạt. Việc thực thi có thời gian chờ 180 giây. Các bài kiểm tra cấu trúc có thể chạy mà không cần R bằng `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, nhưng chúng **không** xác nhận rằng các ví dụ R được thực thi.

**Học Python**

* [Học Python một cách vui nhộn với Turtle Graphics và Fractals](https://github.com/shwars/pycourse)
* [Bước đầu với Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) trên [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Bài tập

[Thực hiện nghiên cứu dữ liệu chi tiết hơn cho các thử thách trên](assignment.md)

## Lời cảm ơn

Bài học này được tác giả với ♥️ bởi [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->