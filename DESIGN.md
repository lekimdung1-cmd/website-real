---
name: Cơ Điện REAL (Real M&E)
description: Website nhà thầu cơ điện MEPF, nền tối kính mờ xen nền sáng, chữ không chân mảnh
colors:
  bg: "#0B0D16"
  footer: "#07080F"
  ink: "#0D0F1A"
  paper: "#F4F5F9"
  white: "#FFFFFF"
  on-dark: "#EEF0FA"
  on-dark-mute: "#A9AEC8"
  mute: "#565B73"
  accent: "#8C9BFF"
  accent-ink: "#3F49C8"
  error: "#B3261E"
  error-on-dark: "#FFB4AB"
  field-border: "#8C91A8"
  sys-m: "#4C9BFF"
  sys-e: "#FFC24B"
  sys-p: "#3DDC97"
  sys-f: "#FF6B5E"
typography:
  display:
    fontFamily: "Be Vietnam Pro, system-ui, sans-serif"
    fontSize: "clamp(2.4rem, 4.5vw, 4.3rem)"
    fontWeight: 200
    lineHeight: 1.1
    letterSpacing: "-0.028em"
  headline:
    fontFamily: "Be Vietnam Pro, system-ui, sans-serif"
    fontSize: "clamp(2rem, 3.9vw, 3.4rem)"
    fontWeight: 200
    lineHeight: 1.1
    letterSpacing: "-0.028em"
  title:
    fontFamily: "Be Vietnam Pro, system-ui, sans-serif"
    fontSize: "clamp(1.2rem, 1.6vw, 1.4rem)"
    fontWeight: 500
    lineHeight: 1.3
  body:
    fontFamily: "Be Vietnam Pro, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.7
  label:
    fontFamily: "Be Vietnam Pro, system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 500
    lineHeight: 1.4
rounded:
  sm: "12px"
  md: "20px"
  pill: "999px"
spacing:
  gutter: "clamp(20px, 4vw, 48px)"
  section: "clamp(80px, 10vw, 144px)"
  wrap: "1240px"
components:
  button-primary:
    backgroundColor: "{colors.on-dark}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 28px"
    height: "54px"
  button-primary-light:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    rounded: "{rounded.pill}"
    height: "54px"
  card-glass:
    rounded: "{rounded.md}"
    padding: "clamp(24px, 2.6vw, 36px)"
  input:
    textColor: "{colors.on-dark}"
    rounded: "{rounded.sm}"
    padding: "12px 16px"
    height: "52px"
---

# Design System: Cơ Điện REAL (Real M&E)

## Overview

**Creative North Star: "Tòa nhà cắt lớp sau tấm kính"**

Hướng này do chủ dự án chọn ngày 11/11/2026: nền tối kính mờ xen nền sáng, chữ không chân mảnh, icon khối 3D nét, minh họa vẽ bằng code. Nó thay cho hướng "chuẩn ngành" của bản trước.

Dải tối là nơi có ánh sáng màu của bốn hệ M, E, P, F hắt lên từ phía sau, và các tấm kính mờ đặt trên đó. Dải sáng dùng thẻ trắng viền mảnh, bóng rất nhẹ. Hình ảnh trên site là bản vẽ khối đẳng trục dựng bằng code, không có ảnh chụp cho tới khi công ty cung cấp.

**Key Characteristics:**
- Tiêu đề nét 200, một cụm từ khóa nét 500.
- Kính mờ chỉ trên nền tối; trên nền sáng là thẻ trắng.
- Bốn màu hệ là ánh sáng và nét vẽ, không tô mảng.
- Góc bo 20px, nút dạng viên thuốc.

## Colors

Đen xanh sâu, trắng ngả lạnh, một màu nhấn tím lam, bốn màu hệ.

### Primary
- **Đen xanh sâu** (#0B0D16): nền dải tối, màn hình đầu, đầu trang con, dải form.
- **Tím lam** (#8C9BFF): trạng thái và tiến trình trên nền tối: nút đã sáng của vòng đời, thanh trượt công trình, viền focus. Trên nền sáng dùng bản đậm #3F49C8.

### Secondary
- **M xanh dương** (#4C9BFF), **E vàng** (#FFC24B), **P xanh lá** (#3DDC97), **F đỏ san hô** (#FF6B5E): nét trong minh họa, chấm mã hệ, quầng sáng sau kính, dải bốn màu dưới đầu trang con.

### Neutral
- **Giấy lạnh** (#F4F5F9) và **trắng**: nền dải sáng. **Mực** (#0D0F1A): chữ trên nền sáng.
- **Chữ sáng** (#EEF0FA) và **chữ phụ sáng** (#A9AEC8) trên nền tối; **chữ phụ** (#565B73) trên nền sáng.

### Named Rules
**Quy tắc kính có lý do.** Kính mờ chỉ đặt ở nơi có thứ gì đó phía sau để làm mờ: thanh menu, thẻ trên dải tối. Không phủ kính lên nền phẳng.

**Quy tắc nút trắng.** Nút chính trên nền tối là viên trắng chữ đen. Màu nhấn không dùng làm nền nút.

## Typography

**Display và Body:** Be Vietnam Pro, các nét 200, 300, 400, 500, 600, tự lưu trong site.

**Character:** Một họ chữ duy nhất, độ sang đến từ chênh lệch nét: tiêu đề rất mảnh và lớn, chữ đọc đều đặn.

### Hierarchy
- **Display** (200, clamp(2.4rem, 4.5vw, 4.3rem), 1.1): H1 trang chủ. Đầu trang con dùng clamp(2.7rem, 6.2vw, 5.6rem).
- **Headline** (200, clamp(2rem, 3.9vw, 3.4rem), 1.1): H2. Từ khóa trong tiêu đề nét 500.
- **Title** (500, clamp(1.2rem, 1.6vw, 1.4rem)): H3. Tên thẻ lớn dùng nét 300 cỡ 1.5 đến 1.9rem.
- **Body** (400, 1.0625rem, 1.7), đoạn dẫn nét 300.
- **Số liệu lớn** (200, clamp(2.6rem, 5.2vw, 4.6rem), chữ số đều cột).

### Named Rules
**Quy tắc không chữ hoa.** Không viết hoa toàn bộ tiêu đề; dấu tiếng Việt cần chỗ.

## Layout

Khung 1240px, lề clamp(20px, 4vw, 48px), dải cách nhau clamp(80px, 10vw, 144px). Trang chủ: màn hình đầu hai cột 1.2/0.8, lưới bento 12 cột cho bốn hệ, ba thẻ cho ba nhóm khách, dải công trình ghim lại và trượt ngang. Dưới 900px mọi thứ về một cột, dải công trình thành cuộn ngang bằng tay.

## Elevation & Depth

Trên nền tối, chiều sâu đến từ kính mờ (blur 18px, viền sáng 1px, quầng màu phía sau). Trên nền sáng, thẻ trắng có bóng rất mềm.

### Shadow Vocabulary
- **Thẻ sáng** (`box-shadow: 0 30px 60px -40px rgba(13,15,26,.35)`).
- **Kính** (`inset 0 1px 0 rgba(255,255,255,.10)` cùng `backdrop-filter: blur(18px) saturate(150%)`).

## Shapes

Thẻ bo 20px, ô nhập bo 12px, nút và thanh menu dạng viên thuốc. Minh họa là khối hộp đẳng trục nét 1px, mặt trên sáng hơn hai mặt bên, đường ống là nét màu bo đầu.

## Components

### Buttons
- **Shape:** viên thuốc, cao 54px (bản nhỏ 44px).
- **Primary:** trắng chữ đen trên nền tối; đen chữ trắng trên nền sáng.
- **Hover / Focus:** nhấc lên 2px, mũi tên trượt 5px; viền focus 2px tím lam.

### Cards / Containers
- **Kính:** nền trắng 5,5%, viền sáng 16%, bo 20px; rê chuột thì nhấc lên và viền đổi sang màu hệ.
- **Thẻ sáng:** nền trắng 72%, viền mực 8%.

### Inputs / Fields
- Nền tối trong, viền sáng 30%, bo 12px, cao 52px; focus viền tím lam kèm quầng 3px; lỗi viền và chữ đỏ nhạt.

### Navigation
- Thanh menu nổi dạng viên thuốc, kính tối, cách mép trên 14px; ẩn khi cuộn xuống, hiện khi cuộn lên. Menu con là bảng kính bo 20px. Dưới 1140px thành bảng toàn màn hình.

### Minh họa và icon khối 3D
- Sinh từ `tools/build.py` bằng các hàm `box`, `ln`, `svg`. Icon 72px, bảy mẫu: M, E, P, F, nhà máy, mặt bằng, tháp tầng.

### Chuyển động
- Cuộn mượt bằng Lenis; chữ trượt lên theo dòng; các tầng của tòa nhà trôi lệch tốc độ; dải công trình ghim và trượt ngang; bốn tuyến và dải vòng đời vẽ theo cuộn; rê chuột lên thẻ công trình thì minh họa phóng nhẹ và hiện chú thích. Tất cả tắt khi người dùng bật giảm chuyển động.

## Do's and Don'ts

### Do:
- Giữ chữ phụ trên nền tối ở #A9AEC8 trở lên để đủ tương phản.
- Để ô trống có nhãn khi thiếu tư liệu.
- Kiểm độ dài trang và trùng lặp bằng `tools/check.py`.

### Don't:
- Không thêm giá, giỏ hàng, khuyến mãi.
- Không dùng chữ chuyển sắc, không thêm bóng phát sáng màu cho nút.
- Không phủ kính mờ lên nền sáng phẳng.
- Không bịa số liệu, tên khách hàng, chứng chỉ.
