# Khoa học dữ liệu trên đám mây: Azure Machine Learning SDK v2

## Giới thiệu

Trong bài học 18, bạn đã dùng Azure Machine Learning Studio để mô tả một
thử nghiệm huấn luyện. Ở đây, bạn mô tả cùng một tác vụ phân loại dữ liệu dạng bảng cổ điển bằng
Python. Nền tảng vẫn là **Azure Machine Learning**, chứ không phải một dịch vụ AI
khác.

Bắt đầu cục bộ: bạn có thể xác thực dữ liệu và tạo các đối tượng SDK mà không cần đăng nhập
hay tốn tiền. Huấn luyện và triển khai tùy chọn là các bước riêng biệt, cần được
cho phép rõ ràng. **Các bước kiểm tra ngoại tuyến không chứng minh rằng một tác vụ hoặc điểm cuối trên đám mây
hoạt động.**

[Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Mục tiêu học tập

Bạn sẽ liên kết các giai đoạn thu thập, phân tích và bảo trì trong vòng đời với
các tài sản Azure ML được quản lý phiên bản. Một phiên bản là ảnh chụp nhanh có tên, giúp
xác định những đầu vào nào đã tạo ra kết quả.

Kết thúc bài học, bạn có thể chuẩn bị một phép chia tập dữ liệu tránh rò rỉ, mô tả một
tác vụ AutoML có giới hạn, truy vết dòng dõi của dữ liệu/tác vụ/môi trường/mô hình, và giải thích cách kiểm thử cũng như
xóa một điểm cuối được quản lý có xác thực tùy chọn.

## Nền tảng khái niệm

Biến mục tiêu `DEATH_EVENT` có nghĩa là **tử vong trong thời gian theo dõi ở những bệnh nhân bị suy
tim**. Điều này không có nghĩa là nhồi máu cơ tim hay khởi phát suy tim. Tập dữ liệu lịch sử
nhỏ này chỉ phục vụ giáo dục, không dùng để chẩn đoán, phân loại ưu tiên hay điều trị.
Thời gian theo dõi khác nhau và quần thể được tuyển chọn làm hạn chế khả năng khái quát hóa.

Chúng tôi loại `time` (thời lượng theo dõi) khỏi các biến dự đoán vì không biết giá trị này tại thời điểm
dự đoán cơ sở đề xuất. Việc loại bỏ nó không biến bài tập này
thành một mô hình lâm sàng đã được xác thực. Xem [bài học 18](../18-Low-Code/README.md) để biết
ý nghĩa các đặc trưng, nguồn gốc dữ liệu và các cài đặt Studio tương ứng.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Chuẩn bị môi trường cục bộ

Dùng môi trường Python của khóa học cho notebook. Cài đặt thêm
[hồ sơ đám mây](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) vào một môi trường biệt lập, không phải
môi trường chạy ứng dụng sản xuất. Python 3.10–3.13 đáp ứng các yêu cầu của
gói máy khách này; môi trường huấn luyện AutoML được quản lý từ xa
là một môi trường khác.

Các bản phát hành công khai ổn định được kiểm tra vào ngày **11 tháng 12 năm 2026** là
`azure-ai-ml==1.35.2` và `azure-identity==1.27.1`. “SDK v2” là thế hệ API;
phiên bản `1.x` của gói không **khiến nó trở thành** SDK v1. Không sử dụng đường dẫn
`azureml.core`/`azureml-sdk` đã ngừng hỗ trợ. Đừng sao chép các ví dụ `AutoMLConfig`,
`AciWebservice` hoặc `Model.deploy` của nó vào notebook này.

Từ `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Các kiểm thử này tạo và tuần tự hóa những thực thể SDK thực tế trong khi chặn kết nối mạng.
Chúng cũng từ chối dữ liệu đầu vào chấm điểm không hợp lệ. Chúng không xác thực, gửi
tác vụ hay xác minh quyền dịch vụ.

### Tải và chuẩn bị dữ liệu

Tải xuống [tệp ZIP UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
và giải nén `heart_failure_clinical_records_dataset.csv` vào `artifacts/source`.
Hoặc lấy cùng các byte đó từ [bản sao Kaggle của khóa học](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Không tải dữ liệu bệnh nhân cá nhân lên. Các byte nguồn đã được kiểm tra theo SHA-256 này:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Tập lệnh [chuẩn bị dữ liệu](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) kiểm tra tổng kiểm này, 13 cột nguồn,
các giá trị số hữu hạn, 299 hàng và số lượng mục tiêu (203 số 0, 96 số 1).
Cần điều tra bản tải xuống khác, không âm thầm chấp nhận nó là phiên bản 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Tập lệnh ghi ra 239 hàng huấn luyện và 60 hàng giữ lại để kiểm thử, một tệp `MLTable` bên cạnh mỗi CSV,
`request.json` và `data-manifest.json`. MLTable mô tả cách đọc một bảng.
Mỗi tệp chuyển đổi rõ ràng `DEATH_EVENT` thành số nguyên: văn bản CSV không
khai báo kiểu cột, và Studio từ chối các mục tiêu thập phân được suy luận cho
bài toán phân loại. Chỉ thị đọc này không ghi lại các giá trị CSV.
SDK chỉ tải thư mục lên khi bạn đăng ký dữ liệu một cách rõ ràng.

Phép chia dùng seed 42 trong từng lớp mục tiêu, với 19 trường hợp dương tính trong tập kiểm thử.
Không dùng tập kiểm thử đó để chọn mô hình. Các CSV đã chuẩn bị chứa 11 biến dự đoán cơ sở
cộng với mục tiêu; không tệp nào bao gồm `time`.

### Mở các notebook

Chạy [notebook có hướng dẫn](notebook.ipynb) từ thư mục bài học này. Notebook bắt đầu
chỉ với dữ liệu tổng hợp để kiểm thử định dạng yêu cầu, không mô phỏng bằng chứng lâm sàng.
Chạy [notebook tham chiếu](solution/notebook.ipynb) từ `solution`;
notebook này xác định rõ thư mục trợ giúp và các cấu phần tạo tác cha.

Tất cả các công tắc đám mây trong tài liệu tham chiếu mặc định ở trạng thái `False`. Hãy để chúng tắt cho đến khi đáp ứng
điều kiện bên dưới. Đừng dùng “Run all” sau khi bật các thao tác đám mây.

## 2. Cho phép một lượt chạy huấn luyện nhỏ

Dùng một không gian làm việc Azure ML hiện có đã được phê duyệt rõ ràng. Thống nhất đăng ký thuê bao,
nhóm tài nguyên, khu vực, quyền được quản trị viên phê duyệt, hạn mức CPU và
ngân sách trước khi đăng nhập. Notebook không tạo không gian làm việc hay
gán vai trò. Chỉ yêu cầu quản trị viên cấp các quyền cần thiết đối với dữ liệu không gian làm việc,/tác vụ
tính toán và (nếu cần) các thao tác với điểm cuối, không yêu cầu quyền Owner trên toàn bộ đăng ký thuê bao.

Sau khi được cấp quyền, xác thực bằng Azure CLI trên máy của bạn và chọn
đăng ký thuê bao đã được phê duyệt. Tài liệu tham chiếu dùng `AzureCliCredential` để
sử dụng lần đăng nhập có chủ đích đó thay vì thử các thông tin xác thực không liên quan. Đặt
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` và
`AZUREML_TRAINING_SKU` trong shell cục bộ. Đây là các mã định danh cấu hình,
không phải bí mật; tuyệt đối không đưa mã thông báo hay thông tin xác thực vào notebook.

SKU là lựa chọn có chủ đích sau khi kiểm tra tính khả dụng theo khu vực, bộ nhớ,
giá và hạn mức. Một kích thước CPU như `Standard_DS3_v2` chỉ là ví dụ, không phải lời
đảm bảo về năng lực hay giá cố định.

| Cài đặt | Mặc định của khóa học | Lý do |
| --- | --- | --- |
| Nút huấn luyện | Tối thiểu 0, tối đa 1 | Thu nhỏ tài nguyên tính toán huấn luyện khi không hoạt động. |
| Thu nhỏ khi nhàn rỗi | 120 giây | Tránh duy trì một nút tối thiểu luôn bật. |
| Mức đồng thời của lượt thử | 1 | Giới hạn số lượt huấn luyện đồng thời. |
| Thời gian chờ AutoML / thời gian chờ của lượt thử | 20 / 5 phút | Giới hạn phạm vi tìm kiếm; không đảm bảo tìm được mô hình hữu ích. |
| Lượt thử / các fold xác thực | 3 / 3 | Tìm kiếm quy mô nhỏ với xác thực chéo chỉ trên dữ liệu huấn luyện. |
| Tổ hợp / các tác vụ giải thích | Ban đầu tắt | Tránh công việc bổ sung ngoài thời gian chờ chính. |
| Phiên bản tính toán của notebook | Không bắt buộc | Điều phối cục bộ thay vì thuê thêm một máy ảo. |
| Triển khai trực tuyến | Tắt | Suy luận đã cấp phát tài nguyên có thể bị tính phí ngay cả khi nhàn rỗi. |

Thời gian chờ không phải giới hạn chi phí: hàng đợi,/cấp phát tài nguyên, lưu trữ và dọn dẹp có thể
kéo dài thời gian thực tế. Tài liệu tham chiếu còn hủy một tác vụ huấn luyện chưa hoàn tất
sau khoảng thời gian giám sát cục bộ 30 phút. Theo dõi Cost Management và
tác vụ trong Studio; ngắt kết nối notebook **không** hủy công việc từ xa.

## 3. Xây dựng, kiểm tra và truy vết tác vụ

Trình trợ giúp tạo tác vụ mà không gửi đến Azure. Hãy bắt đầu với một đối tượng nhỏ:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Tài liệu tham chiếu đăng ký thư mục đã chuẩn bị dưới dạng MLTable có phiên bản rõ ràng,
sau đó cung cấp ID tài sản trả về cho hàm này. Tài liệu dùng bài toán phân loại,
`AUC_weighted` và xác thực chéo ba fold. AUC đo thứ hạng qua các
ngưỡng; đây không phải xác suất cá nhân đã hiệu chỉnh hay sự chấp thuận lâm sàng.
Hãy kiểm tra cả độ thu hồi theo lớp, ma trận nhầm lẫn và các giới hạn của quần thể.

Sau khi tác vụ cha ở trạng thái **Completed** hãy dùng mục **Models + child jobs** trong Studio để kiểm tra
lượt thử được chọn. Ghi lại chính xác tên tác vụ con và một chỉ số chính hữu hạn
trong khoảng từ 0 đến 1. Đừng chọn bằng cách xem kết quả của tập kiểm thử giữ lại. Tài liệu
tham chiếu chủ ý yêu cầu bạn xem xét tác vụ con đó thay vì đưa vào một môi trường chạy
AutoML cục bộ/MLflow thứ hai.

Trong **Outputs + logs**, hãy xác minh thư mục `outputs/mlflow-model` chứa
`MLmodel`, chữ ký mô hình và `conda.yaml`của nó. Notebook đăng ký
thư mục đó, không phải tệp pickle phỏng đoán, bằng tên và phiên bản mô hình được chỉ định rõ ràng.
Sau đó, notebook tải mô hình đã đăng ký qua API tài sản mô hình và kiểm tra
chữ ký đặc trưng, vị trí tệp phụ thuộc và mã băm tệp mà không
giải tuần tự hóa mô hình. Cách này cũng tránh `jobs.download()`, vốn gọi nội bộ
thao tác truy xuất tác vụ con không được hỗ trợ đối với một số lượt chạy AutoML.
Notebook kiểm tra rằng tác vụ được chọn là tác vụ con đã hoàn tất, được liệt kê dưới tác vụ cha này.
Một số tác vụ con AutoML có thể được liệt kê qua SDK nhưng không thể truy xuất bằng
`jobs.get(child_name)`. Tài liệu tham chiếu dùng danh sách, không dùng thao tác
truy xuất không được hỗ trợ đó. Nếu danh sách không có môi trường, hãy sao chép phiên bản đã phân giải
của tác vụ được chọn **Environment** từ Studio vào `REVIEWED_ENVIRONMENT_ID`.
Đừng thay bằng một phiên bản phỏng đoán hay một `latest` nhãn.

Tài liệu tham chiếu tra cứu chính xác phiên bản môi trường đó trong registry hoặc
không gian làm việc hiện tại; ID đúng định dạng nhưng không tồn tại là chưa đủ.
Tài liệu ghi lại ID môi trường đã phân giải và nguồn gốc của nó cùng với dữ liệu,
tác vụ cha, tác vụ con và ID mô hình trong `lineage.json`. Lưu giữ định nghĩa môi trường,
mã huấn luyện được tạo và các tệp phụ thuộc của mô hình cùng với bằng chứng lần chạy
của bạn. Không khẳng định rằng tham chiếu môi trường đã được xem xét thủ công này
được suy ra tự động từ SDK.

Tài liệu tham chiếu từ chối ghi đè lên một `lineage.json`đã tồn tại. Trước khi bắt đầu
lượt chạy khác, hãy hoàn tất và xác minh việc dọn dẹp, rồi lưu biên nhận đó dưới ID lần chạy
tương ứng trong thư mục bằng chứng. Đừng bao giờ xóa biên nhận chưa hoàn tất chỉ để bỏ qua
kiểm tra này; đây là cách tìm tài nguyên sau một phiên notebook gặp lỗi.

AutoML chọn môi trường huấn luyện được quản lý; SDK được ghim phiên bản cục bộ không
ghim môi trường chạy từ xa đó. Đừng ghi đè bằng một ảnh “latest” tự nghĩ ra.
Để tái huấn luyện có khả năng tái lập nghiêm ngặt, hãy xem xét mã huấn luyện đã xuất
và môi trường đã phân giải trước khi xây dựng một tác vụ lệnh riêng.

## 4. Suy luận HTTPS được quản lý tùy chọn và dọn dẹp

Tài liệu tham chiếu kết hợp một `python_function` mô hình MLflow đã đăng ký với
[bộ chuyển đổi chấm điểm tường minh](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) và môi trường huấn luyện đã phân giải. Với ví dụ AutoML này, hãy dùng môi trường tương ứng do Microsoft tuyển chọn
và xác minh rằng môi trường hỗ trợ mô hình đã xuất cùng máy chủ suy luận.
Đừng tự nghĩ ra thẻ ảnh hay cài gói vào một
bản dựng container chưa được xem xét.
Đây là lộ trình chấm điểm tùy chỉnh được tài liệu hóa, không phải cách tự động

tạo môi trường không cần mã. Bộ chuyển đổi tải mô hình đã xác minh một lần, đọc tên đặc trưng
từ chữ ký mô hình, xác thực yêu cầu và trả về nhãn lớp dạng số.
Bộ chuyển đổi không cài đặt gói. Chỉ cung cấp môi trường huấn luyện không
chứng minh rằng container suy luận được tạo tự động sẽ khởi động.
Hãy kiểm tra

hạn mức dự phòng cho điểm cuối được quản lý [chứ không chỉ số lõi của một máy ảo. Với SKU chịu mức dự phòng phiên bản 20%,](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
một phiên bản cần hạn mức cho hai phiên bản sau khi làm tròn lên. Vì vậy,
DS3_v2 DS3_v2
cần tám lõi khả dụng trong nhóm để xác thực, không phải sáu. Hãy chọn
SKU được phê duyệt đáp ứng cả nhu cầu bộ nhớ khi chạy lẫn hạn mức thực tế;
đừng bỏ qua bước kiểm tra này hay cho rằng phiên bản nhỏ hơn lúc nào cũng hoạt động.

Trình trợ giúp kiểm tra lại mã băm của cấu phần tạo tác đã tải xuống trước khi triển khai. Kiểm tra
chữ ký mô hình trước khi gửi `input_data` JSON đã chuẩn bị. Một
tập lệnh chấm điểm được tạo ra có `Inputs` định dạng bao ngoài là một **hợp đồng** khác.

Khi đã được phê duyệt riêng hạn mức phục vụ/và ngân sách, hãy đặt `AZUREML_SERVING_SKU` và
bật triển khai. Điểm cuối được quản lý dùng xác thực Microsoft Entra
(`aad_token`), một phiên bản và HTTPS. Danh tính gọi cũng cần có quyền chấm điểm điểm cuối
phù hợp. Đừng tắt xác minh TLS hay in mã thông báo bearer. Notebook xác minh URI chấm điểm HTTPS, gọi
triển khai cụ thể và kiểm tra một kết quả 0
hoặc 1 cho mỗi đầu vào. Notebook không bao giờ đảm bảo/các nhãn cụ thể. Yêu cầu thiếu cột phải bị từ chối khi xác thực; Azure có thể
trả về HTTP 400
hoặc 422 trực tiếp, hoặc HTTP 424 cùng tiêu đề lỗi mô hình xác định/422. Lỗi xác thực không phải là kiểm thử đầu vào sai định dạng thành công.
400/Khi triển khai thất bại, trình trợ giúp cố gắng lưu nhật ký chẩn đoán cục bộ
trước khi dọn dẹp. Hãy giữ kín các nhật ký này. Lỗi khởi động container cần được
chẩn đoán ở thời gian chạy, không phải giảm mức xác thực hay mặc định rằng nguyên nhân là hạn mức.
Dùng nhãn của tập kiểm thử giữ lại một lần để báo cáo độ chính xác và độ thu hồi theo lớp,

bao gồm cả mức cơ sở của lớp chiếm đa số và kích thước nhỏ của tập kiểm thử. Việc liên tục
tinh chỉnh theo tập kiểm thử này sẽ biến nó thành một tập xác thực khác. Giải thích mô hình tùy chọn
phát sinh thêm công việc và giải thích mô hình đã khớp, không phải quan hệ nhân quả.
Chạy quy trình dọn dẹp đã được xác nhận rõ ràng của tài liệu tham chiếu kể cả sau khi gặp lỗi. Quy trình

chỉ xóa điểm cuối và cụm huấn luyện có tên duy nhất
và thẻ sở hữu của lần chạy này. Xóa điểm cuối cũng xóa các triển khai của nó. Xác nhận việc xóa
và kiểm tra trong Studio các tác vụ đang chạy, nút và mọi phiên bản tính toán được tạo riêng
khác. Tài sản mô hình,
tài sản dữ liệu, blob đã tải lên, ảnh registry và nhật ký có thể/vẫn còn và phát sinh phí. Lưu trữ tài sản không xóa các byte được lưu trữ
. Chỉ xóa toàn bộ nhóm tài nguyên thông qua quy trình dọn dẹp tài nguyên riêng
đã được phê duyệt—không thực hiện bằng notebook này.
Azure ML

tính năng xóa mềm không gian làm việc [có thể giữ lại siêu dữ liệu và dành riêng tên của không gian làm việc đã xóa trong 14 ngày. Xóa](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
nhóm tài nguyên không có nghĩa là tên được dùng lại ngay lập tức. Với một không gian làm việc dùng một lần
được cấp phép riêng, hãy xem xét thao tác xóa vĩnh viễn
trước khi **xóa** nhóm tài nguyên của nó; tuyệt đối không xóa hẳn một không gian làm việc
dùng chung hiện có để né tránh xung đột/tên.
.

## Kết hợp lại

Hiện bạn có hai loại bằng chứng riêng biệt: lược đồ cục bộ/các kiểm tra API và,
chỉ sau khi thực thi được cấp quyền, kết quả dịch vụ trực tiếp. Hãy ghi lại chúng riêng biệt.
Hãy lưu cùng nhau mã băm nguồn, mã băm của các phần dữ liệu được tạo, tài sản chính xác/môi trường/ID công việc,
chỉ số, chữ ký mô hình, hình dạng phản hồi và biên nhận dọn dẹp.

Vào ngày 11 tháng 12 năm 2026, các kiểm tra Azure ML cổ điển trong môi trường cô lập đã hoàn tất đăng ký dữ liệu,
cả ba lần thử AutoML có giới hạn, đăng ký mô hình và xác minh năm
tệp mô hình đã tải xuống. Bộ điều hợp chấm điểm tường minh được triển khai trên một DS2_v2
phiên bản có môi trường do Microsoft tuyển chọn đã được phân giải và trả về 60
dự đoán dạng số qua điểm cuối HTTPS được xác thực.

Độ chính xác trên tập dữ liệu giữ lại là **70%**, so với **68.3%** lớp chiếm đa số
mốc cơ sở. Khả năng thu hồi của lớp tử vong chỉ đạt **36.8%**; khả năng thu hồi của lớp không tử vong là
**85.4%**. AUC kiểm định chéo khi huấn luyện là **0.7738** một chỉ số khác
được tính trên các hàng khác. Những kết quả từ nhóm nhỏ này không phải là xác thực lâm sàng.

Lần kiểm tra yêu cầu sai định dạng đầu tiên cho thấy lỗi phân tích lỗi của SDK vì
bộ điều hợp trả về một chuỗi lỗi thay vì một đối tượng có mã và
thông báo. Sau khi sửa lỗi đó, một lần kiểm tra trực tiếp có giới hạn đã xác minh cả việc gọi SDK
lẫn HTTPS trực tiếp có xác thực. Cả hai đều trả về cùng 60 dự đoán
với đầu vào hợp lệ. Các yêu cầu thiếu cột và có số nguyên quá lớn đều trả về
HTTP 424 cùng trạng thái mô hình 400 và lỗi có cấu trúc `InvalidRequest` . Ở đây,
424 cho biết mô hình đã từ chối đầu vào; đây là các kiểm tra từ chối dự kiến,
không phải dự đoán thành công hay lỗi xác thực.

Lần kiểm tra tiếp theo sử dụng lại mô hình đã xác minh và môi trường được tạo sẵn chính xác mà không
huấn luyện lại; mã băm mã nguồn chấm điểm của nó khớp với bộ điều hợp đã công bố. Điểm cuối
và không gian làm việc chuyên dụng đã được xóa, đồng thời xác minh độc lập rằng nhóm tài nguyên không còn tồn tại. Các lỗi khởi động vùng chứa và hạn ngạch phục vụ trước đó
vẫn là các lỗi thực sự trong quá khứ, không phải các bài kiểm tra âm tính dự kiến.
Lần hướng dẫn toàn diện riêng biệt trên trình duyệt sau đó đã tạo tài sản huấn luyện có phiên bản,

hoàn tất một công việc có giới hạn được gửi qua Studio và kiểm tra các chỉ số,
ma trận nhầm lẫn, năm tệp MLflow và siêu dữ liệu thời gian chạy. Mô hình chiến thắng
VotingEnsemble được đăng ký qua Studio. AUC kiểm định chéo của mô hình là
0.7644; đừng nhầm lần chạy đó với mô hình được huấn luyện bằng SDK đã đánh giá ở trên.
**0.7644**; Xem
hướng dẫn từng bước ở bài 18 [để biết cấu hình giao diện người dùng và cách diễn giải.](../18-Low-Code/README.md#putting-it-together)
Trình hướng dẫn điểm cuối nâng cao hiển thị tùy chọn xác thực Entra và chấm điểm tùy chỉnh,

nhưng bộ chọn môi trường được tuyển chọn không liệt kê phiên bản đã phân giải của mô hình.
Trang đăng ký có phiên bản vẫn truy cập được. Một phương án dự phòng SDK được phê duyệt
đã triển khai chính xác môi trường đó và bộ điều hợp không thay đổi cùng với mô hình
được đăng ký qua Studio. Lệnh gọi SDK và HTTPS được xác thực một lần nữa trả về
60 dự đoán khớp nhau, và cả hai trường hợp đầu vào sai định dạng đều trả về HTTP 424 với
trạng thái mô hình 400 và
Đối với mô hình được huấn luyện bằng Studio này, độ chính xác trên tập dữ liệu giữ lại là `InvalidRequest`.

71.67% **71.67%** so với
cùng mức **68.33%** mốc cơ sở. Khả năng thu hồi của lớp tử vong là **26.32%** và của lớp không tử vong là
92.68%. **92.68%**. Độ chính xác cao hơn không có nghĩa là nhận diện lớp tử vong tốt hơn.
Các kết quả này thuộc về lần chạy VotingEnsemble riêng biệt,
không phải RandomForest được huấn luyện bằng SDK trước đó. Không tính AUC trên tập dữ liệu giữ lại từ
các nhãn lớp đã thu thập.

Tab **Kiểm tra** gốc trong Studio xuất hiện sau khi triển khai hoàn tất. Yêu cầu một hàng do người dùng
khởi chạy hiển thị thông báo **Không kiểm tra được mô hình: Lỗi mạng**,
dù chính yêu cầu đó đã thành công qua HTTPS được xác thực. Vì vậy, suy luận trên trình duyệt
chưa được xác minh; dịch vụ thành công không xóa bỏ lỗi giao diện người dùng.
Không được âm thầm chuyển đổi thời gian chạy, tắt xác thực hoặc làm suy yếu
các biện pháp bảo vệ của trình duyệt. Hãy lưu biên nhận dọn dẹp theo phạm vi cho mọi lần chạy;
chi phí thanh toán cuối cùng trên đám mây vẫn chưa được xác minh.

## Thời gian thực hành

Hoàn thành [bài tập](assignment.md). Nếu không có quyền truy cập Azure, hãy nộp các kiểm tra cục bộ
và đặc tả công việc đã được xem xét, đồng thời ghi rõ các bước trực tiếp bị chặn.
Đó là bằng chứng hữu ích, không phải tuyên bố rằng mô hình đã được triển khai.

So sánh phần giải thích của bạn về phân loại và đánh giá với các bài học
[phân loại trong ML for Beginners của Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Tài liệu bổ sung về học máy cổ điển này không thay thế nền tảng Azure ML.

Nếu sau này bạn muốn xây dựng ứng dụng AI tạo sinh,
[Generative AI for Beginners của Microsoft](https://github.com/microsoft/generative-ai-for-beginners)
là một lộ trình học tập riêng biệt, không bắt buộc. Các mô hình và quy trình ứng dụng trong đó
không thay thế cho thử nghiệm Azure ML SDK v2 về học máy cổ điển trong bài học này.

## Hướng dẫn lời giải

Sổ tay [tham khảo](solution/notebook.ipynb) phân tách các bước chuẩn bị, huấn luyện,
lựa chọn,/đăng ký, triển khai và dọn dẹp. Hãy đọc ô giải thích
trước khi bật từng giai đoạn. Trình trợ giúp được dùng chung với sổ tay hướng dẫn, vì vậy
lược đồ tải dữ liệu và cài đặt công việc an toàn của chúng không thể tự khác biệt với nhau.

Kết quả cục bộ dự kiến là 239/hàng huấn luyện và 60/hàng kiểm tra, không có các cột/theo dõi của biến mục tiêu
trong yêu cầu, và các kiểm tra ngoại tuyến đều đạt. Mô hình chiến thắng, chỉ số và nhãn dự đoán trực tiếp
phụ thuộc vào lần chạy; cần báo cáo các lỗi và hạn ngạch không khả dụng.

## Kiểm tra kiến thức

1. Vì sao việc loại trừ `time` giúp giảm rò rỉ tại thời điểm dự đoán mà không chứng minh được tính hợp lệ lâm sàng?
2. Những khoản chi phí nào có thể còn tồn tại sau khi cụm huấn luyện có mức tối thiểu bằng không chuyển sang trạng thái nhàn rỗi?

## Tóm tắt chương

Bạn đã kết nối một hợp đồng dữ liệu với quy trình AutoML có giới hạn và có phiên bản, đồng thời tìm hiểu
giới hạn của bằng chứng cục bộ. Tiếp theo, bài 20 sẽ tìm hiểu cách chất vấn bằng chứng
trong các ứng dụng thực tế.

[Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Nguồn và rà soát phiên bản

Đã rà soát ngày 11 tháng 12 năm 2026:

- [Lịch sử phát hành Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) và [Lịch sử phát hành Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): các phiên bản cố định của ứng dụng khách hiện đang ổn định ở trên; không dùng các mục chưa phát hành làm mục tiêu cài đặt.
- [Các bản phát hành PyYAML](https://github.com/yaml/pyyaml/releases): trình phân tích cú pháp được cố định phiên bản đọc siêu dữ liệu mô hình đã xuất với `safe_load`; cấu hình này không phải là tệp khóa đầy đủ cho các phụ thuộc bắc cầu.
- [Cấu hình AutoML bằng SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, phân loại và các giới hạn.
- [Ví dụ AutoML dạng bảng chính thức](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): các công việc con và cấu phần được tạo; tập dữ liệu của ví dụ này khác với tập dữ liệu của chúng ta.
- [Hướng dẫn điểm cuối được quản lý bằng MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): mô hình đã đăng ký, chấm điểm không cần mã và chấm điểm tùy chỉnh tường minh, cùng `input_data`.
- [Xác thực điểm cuối](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) và [quyền không gian làm việc](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Thông báo hỗ trợ SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): hỗ trợ đã kết thúc vào ngày 30 tháng 6 năm 2026; điều này không khẳng định rằng mọi công việc v1 hiện có đều đã ngừng chạy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->