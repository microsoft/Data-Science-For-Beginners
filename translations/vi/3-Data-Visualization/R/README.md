# Trực quan hóa với R

Các phương án R bằng tiếng Anh bao gồm các bài học 09–12 với cùng bộ dữ liệu được đóng gói như lộ trình Python. Bài học 13 sử dụng [dự án mạng JavaScript dùng chung](../13-meaningful-visualizations/README.md), chứ không phải một ứng dụng R riêng.

Trước khi bắt đầu, hãy chuẩn bị một bản cài đặt R hiện được hỗ trợ cùng với **ggplot2 4.0 trở lên** và **dplyr 1.1 trở lên** theo quy trình gói của máy nhân bản CRAN được tổ chức của bạn phê duyệt/; các ví dụ phân tích không bao giờ cài đặt gói hoặc tải dữ liệu xuống. Bạn không cần tidyverse, lubridate, colorspace, webr hay waffle cho các ví dụ này.

## Chạy một bài học

Đặt thư mục làm việc của R thành thư mục chứa README của bài học đó (ví dụ `3-Data-Visualization/R/09-visualization-quantities`). Chạy các khối mã của bài học `r` theo thứ tự trong một phiên R mới. Các đường dẫn dữ liệu như `../../../data/birds.csv` được tính tương đối so với thư mục đó. Hình minh họa hiện có chỉ mang tính lịch sử; mã xác định các nhãn, phép tổng hợp và ngữ nghĩa biểu đồ hiện tại.

Có thể kiểm tra các gói cần thiết mà không cần cài đặt gì:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Xác thực các ví dụ tiếng Anh

Từ thư mục gốc của kho lưu trữ, khi Python và `Rscript` có trong PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Trình chạy chỉ trích xuất các khối R trong bốn README bài học tiếng Anh, thực thi từng chuỗi trong một tiến trình **mới** `Rscript --vanilla` , in các đối tượng ggplot ra PDF và kiểm tra tổng dữ liệu cùng phép tổng hợp. Trình chạy không bao giờ thực thi các khối cài đặt shell hoặc nội dung đã bản địa hóa. Các tập lệnh, PDF và nhật ký được ghi vào thư mục bị bỏ qua/; không ghi đè sổ tay nguồn hay hình minh họa. `3-Data-Visualization/artifacts/r`; không ghi đè sổ tay nguồn hay hình minh họa.

Thiếu môi trường chạy R hoặc gói cần thiết là một **cổng xác thực thất bại**, chứ không phải đạt. Hãy chạy lệnh này trên máy có R để kiểm tra các thay đổi của bạn; các bài kiểm thử sổ tay Python hoặc JavaScript không xác thực R. Xem [biên bản xác thực](../../VALIDATION.md) của kho lưu trữ để phân biệt giữa khả năng chạy cục bộ và các lượt chạy CI R đã hoàn tất.

## Thực hành và kết quả mong đợi

- [09: Số lượng](09-visualization-quantities/README.md): 443 bản ghi loài chim; tổng số lượng theo danh mục bằng 443. Giữ nguyên các quan sát sải cánh đáng ngờ trong nguồn.
- [10: Phân phối](10-visualization-distributions/README.md): 193 bản ghi loài trong tập con 1–60 g; các khoảng chia dùng chung và nhãn số lượng trung thực.
- [11: Tỷ lệ](11-visualization-proportions/README.md): 8.124 quan sát nấm; 4.208 nấm ăn được và 3.916 nấm độc. Biểu đồ waffle 1.000 ô sử dụng cách làm tròn tường minh.
- [12: Mối quan hệ](12-visualization-relationships/README.md): 626 quan sát mật ong theo bang/và năm; tổng số cùng năng suất có trọng số theo đàn ong khác với giá trung bình của bang không có trọng số.
- [13: Trực quan hóa có ý nghĩa](13-meaningful-vizualizations/README.md): bài tập đồ thị dùng chung và bài tập được giao.

Bài tập vẫn là phần việc của người học. Hoạt động Excel là bài tập xem xét biểu đồ thủ công; chạy các bước kiểm tra này không hoàn thành bài tập đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->