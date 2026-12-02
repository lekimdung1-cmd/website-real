# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

delegated: HTML/CSS tĩnh, mỗi trang một file `.html`, dùng chung một file CSS và một file JS nhỏ, không framework, không bước build. Lý do: duyệt giao diện được ngay, không phụ thuộc máy chủ, và chuyển thành theme WordPress sau này chỉ là tách header/footer và thay nội dung tĩnh bằng vòng lặp. Các file `.html` trong `site/` được sinh từ `tools/build.py` (Python 3 thuần) để header, footer và form đồng nhất; thứ triển khai vẫn là file tĩnh. Site hiện tại (dienmayreal.com.vn) chạy WordPress + Flatsome + WooCommerce; việc có chuyển bản mới thành theme WordPress hay không là quyết định còn mở.

## Users

Ba nhóm, ngang nhau, không nhóm nào được ưu tiên:

- Chủ đầu tư nhà máy, khu công nghiệp (kể cả doanh nghiệp FDI) cần nhà thầu cơ điện cho nhà xưởng, kho.
- Chủ đầu tư công trình dân dụng: khách sạn, chung cư, bệnh viện, trung tâm thương mại.
- Tổng thầu xây dựng đang tìm thầu phụ MEPF cho gói thầu.

Tình huống chung: đang chọn hoặc sơ tuyển nhà thầu cho một dự án cụ thể, cần biết công ty làm được hệ nào, đã làm công trình nào, và liên hệ ai.

## Product Purpose

Website giới thiệu Công ty Cơ Điện REAL (thương hiệu Real M&E) như một nhà thầu thi công cơ điện MEPF. Không phải site bán hàng: không danh mục sản phẩm, không giá, không giỏ hàng, không khuyến mãi, không chính sách bán hàng. Thành công là khách hiểu năng lực và gửi yêu cầu tư vấn cho dự án của họ.

## Positioning

Trọn gói một đầu mối: một nhà thầu nhận cả bốn hệ M, E, P, F và đi hết vòng đời hệ thống, từ thi công tới bảo trì, bảo hành, nâng cấp và mở rộng.

## Capabilities and Constraints

Phạm vi dịch vụ đã xác nhận:

- M (Cơ): điều hòa không khí, thông gió, hút khói, kho lạnh, kho đông.
- E (Điện).
- P (Cấp thoát nước).
- F (PCCC).
- Dịch vụ sau thi công cho cả bốn mảng: bảo trì, bảo hành, nâng cấp, mở rộng.

Cấu trúc menu bắt buộc (menu của site hiện tại, bỏ nhánh Sản phẩm):

- Trang chủ
- Real M&E: Về Real M&E, Lĩnh vực hoạt động, Chính sách hoạt động
- Giải pháp: Giải pháp MEPF dân dụng, Giải pháp MEPF công nghiệp, Tin tức trong ngành, Video thi công
- Công trình tiêu biểu
- Tin tức
- Tư vấn

Ràng buộc: không có bất kỳ liên kết bán hàng nào trên toàn site.

Chưa quyết định:

- Tên pháp nhân hiển thị (site hiện tại ghi "Công ty TNHH Điện Máy REAL").
- Có bản tiếng Anh hay không.
- Có chuyển thành theme WordPress hay không, và máy chủ triển khai.
- Chi tiết từng hạng mục trong mảng E và F.

## Brand Commitments

- Tên: Công ty Cơ Điện REAL; tên menu "Real M&E".
- Chưa có logo, màu, font chuẩn nào được cung cấp. Nhận diện làm mới hoàn toàn, không giữ logo hay màu của site cũ; chỗ logo để trống có nhãn chờ file thật.
- Hướng thị giác hiện hành, người dùng chọn lại ngày 11/11/2026 để site sang trọng hơn: nền tối kính mờ xen nền sáng; chữ tiêu đề không chân, mảnh; icon khối 3D nét; minh họa vẽ bằng code thay ảnh; hiệu ứng: chữ trượt lên, cuộn mượt quán tính, parallax nhiều lớp, ghim khối cuộn ngang, tuyến vẽ theo cuộn, rê chuột trên hình; mức chuyển động 3/5; làm lại bố cục cả site; site tham khảo newtecons.vn. Hướng này thay cho lựa chọn trước đó:
- Hướng thị giác người dùng chọn (11/11/2026): chuẩn ngành, làm chỉn chu. Quy ước của site nhà thầu cơ điện là cam kết, không phá cách.
- Site mốc người dùng nêu: codienreal.com. Chưa xem được (site chặn công cụ đọc tự động); chờ người dùng gửi ảnh chụp màn hình.
- Điều làm bản thiết kế bị coi là sai: trông như mẫu web xây dựng đại trà.
- Hành động chính trên toàn site: gửi form yêu cầu tư vấn.

## Evidence on Hand

Chưa có tư liệu thật nào được cung cấp cho bản mới. Người dùng chọn "dựng khung trước": mọi chỗ cần nội dung thật đều để trống có nhãn, điền sau.

Đã lấy từ site cũ (11/11/2026) và đưa vào bản mới: tên, địa điểm, phạm vi và số liệu kỹ thuật của 5 công trình; tầm nhìn, sứ mệnh, triết lý, cam kết; 4 nguyên tắc hoạt động; địa chỉ, điện thoại, email, mã số thuế. Hạng mục chi tiết của hệ E, P, F và 3 bài kỹ thuật là nội dung do Claude soạn, chờ công ty duyệt.

Yêu cầu nội dung của người dùng (11/11/2026): mỗi trang cuộn được ít nhất 4 màn hình, không trùng lặp nội dung ở bất kỳ đâu; tham khảo cấu trúc từ tdicons.vn/tong-thau-co-dien và hai trang giới thiệu, dịch vụ của doannhat.com (chỉ mượn cấu trúc, không dùng chữ hay số liệu của họ). Nội dung do Claude soạn và cần duyệt: hạng mục E, P, F; phần diễn giải chính sách; 7 bài kỹ thuật; 5 bản tin viết lại từ hồ sơ công trình; hỏi đáp và quy trình.

Ảnh công trình: phiên làm việc không tải được ảnh từ site cũ, nên các ô ảnh đang trỏ thẳng tới đường dẫn ảnh trên dienmayreal.com.vn và hiện ô chờ khi ảnh không tải được. Cần chép ảnh gốc vào `site/assets/img/`.

Ngoại lệ đã được người dùng cho phép: ảnh công trình trong mục Công trình tiêu biểu của site cũ (dienmayreal.com.vn) được dùng tạm cho ảnh đầu trang chủ, nếu đủ nét. Chưa tải về, chưa kiểm tra độ phân giải.

Dải số liệu và dãy logo khách hàng trên trang chủ: giữ khối, từng ô để trống có nhãn ghi rõ cần số gì.

Không được bịa: số năm kinh nghiệm, số công trình, tên khách hàng, tên công trình, chứng chỉ, số liệu, lời chứng thực, ảnh công trình, địa chỉ, số điện thoại, email.

## Product Principles

1. Một đầu mối cho cả vòng đời: thi công, bảo trì, bảo hành, nâng cấp, mở rộng luôn đi cùng nhau.
2. Nhà thầu, không phải cửa hàng: không yếu tố bán lẻ nào xuất hiện.
3. Ba nhóm khách ngang nhau: mỗi nhóm tự tìm được đường của mình, không nhóm nào bị đẩy xuống.
4. Chỉ nói điều có thật: thiếu tư liệu thì để trống có nhãn.
5. Giữ khung điều hướng quen thuộc của site cũ, trừ nhánh Sản phẩm.
