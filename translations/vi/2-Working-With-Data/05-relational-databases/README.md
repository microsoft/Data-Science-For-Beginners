# Làm việc với dữ liệu: Cơ sở dữ liệu quan hệ

|![ Sketchnote của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Làm việc với dữ liệu: Cơ sở dữ liệu quan hệ - _Sketchnote của [@nitya](https://twitter.com/nitya)_ |

Có thể bạn đã từng dùng bảng tính để lưu trữ thông tin. Bạn có một tập hợp các hàng và cột, trong đó các hàng chứa thông tin (hoặc dữ liệu), còn các cột mô tả thông tin (đôi khi được gọi là siêu dữ liệu). Cơ sở dữ liệu quan hệ được xây dựng dựa trên nguyên tắc cốt lõi này về các cột và hàng trong bảng, cho phép bạn phân bổ thông tin trên nhiều bảng. Nhờ đó, bạn có thể làm việc với dữ liệu phức tạp hơn, tránh trùng lặp và linh hoạt hơn khi khám phá dữ liệu. Hãy cùng tìm hiểu các khái niệm về cơ sở dữ liệu quan hệ.

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Mọi thứ bắt đầu từ các bảng

Cốt lõi của cơ sở dữ liệu quan hệ là các bảng. Cũng như trong bảng tính, một bảng là tập hợp các cột và hàng. Hàng chứa dữ liệu hoặc thông tin mà chúng ta muốn làm việc, chẳng hạn như tên thành phố hoặc lượng mưa. Các cột mô tả dữ liệu mà chúng lưu trữ.

Hãy bắt đầu khám phá bằng cách tạo một bảng để lưu thông tin về các thành phố. Ta có thể bắt đầu với tên thành phố và quốc gia. Bạn có thể lưu thông tin này trong một bảng như sau:

| Thành phố     | Quốc gia       |
| -------- | ------------- |
| Tokyo    | Nhật Bản         |
| Atlanta  | Hoa Kỳ |
| Auckland | New Zealand   |

Lưu ý rằng tên cột **Thành phố** và **Quốc gia** mô tả dữ liệu được lưu trữ, và mỗi hàng chứa thông tin về một thành phố.

## Nhược điểm của cách tiếp cận chỉ dùng một bảng

Có lẽ bảng ở trên khá quen thuộc với bạn. Hãy bắt đầu bổ sung thêm dữ liệu vào cơ sở dữ liệu đang phát triển của chúng ta — lượng mưa hằng năm (tính bằng milimét). Ta sẽ tập trung vào các năm 2018, 2019 và 2020. Nếu thêm dữ liệu cho Tokyo, bảng có thể trông như sau:

| Thành phố  | Quốc gia | Năm | Lượng mưa |
| ----- | ------- | ---- | ------ |
| Tokyo | Nhật Bản   | 2020 | 1690   |
| Tokyo | Nhật Bản   | 2019 | 1874   |
| Tokyo | Nhật Bản   | 2018 | 1445   |

Bạn nhận thấy điều gì ở bảng này? Có thể bạn nhận ra rằng chúng ta đang lặp đi lặp lại tên thành phố và quốc gia. Việc này có thể chiếm khá nhiều dung lượng lưu trữ, và phần lớn không cần thiết vì phải có nhiều bản sao. Xét cho cùng, Tokyo chỉ có một tên mà chúng ta cần quan tâm.

Được rồi, hãy thử cách khác. Ta hãy thêm cột mới cho từng năm:

| Thành phố     | Quốc gia       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Nhật Bản         | 1445 | 1874 | 1690 |
| Atlanta  | Hoa Kỳ | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Cách này tránh được việc lặp lại hàng, nhưng lại tạo ra một số vấn đề khác. Mỗi khi có năm mới, chúng ta sẽ phải sửa cấu trúc bảng. Ngoài ra, khi dữ liệu tăng lên, việc đặt các năm làm cột sẽ khiến việc truy xuất và tính toán giá trị trở nên khó khăn hơn.

Đó là lý do chúng ta cần nhiều bảng và các mối quan hệ. Bằng cách tách dữ liệu thành nhiều phần, ta có thể tránh trùng lặp và linh hoạt hơn trong cách làm việc với dữ liệu.

## Các khái niệm về mối quan hệ

Hãy quay lại với dữ liệu và xác định cách chúng ta muốn chia nhỏ dữ liệu. Ta biết rằng mình muốn lưu tên và quốc gia của các thành phố, vì vậy có lẽ tốt nhất là đặt chúng trong một bảng.

| Thành phố     | Quốc gia       |
| -------- | ------------- |
| Tokyo    | Nhật Bản         |
| Atlanta  | Hoa Kỳ |
| Auckland | New Zealand   |

Nhưng trước khi tạo bảng tiếp theo, chúng ta cần tìm cách tham chiếu đến từng thành phố. Ta cần một dạng mã định danh, ID hoặc (theo thuật ngữ kỹ thuật về cơ sở dữ liệu) khóa chính. Khóa chính là một giá trị dùng để xác định một hàng cụ thể trong bảng. Mặc dù giá trị này có thể dựa trên chính dữ liệu đó (chẳng hạn như tên thành phố), nhưng hầu như luôn nên là một con số hoặc mã định danh khác. Chúng ta không muốn ID thay đổi vì điều đó sẽ phá vỡ mối quan hệ. Trong hầu hết các trường hợp, khóa chính hoặc ID sẽ là một số được tạo tự động.

> ✅ Khóa chính thường được viết tắt là PK

### các thành phố

| city_id | Thành phố     | Quốc gia       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Nhật Bản         |
| 2       | Atlanta  | Hoa Kỳ |
| 3       | Auckland | New Zealand   |

> ✅ Trong các bảng này, mỗi `city_id` là khóa chính: giá trị này phải duy nhất và không được null. Chỉ mục của pandas DataFrame, được giới thiệu sau, không tự động là khóa chính; pandas cho phép nhãn chỉ mục trùng lặp trừ khi bạn kiểm tra hoặc giới hạn chúng.

Sau khi tạo bảng thành phố, hãy lưu lượng mưa. Thay vì lặp lại toàn bộ mô tả của từng thành phố, ta có thể tham chiếu đến ID của thành phố. Ở đây, mỗi bản ghi lượng mưa được gán một `rainfall_id` khóa chính. Khóa chính cũng có thể gồm nhiều cột: với mỗi phép đo hằng năm cho một thành phố, `(city_id, year)` có thể là một tổ hợp duy nhất.

### lượng mưa

| rainfall_id | city_id | Năm | Lượng mưa |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Lưu ý **city_id** cột trong bảng **lượng mưa** . Cột này chứa các giá trị tham chiếu đến ID trong bảng **các thành phố** . Theo thuật ngữ kỹ thuật về dữ liệu quan hệ, đây được gọi là **khóa ngoại**; đó là khóa chính từ một bảng khác. Bạn có thể hiểu đơn giản đây là một tham chiếu hoặc con trỏ. **city_id** 1 tham chiếu đến Tokyo.

> [!NOTE] 
> Khóa ngoại thường được viết tắt là FK

## Truy xuất dữ liệu

Khi dữ liệu đã được tách thành hai bảng, có thể bạn sẽ tự hỏi làm cách nào để truy xuất dữ liệu. Nếu sử dụng cơ sở dữ liệu quan hệ như MySQL, SQL Server hoặc Oracle, ta có thể dùng một ngôn ngữ gọi là Ngôn ngữ truy vấn có cấu trúc, hay SQL. SQL (đôi khi được phát âm là “sequel”) là ngôn ngữ tiêu chuẩn dùng để truy xuất và chỉnh sửa dữ liệu trong cơ sở dữ liệu quan hệ.

Để truy xuất dữ liệu, bạn dùng lệnh `SELECT`. Về cốt lõi, bạn **chọn** các cột muốn xem **từ** bảng chứa chúng. Nếu muốn chỉ hiển thị tên các thành phố, bạn có thể dùng câu lệnh sau:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` là nơi bạn liệt kê các cột, còn `FROM` là nơi bạn liệt kê các bảng.

> [!NOTE] 
> Cú pháp SQL không phân biệt chữ hoa chữ thường, nghĩa là `select` và `SELECT` có cùng ý nghĩa. Tuy nhiên, tùy thuộc vào loại cơ sở dữ liệu bạn đang dùng, tên cột và tên bảng có thể phân biệt chữ hoa chữ thường. Vì vậy, tốt nhất là luôn xử lý mọi thứ trong lập trình như thể chúng phân biệt chữ hoa chữ thường. Khi viết truy vấn SQL, thông lệ phổ biến là viết các từ khóa bằng chữ in hoa.

Câu truy vấn ở trên sẽ hiển thị tất cả thành phố. Hãy tưởng tượng rằng ta chỉ muốn hiển thị các thành phố ở New Zealand. Ta cần một dạng bộ lọc. Từ khóa SQL dùng cho việc này là `WHERE`, hay “nơi điều kiện nào đó đúng”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Mục tiêu học tập và kiến thức tiên quyết

Sử dụng các bảng được giới thiệu ở trên, bạn sẽ chọn cột, lọc hàng và kết hợp bản ghi bằng khóa. Bài đọc không yêu cầu tài khoản hay máy chủ cơ sở dữ liệu. Với bài tập, hãy dùng tệp SQLite đi kèm và một ứng dụng khách SQLite cục bộ; các truy vấn tham khảo giải thích số lượng kết quả mong đợi và các hàng không khớp.

## Kết hợp dữ liệu

Cho đến nay, chúng ta đã truy xuất dữ liệu từ một bảng. Bây giờ, ta muốn kết hợp dữ liệu từ cả hai bảng **cities** và **rainfall**. Việc này được thực hiện bằng cách *kết hợp* chúng với nhau. Trên thực tế, bạn sẽ tạo một điểm nối giữa hai bảng và ghép các giá trị từ một cột của mỗi bảng.

Trong ví dụ này, ta sẽ ghép cột **city_id** trong bảng **rainfall** với cột **city_id** trong bảng **cities**. Việc này sẽ ghép giá trị lượng mưa với thành phố tương ứng. Loại phép kết hợp mà chúng ta sẽ thực hiện được gọi là kết hợp *trong* , nghĩa là mọi hàng không khớp với hàng nào trong bảng kia sẽ không được hiển thị. Trong trường hợp này, mọi thành phố đều có dữ liệu lượng mưa nên tất cả sẽ được hiển thị.

Hãy truy xuất lượng mưa năm 2019 của tất cả các thành phố.

Chúng ta sẽ thực hiện việc này theo từng bước. Bước đầu tiên là kết hợp dữ liệu bằng cách chỉ định các cột tạo điểm nối — **city_id** như đã nêu ở trên.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Chúng ta đã đánh dấu hai cột cần dùng và chỉ ra rằng muốn kết hợp các bảng theo **city_id**. Bây giờ ta có thể thêm mệnh đề `WHERE` để lọc chỉ riêng năm 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Tóm tắt

Cơ sở dữ liệu quan hệ tập trung vào việc chia thông tin thành nhiều bảng, sau đó kết hợp chúng lại để hiển thị và phân tích. Cách này mang lại tính linh hoạt cao trong việc tính toán và thao tác dữ liệu theo những cách khác. Bạn đã tìm hiểu các khái niệm cốt lõi của cơ sở dữ liệu quan hệ và cách thực hiện phép kết hợp giữa hai bảng.

## 🚀 Thử thách

Có rất nhiều cơ sở dữ liệu quan hệ trên internet. Bạn có thể khám phá dữ liệu bằng những kỹ năng đã học ở trên.

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Ôn tập & Tự học

Có một số tài nguyên trên [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) để bạn tiếp tục khám phá SQL và các khái niệm về cơ sở dữ liệu quan hệ

- [Mô tả các khái niệm về dữ liệu quan hệ](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Bắt đầu truy vấn bằng Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL là một phiên bản của SQL)
- [Nội dung về SQL trên Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Bài tập

[Hiển thị dữ liệu sân bay](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->