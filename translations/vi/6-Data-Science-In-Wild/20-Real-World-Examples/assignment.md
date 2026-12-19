# Khám phá tập dữ liệu của Planetary Computer

## Hướng dẫn

Sử dụng [Catalog](https://planetarycomputer.microsoft.com/catalog) và
[Explorer](https://planetarycomputer.microsoft.com/explore) để tìm hiểu một
ví dụ nhỏ, có thể tái lập về tính bền vững. Không cần đăng ký Azure, tài khoản
ứng dụng hay Hub được quản lý cho hoạt động cốt lõi này.

1. Đọc [hướng dẫn Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   và phần mô tả của một bộ sưu tập, giấy phép, nhà cung cấp, đơn vị và độ phân giải.
2. Chọn [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   hoặc một bộ sưu tập khác có tài liệu mô tả. Với một ví dụ giới hạn, hãy dùng khu vực
   Seattle (kinh độ -122.4 đến -122.2; vĩ độ 47.5 đến 47.7) và tháng 7 năm 2023.
3. Kết xuất một cảnh đơn lẻ trước khi mở rộng truy vấn. Ghi lại bộ sưu tập/ID mục,
   hộp giới hạn, ngày tháng, các dải phổ được chọn/thang màu và ngày truy cập. Không
   tải xuống toàn bộ bộ sưu tập.
4. Đính kèm ảnh chụp màn hình và mô tả bằng văn bản về cùng bằng chứng hiển thị đó.
   Phân biệt quan sát của bạn với các giả thuyết cần thêm dữ liệu để kiểm chứng.

### Phương án thay thế dùng siêu dữ liệu công khai

Ví dụ Python dùng thư viện chuẩn sau đây đọc tối đa một trang có một
mục. Ví dụ này cần Internet nhưng không cần đăng nhập hay tài nguyên điện toán trả phí. Nó không tải xuống
các raster vệ tinh và cũng không chứng minh rằng Explorer đã kết xuất chúng.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Truy vấn này trả về `LC08_L2SP_046027_20230731_02_T1` trong lần rà soát ngày 11 tháng 12 năm 2026
Sắp xếp hoặc nội dung trong Catalog có thể thay đổi; hãy ghi lại mục thực tế bạn
nhận được thay vì buộc dùng ID đó. Phạm vi của một cảnh có thể vượt ra ngoài
hộp giới hạn được yêu cầu. Siêu dữ liệu mô tả một quan sát, chứ không phải
kết luận về môi trường.

Mở liên kết xem trước HTTPS được trả về để xem riêng cảnh đó mà không tải xuống
các dải raster có độ phân giải đầy đủ. Tệp PNG 1,24 MB trong ví dụ đã được tải về và
kiểm tra trực quan trong lần rà soát: hình cho thấy nước, khu vực đô thị hóa, thảm thực vật,
núi và những đám mây sáng rải rác/tuyết. Những quan sát đó không chứng minh sự thay đổi
trong sử dụng đất hay xu hướng khí hậu. Ghi lại các dải phổ đỏ/lục/lam được chọn và
thiết lập màu trong liên kết trả về; việc xác nhận trực tiếp trên Explorer vẫn là một
bước kiểm tra riêng.

### Phương án dự phòng ngoại tuyến

Nếu dịch vụ, trình duyệt hoặc mạng không khả dụng, hãy dùng hình minh họa Explorer
lịch sử được cung cấp kèm theo này. Ghi nhãn hình là **hình minh họa lịch sử, không phải kết quả truy vấn mới**.
Chỉ mô tả những gì nhìn thấy; đánh dấu bộ sưu tập,/ngày tháng/và chi tiết dải phổ là chưa rõ
và giải thích những gì bạn cần xác minh. Bạn có thể trả lời cùng năm
câu hỏi, nhưng không được khẳng định có phép đo môi trường mới hoặc xác nhận giao diện hiện tại.
hợp lệ.

![Giao diện Planetary Computer Explorer trong hình minh họa lịch sử dùng cho phần đánh giá ngoại tuyến](../../../../translated_images/vi/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Nhiệm vụ của bạn

Trả lời cả năm câu hỏi:

1. Tập dữ liệu có những đặc điểm, đơn vị và phạm vi không gian/và thời gian nào?
2. Hình ảnh trực quan hỗ trợ những nhận định nào, và điều gì vẫn chỉ là giả thuyết?
3. Những quan sát đó có thể đóng góp như thế nào cho một câu hỏi về tính bền vững?
4. Những hạn chế nào phát sinh từ độ phân giải, mây, cách lấy mẫu, khoảng thời gian hoặc cách kết xuất?
5. Hình ảnh trực quan thay thế nào sẽ hữu ích, và cần thêm dữ liệu gì?

## Phần mở rộng tùy chọn

Sử dụng sổ tay mẫu có tài liệu hướng dẫn của bộ sưu tập trên **máy cục bộ của bạn** để
khám phá một tập con nhỏ và tạo hình ảnh trực quan thay thế. Trước tiên, hãy đọc các yêu cầu về
thành phần phụ thuộc, dung lượng tải xuống và giấy phép. URL tài sản đã ký
có thể hết hạn; hãy dùng quy trình ký của Planetary Computer được tài liệu hướng dẫn thay vì
công bố token. Không bắt buộc xử lý trên đám mây và bài tập này không cho phép
thực hiện việc đó.

## Thang đánh giá

| Xuất sắc | Đạt yêu cầu | Cần cải thiện |
| --- | --- | --- |
| Trả lời cả năm câu hỏi; ghi lại truy vấn có thể tái lập/và lựa chọn kết xuất, hoặc ghi rõ đây là phương án dự phòng ngoại tuyến; trích dẫn giấy phép/và nhà cung cấp; phân biệt quan sát, độ không chắc chắn và giả thuyết về tính bền vững; cung cấp phần mô tả thay thế bằng văn bản. | Trả lời cả năm câu hỏi, có nguồn và nêu một số hạn chế, nhưng phần tái lập hoặc diễn giải cần chi tiết hơn. | Bỏ sót câu hỏi hoặc ghi nguồn, trình bày hình ảnh lịch sử như bằng chứng mới, hoặc đưa ra kết luận không được hình ảnh trực quan hỗ trợ. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->