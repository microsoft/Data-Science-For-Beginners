# Làm việc với dữ liệu: Chuẩn bị dữ liệu

|![ Phác họa ghi chú bởi [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Chuẩn bị dữ liệu - _Phác họa ghi chú bởi [@nitya](https://twitter.com/nitya)_ |

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Tùy thuộc vào nguồn, dữ liệu thô có thể chứa một số điểm không nhất quán gây khó khăn cho việc phân tích và xây dựng mô hình. Nói cách khác, dữ liệu này có thể được phân loại là “bẩn” và cần được làm sạch. Bài học này tập trung vào các kỹ thuật làm sạch và chuyển đổi dữ liệu để xử lý những vấn đề do dữ liệu bị thiếu, không chính xác hoặc chưa đầy đủ. Các chủ đề trong bài học này sẽ sử dụng Python và thư viện Pandas, đồng thời sẽ được [minh họa trong notebook](notebook.ipynb) trong thư mục này.

Sử dụng các yêu cầu Python ở thư mục gốc và chạy từ thư mục bài học này. Notebook cố ý phát sinh lỗi `TypeError` khi tính tổng một mảng có chứa `None`; hãy đọc phần giải thích, sau đó tiếp tục với ô kế tiếp. Ô này được gắn thẻ `raises-exception` để kiểm tra có giới hạn. Các ô thực hành chỉ có chú thích và TODO cuối cùng là phần dành cho học viên, không phải lời giải hoàn chỉnh.

Gán rõ ràng các cột đã được điền giá trị, chẳng hạn như `df['age'] = df['age'].fillna(df['age'].median())`. Không sử dụng `df['age'].fillna(..., inplace=True)`: việc thay đổi một Series đã chọn không đảm bảo cập nhật Series cha, đặc biệt khi pandas Copy-on-Write được bật. Điền giá trị phía trước/và phía sau sử dụng `.ffill()` và `.bfill()`; chỉ dùng cách này khi thứ tự các hàng có mối quan hệ có ý nghĩa.

Với các mục gần trùng lặp, `.str.strip()` chỉ xóa khoảng trắng ở hai đầu; còn `.str.replace(r'\s+', ' ', regex=True).str.strip()` cũng gộp khoảng trắng bên trong. Các tên trùng khớp là những trường hợp cần xem xét, **không phải ID định danh duy nhất của người**. Notebook đánh dấu các trường hợp cần xem xét và giữ nguyên các ID riêng biệt cùng bản ghi mua hàng, thay vì âm thầm xóa người dùng.

## Mục tiêu học tập và kiến thức tiên quyết

Sau bài học 07, bạn sẽ kiểm tra các giá trị bị thiếu, lựa chọn và giải thích chiến lược làm sạch, đồng thời phân biệt bản ghi trùng lặp với tên có thể được nhiều người dùng chung. Môi trường Python ở thư mục gốc cung cấp các thư viện; không cần tài khoản dịch vụ. Hãy giữ nguyên các giá trị ban đầu và giải thích từng phép biến đổi để người khác có thể xem lại các quyết định của bạn.

## Tầm quan trọng của việc làm sạch dữ liệu

- **Dễ sử dụng và tái sử dụng**: Khi dữ liệu được sắp xếp và chuẩn hóa đúng cách, việc tìm kiếm, sử dụng và chia sẻ dữ liệu với người khác sẽ dễ dàng hơn.

- **Tính nhất quán**: Khoa học dữ liệu thường đòi hỏi làm việc với nhiều bộ dữ liệu, trong đó các bộ dữ liệu từ những nguồn khác nhau cần được kết hợp với nhau. Đảm bảo mỗi bộ dữ liệu được chuẩn hóa thống nhất sẽ giúp dữ liệu vẫn hữu ích khi được gộp thành một bộ dữ liệu duy nhất.

- **Chất lượng mô hình**: Việc làm sạch phù hợp có thể cải thiện chất lượng mô hình; tuy nhiên, điền giá trị hoặc xóa dữ liệu mà không có căn cứ cũng có thể tạo ra thiên lệch. Chỉ khớp quy trình tiền xử lý đã học trên dữ liệu huấn luyện, và đánh giá tác động của quy trình thay vì cho rằng mọi bước làm sạch đều có ích.

## Các mục tiêu và chiến lược làm sạch phổ biến

- **Khám phá bộ dữ liệu**: Việc khám phá dữ liệu, được đề cập trong một [bài học sau](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) có thể giúp bạn phát hiện dữ liệu cần được làm sạch. Quan sát trực quan các giá trị trong bộ dữ liệu có thể giúp hình dung những phần còn lại sẽ trông như thế nào hoặc nhận biết các vấn đề có thể khắc phục. Việc khám phá có thể bao gồm truy vấn cơ bản, trực quan hóa và lấy mẫu.

-  **Định dạng**: Tùy thuộc vào nguồn, cách trình bày dữ liệu có thể không nhất quán. Điều này có thể gây khó khăn khi tìm kiếm và biểu diễn giá trị: giá trị có thể xuất hiện trong bộ dữ liệu nhưng không được thể hiện chính xác trong biểu đồ hoặc kết quả truy vấn. Các vấn đề định dạng phổ biến liên quan đến khoảng trắng, ngày tháng và kiểu dữ liệu. Việc xử lý vấn đề định dạng thường do những người sử dụng dữ liệu quyết định. Ví dụ, tiêu chuẩn trình bày ngày tháng và số có thể khác nhau giữa các quốc gia. 

- **Bản ghi trùng lặp**: Các hàng lặp lại có thể là do nhập dữ liệu vô tình lặp lại, một sự kiện lặp hợp lệ hoặc phép kết hợp một-nhiều. Hãy xác định một bản ghi biểu thị điều gì trước khi xóa bất kỳ dữ liệu nào. Kiểm tra mã định danh và tổng số để phân biệt bản ghi trùng lặp với các giá trị lặp lại.

- **Dữ liệu bị thiếu**: Dữ liệu bị thiếu có thể dẫn đến kết quả không chính xác, yếu kém hoặc thiên lệch. Đôi khi có thể khắc phục bằng cách “tải lại” dữ liệu, điền các giá trị bị thiếu bằng tính toán và mã như Python, hoặc đơn giản là xóa giá trị đó cùng dữ liệu tương ứng. Có nhiều lý do khiến dữ liệu bị thiếu; cách xử lý các giá trị bị thiếu có thể phụ thuộc vào việc chúng bị thiếu như thế nào và vì sao ngay từ đầu. 

## Khám phá thông tin DataFrame
>
> **Mục tiêu học tập:** Đến cuối phần này, bạn sẽ thành thạo việc tìm thông tin tổng quan về dữ liệu được lưu trong các DataFrame của pandas.

Sau khi tải dữ liệu vào pandas, nhiều khả năng dữ liệu sẽ nằm trong một DataFrame(hãy tham khảo [bài học trước](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) để xem phần tổng quan chi tiết). Tuy nhiên, nếu bộ dữ liệu trong DataFrame có 60.000 hàng và 400 cột, làm thế nào để bạn bắt đầu hình dung về dữ liệu mình đang làm việc? May mắn là [pandas](https://pandas.pydata.org/) cung cấp một số công cụ tiện lợi giúp nhanh chóng xem thông tin tổng quan về DataFrame, bên cạnh một vài hàng đầu và cuối.

Để khám phá chức năng này, chúng ta sẽ nhập thư viện scikit-learn của Python và sử dụng một bộ dữ liệu nổi tiếng: **bộ dữ liệu Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |chiều dài lá đài (cm)|chiều rộng lá đài (cm)|chiều dài cánh hoa (cm)|chiều rộng cánh hoa (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Đầu tiên, phương thức `info()` được dùng để in bản tóm tắt nội dung có trong một `DataFrame`. Hãy xem bộ dữ liệu này để biết chúng ta có gì:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Từ đây, chúng ta biết rằng bộ dữ liệu *Iris* có 150 mục trong bốn cột và không có giá trị null. Toàn bộ dữ liệu được lưu dưới dạng số dấu phẩy động 64 bit.

- **DataFrame.head()**: Tiếp theo, để kiểm tra nội dung thực tế của `DataFrame`, chúng ta dùng phương thức `head()` . Hãy xem một vài hàng đầu tiên của `iris_df` trông như thế nào:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Ngược lại, để kiểm tra một vài hàng cuối của `DataFrame`, chúng ta dùng phương thức `tail()` :

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Điểm chính:** Chỉ cần xem siêu dữ liệu về thông tin trong DataFrame hoặc một vài giá trị đầu và cuối, bạn đã có thể hình dung ngay về kích thước, hình dạng và nội dung của dữ liệu đang làm việc.

## Xử lý dữ liệu bị thiếu
>
> **Mục tiêu học tập:** Đến cuối phần này, bạn sẽ biết cách thay thế hoặc xóa các giá trị null khỏi DataFrame.

Nhiều bộ dữ liệu có chứa giá trị bị thiếu. Cách xử lý chúng có thể ảnh hưởng đến cả quá trình phân tích lẫn các quyết định dựa trên kết quả đó.

Một dấu hiệu bạn đã gặp là `NaN`, hay Not a Number (không phải số). Đây là một giá trị dấu phẩy động đặc biệt mà pandas thường dùng để biểu thị một quan sát số bị thiếu.

Dấu hiệu giá trị bị thiếu phụ thuộc vào dtype: các cột dấu phẩy động thường dùng `NaN`, các cột ngày giờ dùng `NaT`, còn các kiểu pandas cho phép null có thể dùng `pd.NA`. Giá trị Python `None` cũng có thể xuất hiện trong các cột object hoặc được chuyển thành dấu hiệu giá trị bị thiếu của cột. Hãy dùng `isna()`/`notna()` thay vì so sánh trực tiếp các giá trị với những dấu hiệu này, đồng thời kiểm tra dtype trước khi chọn thao tác.

Khám phá `NaN` và `None` trong [notebook](notebook.ipynb)của bài học này. Lệnh `TypeError` có chủ đích minh họa một mảng đối tượng NumPy, chứ không phải hành vi của mọi phép rút gọn trong pandas.

- **Phát hiện giá trị null**: Trong `pandas`, các phương thức `isnull()` và `notnull()` là những phương thức chính để phát hiện dữ liệu null. Cả hai đều trả về các mặt nạ Boolean trên dữ liệu. Chúng ta sẽ sử dụng `numpy` cho các `NaN` giá trị:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Hãy xem kỹ kết quả. Số 0 là một số hợp lệ, không phải giá trị bị thiếu. Chuỗi rỗng `''` cũng được xem là một giá trị hiện diện ở đây. Nếu nguồn dữ liệu dùng chuỗi rỗng để biểu thị “không xác định”, hãy ghi lại quy ước đó và chuyển đổi rõ ràng thành dấu hiệu giá trị bị thiếu trước khi phân tích.

Bây giờ, hãy đảo ngược cách làm và sử dụng các phương thức này theo cách gần với thực tế hơn. Bạn có thể dùng trực tiếp các mặt nạ Boolean làm ``Series`` hoặc ``DataFrame`` chỉ mục, rất hữu ích khi cần làm việc với các giá trị bị thiếu (hoặc hiện diện) riêng lẻ.

> **Điểm chính**: Cả hai phương thức `isnull()` và `notnull()` đều tạo ra kết quả tương tự khi dùng trong các `DataFrame`: chúng hiển thị kết quả cùng chỉ mục tương ứng, giúp ích rất nhiều khi bạn xử lý dữ liệu.

- **Xóa giá trị null**: pandas có thể xóa các mục bị thiếu khỏi một `Series` hoặc xóa hàng và cột khỏi một `DataFrame`. Chỉ riêng quy mô bộ dữ liệu không phải là lý do đủ để xóa dữ liệu: trước tiên hãy cân nhắc vì sao giá trị bị thiếu và liệu việc xóa có làm sai lệch kết quả hay không. Để xem thao tác này, hãy quay lại `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Trước khi gán kết quả trở lại, `example1.dropna()` chọn các giá trị giống như `example1[example1.notnull()]`. Việc gán kết quả sẽ thay thế biến của chúng ta bằng Series đã lọc; các nhãn chỉ mục còn lại vẫn là 0 và 2.

Vì `DataFrame`có hai chiều nên chúng cho phép nhiều tùy chọn xóa dữ liệu hơn.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Bạn có nhận thấy pandas đã chuyển kiểu hai cột sang số thực để chứa các giá trị `NaN`không?)

Bạn không thể xóa một giá trị đơn lẻ khỏi một `DataFrame`, vì vậy bạn phải xóa toàn bộ hàng hoặc cột. Tùy việc đang làm, bạn có thể muốn chọn cách này hoặc cách kia, và pandas cung cấp tùy chọn cho cả hai. Vì trong khoa học dữ liệu, các cột thường biểu thị biến còn các hàng biểu thị quan sát, nhiều khả năng bạn sẽ xóa các hàng dữ liệu; thiết lập mặc định của `dropna()` là xóa tất cả các hàng có chứa bất kỳ giá trị null nào:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Nếu cần, bạn có thể xóa các giá trị NA khỏi các cột. Dùng `axis=1` để thực hiện việc này:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Lưu ý rằng thao tác này có thể xóa nhiều dữ liệu mà bạn muốn giữ lại, đặc biệt là trong các bộ dữ liệu nhỏ. Nếu bạn chỉ muốn xóa những hàng hoặc cột có nhiều giá trị null, hoặc thậm chí chỉ những hàng hoặc cột toàn giá trị null thì sao? Hãy chỉ định các thiết lập đó trong `dropna` bằng các tham số `how` và `thresh` .

Theo mặc định, `how='any'`. Dùng `help(example2.dropna)` để kiểm tra các tùy chọn hiện có. Thiết lập `how='all'` chỉ xóa những hàng hoặc cột mà tất cả giá trị đều bị thiếu. Hãy thêm một cột hoàn toàn bị thiếu vào ví dụ của chúng ta:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Tham số `thresh` cho phép kiểm soát chi tiết hơn: bạn đặt số lượng giá trị *không null* mà một hàng hoặc cột cần có để được giữ lại:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Ở đây, hàng đầu tiên và hàng cuối cùng đã bị xóa vì mỗi hàng chỉ chứa hai giá trị không null.

- **Điền các giá trị null**: Tùy vào tập dữ liệu, đôi khi việc điền các giá trị null bằng giá trị hợp lệ sẽ hợp lý hơn là loại bỏ chúng. Bạn có thể dùng `isnull` để thực hiện việc này ngay tại chỗ, nhưng cách đó có thể khá tốn công, đặc biệt nếu bạn cần điền nhiều giá trị. Vì đây là một tác vụ rất phổ biến trong khoa học dữ liệu, pandas cung cấp `fillna`, trả về một bản sao của `Series` hoặc `DataFrame` với các giá trị thiếu được thay bằng giá trị bạn chọn. Hãy tạo một ví dụ khác `Series` để xem cách này hoạt động trong thực tế.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Bạn có thể điền tất cả các mục null bằng một giá trị duy nhất, chẳng hạn như `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Bạn có thể **điền xuôi** các giá trị null, tức là dùng giá trị hợp lệ gần nhất trước đó để điền vào giá trị null:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Bạn cũng có thể **điền ngược** để lan truyền giá trị hợp lệ kế tiếp ngược về trước nhằm điền vào giá trị null:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Với một `DataFrame`, bạn có thể chỉ định `axis` trục cần dùng để điền các giá trị thiếu. Dùng lại `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Lưu ý rằng khi không có giá trị trước đó để điền xuôi, giá trị null vẫn được giữ nguyên.

Đây chỉ là minh họa máy móc, không phải khuyến nghị sao chép dữ liệu giữa các cột không liên quan. Việc lấy nhiệt độ còn thiếu từ một cột dân số bên cạnh sẽ không có ý nghĩa. Chỉ điền xuôi khi thứ tự và ý nghĩa của các quan sát cho phép làm như vậy.

> **Điểm chính:** Có nhiều cách xử lý các giá trị thiếu trong tập dữ liệu. Chiến lược cụ thể bạn chọn (dù là loại bỏ chúng, thay thế chúng hay cách bạn thay thế chúng) nên được quyết định dựa trên đặc điểm của dữ liệu đó. Bạn sẽ dần hiểu rõ hơn cách xử lý các giá trị thiếu khi làm việc và tương tác nhiều hơn với các tập dữ liệu.

## Loại bỏ dữ liệu trùng lặp

> **Mục tiêu học tập:** Đến cuối tiểu mục này, bạn sẽ có thể xác định và loại bỏ các giá trị trùng lặp khỏi DataFrame.

Ngoài dữ liệu thiếu, bạn sẽ thường gặp dữ liệu trùng lặp trong các tập dữ liệu thực tế. May mắn thay, `pandas` cung cấp một cách dễ dàng để phát hiện và loại bỏ các mục trùng lặp.

- **Xác định mục trùng lặp: `duplicated`**: Bạn có thể dễ dàng nhận ra các giá trị trùng lặp bằng phương thức `duplicated` trong pandas, phương thức này trả về một mặt nạ Boolean cho biết một mục trong `DataFrame` có trùng với một mục xuất hiện trước đó hay không. Hãy tạo một ví dụ khác `DataFrame` để xem cách này hoạt động.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |chữ cái|số|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Loại bỏ mục trùng lặp: `drop_duplicates`:** chỉ đơn giản trả về một bản sao của dữ liệu mà tất cả các `duplicated` giá trị đều được `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Cả hai phương thức `duplicated` và `drop_duplicates` đều mặc định xem xét tất cả các cột, nhưng bạn có thể chỉ định chúng chỉ kiểm tra một tập con các cột trong `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Điểm chính:** Hãy kiểm tra các bản ghi trùng lặp trước khi loại bỏ chúng. Giao dịch, phép đo hoặc tên được chia sẻ lặp lại có thể là hợp lệ. Xác định khóa của bản ghi và kiểm tra tác động đến các tổng số; ghi lại mọi hàng bị loại bỏ.


## 🚀 Thử thách

Tất cả tài liệu đã thảo luận đều được cung cấp dưới dạng [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Ngoài ra, sau mỗi phần đều có bài tập; hãy thử làm nhé!

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Ôn tập & tự học

Có nhiều cách để khám phá và chuẩn bị dữ liệu cho việc phân tích và lập mô hình; làm sạch dữ liệu là một bước quan trọng đòi hỏi trải nghiệm thực hành. Hãy thử các thử thách này từ Kaggle để khám phá những kỹ thuật chưa được đề cập trong bài học.

- [Thử thách làm sạch dữ liệu: Phân tích ngày tháng](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Thử thách làm sạch dữ liệu: Điều chỉnh tỷ lệ và chuẩn hóa dữ liệu](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Bài tập

[Đánh giá dữ liệu từ biểu mẫu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->