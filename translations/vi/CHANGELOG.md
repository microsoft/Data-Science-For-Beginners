# Nhật ký thay đổi

Nhật ký này ghi lại những thay đổi dành cho người học trong chương trình tiếng Anh và
các bước kiểm tra dùng để duy trì chương trình. Hãy bắt đầu từ mục mới nhất nếu bạn
quay lại khóa học.

Để tìm lộ trình học qua các bài, hãy dùng [hướng dẫn học tập](study_guide.md).
Để biết các lệnh có thể chạy lại và giới hạn của từng bước kiểm tra, hãy xem
[VALIDATION.md](VALIDATION.md). Một mục chưa phát hành không có nghĩa là
các thay đổi đã được hợp nhất hoặc triển khai.

## Chưa phát hành

Các câu hỏi về khóa học và thiết lập hiện được gửi đến
[kênh Discord riêng](https://aka.ms/foundry/discord).
Các lỗi có thể tái hiện và yêu cầu tính năng vẫn được gửi qua GitHub Issues, còn các báo cáo
bảo mật vẫn được giữ riêng tư như mô tả trong `SECURITY.md`.

Các chỉnh sửa tiếp theo cho Studio và ghi chú xác thực này không được đưa vào
bản cập nhật đã hợp nhất bên dưới.

### Các cập nhật tiếp theo cho Studio

- **Bố cục PDF**: Đã thêm lề hai bên và giữ tiêu đề cùng với
  nội dung theo sau để khóa học xuất ra dễ đọc hơn.
- **Hướng dẫn đăng nhập Studio**: Đã bổ sung hướng dẫn đăng nhập bằng trình duyệt đầy đủ và kiểm tra
  để đảm bảo Studio sử dụng tài khoản được phê duyệt, thay vì giả định rằng nó dùng chung
  danh tính với CLI.
- **Bằng chứng xác thực phục vụ mô hình**: Một lần kiểm tra trực tiếp tiếp theo đã được hiệu chỉnh xác nhận các yêu cầu hợp lệ
  và sai định dạng qua cả SDK lẫn HTTPS có xác thực, đồng thời
  xác minh việc dọn dẹp trong phạm vi đã định. Bằng chứng từ giao diện Studio vẫn tách biệt với các
  kiểm tra phục vụ trực tiếp này và các kiểm tra hồi quy xử lý lỗi ngoại tuyến.
- **Tải dữ liệu lên Studio**: Đã sửa hướng dẫn chỉ dùng CSV cho trình hướng dẫn
  Table (mltable) hiện tại. Chỉ tải lên thư mục huấn luyện đã chuẩn bị chứa
  CSV và hướng dẫn đọc `MLTable` của nó; giữ dữ liệu kiểm định trên máy cục bộ.
- **Lược đồ biến mục tiêu phân loại**: Công cụ hỗ trợ chuẩn bị dữ liệu hiện chuyển đổi rõ ràng
  giá trị `DEATH_EVENT` thành số nguyên trong hướng dẫn MLTable. Studio
  đã từ chối các nhãn được suy luận là số thập phân dù giá trị của chúng là 0 và 1.
  Bản sửa giữ nguyên các byte của CSV và phần dữ liệu kiểm định đã tách; các tài nguyên hiện có
  cần một phiên bản mới thay vì ghi đè các tệp dữ liệu bên dưới. Studio đã xác nhận
  biến mục tiêu Integer đã sửa. Hướng dẫn thực hành cũng chọn lại các tài nguyên đã cập nhật
  và kiểm tra lại các tập xác thực sau khi thay đổi lựa chọn dữ liệu.
- **Giới hạn công việc Studio**: Đã ghi lại thời gian chờ tối thiểu 15 phút cho mỗi lần thử trên giao diện
  và tùy chọn điều khiển stacking riêng. Các lần thử năm phút của SDK và
  việc tắt rõ ràng cả hai phương pháp ensemble là một cấu hình khác;
  thời gian chờ tìm kiếm lẫn cụm có số nút tối thiểu bằng không đều không đảm bảo giới hạn chi tiêu.
- **Kiểm tra kết quả Studio**: Đã thay bằng chứng chỉ dựa trên việc điều hướng bằng
  một thí nghiệm hoàn chỉnh được gửi qua trình duyệt, phần diễn giải ma trận nhầm lẫn,
  kiểm tra môi trường chạy MLflow và đăng ký mô hình. Hướng dẫn triển khai
  nâng cao hiện phân biệt hỗ trợ chấm điểm tùy chỉnh bằng Entra/với tính sẵn có
  của một phiên bản môi trường được tuyển chọn chính xác; phiên bản không được liệt kê yêu cầu
  phương án dự phòng SDK rõ ràng, không phải môi trường chạy mới hơn chưa được kiểm tra.
- **Bằng chứng phục vụ mô hình trên Studio**: Đã xác minh mô hình được huấn luyện trên Studio qua SDK
  và HTTPS có xác thực bằng các yêu cầu hợp lệ và sai định dạng. Thay vào đó, bảng
  Test của trình duyệt hiển thị lỗi mạng; hướng dẫn thực hành ghi lại
  luồng giao diện chưa được giải quyết này mà không khẳng định các kiểm tra dịch vụ chứng minh khả năng
  suy luận trên trình duyệt hay đề xuất xác thực yếu hơn.

## 2026-12-11

Bản cập nhật tiếng Anh đã được hợp nhất trong
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Bản cập nhật giữ nguyên cấu trúc 20 bài học và lộ trình Azure Machine Learning cổ điển
đồng thời cập nhật ví dụ, phần giải thích và các bước xác thực.

Các bản dịch và phần dịch được tạo tự động không thuộc phạm vi của bản cập nhật này.
Các bài tập hiện có vẫn là bài tập: những TODO được cố ý để lại không được hoàn thành
chỉ để các bước kiểm tra tự động vượt qua.

### Đã thêm

- **Hướng dẫn học tập cho người mới bắt đầu**: Lộ trình mười tuần, các mốc kiểm tra bài học, ví dụ
  Python từ cơ bản đến nâng cao, phần giải thích thực hành và các khóa học Microsoft
  dành cho người mới bắt đầu tùy chọn để học tiếp.
- **Phạm vi xác thực rõ ràng**: Danh mục phân biệt các tài liệu tham khảo
  có thể chạy, thiết lập bài tập, bộ khởi đầu trống và các lộ trình R/đám mây riêng biệt.
  Việc chạy notebook sử dụng các kernel mới và ghi kết quả ra ngoài
  thư mục checkout.
- **Kiểm tra hồi quy**: Các bài kiểm thử bao gồm tập lệnh nhập môn, dữ liệu mẫu SQL cục bộ,
  thống kê, chuẩn bị dữ liệu pandas, tính toán R, biểu đồ, câu đố,
  các tuyến trình duyệt, hành vi đồ thị, phân phối PDF và các hợp đồng Azure SDK ngoại tuyến.
- **Cổng kiểm soát chất lượng Markdown và workflow**: Các bước kiểm tra chỉ dành cho tiếng Anh bao gồm
  cấu trúc tài liệu và tham chiếu cục bộ. Các bước kiểm tra PR cũng xác minh hợp đồng workflow,
  cú pháp workflow và việc dọn dẹp trình duyệt khi có lỗi.
- **Kiểm tra bằng công cụ bảng tính thực**: Các bản sao workbook dùng một lần được
  tính toán lại và biểu đồ của chúng được kết xuất trong cấu hình CI Linux; các trường hợp thay đổi đầu vào
  giúp phát hiện kết quả công thức và chuỗi dữ liệu biểu đồ chưa được cập nhật.
- **Xác thực NoSQL tùy chọn**: Một cấu hình Cosmos SDK và trình chạy riêng kiểm tra
  các lệnh import, truy vấn và trường hợp bị từ chối trong bài học. PR chỉ chạy các bước kiểm tra ngoại tuyến
  dữ liệu mẫu/và tính cách ly; kiểm thử trực tiếp yêu cầu một đích chuyên dụng
  được cấp phép và người chịu trách nhiệm dọn dẹp rõ ràng.
- **Cấu hình có thể tái hiện**: Các bước kiểm tra trên Linux và Windows bao gồm Python 3.12, 3.13
  và đúng phiên bản 3.13.5 làm chuẩn giảng dạy, cùng một bước kiểm tra riêng
  khả năng tương thích với pandas 3. Phiên bản chuẩn cũ được chỉ định chính xác không phải là khuyến nghị
  tránh các bản vá bảo mật hiện hành.

### Đã thay đổi

- **Các bài học Azure ML cổ điển**: Đã thay workflow SDK v1 lỗi thời bằng
  các client SDK v2, dữ liệu đầu vào có phiên bản, công việc AutoML có giới hạn và các hợp đồng
  endpoint có xác thực. Tiếp tục nêu rõ quyền truy cập đám mây, hạn ngạch, giới hạn thời gian chạy và
  việc dọn dẹp.
- **Hướng dẫn học tập**: Đã cập nhật hướng dẫn thiết lập, khắc phục sự cố và
  dành cho giáo viên, bao gồm việc không có Dev Container được lưu trong kho mã,
  hành vi phát triển câu đố hiện tại và nhu cầu kết nối mạng của Docsify.
- **Bối cảnh công cụ và dịch vụ**: Đã phân biệt các tài nguyên mang tính lịch sử và
  dịch vụ đã ngừng hoạt động với các lộ trình học được hỗ trợ. Tài liệu liên quan đến AI tạo sinh
  là phần học tiếp tùy chọn, không thay thế ML cổ điển.
- **Hướng dẫn cho người bảo trì**: Đã cập nhật `AGENTS.md` để mô tả các
  môi trường thực tế, phạm vi chỉ dành cho tiếng Anh, danh mục nguồn và trách nhiệm
  xác thực.

### Đã sửa

- **Phân tích và chuẩn bị**: Đã sửa các phần giải thích thống kê, ví dụ SQL,
  hành vi tổng hợp/và điền giá trị thiếu của pandas, cách xử lý lịch và
  các đường dẫn phụ thuộc vào thư mục khởi đầu của terminal. Phần điền bằng giá trị trung bình
  hiện giải thích chính xác giá trị trung bình theo từng cột và các cột thiếu toàn bộ dữ liệu.
- **Diễn giải dữ liệu**: Đã phân biệt số lượng loài với
  mật độ quần thể, nhóm Sắp bị đe dọa với các nhóm bị đe dọa, mối liên hệ với
  quan hệ nhân quả và cảm xúc trong văn bản với bằng chứng về trạng thái tinh thần của một người.
- **Trực quan hóa và câu đố**: Đã sửa các kết nối trong đồ thị tham chiếu,
  cách diễn giải biểu đồ và các đáp án tiếng Anh mơ hồ hoặc không chính xác, đồng thời
  giữ nguyên mã định danh câu đố và trạng thái khởi đầu có chủ ý.
- **Phân phối**: Đã thay cấu hình định tuyến Static Web Apps không còn được khuyến nghị,
  tạo lại đầu ra câu đố được theo dõi và tăng cường kiểm tra PDF/và liên kết.
- **Danh mục nguồn**: Đã loại trừ các thư mục `artifacts` được tạo tự động để đầu ra
  xác thực cục bộ không bị nhầm là nguồn chương trình học.
- **Hợp đồng phục vụ mô hình**: Đã thêm bộ chuyển đổi chấm điểm có xét đến chữ ký mô hình,
  phản hồi có cấu trúc cho yêu cầu không hợp lệ, xác minh siêu dữ liệu tạo phẩm mô hình
  và giới hạn thời gian chờ các thao tác Azure. Bằng chứng trực tiếp vẫn tách biệt với
  các kiểm tra hồi quy xử lý lỗi ngoại tuyến.

### Mức bảo mật cơ sở và hợp nhất

- **Điều kiện tiên quyết về bảo mật**: Công việc này bao gồm bản cập nhật bảo mật trước đó
  trong [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  bao gồm cả phần ghi đè `css-what` . Bản cập nhật đó là điều kiện tiên quyết, không phải bản sửa lỗi
  bảo mật mới do nhật ký thay đổi này đưa ra.
- **An toàn của phần phụ thuộc Markdown**: Đã giới hạn phần phụ thuộc toán học của trình xác thực vào
  KaTeX 0.18.2 đã được vá và thêm kiểm tra hồi quy cho các thiết lập
  tin cậy được kế thừa, mà không thay đổi cấu hình tương thích frontend hiện có.
- **Một PR cập nhật**: Các cải tiến bổ sung được chọn từ
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  đã được đưa vào #877. PR trùng lặp đã được đóng, còn nhánh và
  lịch sử của nó được giữ lại.
- **Giữ lại các bản sửa của người đóng góp**: Ý tưởng hữu ích của
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  do @kmsudhir đóng góp và
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  do @aman7052 đóng góp đã được đưa vào bản cập nhật hợp nhất, bao gồm
  phần giải thích giá trị trung bình theo cột. Các PR này đã được đóng vì được thay thế sau khi
  xem xét và xác nhận, đồng thời các nhánh của chúng được giữ lại.

### Giới hạn xác thực

- **Kiểm tra cục bộ và dịch vụ trực tiếp là hai việc khác nhau**: Một bản dựng thành công hoặc
  bài kiểm thử SDK ngoại tuyến đạt yêu cầu không chứng minh được quyền truy cập Azure, việc đăng ký mô hình,
  khả năng suy luận đã triển khai hay giao diện Studio hiện tại.
- **Hành vi của bảng tính và trình duyệt cần được kiểm tra bằng cách chạy**: Cấu trúc workbook
  không chứng minh việc tính toán lại, và một trang trình duyệt trống tải thành công không
  chứng minh các tuyến và tương tác của khóa học hoạt động.
- **Bằng chứng gắn với một phiên bản cụ thể**: Ghi lại chính xác các lệnh,
  phiên bản phần mềm, kết quả và các bước kiểm tra chưa được giải quyết cho commit đã kiểm thử. Hãy dùng
  bằng chứng hiện tại của PR thay vì coi một lần chạy thành công cũ là bằng chứng
  cho các chỉnh sửa sau đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->