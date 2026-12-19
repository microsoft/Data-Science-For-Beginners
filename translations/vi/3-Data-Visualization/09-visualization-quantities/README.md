# Trực quan hóa số lượng

|![ Phác họa ghi chú bởi [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Trực quan hóa số lượng - _Phác họa ghi chú bởi [@nitya](https://twitter.com/nitya)_ |

Trong bài học này, bạn sẽ dùng Python để so sánh các phép đo và đếm các nhóm trong tập dữ liệu về các loài chim ở Minnesota. Mỗi trong số 443 hàng mô tả một loài, chứ không phải một cá thể chim hay một cuộc khảo sát quần thể. Bạn cũng sẽ kiểm tra những phép đo đáng ngờ thay vì cho rằng tập dữ liệu đã được chuẩn bị thì không thể có lỗi.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Quan sát sải cánh bằng Matplotlib

Một thư viện tuyệt vời để tạo cả biểu đồ đơn giản lẫn phức tạp với nhiều kiểu khác nhau là [Matplotlib](https://matplotlib.org/stable/index.html). Nói chung, quy trình vẽ dữ liệu bằng các thư viện này gồm việc xác định các phần trong dataframe mà bạn muốn sử dụng, thực hiện mọi phép biến đổi cần thiết trên dữ liệu đó, gán giá trị cho trục x và y, quyết định kiểu biểu đồ cần hiển thị, rồi hiển thị biểu đồ. Matplotlib cung cấp rất nhiều kiểu trực quan hóa, nhưng trong bài học này, hãy tập trung vào những kiểu phù hợp nhất để trực quan hóa số lượng: biểu đồ đường, biểu đồ phân tán và biểu đồ cột.

> ✅ Chọn biểu đồ phù hợp nhất với cấu trúc dữ liệu và câu chuyện bạn muốn kể. 
>
> - Để phân tích xu hướng theo thời gian: biểu đồ đường
> - Để so sánh giá trị giữa các nhóm: biểu đồ thanh hoặc biểu đồ cột
> - Để cho thấy các phần liên hệ với toàn thể như thế nào: biểu đồ tròn
> - Để thể hiện phân bố số liệu: biểu đồ tần suất hoặc biểu đồ hộp
> - Để thể hiện mối quan hệ giữa hai phép đo: biểu đồ phân tán

Nếu có một tập dữ liệu và cần tìm hiểu một mục nhất định xuất hiện với số lượng bao nhiêu, một trong những việc đầu tiên bạn cần làm là kiểm tra các giá trị của nó. 

✅ Có sẵn nhiều “bảng tóm tắt” rất hữu ích cho Matplotlib [tại đây](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Tạo biểu đồ đường về sải cánh của chim

Mở `notebook.ipynb` trong thư mục gốc của thư mục bài học này và thêm một ô.

> Lưu ý: dữ liệu được lưu trong thư mục gốc của kho lưu trữ này, bên trong thư mục `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Dữ liệu này bao gồm cả văn bản lẫn số:


|      | Tên                         | Tên khoa học         | Danh mục              | Bộ        | Họ   | Chi       | Tình trạng bảo tồn | Chiều dài tối thiểu | Chiều dài tối đa | Khối lượng cơ thể tối thiểu | Khối lượng cơ thể tối đa | Sải cánh tối thiểu | Sải cánh tối đa |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Hãy vẽ các giá trị sải cánh tối đa. Đường đầu tiên này nối các hàng theo thứ tự trong tập dữ liệu, không phải theo thứ tự thời gian: các đoạn nối chỉ nhằm minh họa cách vẽ, chứ không phải bằng chứng về xu hướng. Chiều dài và sải cánh được tính bằng centimet (cm), còn khối lượng cơ thể tính bằng gam (g), các giá trị đáng ngờ sẽ được kiểm tra bên dưới.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Sải cánh tối đa](../../../../translated_images/vi/max-wingspan-02.e79fd847b2640b89.webp)

Bạn nhận thấy điều gì ngay lập tức? Có vẻ có ít nhất một giá trị ngoại lệ — sải cánh đó thật đáng kinh ngạc! Sải cánh 2300 centimet tương đương 23 mét — liệu có thằn lằn bay Pterodactyl lang thang ở Minnesota không? Hãy cùng tìm hiểu.

Bạn có thể sắp xếp các phép đo trong Excel để tìm những giá trị bất thường này. Ở đây, hãy tiếp tục kiểm tra chúng trực tiếp trên biểu đồ; đừng sửa chúng khi chưa kiểm tra nguồn dữ liệu và đơn vị đo.

Thêm nhãn vào trục x để cho biết đây là những loài chim nào:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![sải cánh có nhãn](../../../../translated_images/vi/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Ngay cả khi xoay nhãn 45 độ, vẫn có quá nhiều nhãn để đọc. Hãy thử một cách khác: chỉ gắn nhãn cho các giá trị ngoại lệ và đặt nhãn bên trong biểu đồ. Bạn có thể dùng biểu đồ phân tán để có thêm chỗ cho nhãn:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Có chuyện gì ở đây? Bạn đã dùng `tick_params` để ẩn các nhãn phía dưới, rồi tạo một vòng lặp qua tập dữ liệu chim. Khi vẽ biểu đồ bằng các chấm tròn nhỏ màu xanh với `bo`, bạn kiểm tra xem có loài chim nào có sải cánh tối đa trên 500 hay không và nếu có thì hiển thị nhãn bên cạnh chấm đó. Bạn dịch nhãn lên một chút trên trục y (`y * (1 - 0.05)`) và dùng tên loài chim làm nhãn.

Bạn đã phát hiện ra điều gì?

![các giá trị ngoại lệ](../../../../translated_images/vi/labeled-wingspan-02.6110e2d2401cd523.webp)

## Lọc dữ liệu

Đại bàng đầu trắng và cắt đồng cỏ có số liệu sải cánh được ghi nhận lớn bất thường. Một **giá trị ngoại lệ** là giá trị khác xa phần lớn các giá trị còn lại; nguyên nhân có thể là nhầm lẫn đơn vị, lỗi ghi chép hoặc một quan sát có thật. Chỉ nhìn biểu đồ thì không thể biết nguyên nhân nào đúng. Để so sánh, hãy vẽ một biểu đồ tạm thời bỏ qua hai loài này:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Biểu đồ này tạm thời loại trừ hai giá trị sải cánh đáng ngờ; việc đó không thay đổi `birds`. Hãy đối chiếu đơn vị với nguồn dữ liệu trước khi sửa các phép đo. Khi đếm và tính chiều dài — vốn không phụ thuộc vào những số liệu sải cánh này — hãy giữ lại tất cả các loài chim.

![biểu đồ phân tán về sải cánh](../../../../translated_images/vi/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Giờ đây, khi sải cánh của các loài còn lại dễ so sánh hơn, hãy quay lại tập dữ liệu đầy đủ để tìm hiểu những câu hỏi khác.

Biểu đồ đường và biểu đồ phân tán có thể hiển thị thông tin về các giá trị dữ liệu và phân bố của chúng, nhưng ta muốn xem xét các giá trị vốn có trong tập dữ liệu này. Bạn có thể tạo biểu đồ để trả lời những câu hỏi về số lượng sau đây:

> - Có bao nhiêu loài được liệt kê thuộc mỗi nhóm chim?
> - Có bao nhiêu loài được liệt kê có từng tình trạng bảo tồn được ghi nhận?
> - Có bao nhiêu loài được liệt kê thuộc mỗi chi hoặc bộ (các nhóm phân loại sinh học)?

## Khám phá biểu đồ cột

Biểu đồ cột rất hữu ích khi bạn cần thể hiện các nhóm dữ liệu. Hãy khám phá các nhóm chim trong tập dữ liệu này để xem nhóm nào phổ biến nhất về số lượng.

Trong tệp notebook, hãy tạo một biểu đồ cột cơ bản.

✅ Dùng dữ liệu của cả 443 loài để đếm số lượng theo nhóm. Sải cánh đáng ngờ không làm mất giá trị phân loại của một loài.

Chọn một đại lượng có đơn vị rõ ràng. Hãy đếm số loài trong mỗi nhóm thay vì xếp chồng chiều dài và khối lượng, vì không thể cộng chúng một cách có ý nghĩa:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Nhiều tên nhóm chen chúc trên trục ngang. Xoay các cột nằm ngang để nhãn dễ đọc hơn mà không làm thay đổi số lượng.

✅ Lưu ý rằng bạn dùng Pandas để quản lý dữ liệu, rồi để Matplotlib vẽ biểu đồ.

Vì có nhiều nhóm, hãy đặt nhãn trên trục dọc và dùng các thanh ngang:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![nhóm và chiều dài](../../../../translated_images/vi/category-counts-02.0b9a0a4de42275ae.webp)

Nhóm Vịt/Ngỗng/Nhóm Thủy cầm có nhiều loài được liệt kê nhất: 45. Điều này không có nghĩa là nhóm này có nhiều cá thể chim nhất ở Minnesota; tập dữ liệu không đo độ phong phú. Hãy thêm số lượng theo nhóm vào một bảng đặt cạnh biểu đồ để người đọc có thể tra cứu giá trị chính xác mà không phải dựa vào hình ảnh.

✅ Thử đếm một số mục khác trong tập dữ liệu này. Có điều gì khiến bạn ngạc nhiên không?

## So sánh dữ liệu

Bạn có thể thử những cách so sánh khác nhau giữa các nhóm dữ liệu bằng cách tạo các trục mới. Hãy thử so sánh MaxLength của một loài chim dựa trên nhóm của nó:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![so sánh dữ liệu](../../../../translated_images/vi/category-length-02.7304bf519375c980.webp)

So sánh các giá trị với những gì bạn mong đợi về các loài chim này, nhưng hãy kiểm tra bảng trước khi chấp nhận kết quả. Một biểu đồ trông có vẻ hợp lý không chứng minh rằng các phép đo bên dưới là chính xác.

Bạn có thể tạo biểu đồ cột thú vị hơn bằng cách chồng dữ liệu lên nhau. Hãy chồng Chiều dài tối thiểu và tối đa cho một nhóm chim:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Mỗi nhóm có một cột biểu thị chiều dài tối đa lớn nhất và một cột biểu thị chiều dài tối thiểu nhỏ nhất. Các giá trị cực đại này có thể thuộc về những loài khác nhau, vì vậy khoảng cách giữa chúng không phải là phạm vi tăng trưởng của một cá thể chim. Hình ảnh cũ thể hiện các phiên bản trước; hãy dùng phép tổng hợp và chú giải được nêu rõ trong mã hiện tại.

![các giá trị chồng lên nhau](../../../../translated_images/vi/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Thử thách

Tập dữ liệu về chim này cung cấp rất nhiều thông tin về các loại chim khác nhau trong một hệ sinh thái cụ thể. Hãy tìm kiếm trên Internet để xem có thể tìm thấy những tập dữ liệu khác về chim hay không. Thực hành tạo biểu đồ về các loài chim này để khám phá những điều bạn chưa biết.

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ôn tập và tự học

Bài học đầu tiên này đã cung cấp cho bạn một số thông tin về cách dùng Matplotlib để trực quan hóa số lượng. Hãy tìm hiểu thêm những cách khác để làm việc với tập dữ liệu nhằm trực quan hóa chúng. [Plotly](https://github.com/plotly/plotly.py) là một thư viện chúng ta sẽ không học trong các bài này, vì vậy hãy xem thử những gì thư viện này có thể làm.

## Bài tập

[Đường, điểm phân tán và cột](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->