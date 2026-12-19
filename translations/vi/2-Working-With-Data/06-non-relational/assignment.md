# Lợi nhuận Soda

## Hướng dẫn

Bảng tính [Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) thiếu một số phép tính. Trước tiên, hãy mở một bản sao riêng trong Excel hoặc LibreOffice Calc. Cả hai đều hỗ trợ phép trừ cơ bản và `AVERAGE` nhưng định dạng có thể khác nhau. Hãy tắt macro; bài tập này không cần dùng đến macro.

Nhiệm vụ của bạn là:

1. Tính lợi nhuận gộp của các năm tài chính '15, '16, '17 và '18
    - Gross Profit = Net Operating revenues - Cost of goods sold
1. Tính trung bình của tất cả lợi nhuận gộp. Hãy thử dùng một hàm để tính.
    - Trung bình = Tổng lợi nhuận gộp chia cho số năm tài chính (10)
    - Tài liệu về hàm [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Ghi nhận nguồn dữ liệu: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Thang đánh giá

Xuất sắc | Đạt yêu cầu | Cần cải thiện
--- | --- | -- |
Cả bốn khoản lợi nhuận còn thiếu đều dùng công thức, giá trị trung bình mười năm tham chiếu đến mười khoản lợi nhuận dạng số và một kết quả được kiểm tra độc lập | Lợi nhuận và giá trị trung bình chính xác, nhưng thiếu công thức hoặc bước kiểm tra độc lập | Thiếu năm, phép trừ không chính xác hoặc tính trung bình trên phạm vi sai |

## Phương pháp tham khảo

Đối với mỗi cột năm tài chính, hãy nhập `=<revenue cell>-<cost cell>` vào hàng Gross Profit tương ứng, sau đó điền ngang qua bốn năm còn thiếu. Dùng `=AVERAGE(<ten gross-profit cells>)` cho phần tổng hợp và kiểm tra để đảm bảo phạm vi chứa mười giá trị số, không phải nhãn hoặc ô trống. Chọn một ô đã điền để xác minh rằng các tham chiếu trỏ đến **cùng một năm**. `SUM` của mười khoản lợi nhuận đó, chia cho 10, phải khớp với `AVERAGE`.

Trong sổ làm việc đi kèm, hãy nhập `=I4-I5` vào `I6` rồi điền đến `L6`Lợi nhuận dự kiến (triệu USD) là **26,812**, **25,398**, **22,155**, và **20,086**. Trong `C8`, `=AVERAGE(C6:L6)` cho kết quả **25.061,2 triệu USD**. Hãy kiểm tra `=SUM(C6:L6)/10` một cách độc lập. Các giá trị này mô tả giai đoạn FY 2009–2018, không phản ánh tình hình tài chính hiện tại của công ty.

Lưu một sổ làm việc đã hoàn thành riêng và nộp bốn khoản lợi nhuận, giá trị trung bình mười năm, các tham chiếu công thức cùng ảnh chụp màn hình hoặc bản xuất văn bản có thể truy cập. Mở thành công vùng chứa ZIP không xác nhận rằng các công thức đã được tính toán lại.

Để người bảo trì có thể kiểm tra lặp lại, hãy chạy `python 2-Working-With-Data/tests/validate_spreadsheets.py` từ thư mục gốc của kho lưu trữ bằng LibreOffice Calc và Poppler (`pdftotext` cùng với `pdftoppm`) đã cài đặt. Công cụ này hoàn tất và tính toán lại các bản sao dùng một lần, thay đổi một giá trị doanh thu để kiểm tra rằng các kết quả phụ thuộc được cập nhật, đồng thời xác minh riêng ví dụ biểu đồ của bài học 16. Báo cáo và sản phẩm được kết xuất sẽ nằm trong `2-Working-With-Data/tests/artifacts/spreadsheets-*`Kiểm tra Calc ở chế độ không giao diện này không khẳng định khả năng tương thích với giao diện Excel hoặc tự điền vào sổ làm việc gốc của người học.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->