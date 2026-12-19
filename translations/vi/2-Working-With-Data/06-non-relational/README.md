# Làm việc với dữ liệu: Dữ liệu phi quan hệ

|![ Bản phác thảo của [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/vi/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Làm việc với dữ liệu NoSQL - _Bản phác thảo của [@nitya](https://twitter.com/nitya)_ |

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Dữ liệu không chỉ giới hạn ở cơ sở dữ liệu quan hệ. Bài học này tập trung vào dữ liệu phi quan hệ và sẽ trình bày những kiến thức cơ bản về bảng tính và NoSQL.

## Mục tiêu học tập và điều kiện tiên quyết

Tiếp nối bài học 05 để so sánh sổ làm việc dạng bảng với tài liệu JSON, tính lợi nhuận bằng tham chiếu ô và lọc các trường trong tài liệu. Bài tập bảng tính cần Excel hoặc LibreOffice Calc. Bài tập Cosmos DB cục bộ không bắt buộc bên dưới có các yêu cầu riêng theo nền tảng và không cần đăng ký Azure.

## Bảng tính

Bảng tính là cách quen thuộc để lưu trữ và khám phá dữ liệu mà không cần thiết lập cơ sở dữ liệu trước. Trong bài học này, bạn sẽ tìm hiểu các thành phần cơ bản, công thức và hàm của bảng tính. Các ví dụ sử dụng Microsoft Excel; những ứng dụng bảng tính khác thường có các tính năng tương tự với tên gọi khác.

![Một sổ làm việc Microsoft Excel trống có hai trang tính](../../../../translated_images/vi/parts-of-spreadsheet.120711c82aa18a45.webp)

Bảng tính là một tệp và có thể truy cập được trong hệ thống tệp của máy tính, thiết bị hoặc hệ thống tệp dựa trên đám mây. Phần mềm có thể chạy trên trình duyệt hoặc là ứng dụng cần cài đặt trên máy tính hay tải xuống dưới dạng ứng dụng. Trong Excel, các tệp này còn được gọi là **sổ làm việc** và thuật ngữ này sẽ được dùng trong phần còn lại của bài học.

Một sổ làm việc chứa một hoặc nhiều **trang tính**, mỗi trang được xác định bằng một thẻ. Một trang tính chứa các **ô**, lưu giá trị hoặc công thức. Ô là giao điểm của một hàng và một cột: cột được đánh dấu bằng chữ cái, còn hàng được đánh dấu bằng số. Ví dụ, `B3` là ô ở cột B, hàng 3. Các ô tiêu đề mô tả ý nghĩa của những giá trị trong một hàng hoặc cột.

Để thực hành các khái niệm này, chúng ta sẽ dùng ví dụ hàng tồn kho đi kèm, ban đầu được phân phối qua [Mẫu của Microsoft](https://templates.office.com/).

### Quản lý hàng tồn kho 

Tệp bảng tính có tên "InventoryExample" là bảng tính được định dạng về các mặt hàng trong kho, gồm ba trang tính có các thẻ mang tên "Inventory List", "Inventory Pick List" và "Bin Lookup". Hàng 4 của trang tính Inventory List là hàng tiêu đề, mô tả ý nghĩa của từng ô trong cột tiêu đề.

Mở một bản sao của `InventoryExample.xltm` bằng Excel với **macro bị tắt**. Bài tập đọc công thức không cần VBA. Trong LibreOffice Calc, hãy kiểm tra các công thức nhưng lưu ý có thể có một số khác biệt về định dạng; việc tải tệp hoặc xem giá trị đã lưu trong bộ nhớ đệm đều không xác nhận rằng phép tính đã được tính lại.

![Một công thức được tô sáng trong danh sách hàng tồn kho mẫu trong Microsoft Excel](../../../../translated_images/vi/formula-excel.ad1068c220892f5e.webp)

Có những trường hợp giá trị của một ô phụ thuộc vào giá trị của các ô khác. Bảng tính Inventory List theo dõi chi phí của mọi mặt hàng trong kho, nhưng nếu cần biết giá trị của toàn bộ hàng tồn kho thì sao? [**Công thức**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) thực hiện các thao tác trên dữ liệu ô và được dùng trong ví dụ này để tính giá trị hàng tồn kho. Bảng tính này dùng công thức trong cột Inventory Value để tính giá trị của từng mặt hàng bằng cách nhân số lượng dưới tiêu đề QTY với chi phí trong các ô dưới tiêu đề COST. Nhấp đúp hoặc tô sáng một ô sẽ hiển thị công thức. Bạn sẽ thấy công thức bắt đầu bằng dấu bằng, theo sau là phép tính hoặc thao tác. 

![Một hàm được tô sáng trong danh sách hàng tồn kho mẫu trong Microsoft Excel](../../../../translated_images/vi/function-excel.be2ae4feddc10ca0.webp)

Để tính tổng cột Inventory Value, hãy dùng hàm [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Hàm là một phép tính có tên; các **đối số** là các giá trị hoặc phạm vi ô mà hàm sử dụng. Ví dụ, `=SUM(D5:D10)` cộng các giá trị trong các ô từ D5 đến D10. Trong ví dụ hàng tồn kho, hãy kiểm tra công thức trong `B3` để xem những ô giá trị hàng tồn kho nào được tính vào tổng.

## NoSQL

NoSQL là thuật ngữ bao quát các cách lưu trữ dữ liệu phi quan hệ khác nhau và có thể được hiểu là "không SQL", "phi quan hệ" hoặc "không chỉ SQL". Các hệ thống cơ sở dữ liệu này có thể được chia thành 4 loại.

![Sơ đồ minh họa kho dữ liệu khóa-giá trị, với 4 khóa số duy nhất được liên kết với 4 giá trị khác nhau](../../../../translated_images/vi/kv-db.e8f2b75686bbdfcb.webp)
> Nguồn từ [Blog của Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Cơ sở dữ liệu khóa-giá trị](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) ghép các khóa duy nhất, là mã định danh duy nhất liên kết với một giá trị. Các cặp này được lưu bằng [bảng băm](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) cùng với hàm băm phù hợp.


![Sơ đồ minh họa kho dữ liệu đồ thị, thể hiện mối quan hệ giữa mọi người, sở thích và địa điểm của họ](../../../../translated_images/vi/graph-db.d13629152f79a9da.webp)
> Nguồn từ [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Cơ sở dữ liệu đồ thị](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) mô tả các mối quan hệ trong dữ liệu và được biểu diễn dưới dạng tập hợp các nút và cạnh. Nút đại diện cho một thực thể, tức là thứ tồn tại trong thế giới thực, chẳng hạn như một sinh viên hoặc sao kê ngân hàng. Cạnh biểu thị mối quan hệ giữa hai thực thể. Mỗi nút và cạnh có các thuộc tính cung cấp thêm thông tin về nút và cạnh đó.

![Sơ đồ minh họa kho dữ liệu dạng cột, thể hiện cơ sở dữ liệu khách hàng với hai nhóm cột có tên Identity và Contact Info](../../../../translated_images/vi/columnar-db.ffcfe73c3e9063a8.webp)

[Kho dữ liệu dạng cột](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) sắp xếp dữ liệu thành các cột và hàng như cấu trúc dữ liệu quan hệ, nhưng mỗi cột được chia thành các nhóm gọi là nhóm cột; mọi dữ liệu trong một cột có liên quan với nhau và có thể được truy xuất cũng như thay đổi như một đơn vị. 


### Kho dữ liệu tài liệu với Azure Cosmos DB 

[Kho dữ liệu tài liệu](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) được xây dựng dựa trên khái niệm kho dữ liệu khóa-giá trị và bao gồm một chuỗi các trường và đối tượng. Phần này sẽ khám phá cơ sở dữ liệu tài liệu bằng trình mô phỏng Cosmos DB. 

Azure Cosmos DB for NoSQL lưu trữ tài liệu JSON và hỗ trợ ngôn ngữ truy vấn tương tự SQL. `SELECT` và `WHERE` sẽ quen thuộc nếu bạn đã xem [bài học trước](../05-relational-databases/README.md), nhưng đây không phải cùng phương ngữ SQL hay mô hình quan hệ. Ví dụ, phép nối trong Cosmos DB hoạt động bên trong một mục, chứ không phải giữa các vùng chứa như phép nối quan hệ giữa các bảng. Chúng ta sẽ dùng Cosmos DB Emulator cục bộ để thực hành nhập tài liệu và truy vấn.

Tài liệu là tập hợp các trường và giá trị đối tượng, trong đó các trường mô tả ý nghĩa của giá trị đối tượng. Dưới đây là ví dụ về một tài liệu.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Các trường cần chú ý trong tài liệu này là: `firstname`, `id`, và `age`. Các trường còn lại có dấu gạch dưới được Cosmos DB tạo ra.

#### Khám phá dữ liệu bằng Cosmos DB Emulator

Hãy dùng **Azure Cosmos DB for NoSQL** Emulator cục bộ, không dùng tài khoản Azure trả phí. Hướng dẫn [thiết lập chính thức](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) cung cấp trình cài đặt Windows (Windows 10 64-bit/11 hoặc Windows Server 2019, quyền cài đặt của quản trị viên, tối thiểu 2 GB RAM và 10 GB dung lượng đĩa). Làm theo hướng dẫn đó để khởi động trình mô phỏng và mở Data Explorer cục bộ. Chỉ cài đặt trình mô phỏng trên máy mà bạn có quyền thay đổi chứng chỉ và quy tắc tường lửa.

Người dùng Linux/và macOS nên xem lại [các biến thể và hạn chế của trình mô phỏng](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) cùng với [tài liệu về trình mô phỏng Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), thay vì cho rằng các bước dành cho Windows có thể áp dụng nguyên trạng. Các biến thể khác nhau về nền tảng và khả năng hỗ trợ tính năng. Hãy làm theo hướng dẫn nhập chứng chỉ; không tắt xác thực TLS. Các hướng dẫn nguồn này đã được rà soát vào tháng 12 năm 2026; giao diện người dùng của trình mô phỏng chưa được kiểm tra trong lần cập nhật này.

Trình mô phỏng mở một cửa sổ trình duyệt, trong đó chế độ xem Explorer cho phép bạn khám phá tài liệu.

![Chế độ xem Explorer của Cosmos DB Emulator](../../../../translated_images/vi/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Tạo cơ sở dữ liệu cục bộ có tên `SampleDB` và vùng chứa có tên `Persons` với khóa phân vùng `/id`. Vùng chứa lưu trữ các tài liệu. Để kết quả có thể tái lập, hãy dùng sáu bản ghi từ `PersonsData.json`, **chứ không phải** tập dữ liệu “Start with Sample” có thể thay đổi tùy phiên bản. Với **New Item**, dán từng đối tượng một và thêm một chuỗi duy nhất `id` (`"person-1"` đến `"person-6"`), sau đó lưu. Không sao chép mảng JSON bên ngoài thành một mục duy nhất. Nếu dùng giao diện tải lên hàng loạt, hãy xác minh rằng giao diện nhập sáu tài liệu riêng biệt và tạo hoặc giữ lại các ID chuỗi duy nhất.

![Khám phá dữ liệu mẫu trong Cosmos DB Emulator](../../../../translated_images/vi/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Truy vấn dữ liệu tài liệu bằng Cosmos DB Emulator

Chúng ta cũng có thể truy vấn dữ liệu mẫu bằng cách nhấp vào nút SQL Query mới (nút thứ hai từ bên trái).

`SELECT * FROM c` trả về tất cả tài liệu trong vùng chứa. Hãy thêm mệnh đề where để tìm mọi người dưới 40 tuổi.

`SELECT * FROM c where c.age < 40`

 ![Chạy truy vấn SELECT trên dữ liệu mẫu trong Cosmos DB Emulator để tìm tài liệu có giá trị trường age nhỏ hơn 40](../../../../translated_images/vi/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Với sáu người đi kèm, truy vấn trả về **bốn** tài liệu: Christophe, Prema, Arthur và Zoe. Ảnh chụp màn hình cũ hiển thị một tập dữ liệu mẫu khác; kết quả của bạn phải khớp với các bản ghi đi kèm.

#### JSON và tài liệu

JSON biểu diễn đối tượng, mảng và giá trị nguyên thủy. Tệp `PersonsData.json` chứa sáu đối tượng được dùng ở trên. Hãy xác nhận ID chuỗi duy nhất và khóa phân vùng trước khi nhập; phản hồi JSON không tự động trở thành một mục cơ sở dữ liệu hợp lệ.

Phản hồi JSON của API có thể cần được chuẩn bị trước khi trở thành một mục cơ sở dữ liệu: hãy kiểm tra cấu trúc, mã định danh, khóa phân vùng và các trường dành riêng. Ví dụ lịch sử bên dưới là một tweet được truy xuất từ tài khoản Twitter của Microsoft và lưu dưới dạng tài liệu.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Các trường cần chú ý trong tài liệu này là: `created_at`, `id`, và `text`.

Đây là ảnh chụp **lịch sử Twitter năm 2021**, , không phải hướng dẫn gọi API X/Twitter hiện nay. Không cần tài khoản API. Khi nhập các đối tượng tweet được cung cấp, hãy giữ lại chuỗi `id`, `text` và `created_at`; bỏ các trường do Cosmos tạo là `_rid`, `_self`, `_etag`, `_attachments` và `_ts` . Trình mô phỏng sẽ tự tạo siêu dữ liệu.

## 🚀 Thử thách


Dùng mười bản ghi lịch sử trong `TwitterData.json` trong một vùng chứa riêng:

1. Tạo một bản sao làm việc riêng của tệp JSON. Với mỗi đối tượng, hãy giữ lại `id`, `text` và `created_at`; xóa các trường do Cosmos tạo được liệt kê ở trên.
1. Chọn **New Container**, chọn cơ sở dữ liệu hiện có `SampleDB` và đặt tên cho vùng chứa `Tweets`.
1. Đặt khóa phân vùng thành `/id`. Xác nhận rằng bạn đang dùng **trình mô phỏng cục bộ**, chứ không phải tài khoản Azure tính phí.
1. Mở `Tweets` và dùng **Upload Item** để nhập bản sao đã làm sạch. Nếu biến thể trình mô phỏng của bạn không hỗ trợ tải lên hàng loạt, hãy dùng **New Item** cho từng đối tượng.
1. Chạy `SELECT * FROM c` và xác minh có **mười mục riêng biệt**, mỗi mục có chuỗi duy nhất ban đầu `id`. Không lưu mảng bên ngoài thành một mục duy nhất.

Thử chạy một vài truy vấn select để tìm các tài liệu có Microsoft trong trường text. Gợi ý: hãy thử dùng từ khóa [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Truy vấn tham khảo: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Khớp chính xác chữ hoa chữ thường như trong ví dụ này: sáu trong số mười đối tượng tweet được cung cấp có chứa `Microsoft`. Nếu không dùng được trình mô phỏng, bạn vẫn có thể kiểm tra JSON và áp dụng bộ lọc Python tương đương (`'Microsoft' in item['text']`) để hiểu dữ liệu, nhưng việc này **không xác thực** việc thực thi truy vấn Cosmos.

### Xác thực thời gian chạy tùy chọn

Trình trợ giúp của người duy trì [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) thực hiện các thao tác nhập và truy vấn này trên một điểm cuối **NoSQL** đang chạy sẵn. Ở chế độ trình mô phỏng, công cụ tạo một cơ sở dữ liệu xác thực có tên duy nhất, kiểm tra `/id` khóa phân vùng và khả năng nhập-xuất tài liệu, rồi chỉ xóa cơ sở dữ liệu đó. Công cụ cũng kiểm tra rằng mục trùng lặp bị từ chối với HTTP 409 và truy vấn sai định dạng trả về HTTP 400. Công cụ không cài đặt trình mô phỏng, cấp phát tài khoản Azure hay xác thực giao diện Data Explorer.

Từ thư mục gốc của kho lưu trữ, hãy cài đặt các phần phụ thuộc tùy chọn vào một môi trường biệt lập:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Trước khi chạy, hãy cung cấp `COSMOS_KEY` một cách riêng tư thông qua môi trường của bạn và đặt `COSMOS_ENDPOINT` thành điểm cuối HTTPS của trình mô phỏng (mặc định là `https://localhost:8081/`). Hãy làm theo hướng dẫn nhập chứng chỉ chính thức; `COSMOS_CA_BUNDLE` có thể trỏ đến một gói chứng chỉ PEM đáng tin cậy. Tuyệt đối không tắt xác minh TLS hoặc commit khóa. Số lượng dự kiến là **6 người, 4 người dưới 40 tuổi, 10 tweet và 6 kết quả khớp Microsoft phân biệt chữ hoa chữ thường**. Thiếu phần phụ thuộc hoặc cấu hình sẽ được báo là kiểm tra bị chặn, không phải đạt.

Việc kiểm thử trên đám mây là một quy trình riêng dành cho người bảo trì, được ủy quyền rõ ràng và sử dụng **xác thực Microsoft Entra không cần khóa**, chứ không phải `COSMOS_KEY`. Người bảo trì được ủy quyền trước tiên phải chuẩn bị một `dsbeg-validate-*` tài khoản NoSQL chuyên dụng, một `dsbeg-validation-*` cơ sở dữ liệu và các `Persons`/`Tweets` vùng chứa trống có khóa phân vùng `/id` thông qua API quản lý của Azure. Quyền trên mặt phẳng dữ liệu của Entra không thay thế quyền quản lý cần thiết để tạo cơ sở dữ liệu và vùng chứa. Hãy sử dụng [hướng dẫn về vai trò dữ liệu gốc của Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), giới hạn vai trò Data Contributor tích hợp sẵn trong cơ sở dữ liệu chuyên dụng đó.

Sau khi xác nhận danh tính CLI đang đăng nhập và gói đăng ký, hãy cung cấp riêng tư điểm cuối rồi chạy:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Ở chế độ này, trình trợ giúp chỉ nhập và truy vấn dữ liệu; nó không tạo cũng không xóa cơ sở dữ liệu đã chuẩn bị. Chủ sở hữu tài nguyên phải xóa tài khoản chuyên dụng/nhóm tài nguyên trong một quy trình `finally` dọn dẹp và xác minh độc lập rằng tài nguyên không còn tồn tại, ngay cả khi quá trình xác thực thất bại. Báo cáo API thành công không chứng nhận rằng việc dọn dẹp đã diễn ra. Tuyệt đối không cấp quyền trên toàn bộ gói đăng ký để thực hiện bước kiểm tra này.

Kiểm thử trên đám mây có thể phát sinh chi phí, và kết quả của nó không chứng minh rằng trình giả lập cục bộ hoặc giao diện người dùng của nó hoạt động. Các yêu cầu kéo thông thường không được phép cấp phát tài nguyên đám mây hoặc nhận thông tin xác thực Azure. Chúng có thể chạy bộ kiểm thử fixture và cách ly dùng thư viện chuẩn với `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Ôn tập và tự học

- Bảng tính này có thêm một số tính năng và định dạng mà bài học này không đề cập đến. Microsoft có một [thư viện lớn gồm tài liệu và video](https://support.microsoft.com/excel) về Excel nếu bạn muốn tìm hiểu thêm.

- Tài liệu kiến trúc này trình bày các đặc điểm của những loại dữ liệu phi quan hệ khác nhau: [Dữ liệu phi quan hệ và NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB là cơ sở dữ liệu phi quan hệ trên đám mây, cũng có thể lưu trữ các loại NoSQL khác nhau được đề cập trong bài học này. Tìm hiểu thêm về các loại này trong [Mô-đun Microsoft Learn về Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Bài tập

[Lợi nhuận Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->