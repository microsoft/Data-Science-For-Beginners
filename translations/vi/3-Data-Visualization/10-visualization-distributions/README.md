# Trực quan hóa phân phối

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Trực quan hóa phân phối - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

Trong bài học trước, bạn đã điều tra các giá trị sải cánh đáng ngờ và so sánh các nhóm chim theo chiều dài. Ở đây, bạn sẽ khám phá cách phân phối các số đo giữa những loài được liệt kê. Một giá trị đáng ngờ cần được điều tra; giá trị ngoại lệ không tự động có nghĩa là sai sót.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Khám phá tập dữ liệu về chim

Một cách khác để đào sâu vào dữ liệu là xem xét phân phối của nó, hay cách dữ liệu được sắp xếp dọc theo một trục. Chẳng hạn, bạn có thể muốn tìm hiểu phân phối tổng thể của sải cánh tối đa hoặc khối lượng cơ thể tối đa của các loài chim ở Minnesota trong tập dữ liệu này. 

Hãy khám phá một số thông tin về phân phối dữ liệu trong tập dữ liệu này. Trong tệp _notebook.ipynb_ ở thư mục gốc của thư mục bài học này, hãy nhập Pandas, Matplotlib và dữ liệu của bạn:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Vịt huýt sáo bụng đen | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Vịt huýt sáo nâu       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ngỗng tuyết                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ngỗng Ross                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ngỗng trán trắng lớn  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Nói chung, bạn có thể nhanh chóng quan sát cách phân phối dữ liệu bằng biểu đồ phân tán như trong bài học trước:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![chiều dài tối đa theo bộ](../../../../translated_images/vi/scatter-wb.9d98b0ed7f0388af.webp)

Mỗi điểm biểu thị chiều dài tối đa tính bằng centimet của một loài, được nhóm theo bộ sinh học. Để xem có bao nhiêu loài thuộc từng khoảng của một số đo, hãy dùng biểu đồ histogram.

## Làm việc với biểu đồ histogram

Một **biểu đồ histogram** chia các giá trị số thành những khoảng được gọi là **khoảng phân lớp**, rồi đếm số quan sát trong mỗi khoảng. Không giống biểu đồ cột về các nhóm có tên, trục ngang của biểu đồ này tuân theo thang số. Ở đây, `kind='hist'` vẽ biểu đồ histogram về khối lượng cơ thể tối đa; mỗi hàng đếm một loài, không phải một cá thể chim.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![phân phối trên toàn bộ tập dữ liệu](../../../../translated_images/vi/dist1-wb.0d0cac82e2974fbb.webp)

Khối lượng cơ thể tối đa của hầu hết các loài được liệt kê đều dưới 2.000 g. Hãy thử dùng 30 khoảng thay vì 10 để xem chi tiết hơn. Việc chọn khoảng làm thay đổi cách hiển thị, chứ không làm thay đổi các quan sát ban đầu:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![phân phối trên toàn bộ tập dữ liệu với tham số khoảng lớn hơn](../../../../translated_images/vi/dist2-wb.2c0a7a3499b2fbf5.webp)

Phân phối tổng thể **lệch phải**: hầu hết các quan sát nằm ở phía giá trị thấp, với phần đuôi dài hướng về các khối lượng lớn hơn. Để nghiên cứu những loài nhỏ hơn, hãy chọn một tập con — nhưng mô tả rõ bộ lọc, vì biểu đồ mới không còn đại diện cho tất cả các loài.

Chọn các loài có khối lượng cơ thể tối đa lớn hơn 1 g và nhỏ hơn 60 g, rồi dùng 40 khoảng:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![biểu đồ histogram đã lọc](../../../../translated_images/vi/dist3-wb.64b88db7f9780200.webp)

✅ Để quay lại phân phối đầy đủ, hãy vẽ `birds['MaxBodyMass']` thay vì `filteredBirds['MaxBodyMass']`. Chọn một cột và lọc các hàng là hai thao tác khác nhau.

Bạn cũng có thể thử thêm một số cải tiến về màu sắc và nhãn cho biểu đồ histogram:

Một **biểu đồ histogram 2D** chia hai trục số thành các khoảng hình chữ nhật. Màu của mỗi hình chữ nhật biểu thị số quan sát thuộc cặp khoảng đó. Hãy so sánh khối lượng cơ thể tối đa tính bằng gam với chiều dài tối đa tính bằng centimet:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Thanh màu biểu thị số lượng loài, không phải mức độ tương quan. Hãy xem các quan sát tập trung ở đâu, rồi kiểm tra xem mối quan hệ có vẻ hiện hữu đó có còn tồn tại khi thay đổi cách chia khoảng hay không.

![biểu đồ 2D](../../../../translated_images/vi/2D-wb.ae22fdd33936507a.webp)

Biểu đồ histogram thường hoạt động hiệu quả ngay với dữ liệu dạng số. Nếu cần xem phân phối theo dữ liệu dạng văn bản thì sao? 

## Khám phá phân phối theo dữ liệu dạng văn bản trong tập dữ liệu 

Tập dữ liệu này cũng chứa thông tin hữu ích về nhóm chim, chi, loài và họ, cũng như tình trạng bảo tồn của chúng. Hãy tìm hiểu sâu hơn về thông tin bảo tồn này. Các loài chim phân phối ra sao theo tình trạng bảo tồn?

> ✅ Trong tập dữ liệu, một số từ viết tắt được dùng để mô tả tình trạng bảo tồn. Các từ viết tắt này lấy từ [Các hạng mục trong Sách đỏ IUCN](https://www.iucnredlist.org/), một tổ chức lập danh mục tình trạng của các loài.
> 
> - CR: Cực kỳ nguy cấp
> - EN: Nguy cấp
> - EX: Tuyệt chủng
> - LC: Ít quan tâm
> - NT: Sắp bị đe dọa
> - VU: Sẽ nguy cấp

Nhóm các giá trị số về sải cánh tối thiểu theo tình trạng bảo tồn. Dùng cùng các ranh giới khoảng cho mọi nhóm để có thể so sánh số lượng. Ở đây, chúng ta **xếp chồng** các số lượng: tổng chiều cao biểu thị số lượng của tất cả các loài trong khoảng đó. Ngược lại, **chồng lấp**, các cột trong suốt được vẽ chồng lên nhau mà không cộng chiều cao của chúng. Trục y biểu thị số lượng, không phải sải cánh hay khối lượng.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![sải cánh và tình trạng bảo tồn được tổng hợp](../../../../translated_images/vi/histogram-conservation-wb.3c40450eb072c14d.webp)

Mẫu đã lọc có 179 loài LC, 10 loài NT, 3 loài VU và 1 loài EN; nhóm EX và CR không có quan sát nào. Vì vậy, số lượng thô chủ yếu phản ánh nhóm LC, chứ không phải bằng chứng cho thấy sải cánh dự đoán được tình trạng bảo tồn. Hãy so sánh tỷ lệ hoặc thử các bộ lọc khác trước khi đưa ra kết luận. Hình minh họa lịch sử ở trên được tạo trước phiên bản dùng chung các khoảng và xếp chồng; biểu đồ hiện tại của bạn cần có các nhãn và số lượng được chỉ định trong mã.

## Biểu đồ mật độ

Một **ước lượng mật độ hạt nhân (KDE)** vẽ một ước lượng trơn về phân phối của dữ liệu dạng số. Trục dọc biểu thị mật độ xác suất, không phải số lượng: diện tích dưới một đường cong đã chuẩn hóa bằng 1. Điều này không liên quan đến mật độ quần thể chim; muốn tính mật độ đó cần có số lượng cá thể chim trên một đơn vị diện tích.

Để làm việc với biểu đồ mật độ, hãy làm quen với một thư viện vẽ biểu đồ mới, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Sau khi tải Seaborn, hãy thử biểu đồ mật độ cơ bản:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Biểu đồ mật độ](../../../../translated_images/vi/density1.8801043bd4af2567.webp)

Đường cong tóm tắt cùng các giá trị sải cánh tối thiểu như biểu đồ histogram, nhưng chiều cao của nó không thể so sánh trực tiếp với một cột biểu thị số lượng. Như [tài liệu Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) giải thích, việc làm trơn có thể che khuất cấu trúc hoặc mở rộng ra ngoài các giới hạn hợp lệ. Những quan sát bất thường là lý do để điều tra dữ liệu, chứ không phải lý do tự động loại bỏ chúng.

Bây giờ hãy ước lượng phân phối khối lượng cơ thể tối đa. Cách này ước lượng mật độ từ các quan sát ban đầu; nó không làm trơn chiều cao của một biểu đồ histogram có sẵn:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![đường khối lượng cơ thể ít làm trơn](../../../../translated_images/vi/density2.8e7647257060ff54.webp)

Tham số **bandwidth** điều khiển mức độ làm trơn. Giá trị nhỏ hơn `bw_adjust` cho thấy biến thiên cục bộ rõ hơn; giá trị lớn hơn làm trơn nhiều hơn. Không thiết lập nào tự động chính xác hơn thiết lập nào:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![đường khối lượng cơ thể làm trơn ít hơn](../../../../translated_images/vi/density3.84ae27da82f31e6b.webp)

✅ Đọc về các tham số có sẵn cho loại biểu đồ này và thử nghiệm!

So sánh phân phối khối lượng cơ thể theo bộ sinh học. Với `common_norm=False`, đường cong của mỗi nhóm có diện tích bằng 1, vì vậy bạn so sánh hình dạng chứ không phải quy mô nhóm. Hãy đặt một bảng số lượng cạnh biểu đồ để cho biết có bao nhiêu dữ liệu hỗ trợ mỗi đường cong:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![khối lượng cơ thể theo bộ](../../../../translated_images/vi/density4.e9d6c033f15c500f.webp)

Bạn cũng có thể so sánh hai biến. Ước lượng mật độ hạt nhân (KDE) cần đủ số quan sát có biến thiên. Giữ tất cả các loài dưới dạng điểm, nhưng chỉ ước lượng mật độ cho các nhóm có ít nhất năm quan sát và hiệp phương sai không suy biến (biến thiên theo cả hai hướng). Điều kiện kiểm tra này trong bài học không đảm bảo độ tin cậy về mặt thống kê.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![nhiều mật độ chồng lên nhau](../../../../translated_images/vi/multi.56548caa9eae8d0f.webp)

Ba quan sát thuộc nhóm Sẽ nguy cấp và một quan sát thuộc nhóm Nguy cấp vẫn hiển thị dưới dạng điểm, chứ không phải các đường đồng mức mật độ thiếu tin cậy. Hãy nghiên cứu xem mẫu lớn hơn có củng cố được cách phân nhóm có vẻ như vậy hay không trước khi diễn giải.

## 🚀 Thử thách

Tìm ví dụ về biểu đồ histogram được sử dụng trong một lĩnh vực khác. Số đo nào được biểu diễn, mỗi khoảng đếm những gì, và độ rộng khoảng ảnh hưởng đến cách diễn giải ra sao? Biểu đồ phức tạp hơn không tự động hữu ích hơn.

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ôn tập & Tự học

Trong bài học này, bạn đã dùng Matplotlib và bắt đầu làm việc với Seaborn để tạo các biểu đồ tinh vi hơn. Hãy tìm hiểu về `kdeplot` trong Seaborn, một “đường cong mật độ xác suất liên tục trong một hoặc nhiều chiều”. Đọc [tài liệu](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) để hiểu cách hoạt động của nó.

## Bài tập

[Vận dụng kỹ năng của bạn](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->