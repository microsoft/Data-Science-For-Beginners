# Trực quan hóa tỷ lệ

|![ Bản ghi chú hình ảnh của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Trực quan hóa tỷ lệ - _Bản ghi chú hình ảnh của [@nitya](https://twitter.com/nitya)_ |

Trong bài học này, bạn sẽ trực quan hóa **tỷ lệ**: số lượng trong từng danh mục chia cho tổng số quan sát. Bộ dữ liệu nấm Agaricus/Lepiota chứa 8.124 mẫu giả định với 23 cột. Số hàng không phải là số loài riêng biệt hay ước tính mức độ phổ biến của chúng trong tự nhiên.

Các mẫu này phục vụ việc học phân tích dữ liệu, không dùng để quyết định một cây nấm ngoài đời có an toàn để ăn hay không. Bạn sẽ so sánh ba cách biểu diễn các phần của một tổng thể:

- Biểu đồ tròn 🥧
- Biểu đồ vành khuyên 🍩
- Biểu đồ waffle 🧇

> 💡 Hãy dùng các ví dụ Matplotlib và PyWaffle trong bài học này để khám phá bộ dữ liệu nấm. Kho lưu trữ Charticulator của Microsoft [kho lưu trữ Charticulator](https://github.com/microsoft/charticulator) đã được lưu trữ; các hướng dẫn cũ trong đó không phải là lộ trình học bắt buộc hay còn được duy trì.

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Tìm hiểu về các loại nấm 🍄

Nấm rất thú vị. Hãy nhập một bộ dữ liệu để nghiên cứu:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Một bảng dữ liệu với một số thông tin hữu ích cho việc phân tích được in ra:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Các cột mô tả danh mục bằng văn bản. Để vẽ biểu đồ tỷ lệ, hãy đếm số hàng trong mỗi danh mục; bạn không cần gán các con số tùy ý cho tên danh mục. Trong cấu hình pandas 2.3 dùng để giảng dạy trong khóa học, các cột văn bản này sử dụng `object` dtype (kiểu dữ liệu):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Kết quả là:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Các phiên bản pandas mới hơn có thể tự suy luận một dtype dành riêng cho chuỗi, vì vậy danh sách trên có thể khác. Phép chuyển đổi tùy chọn sau đây đổi các cột văn bản được nhận diện sang dtype `category` ; các bước đếm hoạt động với cả cột văn bản lẫn cột phân loại.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` là bản tóm tắt mới được nhóm theo lớp ăn được/hoặc có độc tính; các hàng ban đầu trong `mushrooms` vẫn được giữ lại. `count()` đếm các mục không bị thiếu trong từng cột. Ở đây, các số đếm đó bằng nhau vì những cột dùng cho các biểu đồ này không có mục nào bị thiếu.


| Lớp | Số lượng mẫu | Tỷ lệ trên 8.124 mẫu |
| --- | ---: | ---: |
| Ăn được | 4,208 | 51.8% |
| Có độc tính | 3,916 | 48.2% |

Bảng ngắn gọn này tóm tắt các số đếm được dùng bên dưới. Cột nguồn `population` chứa các nhãn danh mục như “Scattered”; `edibleclass['population']` chứa **số lượng mục không bị thiếu**, chứ không phải số lượng nấm được đo đạc trong tự nhiên.

Nếu làm theo thứ tự trình bày trong bảng này để tạo nhãn danh mục cho các lớp, bạn có thể tạo biểu đồ tròn:

## Biểu đồ tròn!

Một **biểu đồ tròn** chia hình tròn thành các lát có tỷ lệ tương ứng với số lượng. Hãy dùng các danh mục loại trừ lẫn nhau và cộng lại thành tổng thể đã nêu. Đặt bảng số đếm bên cạnh biểu đồ để người đọc không phải ước lượng giá trị dựa trên góc của các lát.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Vậy là xong, đây là biểu đồ tròn thể hiện tỷ lệ của dữ liệu này theo hai lớp nấm. Việc sắp xếp nhãn đúng thứ tự đặc biệt quan trọng ở đây, vì vậy hãy kiểm tra thứ tự tạo mảng nhãn.!

![biểu đồ tròn](../../../../translated_images/vi/pie1-wb.e201f2fcc3354131.webp)

## Biểu đồ vành khuyên!

Biểu đồ vành khuyên là một dạng biểu đồ tròn trông bắt mắt hơn đôi chút, với một lỗ ở giữa. Hãy xem dữ liệu của chúng ta theo cách này.

Hãy xem các môi trường sống khác nhau nơi nấm mọc:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Ở đây, bạn đang nhóm dữ liệu theo môi trường sống. Có 7 môi trường được liệt kê, vì vậy hãy dùng chúng làm nhãn cho biểu đồ vành khuyên:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![biểu đồ vành khuyên](../../../../translated_images/vi/donut-wb.be3c12a22712302b.webp)

Đoạn mã này thêm một hình tròn màu trắng đè lên tâm của biểu đồ tròn. Thay đổi `0.40` để điều chỉnh bán kính lỗ, chứ không phải tỷ lệ bên dưới. Với bảy danh mục, biểu đồ thanh ngang có nhãn thường giúp so sánh dễ hơn so với các lát.

Bạn có thể điều chỉnh biểu đồ vành khuyên theo nhiều cách để thay đổi nhãn. Đặc biệt, có thể làm nổi bật nhãn để dễ đọc hơn. Tìm hiểu thêm trong [tài liệu](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Giờ đây bạn đã biết cách nhóm dữ liệu rồi biểu diễn dữ liệu bằng biểu đồ tròn hoặc vành khuyên, bạn có thể khám phá các dạng biểu đồ khác. Hãy thử biểu đồ waffle, một cách khác để khám phá số lượng.

## Biểu đồ waffle!

Biểu đồ “waffle” biểu diễn tỷ lệ dưới dạng một lưới các ô vuông. Hãy dùng [PyWaffle](https://pywaffle.readthedocs.io/) từ [môi trường dùng chung của khóa học](../../INSTALLATION.md); hãy chuẩn bị môi trường này trước khi mở notebook thay vì cài đặt gói ngay trong các ô phân tích.

Chọn một phần dữ liệu để nhóm:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Tạo biểu đồ waffle bằng cách tạo nhãn rồi nhóm dữ liệu:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Mỗi ô trong số 1.000 ô biểu thị khoảng 0,1% số quan sát. Làm tròn xuống các hạn ngạch chính xác rồi phân bổ số ô còn lại cho các phần dư thập phân lớn nhất giúp tổng số luôn đúng 1.000; số ô của mỗi danh mục chênh lệch chưa đến một ô so với tỷ lệ chính xác. Nhãn và màu sắc tuân theo cùng một chỉ số danh mục, nên chúng không thể âm thầm lệch nhau. Các mẫu giả định này chỉ dùng để phân tích, tuyệt đối không phải hướng dẫn về việc nấm có ăn được hay không.

![biểu đồ waffle](../../../../translated_images/vi/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle cũng hỗ trợ các biểu tượng từ tài nguyên Font Awesome đi kèm; những biểu tượng khả dụng tùy thuộc vào phiên bản đã cài đặt. Nếu thử dùng biểu tượng, hãy giữ kích thước của chúng nhất quán và cung cấp số đếm hoặc tỷ lệ bằng văn bản thay vì chỉ dựa vào màu sắc.

Bạn đã thực hành ba cách biểu diễn các phần của một tổng thể. Trước khi chọn một cách, hãy kiểm tra để bảo đảm các danh mục không chồng lấn và số đếm của chúng cộng lại bằng tổng số đã nêu. Luôn cung cấp số đếm chính xác và dùng biểu đồ thanh khi việc so sánh chính xác quan trọng hơn góc nhìn về các phần trong tổng thể.

## 🚀 Thử thách

Dùng Matplotlib để so sánh số lượng trong cùng một danh mục bằng biểu đồ tròn và biểu đồ thanh. Giữ nhãn danh mục và màu sắc nhất quán, rồi giải thích biểu đồ nào giúp so sánh các chênh lệch nhỏ dễ hơn.

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ôn tập & tự học

Đôi khi không dễ nhận ra khi nào nên dùng biểu đồ tròn, vành khuyên hay waffle. Dưới đây là một số bài viết về chủ đề này:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Hãy tìm hiểu thêm để có thêm thông tin về quyết định khó khăn này.

## Bài tập

[Thử thực hiện trong Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->