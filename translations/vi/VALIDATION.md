# Xác thực khóa học tiếng Anh

Khóa học bao gồm các ví dụ tham khảo có thể chạy, bài tập dành cho học viên được cố ý để chưa hoàn chỉnh
và các hoạt động cần trình duyệt, bảng tính, R hoặc tài khoản Azure.
Các nội dung này cần được kiểm tra theo những cách khác nhau. Việc nhập Python thành công hoặc tạo bản dựng JavaScript
thành công không chứng minh rằng mọi bài học đều hoạt động.

Trước tiên, hãy làm theo [INSTALLATION.md](INSTALLATION.md) trước. Sử dụng một môi trường Python biệt lập
và hồ sơ phụ thuộc đã được đưa vào kho mã. Hồ sơ cục bộ tách biệt với hồ sơ SDK
[Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Lộ trình đám mây vẫn là học máy cổ điển trên dữ liệu dạng bảng trong Azure ML Studio
và SDK v2, không phải là chuyển sang một nền tảng AI khác.

## Phạm vi chỉ tiếng Anh

`scripts/english-manifest.json` xác định bài học tiếng Anh và các tệp nguồn phân phối
của khóa học. `scripts/python-assets.json` phân loại sổ tay theo vai trò và yêu cầu
thực thi. Đưa danh mục bài trắc nghiệm tiếng Anh do nhóm biên soạn vào dưới
`quiz-app/src/assets/translations/en`; loại trừ mọi danh mục không phải tiếng Anh,
thư mục gốc/cây thư mục bản dịch lồng bên trong và các thư mục `translated_images`.
được tạo `artifacts` được loại trừ để kết quả xác thực cục bộ
không bị tính là mã nguồn chương trình học.

Không điền các TODO của học viên chỉ để có lượt chạy đạt yêu cầu. Không sửa biểu mẫu HTML
cố ý có lỗi trong bài tập chuẩn bị như thể đó là
lời giải tham khảo. Không sửa các phần bản dịch được tạo trong những tệp ở thư mục gốc.
Khi thêm tài nguyên tiếng Anh, hãy cập nhật danh mục và các bước kiểm tra chấp nhận.

## Các ví dụ Python cục bộ

Từ thư mục gốc của kho mã:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Các bài kiểm thử ví dụ chạy tập lệnh từ thư mục gốc của kho mã, thư mục riêng của chúng
và một thư mục không liên quan; chúng kiểm tra các kết quả có ý nghĩa và sáu tệp PNG
thực tế. Chúng cũng bao quát đầu ra được chuyển hướng trên Windows và các chế độ
tương tác/và không tương tác của quy trình làm việc với chim. Các tệp được tạo nằm trong một thư mục tạm.

Hồ sơ được ghim phiên bản đã được phân giải trên Windows/Python 3.13; các phần phụ thuộc chỉ dành cho Windows
được đánh dấu tương ứng. CI cài đặt hồ sơ này vào các môi trường Linux và Windows mới
cho mốc giảng dạy CPython 3.13.5 chính xác và các bản phát hành bảo trì/3.13
hiện tại. Mốc cũ hơn không phải là khuyến nghị cập nhật bảo mật; xem
[INSTALLATION.md](INSTALLATION.md). Ghi lại phiên bản trình thông dịch thực tế và
kết quả của từng tác vụ thay vì suy đoán khả năng tương thích từ một lần chạy cục bộ khác.
`requirements.in` ghi lại các khoảng phiên bản phụ thuộc trực tiếp; người bảo trì nên phân giải
và kiểm thử các thay đổi một cách có chủ đích thay vì bỏ ghim toàn bộ môi trường để sửa
một gói. Hồ sơ giảng dạy này ghim pandas 2.3. Một tác vụ tương thích Linux riêng/cho CPython 3.13.5
chỉ nâng cấp pandas lên bản phát hành 3.x hiện tại và chạy các bước kiểm tra
tương tự mà không thay đổi tệp khóa giảng dạy. Báo cáo riêng phiên bản pandas
thực tế và kết quả của tác vụ đó.

## Sổ tay với kernel mới

Trước tiên, xác thực cấu trúc và báo cáo vai trò của từng tài nguyên:

```console
python scripts/validate_notebooks.py
```

Chạy các sổ tay Python tham khảo cục bộ đã được duyệt:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Sử dụng `--only <path-fragment>` để chạy lại có chọn lọc. Trình chạy dùng kernel của trình thông dịch này,
không dùng một kernel Jupyter bất kỳ do người dùng cài đặt. Nó sao chép các tài nguyên hỗ trợ
vào một thư mục tạm, chạy từ vị trí đã khai báo của từng sổ tay,
giới hạn thời gian chạy của ô và ghi sổ tay đã thực thi cùng báo cáo `notebook-results.json`
bên ngoài bản sao làm việc. Trình chạy không bao giờ ghi kết quả thực thi vào các tệp nguồn bài học.

Lỗi ngoài dự kiến sẽ khiến lần chạy thất bại. Ngoại lệ có chủ ý nhằm mục đích giảng dạy trong bài học chuẩn bị dữ liệu
được xác định theo ô và loại ngoại lệ; điều này không có nghĩa là cho phép mọi lỗi.
Các lệnh cài đặt/trong ô lệnh shell sẽ bị từ chối trên đường dẫn thực thi cục bộ.
Hãy cài đặt các phần phụ thuộc trước khi chạy phân tích.

Báo cáo chính xác số lượng mục **đạt**, **không đạt**, **bị chặn**, **bài tập có chủ ý**, hoặc
**đạt kiểm tra cấu trúc** . Đạt kiểm tra cấu trúc không phải là bằng chứng thực thi.
Các mục sổ tay trên đám mây và R vẫn bị chặn trong trình chạy Python cho đến khi vượt qua
các bước kiểm tra riêng. `--require-all` trả về trạng thái lỗi nếu một mục tham khảo vẫn bị chặn; lệnh cục bộ thông thường
chỉ cố ý kiểm tra phạm vi cục bộ đã khai báo.
Các biểu đồ, R, cơ sở dữ liệu và bài tập

## Biểu đồ, R, cơ sở dữ liệu và bài tập

Sau khi chạy sổ tay vẽ biểu đồ, hãy kiểm tra biểu đồ cũng như trạng thái thoát:
đơn vị, nhãn, phép tổng hợp, chú giải, cảnh báo về nhóm thưa dữ liệu và kết luận phải
phù hợp với dữ liệu. Chỉ riêng việc ảnh không rỗng không thể chứng minh biểu đồ là chính xác.

Làm theo [hướng dẫn R bằng tiếng Anh](3-Data-Visualization/R/README.md) trong một môi trường R
thực tế. Kết quả Python và hình ảnh cũ không xác thực mã R. Chạy
các ví dụ không cần cài đặt bằng `Rscript --vanilla`, sau đó kiểm tra các biểu đồ được tạo.

Xác thực các ví dụ SQL bằng dữ liệu cố định cục bộ mới và
cơ sở dữ liệu sân bay được cung cấp, bao gồm số lượng kết quả nối dự kiến. Bài tập bảng tính cần một
ứng dụng bảng tính thực tế hoặc công cụ tính toán tương thích; tính toàn vẹn của ZIP không
chứng minh công thức hay biểu đồ chính xác. Không bật macro của sổ làm việc chỉ
để xem bài học về công thức. Với phân tích mở, hãy làm theo tiêu chí đánh giá của từng
bài tập thay vì yêu cầu học viên đưa ra kết luận giống hệt nhau.

### Tính toán lại và kết xuất bảng tính

Bước kiểm tra bảng tính có thể lặp lại yêu cầu đã cài LibreOffice Calc và
các công cụ Poppler (`pdftotext` và `pdftoppm`). Bước này dùng các bản sao dùng một lần của
sổ làm việc tài chính bài 6 và sổ làm việc giao tiếp bài 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Trình chạy xóa các giá trị công thức được lưu trong bộ nhớ đệm, yêu cầu Calc tính toán lại và kiểm tra
các phép tính lợi nhuận gộp và trung bình. Trình chạy thay đổi giá trị đầu vào trong các
bản sao riêng biệt để xác minh công thức và chuỗi dữ liệu biểu đồ được cập nhật. Trình chạy cũng kết xuất
biểu đồ giao tiếp sang PDF và PNG, rồi kiểm tra các nhãn biểu đồ dự kiến.
Báo cáo và sổ làm việc dùng một lần được lưu trong
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; mã băm của sổ làm việc nguồn
phải giữ nguyên.

Nếu thiếu công cụ tính, mã thoát trả về là 2 và trạng thái là **bị chặn**, chứ không phải đạt. Lượt chạy Calc không giao diện
đạt chỉ xác lập khả năng tính toán và kết xuất tương thích, không xác lập hành vi giao diện người dùng của Microsoft
Excel. Ghi lại riêng một lượt thực hiện trên Excel về việc nhập công thức,
thay đổi dữ liệu biểu đồ và quan sát các giá trị cùng nhãn kết quả.

### Cosmos DB cho NoSQL

Hồ sơ Cosmos tùy chọn tách biệt với môi trường Python cục bộ:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Các bài kiểm thử đơn vị này kiểm tra dữ liệu cố định, hạn chế điểm cuối, quyền sở hữu việc dọn dẹp và
xử lý lỗi mà không kết nối đến dịch vụ. Chúng không chứng minh rằng một
trình giả lập hay tài khoản Azure hoạt động.

Đối với trình giả lập cục bộ hiện có, hãy đặt `COSMOS_KEY` một cách riêng tư và tin cậy chứng chỉ của nó thông qua
khi cần. Không tắt xác minh TLS `COSMOS_CA_BUNDLE` . Điểm cuối mặc định là
Thử nghiệm Azure trực tiếp còn yêu cầu một tài khoản chuyên dụng được cấp quyền rõ ràng, `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

một cơ sở dữ liệu,
`dsbeg-validate-*` và `dsbeg-validation-*` các vùng chứa `Persons` với khóa phân vùng
`Tweets` . Hãy cấp phát chúng thông qua các API quản lý, `/id`sử dụng quyền truy cập mặt phẳng dữ liệu giới hạn tối thiểu và đặt
một cách riêng tư thành điểm cuối HTTPS của tài khoản đó. Thay các chỗ giữ chỗ bên dưới `COSMOS_ENDPOINT`
bằng đăng ký thử nghiệm và cơ sở dữ liệu đã xác minh:
Trình chạy kiểm tra sáu người, bốn người dưới 40 tuổi, mười tweet và sáu kết quả

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

khớp với Microsoft có phân biệt chữ hoa chữ thường. Trình chạy yêu cầu HTTP 409 đối với mục trùng lặp
và HTTP 400 đối với truy vấn sai định dạng, đồng thời xác minh rằng các tệp dữ liệu cố định
không thay đổi. Báo cáo không chứa thông tin xác thực hay nội dung lỗi thô từ nhà cung cấp.
Trợ giúp trên đám mây không cấp phát hoặc xóa tài khoản đã chuẩn bị

hay cơ sở dữ liệu:/chủ sở hữu nhóm tài nguyên được cấp quyền phải xóa các tài nguyên thử nghiệm đó và xác minh
việc dọn dẹp, kể cả khi có lỗi. Đường dẫn trình giả lập cục bộ chỉ xóa
cơ sở dữ liệu tạm của chính nó. Nếu thiếu phần phụ thuộc hoặc cờ bật tùy chọn thì trạng thái là
bị chặn **chứ không phải**, đạt. Bằng chứng SDK NoSQL trực tiếp trên đám mây không phải là bằng chứng về giao diện trình giả lập.
Trắc nghiệm, trang web và PDF tiếng Anh

## Trắc nghiệm, trang web và PDF tiếng Anh

Cài đặt các phần phụ thuộc ở thư mục gốc và phần trắc nghiệm từ những tệp khóa tương ứng:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Sử dụng các lệnh xác thực tiếng Anh được liệt kê trong `package.json` ở thư mục gốc để kiểm tra
danh mục, liên kết cục bộ và trình duyệt. Chạy các bước kiểm tra lint/bản dựng và hành vi đồ thị của bài 13 trong các thư mục mã khởi đầu
và lời giải. Việc mã khởi đầu chưa có cạnh nào/trước khi hoàn thành bài tập là có chủ ý; còn lời giải tham khảo gán cạnh
cho sai nhân vật thì không.
Đối với các thay đổi Markdown, hãy chạy:

Bước kiểm tra chất lượng dùng danh mục tiếng Anh và cũng bao gồm tệp ở thư mục gốc

```console
npm run test:markdown
npm run validate:markdown
```

. Bước này kiểm tra cấu trúc tiêu đề, hàng rào mã có nhãn và được đóng đúng cách,
`AGENTS.md`số cột trong bảng, khoảng cách cần thiết để các khối dễ đọc, liên kết rỗng và các đích
cục bộ
cùng neo. Các khối bản dịch được tạo sẽ bị loại trừ mà không làm thay đổi/số dòng mã nguồn được báo cáo. Vẫn cần con người xem xét
ý nghĩa của phần giải thích, mô tả biểu đồ dễ tiếp cận hoặc
khẳng định khoa học; công cụ lint không thể xác lập tính chính xác của thông tin.
Bộ bài kiểm thử Python nhập môn cũng thực thi ba ví dụ đã được duyệt

riêng trong
và kiểm tra phép tính cùng hành vi khi đầu vào rỗng `study_guide.md` của chúng. Bộ kiểm thử không thực thi các lệnh shell tùy ý được sao chép từ Markdown.
Kiểm tra chấp nhận trên trình duyệt bao gồm bài trắc nghiệm tiếng Anh đầu tiên và cuối cùng, ID không hợp lệ,

tính điểm
hoàn thành, tải lại trực tiếp và đường dẫn cơ sở triển khai đã được ghi lại. Các bước kiểm tra trang web/bao gồm điều hướng và các hình ảnh cục bộ tiêu biểu. Giữ nguyên hành vi
không phải tiếng Anh mà không chỉnh sửa nội dung được tạo.
Kiểm tra chấp nhận PDF phải bao quát đủ 20 chương, văn bản và hình ảnh tiêu biểu,

cùng các đích liên kết, chứ không chỉ kiểm tra
chữ ký. Liên kết trong PDF được phân phối `%PDF-` không được để lộ đường dẫn bản sao làm việc cục bộ của nhà phát triển. Các PDF được tạo và
bản dựng thử nghiệm biệt lập không phải là thay đổi mã nguồn; không đưa chúng vào commit. Tệp được theo dõi sẵn
là một ngoại lệ có chủ ý: hãy tạo lại tệp từ mã nguồn cuối cùng
`quiz-app/dist` bằng
, tuyệt đối không sao chép một gói từ nhánh khác. `npm --prefix quiz-app run build`Bước kiểm tra trực tiếp Azure Machine Learning

## Chạy

các bài kiểm thử ngoại tuyến của bài 19 [trước khi yêu cầu chạy tác vụ trên đám mây. Chúng tạo các thực thể SDK thực mà không cần truy cập mạng](5-Data-Science-In-Cloud/19-Azure/README.md)
và xác thực lược đồ nguồn, phép chia tất định và tải trọng chấm điểm.
Chúng
không **chứng minh quyền Azure, quá trình huấn luyện, đăng ký mô hình hay suy luận.** Để kiểm tra chấp nhận trực tiếp, hãy chọn rõ đăng ký, không gian làm việc,

nhóm tài nguyên/và khu vực, sau đó xác minh quyền, hạn mức, SKU hiện có và ngân sách.
Dùng một lượt chạy thử nghiệm có gắn thẻ và tên duy nhất; số nút huấn luyện tối thiểu là 0, tối đa là 1; giới hạn
số lượt thử nghiệm AutoML và thời gian chạy; tùy chọn suy luận HTTPS có xác thực trong thời gian ngắn.
Không bao giờ dùng lại điểm cuối của người khác hoặc nới lỏng chính sách tổ chức để làm cho
kiểm thử đạt.
Ghi lại mã băm nguồn và mã băm được suy ra, dữ liệu,

mô hình,/phiên bản môi trường, mã định danh tác vụ cha/và tác vụ con, chỉ số đánh giá hữu hạn, hình dạng phản hồi chấm điểm và hành vi dự kiến với đầu vào/sai định dạng. Kết quả dự đoán không được đảm bảo là nhãn chính xác hay lời khuyên lâm sàng. Kiểm thử
riêng quy trình Studio hiện tại với việc điều phối bằng SDK.
Bộ chuyển đổi chấm điểm của bài học chạy trong môi trường từ xa đã được duyệt và lập phiên bản,
không phải môi trường SDK cục bộ. Xác minh cả dự đoán hợp lệ lẫn yêu cầu sai định dạng

đối với bộ chuyển đổi đã triển khai thực tế. Phản hồi từ chối dự kiến là HTTP 400
hoặc HTTP 424, với tiêu đề lỗi mô hình xác định mã 400
422. Lỗi xác thực, ngoại lệ phân tích cú pháp SDK hay HTTP 404 sau khi tháo dỡ/422,
không phải là bằng chứng cho thấy hợp đồng đầu vào hoạt động. Ghi lại phản hồi trước khi dọn dẹp và/ghi mã băm chính xác của mã nguồn chấm điểm để không nhầm một bản sửa cục bộ sau này là lần kiểm tra trực tiếp đạt.
Hủy các tác vụ chưa hoàn tất, chỉ xóa các tài nguyên thử nghiệm đã được cấp quyền,
và xác minh việc dọn dẹp. Dung lượng lưu trữ, ảnh và nhật ký có thể tiếp tục phát sinh chi phí sau khi
dừng tính toán. Chỉ xóa toàn bộ nhóm tài nguyên nếu nhóm đó được dành riêng rõ ràng cho

lượt chạy này và việc xóa đã được phê duyệt. Mục tiêu chi tiêu không phải là giới hạn thanh toán Azure
được thực thi.
Tự động hóa yêu cầu kéo
Quy trình làm việc chương trình tiếng Anh chạy khi có thay đổi đối với bài học tiếng Anh, dữ liệu hỗ trợ,
ví dụ, mã phân phối và các bước kiểm tra của chính quy trình. Các đường dẫn chỉ có bản dịch được

## loại trừ, đồng thời danh mục bài trắc nghiệm tiếng Anh do nhóm biên soạn được đưa vào rõ ràng.

Quy trình kiểm tra Markdown và liên kết cục bộ, bài trắc nghiệm, hành vi trình duyệt, tương tác đồ thị,
phân phối PDF, ví dụ Python và sổ tay với kernel mới. Các tác vụ riêng biệt
kiểm tra R và các hợp đồng SDK Azure ngoại tuyến. Tác vụ SDK cài đặt và

kiểm tra các hồ sơ ML và Cosmos riêng biệt, đồng thời chạy các bài kiểm thử dữ liệu cố định Cosmos và
cách ly mà không cần xác thực. Một tác vụ Linux duy nhất với khóa
Python 3.13
sẽ cài đặt công cụ bảng tính thực và lưu lại bằng chứng tính toán lại cùng
kết xuất, bao gồm cả báo cáo từ các lần chạy thất bại./Các bài kiểm thử hợp đồng quy trình làm việc và actionlint được ghim checksum sẽ kiểm tra chính phần tự động hóa
này. Các Actions dùng phiên bản bất biến, checkout không lưu thông tin xác thực,
và quyền của yêu cầu kéo chỉ ở chế độ chỉ đọc. Các lượt chạy yêu cầu kéo thông thường không nhận thông tin xác thực Azure

hay tạo tài nguyên đám mây có tính phí. Các buổi kiểm tra trực tiếp Azure và
trên cổng thông tin có xác thực vẫn là những bước kiểm tra chấp nhận riêng, cần được cấp quyền.
Bằng chứng hoàn tất
Ghi lại phiên bản trình thông dịch,
Node,

## R,

trình duyệt,/SDK, các lệnh chính xác, kết quả, các khẳng định có ý nghĩa và những/trở ngại còn lại trong yêu cầu kéo hoặc báo cáo xác thực./Không commit thông tin xác thực, URL gói riêng tư, cấu hình dành riêng cho đăng ký,/nhiễu từ sổ tay đã thực thi hay tập dữ liệu được tạo
và mô hình.
Cả 20 bài học phải có kết quả thực hành đã được xem xét và trạng thái xác thực rõ ràng.
Các bước kiểm tra R, bảng tính, Studio hoặc đám mây trực tiếp chưa thể thực hiện vẫn phải được ghi rõ/là trở ngại đối với tuyên bố toàn khóa học “hoạt động đầy đủ”, ngay cả khi CI cục bộ đạt.

Tất cả 20 bài học phải có kết quả thực hành đã được xem xét và trạng thái xác thực rõ ràng
Các bước kiểm tra R, bảng tính, Studio hoặc đám mây trực tiếp chưa thể thực hiện vẫn là những trở ngại hiển thị
đối với tuyên bố toàn khóa học “hoạt động đầy đủ”, ngay cả khi CI cục bộ đạt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->