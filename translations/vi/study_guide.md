# Hướng dẫn học tập: xây dựng sự tự tin với dữ liệu

Chào mừng! Bạn không cần hiểu toàn bộ lĩnh vực khoa học dữ liệu trước khi
bắt đầu. Hãy bắt đầu với một câu hỏi bạn quan tâm, thực hiện một ví dụ nhỏ,
và dùng những gì học được để đặt câu hỏi tốt hơn.

Hướng dẫn này giúp bạn theo học [chương trình gồm 20 bài học](README.md#lessons).
Đây là tài liệu đồng hành với các bài học, không thay thế phần giải thích,
bộ dữ liệu, câu đố hay bài tập. Hãy ghi chú riêng trong quá trình học.

## Giới thiệu

Khoa học dữ liệu sử dụng các quan sát để tìm hiểu câu hỏi. Ví dụ, danh sách
nhiệt độ hằng ngày có thể giúp bạn mô tả một tuần, nhưng không thể giải thích mọi
lý do thời tiết thay đổi. Học cách phân biệt điều dữ liệu cho thấy với điều
dữ liệu không thể xác lập cũng quan trọng như học viết mã.

Bạn sẽ đi từ việc đặt câu hỏi và sử dụng dữ liệu có trách nhiệm đến khâu chuẩn bị, biểu đồ
và truyền đạt. Các bài học sau giới thiệu dịch vụ đám mây và học máy,
trong đó chương trình học các mẫu từ ví dụ. Hãy bắt đầu với
các hoạt động trên máy; bạn không cần tài khoản Azure để bắt đầu.

## Mục tiêu học tập

Mục tiêu là giải thích lựa chọn của bạn, chứ không chỉ tái tạo kết quả. Một
kết quả hữu ích bao gồm câu hỏi, dữ liệu được sử dụng, các bước bạn đã thực hiện và giới hạn
của kết luận.

Dùng các mục tiêu sau để kiểm tra tiến độ. Nếu mục nào vẫn còn xa lạ,
hãy quay lại bài học đó và thử một ví dụ nhỏ hơn trước khi tiếp tục.

- **Đặt câu hỏi hữu ích**: Xác định điều bạn muốn tìm hiểu và liệu các
  quan sát hiện có có thể giúp trả lời câu hỏi đó hay không.
- **Sử dụng dữ liệu có trách nhiệm**: Kiểm tra quyền sử dụng, quyền riêng tư và thiên lệch có thể có,
  tức sự sai lệch có tính hệ thống trong dữ liệu hoặc cách bạn diễn giải dữ liệu.
- **Chuẩn bị và khám phá các quan sát**: Tìm giá trị bị thiếu, so sánh các nhóm và
  chọn phép tính phù hợp với câu hỏi.
- **Giải thích kết quả rõ ràng**: Chọn biểu đồ phù hợp, mô tả đơn vị
  và tránh khẳng định rằng một mối liên hệ chứng minh quan hệ nhân quả.
- **Đảm bảo công việc có thể tái lập**: Ghi lại đủ thông tin để người khác
  có thể lặp lại các bước của bạn với cùng dữ liệu và phần mềm.

## Kiến thức nền tảng cần thiết

Bắt đầu với [hướng dẫn cài đặt](INSTALLATION.md), sau đó chạy một trong các
[ví dụ nhập môn](examples/README.md). Những chương trình nhỏ này giúp bạn
kiểm tra thiết lập trước khi mở một notebook dài hơn.

Notebook kết hợp phần giải thích với các ô mã có thể chạy. *Kernel* là
tiến trình chạy mã và ghi nhớ các giá trị giữa những ô. Khởi động lại
kernel và chạy các ô theo thứ tự giúp phát hiện những bước vô tình
phụ thuộc vào một thử nghiệm trước đó.

- **Kiến thức Python cơ bản**: Thực hành lưu trữ giá trị, sử dụng danh sách các mục và gọi
  một hàm, tức một thao tác có tên có thể nhận đầu vào và trả về
  kết quả. Bài 07 dựa trên những ý tưởng này thay vì dạy toàn bộ Python.
- **Một môi trường riêng**: Sử dụng môi trường Python được tài liệu khóa học hướng dẫn,
  tức một tập hợp các gói được tách biệt với những dự án khác của bạn. Hãy làm theo
  các phiên bản được hỗ trợ và lưu ý bảo mật trong hướng dẫn cài đặt thay vì
  cài đặt bất kỳ phiên bản nào tình cờ có sẵn.
- **Nơi lưu công việc của bạn**: Giữ ghi chú và bản sao bài tập riêng biệt với
  lời giải tham khảo. Đừng đưa thông tin xác thực, hồ sơ riêng tư hay đầu ra được tạo
  vào nhánh fork khi chia sẻ.

## Lập lộ trình học

Khóa học đề xuất mười tuần, mỗi tuần hai bài. Hãy xem đây là công cụ
lập kế hoạch thay vì hạn chót: thống kê hoặc một công cụ lập trình mới có thể
cần thêm một buổi học.

Bảng đưa ra một kết quả nhỏ để hướng tới ở mỗi giai đoạn. Hãy hoàn thành cả
các hoạt động riêng của bài học; những điểm kiểm tra ngắn này không thay thế
bài tập hay hướng dẫn chấm điểm của bài học.

| Tuần | Bài học | Mốc kiểm tra hữu ích |
| --- | --- | --- |
| 1 | [01: Định nghĩa khoa học dữ liệu](1-Introduction/01-defining-data-science/README.md) và [02: Đạo đức](1-Introduction/02-ethics/README.md) | Viết một câu hỏi và xác định ai có thể bị ảnh hưởng khi sử dụng dữ liệu. |
| 2 | [03: Định nghĩa dữ liệu](1-Introduction/03-defining-data/README.md) và [04: Thống kê và xác suất](1-Introduction/04-stats-and-probability/README.md) | Mô tả các loại giá trị trong tập dữ liệu và giải thích một số liệu tổng hợp mà không đưa ra khẳng định nhân quả. |
| 3 | [05: Dữ liệu quan hệ](2-Working-With-Data/05-relational-databases/README.md) và [06: Dữ liệu phi quan hệ](2-Working-With-Data/06-non-relational/README.md) | Giải thích khi nào các bảng có liên kết hoặc bản ghi dạng tài liệu phù hợp với một câu hỏi. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) và [08: Chuẩn bị dữ liệu](2-Working-With-Data/08-data-preparation/README.md) | Tải một bảng, kiểm tra giá trị bị thiếu và giải thích một quyết định làm sạch dữ liệu. |
| 5 | [09: Đại lượng](3-Data-Visualization/09-visualization-quantities/README.md) và [10: Phân phối](3-Data-Visualization/10-visualization-distributions/README.md) | So sánh các nhóm và thể hiện mức độ phân tán của các phép đo. |
| 6 | [11: Tỷ lệ](3-Data-Visualization/11-visualization-proportions/README.md) và [12: Mối quan hệ](3-Data-Visualization/12-visualization-relationships/README.md) | Ghi nhãn phép so sánh phần với tổng thể và giải thích vì sao tương quan không chứng minh quan hệ nhân quả. |
| 7 | [13: Trực quan hóa có ý nghĩa](3-Data-Visualization/13-meaningful-visualizations/README.md) và [14: Vòng đời khoa học dữ liệu](4-Data-Science-Lifecycle/14-Introduction/README.md) | Chọn biểu đồ phù hợp với đối tượng xem và ghi lại nguồn gốc dữ liệu. |
| 8 | [15: Phân tích](4-Data-Science-Lifecycle/15-analyzing/README.md) và [16: Truyền đạt](4-Data-Science-Lifecycle/16-communication/README.md) | Trình bày một phát hiện cùng bằng chứng hỗ trợ và những giới hạn của nó. |
| 9 | [17: Khái niệm đám mây](5-Data-Science-In-Cloud/17-Introduction/README.md) và [18: Học máy ít mã](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Giải thích khi nào tài nguyên đám mây hữu ích và xác định quyền truy cập, chi phí cũng như nhu cầu dọn dẹp. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) và [20: Ví dụ thực tế](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Phân biệt việc huấn luyện (học các mẫu) với suy luận (dùng mô hình đã huấn luyện để đưa ra dự đoán), và đánh giá một nhận định trong thực tế. |

Nếu muốn dùng ngôn ngữ vẽ biểu đồ khác,
[lộ trình trực quan hóa bằng R](3-Data-Visualization/R/README.md) bao gồm các bài 09–12.
Hãy dùng hướng dẫn thiết lập riêng; môi trường Python đang hoạt động không cài đặt R.

## Xây dựng thói quen học tập

Giờ bạn đã có lộ trình học khóa học. Một thói quen có thể lặp lại giúp bạn dễ dàng
nhận biết khó khăn đến từ ý tưởng mới, dữ liệu hay thiết lập của mình.

Thử thực hiện cùng một chuỗi bước cho mỗi bài học. Các câu đố là cơ hội để nhận ra
điều gì cần xem lại, chứ không phải lý do để vội vàng hoặc so sánh tốc độ của bạn với
người khác.

1. **Làm câu đố trước bài học** và ghi chú những thuật ngữ chưa quen.
2. **Đọc bài học theo từng phần nhỏ**, và giải thích mỗi ý tưởng mới bằng
   lời của bạn trước khi chép mã.
3. **Chạy ví dụ trong môi trường và thư mục làm việc được tài liệu hướng dẫn**.
   Thư mục làm việc là thư mục được dùng để xác định đường dẫn tệp tương đối.
4. **Thay đổi một đầu vào và dự đoán kết quả**. So sánh dự đoán của bạn với
   điều thực sự xảy ra, rồi thử làm bài tập trước khi mở lời giải.
5. **Làm câu đố sau bài học và ghi lại một suy ngẫm ngắn**: điều gì hiệu quả,
   điều gì khiến bạn ngạc nhiên và điều gì bạn muốn xem lại.

Đôi khi một ô bài tập chưa hoàn thành là có chủ đích. Hãy dùng
hướng dẫn của bài học và [hướng dẫn kiểm tra](VALIDATION.md) để phân biệt phần TODO dành cho người học
với ví dụ tham khảo vốn có thể chạy mà không cần thay đổi.

## Thực hành một phép tính nhỏ

Trước khi làm việc với tập dữ liệu lớn hơn, hãy thử một phép tính mà bạn có thể kiểm tra bằng tay.
Ba khối lượng chim dưới đây là **các giá trị thực hành giả định, tính bằng gam,**, không phải
quan sát từ tập dữ liệu chim của khóa học hay mẫu của một quần thể thực.

Chạy mỗi ví dụ trong một ô Python riêng. Mỗi khối bao gồm các đầu vào cần
thiết, vì vậy bạn cũng có thể chạy riêng từng khối. Trước tiên, ta sẽ đếm số quan sát,
sau đó tính giá trị trung bình, cuối cùng biến phép tính thành hàm có thể tái sử dụng.

### Bước 1: đếm số quan sát

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Dấu ngoặc vuông tạo một *danh sách*, một tập hợp giá trị có thứ tự.
`len` đếm các mục trong danh sách, còn `print` hiển thị kết quả: `3`. Hãy hình dung đây là việc
kiểm tra số phép đo trên phiếu ghi trước khi tính số liệu tổng hợp.

### Bước 2: tính giá trị trung bình

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Giá trị *trung bình* là tổng các phép đo chia cho số lượng phép đo.
Ở đây, `20 + 35 + 45` là `100`, còn `100 / 3` xấp xỉ `33.3` gam.
Bạn cũng có thể hình dung việc chia đều tổng khối lượng cho ba quan sát.

Chương trình in ra `Mean mass: 33.3 g`. `f` đặt trước dấu ngoặc kép
cho phép một giá trị bên trong dấu ngoặc nhọn xuất hiện trong văn bản; `:.1f` hiển thị một chữ số thập phân
. Việc làm tròn khi hiển thị không thay đổi phép tính được lưu trữ.

### Bước 3: tái sử dụng phép tính

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` định nghĩa một hàm, còn `masses` là tên của danh sách được truyền vào khi hàm
được gọi. `return` trả giá trị trung bình đã tính về cho nơi gọi hàm. Kết quả vẫn là
một số `Mean mass: 33.3 g`, nhưng giờ bạn có thể tái sử dụng cùng thao tác với một
danh sách phép đo số khác tính bằng gam.

`if not masses` kiểm tra xem danh sách có trống không. Trong trường hợp đó,
`raise ValueError(...)` dừng lại và đưa ra thông báo rõ ràng thay vì chia cho không.
Danh sách trống không có nghĩa là giá trị trung bình bằng không; nó có nghĩa là không thể tính giá trị trung bình
từ các quan sát đã cung cấp.

## Kết nối tất cả lại với nhau

Ví dụ nhỏ này tuân theo cùng một quy trình như một phân tích lớn hơn: đặt
câu hỏi, xem xét các quan sát, thực hiện phép tính phù hợp và giải thích
ý nghĩa của kết quả. Biểu đồ hay mô hình đã huấn luyện bổ sung công cụ cho quy trình này;
chúng không loại bỏ nhu cầu phán đoán.

Dùng vòng lặp này để kết nối các phần của khóa học. Quyền sử dụng, quyền riêng tư và thiên lệch có thể có
đều quan trọng trong suốt quá trình, và một kết quả bất ngờ có thể khiến bạn quay lại
câu hỏi ban đầu.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Sơ đồ dùng Mermaid, một định dạng sơ đồ dạng văn bản được GitHub hỗ trợ.
Nếu trình đọc hiển thị mã nguồn thay vì sơ đồ, hãy đọc các bước như sau:
câu hỏi, dữ liệu, chuẩn bị, phân tích, truyền đạt, rồi đến một câu hỏi khác.

## Thực hành có hướng dẫn

Bạn đã đếm số quan sát và tính giá trị trung bình. Giờ hãy thay đổi các đầu vào
để xem phần nào của kết quả phụ thuộc vào dữ liệu và phần nào phụ thuộc vào thứ tự
của dữ liệu.

Hãy dự đoán trước mỗi thay đổi, rồi chạy lại ví dụ thứ ba.
Giữ lại các giá trị ban đầu trong ghi chú để bạn có thể so sánh kết quả thay vì
cố nhớ chúng.

1. Thêm `100` vào danh sách thực hành. Dự đoán xem giá trị trung bình sẽ tăng hay giảm.
2. Khôi phục các giá trị ban đầu và sắp xếp lại thành `[45, 20, 35]`. Dự đoán
   xem việc đổi thứ tự có làm thay đổi giá trị trung bình hay không.
3. Thử `mean_mass([])` sau khi định nghĩa hàm. Đọc thông báo lỗi
   và giải thích vì sao trả về số không sẽ gây hiểu lầm.
4. Viết hai câu: một câu mô tả giá trị trung bình đã tính, câu còn lại
   giải thích vì sao những quan sát giả định này không thể mô tả tất cả các loài chim.

Để bước tiếp theo với dữ liệu thực của khóa học, hãy thử các ví dụ
[tải và phân tích dữ liệu](examples/README.md). Kiểm tra nguồn dữ liệu,
mô tả cột và đơn vị trước khi diễn giải một giá trị.

## Hướng dẫn lời giải

Sau khi thử bài thực hành, hãy so sánh lập luận của bạn với những giải thích này.
Kết quả bất ngờ là bằng chứng hữu ích: hãy kiểm tra các giá trị đầu vào và
phép tính trước khi cho rằng bạn cần một phương pháp phức tạp hơn.

Cùng một hàm xử lý được hai thay đổi đầu tiên vì nó nhận một danh sách làm
đầu vào. Thay đổi thứ ba cố ý kiểm tra trường hợp đầu vào trống; lỗi đó
được dự kiến, không có nghĩa là bạn cài đặt sai.

- **Thêm một quan sát có giá trị lớn hơn**: Tổng trở thành `200` và số lượng
  trở thành `4`, vì vậy giá trị trung bình là `50.0 g`. Một giá trị lớn hơn có thể làm thay đổi đáng kể giá trị trung bình,
  đó là một lý do nên kiểm tra cả phân phối.
- **Thay đổi thứ tự**: Tổng và số lượng vẫn là `100` và `3`, vì vậy giá trị trung bình
  hiển thị vẫn là `33.3 g`.
- **Loại bỏ tất cả các quan sát**: Hàm phát sinh lỗi `ValueError` với thông báo
  `Provide at least one mass in grams.` Hãy thu thập hoặc cung cấp các quan sát hợp lệ
  trước khi tính giá trị trung bình.
- **Giải thích giới hạn**: Bạn có thể viết: “Giá trị trung bình của ba
  giá trị thực hành này xấp xỉ 33,3 g. Chúng được tạo ra cho bài tập này, nên không
  thể xác lập khối lượng trung bình của bất kỳ quần thể chim nào.”

## Kiểm tra kiến thức

Tạm dừng và giải thích những ý tưởng này mà không nhìn vào mã. Khả năng đưa ra
lời giải thích bằng ngôn ngữ thông thường là cách hữu ích để kiểm tra xem phép tính có
hợp lý với bạn hay không.

Nếu câu trả lời chưa rõ, hãy quay lại ví dụ nhỏ thay vì thêm nhiều
công cụ. Bạn có thể so sánh lập luận của mình với các câu trả lời gợi ý bên dưới.

1. Vì sao danh sách trống không nên cho ra giá trị trung bình bằng không?
2. Nếu hai phép đo có xu hướng cùng tăng, điều đó có chứng minh phép đo này khiến phép đo
   kia thay đổi không?

<details>
<summary>So sánh lập luận của bạn</summary>

Danh sách trống không chứa quan sát nào. Số không là một kết quả đo có thể có,
không thay thế cho bằng chứng còn thiếu.

Không. Mối quan hệ có thể phản ánh những ảnh hưởng khác, cách các quan sát được
chọn hoặc sự ngẫu nhiên. Việc xác lập quan hệ nhân quả đòi hỏi bằng chứng bổ sung và
một thiết kế nghiên cứu phù hợp.

</details>

## Ăn mừng tiến bộ và chọn bước tiếp theo

Bạn đã có lộ trình học tập, thói quen học bài có thể lặp lại và một phép tính nhỏ
mà bạn có thể giải thích và điều chỉnh. Hãy duy trì những thói quen đó khi các tập dữ liệu lớn hơn:
kiểm tra dữ liệu đầu vào, xác minh phép tính và nêu rõ giới hạn của kết quả.

Hãy tiếp tục với bài học tiếp theo trong chương trình học trước khi thêm một nền tảng khác.
Các hoạt động trên đám mây cần có quyền riêng và quy trình dọn dẹp riêng, và một lần kiểm tra
thành công trên máy cục bộ hoặc tự động không chứng minh rằng mọi dịch vụ được lưu trữ đều
khả dụng cho tài khoản của bạn.

- **Đào sâu về học máy cổ điển**: Tiếp tục với
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  khi bạn muốn thực hành thêm việc lựa chọn và đánh giá mô hình.
- **Khám phá các khái niệm AI rộng hơn**: Hãy dùng
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) để tìm hiểu
  các phương pháp nằm ngoài khóa học khoa học dữ liệu này.
- **Khám phá riêng về AI tạo sinh**: Hãy dùng
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  để tìm hiểu các hệ thống tạo ra nội dung. Phần mở rộng tùy chọn này không thay thế
  lộ trình Azure Machine Learning về học máy cổ điển của khóa học.

Nếu một bước không hoạt động, hãy tham khảo [hướng dẫn khắc phục sự cố](TROUBLESHOOTING.md) và
[hỗ trợ](SUPPORT.md), hoặc đặt câu hỏi trong
[kênh Discord dành riêng](https://aka.ms/foundry/discord).
Khi cần trợ giúp, hãy cung cấp bài học, lệnh,
phiên bản phần mềm và thông báo lỗi, nhưng hãy xóa thông tin xác thực và dữ liệu cá nhân.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->