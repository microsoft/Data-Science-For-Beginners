# Khoa học dữ liệu trên đám mây: phương pháp ít mã/không mã

## Giới thiệu

Bạn đã thực hành thu thập, phân tích và truyền đạt dữ liệu. Bây giờ hãy áp dụng những
quyết định tương tự trong **Azure Machine Learning Studio** để cấu hình một thử nghiệm AutoML dạng bảng
cổ điển. AutoML thử các thuật toán và thiết lập; bạn vẫn
quyết định liệu dữ liệu, mục tiêu và đánh giá có phù hợp hay không.

Có thể hoàn tất khâu chuẩn bị cục bộ mà không cần tài khoản Azure. Việc huấn luyện và
triển khai tùy chọn sử dụng tài nguyên trả phí và cần được cho phép rõ ràng.
Việc tạo dữ liệu, huấn luyện có giới hạn, kiểm tra kết quả và đăng ký mô hình đã
được kiểm tra đầy đủ trên trình duyệt. Tính năng phục vụ tùy chọn đã vượt qua các kiểm tra SDK và HTTPS,
nhưng bảng Test của trình duyệt báo lỗi mạng. Bản ghi triển khai và
xác thực bên dưới giải thích giới hạn này. Nhãn giao diện có thể khác; hãy dùng các
hướng dẫn chính thức được liên kết và ghi lại điểm khác biệt thay vì đoán khi thực hiện
thao tác trả phí.

[Bài kiểm tra trước buổi học](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Mục tiêu học tập

Bạn sẽ mô tả một bài toán phân loại, kiểm tra một tài sản dữ liệu có phiên bản,
cấu hình một lượt tìm kiếm AutoML nhỏ và diễn giải kết quả xác thực. Những
kỹ năng này có thể áp dụng cho quy trình SDK Python v2 trong bài 19 trên cùng nền tảng.

Bạn cũng sẽ học cách tách biệt việc huấn luyện với suy luận tùy chọn và lưu lại
bản ghi dọn dẹp. Một thao tác giao diện thành công không chứng minh mô hình
an toàn hoặc hữu ích cho nhóm đối tượng dự kiến.

## Nền tảng khái niệm

Một **thử nghiệm** nhóm các công việc huấn luyện có liên quan. Một **công việc** là một lượt chạy cụ thể,
còn các **công việc con** là những lần thử nghiệm các mô hình khác nhau. Một **tài
sản dữ liệu** đặt tên cho tập dữ liệu và phiên bản để bạn có thể truy dấu đầu vào sau này.

Ví dụ của chúng ta sử dụng bộ dữ liệu lịch sử Heart Failure Clinical Records.
`DEATH_EVENT` là tử vong trong thời gian theo dõi ở những bệnh nhân đã bị suy tim
—không phải đau tim hay khởi phát suy tim. Đây chỉ là bài tập học tập, không phải
dịch vụ dự đoán y tế. Thời gian theo dõi không đồng nhất, nhóm bệnh nhân nhỏ, và
bài tập phân loại nhị phân không thay thế cho phân tích sống còn
hoặc xác thực lâm sàng.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Tìm hiểu và chuẩn bị dữ liệu

Trước tiên, hãy xác định những gì sẽ có sẵn tại thời điểm đưa ra dự đoán. Trong bài
tập này, chúng ta dùng các phép đo ban đầu và loại trừ thời lượng theo dõi `time`.
Việc đưa vào một phép đo chỉ được biết đến về sau được gọi là **rò rỉ dữ liệu tại thời điểm
dự đoán**: điều này có thể khiến kết quả xác thực trông tốt hơn mà không giúp ích cho dự đoán thực tế.

Tệp CSV gốc có 13 cột sau. Giữ các cột nhị phân dạng số ở dạng 0/1;
và 1; không tùy tiện chuyển chúng thành chuỗi hoặc giá trị Boolean JSON giữa
khâu huấn luyện và suy luận.

| Cột | Ý nghĩa / đơn vị |
| --- | --- |
| `age` | Tuổi tính bằng năm |
| `anaemia` | Suy giảm hồng cầu hoặc hemoglobin, mã hóa 0/1 |
| `creatinine_phosphokinase` | Mức enzyme CPK, mcg/L theo mô tả nguồn |
| `diabetes` | Chỉ báo bệnh tiểu đường, 0/1 |
| `ejection_fraction` | Tỷ lệ máu được tim bơm ra trong mỗi lần co bóp |
| `high_blood_pressure` | Chỉ báo tăng huyết áp, 0/1 |
| `platelets` | Tiểu cầu, kiloplatelet/mL theo mô tả nguồn |
| `serum_creatinine` | Creatinine huyết thanh, mg/dL |
| `serum_sodium` | Natri huyết thanh, mEq/L |
| `sex` | Mã hóa giới tính nhị phân của nguồn; không suy diễn thành một định nghĩa giới toàn diện |
| `smoking` | Chỉ báo hút thuốc, 0/1 |
| `time` | Thời gian theo dõi tính bằng ngày; loại khỏi các biến dự đoán ban đầu |
| `DEATH_EVENT` | Tử vong trong thời gian theo dõi, 0/1; mục tiêu, không bao giờ là đặc trưng đầu vào |

Sử dụng [bộ dữ liệu UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([tệp ZIP tải xuống](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Bản [sao lưu trên Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
chỉ là nguồn thay thế nếu CSV khớp với mã checksum bên dưới.
Giữ nguyên thông tin ghi công theo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
và trích dẫn nguồn: Chicco và Jurman (2020), *Học máy có thể dự đoán
khả năng sống còn của bệnh nhân suy tim chỉ từ creatinine huyết thanh và phân suất tống
máu*. Nhóm bệnh nhân lâm sàng ban đầu được mô tả trong tài liệu
bộ dữ liệu được liên kết. Tiêu đề bài báo không phải là sự chứng thực lâm sàng.

Nguồn đã kiểm tra có **299 hàng, 203 nhãn mục tiêu bằng 0 và 96 nhãn bằng 1**. Mã SHA-256 của tệp CSV
là:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Làm theo [hướng dẫn chuẩn bị cục bộ trong bài 19](../19-Azure/README.md#acquire-and-prepare-the-data)
để có đúng phần chia gồm 239 hàng huấn luyện và/60 hàng kiểm tra. Chạy trình trợ giúp cục bộ nhỏ đó
là bước chuẩn bị tùy chọn cho bài học ít mã này, không phải huấn luyện bằng Azure SDK.
Giảng viên có thể cung cấp các thư mục đã chuẩn bị và tệp kê khai cho học viên
muốn dùng hoàn toàn giao diện người dùng. Đừng âm thầm thay bằng một
bộ dữ liệu chưa được xác minh.

Chỉ tải lên thư mục `artifacts/train` mà thôi. Thư mục chứa `records.csv`, cùng với 11
biến dự đoán ban đầu và `DEATH_EVENT`, và một tệp `MLTable` . `MLTable` là một
tệp văn bản nhỏ chứa hướng dẫn đọc: tệp này nêu tên CSV, dấu phân cách,
mã hóa, tiêu đề và kiểu số nguyên của `DEATH_EVENT`. Văn bản CSV không chứa
kiểu cột. Nếu không chuyển đổi rõ ràng sang số nguyên, Studio có thể suy ra nhãn thập phân
và từ chối chúng cho tác vụ phân loại, ngay cả khi mọi giá trị đều là 0 hoặc 1.
Quy trình **Table (mltable)** của Studio yêu cầu tệp này nằm cùng dữ liệu;
chỉ tải CSV lên là chưa đủ.

Kiểm tra để bảo đảm thư mục này chỉ chứa hai tệp đó và `time` đã được
xóa khỏi CSV. Giữ `artifacts/test/records.csv` và `request.json` cục bộ
để đánh giá cuối cùng. Có 19 trường hợp dương tính trong tập kiểm tra. Đừng tải lên toàn bộ thư mục
artifacts, vì như vậy sẽ trộn lẫn các hàng huấn luyện và kiểm tra.

## 2. Cấu hình thử nghiệm nhỏ trong Studio

Trước khi vào Studio, hãy thống nhất về workspace hiện có, gói đăng ký/tài nguyên
group, khu vực, quyền đã được quản trị viên phê duyệt, hạn mức CPU, ngân sách
và người phụ trách dọn dẹp. Đừng tạo workspace hoặc yêu cầu vai trò Owner rộng
chỉ để vượt qua lỗi quyền. Gói đăng ký hoặc khoản tín dụng không
đảm bảo thử nghiệm này miễn phí.

Chỉ đăng nhập vào [Azure Machine Learning Studio](https://ml.azure.com) sau khi có
phê duyệt. Hướng dẫn chính thức [dành cho quy trình không mã](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
mô tả các màn hình tạo công việc nhưng sử dụng **một bộ dữ liệu khác**. Một số ví dụ triển khai trên
trang đó vẫn mô tả ACI/với xác thực bị tắt
khi phục vụ; **đừng dùng các thiết lập đó ở đây**. Việc triển khai tùy chọn của chúng ta tuân theo
hướng dẫn endpoint MLflow được quản lý hiện hành.

Dùng trình duyệt đầy đủ để đăng nhập tương tác và hoàn tất mọi yêu cầu Windows Hello,
khóa bảo mật hoặc xác thực đa yếu tố tại đó. Kiểm tra **Hồ sơ** và **Chuyển
thư mục** để bảo đảm trình duyệt dùng đúng tài khoản, thư mục và gói đăng ký đã được phê duyệt.
Xác thực Azure CLI là riêng biệt: phiên CLI hoạt động tốt không xác nhận
Studio đang sử dụng tài khoản nào.

1. Chọn workspace đã được phê duyệt. Đi tới **Tác giả → ML tự động → Mới
   công việc ML tự động**. Trình hướng dẫn đã kiểm tra nhóm các thiết lập dưới **Phương thức
   huấn luyện**, **Thiết lập cơ bản**, **Loại tác vụ và dữ liệu**, **Thiết lập tác vụ**,
   **Tính toán** và **Xem lại**. Chọn huấn luyện tự động nếu được hỏi về phương thức.
2. Trong phần **Thiết lập cơ bản**, đặt tên thử nghiệm, chẳng hạn `heart-failure-education`
   và đặt cho công việc một tên duy nhất để ghi lại.
3. Trong phần **Loại tác vụ và dữ liệu**, hãy chọn **Phân loại**. Với tài sản mới,
   chọn **Tạo** và đặt tên là `heart-failure-baseline-studio`. Nếu tên đó
   đã tồn tại, hãy để trình hướng dẫn công việc mở và mở danh sách **Dữ liệu**
   của workspace trong một thẻ trình duyệt khác. Chọn tài sản hiện có và chọn
   **Phiên bản mới** thay vì tạo một tên trùng lặp. Dù theo quy trình nào, hãy giữ
   **Table (mltable)** làm loại tài sản, sau đó chọn **Từ tệp cục bộ**.
4. Chọn datastore đã được phê duyệt, sau đó **Tải thư mục lên** và chỉ chọn
   `artifacts/train`. Tệp `MLTable` phải tham chiếu đến `./records.csv` với dấu phẩy làm
   dấu phân cách, mã hóa UTF-8, tiêu đề ở hàng đầu tiên và chuyển đổi sang số nguyên cho
   `DEATH_EVENT`; trình trợ giúp chuẩn bị sẽ ghi các thiết lập này. Xác nhận cả hai
   tệp tải lên hoàn tất, và
   **Ghi đè nếu đã tồn tại** được tắt. Quy trình này dùng `MLTable`
   hướng dẫn đọc thay vì một màn hình định dạng CSV riêng.
5. Xem lại và tạo tài sản. Tài sản mới bắt đầu ở phiên bản `1`; một lần sửa
   sẽ tạo phiên bản mới. Ghi lại loại, ID và phiên bản. Quay lại trình hướng dẫn
   công việc, **Làm mới** danh sách dữ liệu rồi chọn lại tài sản một cách rõ ràng:
   chỉ làm mới có thể vẫn giữ lựa chọn trước đó. Đừng ghi đè các tệp
   đang làm nền tảng cho phiên bản trước. Tên riêng biệt giúp tránh nhầm với MLTable của bài 19.
   `heart-failure-baseline-train:1` Kiểm tra tệp nguồn có 239 hàng
   và 12 cột số, gồm cả hai lớp mục tiêu và không có `time`, rồi kiểm tra
   các cột Studio đọc được trước khi huấn luyện.
6. Chọn `DEATH_EVENT` làm mục tiêu và kiểm tra Studio báo kiểu số nguyên,
   không phải **Số thập phân**. Chọn **AUCWeighted** làm chỉ số chính
   (Cách viết trong SDK: `AUC_weighted`). Chọn **Xác thực chéo k-fold** và đặt
   **Số lần xác thực chéo** thành **3**. Thay đổi lựa chọn dữ liệu có thể
   đặt lại trường này, vì vậy hãy kiểm tra lại trước khi gửi. Để **Dữ liệu kiểm tra** ở trạng thái
   **Không**; đừng dùng tệp kiểm tra được giữ riêng để chọn mô hình.
7. Mở **Xem cài đặt cấu hình bổ sung**. Bỏ chọn **Giải thích mô hình
   tốt nhất** và **Bật xếp chồng tổ hợp**. Tắt **Sử dụng tất cả
   mô hình được hỗ trợ**, rồi chọn **LogisticRegression** và **RandomForest** trong
   **Các mô hình được phép**. Để trống tùy chọn **Nhãn lớp dương** để
   tự động chọn. Đây là thiết lập mô hình, không phải trường đăng nhập: hãy đóng
   các gợi ý của trình quản lý mật khẩu và xóa mọi thông tin tài khoản được tự điền.
   Lưu các thiết lập này. Ghi lại danh sách chặn tương đương nếu giao diện
   cung cấp lựa chọn đó.
8. Mở rộng **Giới hạn**. Đặt **Số lần thử tối đa** thành **3**, **Số lần thử đồng thời tối đa**
   thành **1**, **Số nút tối đa** thành **1**, **Thời gian chờ thử nghiệm (phút)** thành **20**
   và **Thời gian chờ mỗi vòng lặp (phút)** thành **15**. Giao diện Studio đã kiểm tra
   từ chối thời gian chờ mỗi vòng lặp dưới 15 phút; đừng sao chép giới hạn năm phút trong ví dụ SDK
   vào trường này. Kiểm tra thông báo xác thực ngay trên giao diện
   trước khi tiếp tục.
9. Chọn một cụm máy tính **CPU đã được phê duyệt**, tối thiểu **0**, tối đa **1** một nút,
   với thời gian **120 giây** trước khi tự động thu nhỏ khi nhàn rỗi. Đừng dùng một phiên bản máy tính
   luôn chạy hoặc các giá trị mặc định serverless chưa được xem xét. Chỉ chọn SKU thực tế
   sau khi kiểm tra bộ nhớ, giá, khả năng cung cấp theo khu vực và hạn mức.
10. Xem lại toàn bộ thiết lập trước khi **Gửi công việc huấn luyện**. Nếu giao diện hiện tại không thể
    thể hiện các giới hạn, hãy dừng trước khi gửi và dùng cấu hình SDK v2 rõ ràng
    trong bài 19 thay vì chấp nhận các giá trị mặc định không giới hạn.

Giao diện Studio đã kiểm tra có nút bật/tắt stacking nhưng không có nút voting riêng.
Cả hai phương thức đều kết hợp các mô hình đã huấn luyện; chỉ tắt stacking không
chứng minh rằng voting đã bị tắt. Một công việc tổ hợp voting có thể bổ sung công việc sau
các lượt tìm kiếm. Cấu hình SDK trong bài 19 tắt rõ ràng cả hai phương thức và
dùng thời gian chờ năm phút cho mỗi lượt thử. Hãy chọn cấu hình phù hợp với
ngân sách đã được phê duyệt, thay vì xem hai cấu hình này là giống hệt nhau.

Theo dõi công việc và chi phí. Nếu đã đến giới hạn thời gian thực 30 phút mà lượt chạy vẫn chưa hoàn tất,
hãy hủy trong Studio, xác minh việc hủy rồi dọn dẹp. Thời gian chờ tìm kiếm không phải
giới hạn chi tiêu cứng: cấp phát tài nguyên, giải thích và các thao tác khác có thể làm tăng thời gian
và chi phí. Ngân sách nhỏ có thể kết thúc hợp lệ mà không tạo được mô hình thành công.

## 3. Kiểm tra kết quả, không chỉ bảng xếp hạng

Sau khi công việc cha đạt trạng thái **Hoàn tất**, hãy mở **Mô hình + công việc con** và kiểm tra
lượt thử được chọn trong **Chỉ số**. Ghi lại ID công việc cha và con, phiên bản dữ liệu
huấn luyện, phiên bản môi trường đã phân giải, chỉ số và phương pháp xác thực.
Xem xét ma trận nhầm lẫn và khả năng thu hồi theo từng lớp, cũng như AUC.

“Tốt nhất” nghĩa là tốt nhất trong số các lượt thử đã thực hiện theo chỉ số này—không phải tốt nhất có thể,
không thiên lệch hay hợp lệ về lâm sàng. Các giải thích đặc trưng mô tả hành vi của mô hình đã khớp,
không phải quan hệ nhân quả. Tạo phần giải thích là công việc tùy chọn,
được cấp ngân sách riêng.

Trong phần của công việc con đã chọn **Đầu ra + nhật ký**, hãy tìm thư mục mô hình MLflow
có chứa `MLmodel`, chữ ký của mô hình, `conda.yaml`, `python_env.yaml`,
`requirements.txt` và mô hình đã lưu. Đọc siêu dữ liệu thời gian chạy bên cạnh
tên đặc trưng; môi trường thời gian chạy huấn luyện khác với môi trường Python
cục bộ của bạn.

Mở thanh công cụ của công việc con **Thêm lệnh → Đăng ký mô hình**. Chọn đầu ra có tên
chứa thư mục đó, xác nhận loại **MLflow** và nhập tên cùng phiên bản
mô hình. Xem lại trước khi **Đăng ký**. Theo liên kết thành công và kiểm tra
loại, phiên bản và liên kết **Công việc tạo ra** của mô hình có khớp với công việc con đã chọn hay không.
Nếu thiếu các tạo phẩm, hãy điều tra công việc thay vì chọn một
pickle ngẫu nhiên. So sánh với
[hướng dẫn đăng ký chính thức](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Triển khai HTTPS tùy chọn và dọn dẹp

Bạn có thể hoàn thành bài học mà không cần để dịch vụ web tiếp tục chạy.
Việc triển khai là tùy chọn và có hạn mức/quyền/và kiểm soát ngân sách riêng.
Các phiên bản trực tuyến được quản lý có thể tính phí ngay cả khi không có yêu cầu nào được gửi đến.

Để thử suy luận, hãy dùng **Điểm cuối → Điểm cuối thời gian thực → Tạo** và chọn
mô hình MLflow đã đăng ký. Chọn **Tùy chọn khác** thay vì gửi ngay
bảng triển khai nhanh: mặc định được đánh dấu là ba phiên bản.
Trong **Điểm cuối**, hãy chọn tên duy nhất, **Được quản lý** điện toán và **Microsoft Entra
dựa trên mã thông báo (Azure AD)** xác thực (`aad_token`). Xác minh rằng
danh tính đang đăng nhập có quyền chấm điểm. Xem lại các thiết đặt triển khai và điện toán,
bao gồm chính xác một phiên bản phục vụ đã được phê duyệt, trước khi gửi bất kỳ yêu cầu nào.

Tính năng triển khai không cần mã của MLflow có thể tạo môi trường chấm điểm từ mô hình.
Hãy xem lại các phần phụ thuộc và nguồn gói đã được tổ chức phê duyệt trước khi
cho phép tạo bản dựng. Thay vào đó, Bài học 19 cung cấp một môi trường đã được Microsoft tuyển chọn và giải quyết
cùng bộ điều hợp chấm điểm tường minh, đồng thời xác minh các cấu phần
mô hình đã tải xuống.

Bước **Mã + môi trường** của trình hướng dẫn nâng cao có **Tùy chỉnh môi trường
và tập lệnh chấm điểm** chuyển đổi. Với đường dẫn tường minh đó, hãy chọn
[bộ điều hợp chấm điểm của bài học 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) và chính xác phiên bản môi trường đã được tuyển chọn
được ghi lại cho mô hình. Không thay thế bằng phiên bản mới nhất trong bộ chọn. Trong giao diện đã kiểm tra,
được liệt kê, nhưng `ai-ml-automl:65` thì có
lọc theo phiên bản đã giải quyết của mô hình `41` không trả về kết quả nào. Trang đăng ký
theo phiên bản và tài liệu tham khảo SDK vẫn có thể truy cập. Nếu trình hướng dẫn không cung cấp phiên bản bắt buộc
hoặc thiết đặt xác thực, hãy dừng lại trước khi
**Triển khai** và dùng cấu hình SDK tường minh của bài học 19 khi được phê duyệt; không
tắt xác thực hoặc tạo môi trường thay thế chưa được xem xét.

Ghi lại việc triển khai được tạo qua Studio hay SDK. Sau đó kiểm tra
môi trường phục vụ thực tế và chữ ký mô hình có khớp với yêu cầu 11 đặc trưng hay không.
Chờ cho đến khi trạng thái triển khai là **Thành công**; trong giao diện đã kiểm tra
không hiển thị **Kiểm tra** khi triển khai vẫn đang được tạo. Mở **Kiểm tra**,
chọn rõ ràng triển khai mong muốn và dán nội dung đã chuẩn bị `request.json`.
Ví dụ ngắn hơn này thể hiện cùng cấu trúc với một hàng:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Hàng phía trên là dữ liệu tổng hợp, chỉ nhằm minh họa cấu trúc. Không bao giờ đưa biến mục tiêu
hoặc thời lượng theo dõi vào yêu cầu. Phần `input_data` bao này khớp với dịch vụ MLflow không cần mã
và bộ điều hợp của bài học 19; các tập lệnh tùy chỉnh khác có thể yêu cầu định dạng khác. Hãy xác minh rằng
URI của điểm cuối bắt đầu bằng
HTTPS **và**, luôn bật xác minh TLS; tuyệt đối không
dán thông tin xác thực vào sổ tay đã lưu.

Chọn **Kiểm tra** và xem phản hồi thực tế. Nếu bảng hiển thị
**Lỗi mạng**, đừng coi thông báo đó là một dự đoán và cũng đừng thay đổi
xác thực, TLS hoặc các biện pháp bảo vệ của trình duyệt để làm nó biến mất. Ghi lại lỗi trình duyệt
riêng với mọi kiểm tra SDK HTTPS được phép. Trong quá trình/xác thực, yêu cầu một hàng từ tập kiểm tra dành riêng đã thành công qua
HTTPS có xác thực, nhưng cùng yêu cầu đó trong Studio lại hiển thị
Không thể kiểm tra mô hình: Lỗi mạng
**Mỗi hàng dự kiến có một nhãn lớp, không phải một**.

chuỗi. Giá trị 0 `[true, false]` có nghĩa là mô hình đã khớp chọn lớp “không ghi nhận trường hợp tử vong trong thời gian theo dõi”;
điều đó không chứng nhận rằng một người an toàn hoặc sẽ không bị đau tim. Hãy dùng
các nhãn thực tế trong tập dữ liệu giữ lại đúng một lần để báo cáo độ chính xác, độ nhạy và đường cơ sở lớp đa số.
Ghi lại độ bất định thay vì tinh chỉnh theo tập kiểm tra cuối cùng.
Sau khi kiểm tra—hoặc sau khi triển khai thất bại—chỉ xóa

điểm cuối và các triển khai **của bài tập này. Hủy các tác vụ chưa hoàn tất, xóa cụm huấn luyện chuyên dụng**
và dừng
xóa mọi phiên bản điện toán được tạo riêng. Xác minh rằng các/tên đó không còn tồn tại và không có nút nào đang chạy. Ghi lại biên nhận dọn dẹp. Dữ liệu đã tải lên,
tài sản mô hình, bộ lưu trữ, ảnh đăng ký và nhật ký vẫn có thể bị tính phí;
lưu trữ tài sản không đồng nghĩa với xóa dữ liệu của chúng. Chỉ xóa toàn bộ nhóm tài nguyên
khi đã xác nhận riêng rằng mọi tài nguyên đều thuộc bài tập này.
Thời gian lưu giữ xóa mềm của Azure ML có thể giữ chỗ tên không gian làm việc đã xóa; hãy dùng
tên mới cho bài tập dùng một lần tiếp theo thay vì khôi phục hoặc xóa vĩnh viễn
một không gian làm việc mà bạn chưa xác minh quyền sở hữu.
Kết hợp các phần

## Studio và SDK v2 thể hiện cùng các quyết định ML, ngay cả khi trình hướng dẫn tài sản dữ liệu

của chúng khác nhau. Lưu giữ hàm băm dữ liệu gốc, tệp kê khai phân tách đã chuẩn bị,
các ID tài sản chính xác,
phiên bản, tác vụ,/môi trường,/ID mô hình, đánh giá và thông tin dọn dẹp cùng nhau./Vào ngày 11 tháng 12 năm 2026, hướng dẫn thực hiện đầy đủ trên trình duyệt đã tải lên dữ liệu huấn luyện đã chuẩn bị,

tạo phiên bản tài sản có mục tiêu số nguyên đã được chỉnh sửa và gửi một tác vụ Studio có giới hạn.
Tác vụ hoàn tất trong khoảng 12 phút. Bảng xếp hạng có hai lần thử RandomForest
và một VotingEnsemble chiến thắng, với AUC có trọng số
theo xác thực chéo là
Các chỉ số của mô hình chiến thắng, tệp MLflow và siêu dữ liệu thời gian chạy **0.7644**. đã được kiểm tra trước khi đăng ký mô hình qua Studio.
Ma trận nhầm lẫn thô gộp ba phân vùng xác thực. Hàng là

nhãn thực tế và cột là nhãn dự đoán:
Lớp thực tế

| Dự đoán 0 | Dự đoán 1 | Với lớp 1, |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

độ nhạy **là tỷ lệ các trường hợp dương tính thực tế được phát hiện:** là
`38 / (39 + 38)`, hay **49.35%**. Điều đó cảnh báo hữu ích rằng không nên đánh giá
mô hình chỉ dựa trên AUC. Các số đếm này mô tả những hàng xác thực chéo trong dữ liệu huấn luyện,
không phải tập kiểm tra 60 hàng được giữ lại. Các tỷ lệ tính từ số đếm gộp cũng có thể
khác với giá trị trung bình các chỉ số theo từng phân vùng của Studio.

Trình hướng dẫn điểm cuối đã được kiểm tra riêng: có xác thực Entra và tập lệnh chấm điểm tùy chỉnh,
nhưng không liệt kê thời gian chạy đã tuyển chọn chính xác.
Phương án dự phòng SDK được phê duyệt đã triển khai mô hình đăng ký trong Studio bằng bộ điều hợp
của khóa học và thời gian chạy chính xác. Cả lời gọi SDK lẫn HTTPS có xác thực đều trả về
cùng 60 dự đoán cho tập dữ liệu giữ lại. Yêu cầu thiếu cột và số nguyên quá lớn
bị từ chối với HTTP 424 và trạng thái mô hình 400, không được tính là dự đoán.

Trên tập dữ liệu giữ lại chưa từng đụng đến đó, độ chính xác là **71.67%**, so với **68.33%**
đường cơ sở lớp đa số. Độ nhạy của lớp tử vong là **26.32%** (5 trên 19 trường hợp);
độ nhạy của lớp không tử vong là **92.68%** (38 trên 41). Đây là các hàng và
chỉ số khác với kết quả xác thực chéo ở trên. Chỉ thu thập nhãn lớp,
nên không tính AUC cho tập dữ liệu giữ lại.

Thẻ Kiểm tra gốc được xem xét sau khi triển khai. Một yêu cầu do người dùng khởi chạy
hiển thị **Không thể kiểm tra mô hình: Lỗi mạng**, vì vậy suy luận trên trình duyệt vẫn
chưa được xác minh dù các kiểm tra dịch vụ đã thành công. Đây không phải là khẳng định rằng
việc triển khai chỉ qua giao diện người dùng hoặc giao diện người dùng đầu cuối đã thành công. Xem bài học 19 để biết kết quả riêng
của mô hình được huấn luyện bằng SDK. Bạn vẫn cần xác minh hạn mức, quyền, khả năng tương thích
môi trường, việc triển khai, chi phí và dọn dẹp của chính mình; một lần
kiểm tra trước đó không phải là sự bảo đảm hay xác nhận lâm sàng.

## Thời gian thực hành

Hoàn thành [bài tập](assignment.md). Nếu không thể truy cập đám mây, hãy nộp
hợp đồng dữ liệu và kế hoạch cấu hình có chú thích, đồng thời ghi rõ các bước trực tiếp bị chặn;
đừng tạo ảnh chụp màn hình hoặc số liệu giả.

Để tìm hiểu thêm về ML cổ điển, xem chương trình học
[ML for Beginners về phân loại](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
của Microsoft. Chương trình này bổ sung kiến thức về đánh giá mà không thay đổi nền tảng của bài học.

Để tìm hiểu một chủ đề tùy chọn riêng biệt, hãy khám phá
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
của Microsoft. Các bài học về ứng dụng AI tạo sinh không thay thế thử nghiệm Azure ML
Studio về ML cổ điển này hoặc bổ sung yêu cầu cho bài tập.

## Hướng dẫn lời giải

So sánh cấu hình của bạn với bảng và thiết đặt tác vụ có giới hạn trong
[bài học 19](../19-Azure/README.md). Tài liệu tham khảo của bài học bao gồm kiểm tra yêu cầu cục bộ
và quy trình Azure có bảo vệ tùy chọn. Bản thân việc thuật toán chiến thắng hoặc
dự đoán khác đi không phải là lỗi.

Thay vào đó, hãy kiểm tra xem các đặc trưng/có chính xác không, tập kiểm tra có được giữ riêng không,
các chỉ số có hữu hạn không, dòng dõi có được ghi lại không và việc dọn dẹp đã được xác minh chưa. Nếu thiếu hạn mức
hoặc lần chạy huấn luyện không thành công, hãy ghi lại trung thực.

## Kiểm tra kiến thức

1. Vì sao cần loại phép đo theo dõi khỏi dự đoán đường cơ sở?
2. Vì sao AUC xác thực cao không chứng minh được tính hữu ích lâm sàng?

## Tóm tắt chương

Bạn đã liên kết các quyết định về tập dữ liệu với quy trình AutoML của Studio và học cách
phân biệt một thử nghiệm giáo dục nhỏ với một hệ thống vận hành. Trong
bài học tiếp theo, bạn sẽ thể hiện những quyết định tương tự bằng SDK v2 được hỗ trợ.

[Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Ôn tập và tự học

Các nguồn được xem xét ngày 11 tháng 12 năm 2026:

- [Cấu hình AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Điểm cuối MLflow được quản lý và định dạng đầu vào](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Xác thực điểm cuối trực tuyến](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Bộ dữ liệu UCI và ghi nhận nguồn](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Ảnh chụp màn hình cũ trong kho lưu trữ chỉ là minh họa lịch sử, không phải bằng chứng
về hành vi hiện tại của giao diện. Không có hàm ý rằng Azure Container Instances sắp ngừng hoạt động;
khóa học này hiện chọn các điểm cuối được quản lý có xác thực.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->