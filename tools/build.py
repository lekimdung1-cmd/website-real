# file: tools/build.py
# Sinh 11 trang HTML tĩnh vào site/ từ một nguồn nội dung, để header, footer và form luôn đồng nhất.
# Chạy: python3 tools/build.py   (Python 3 thuần, không cần cài thêm gì)
import os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
OLD = 'https://dienmayreal.com.vn/wp-content/uploads/2025/11/'  # ảnh công trình trên site cũ, dùng tạm
PHONE, TEL, MAIL = '0789.75.7979', '0789757979', 'dienmayreal.hvac@gmail.com'
ADDR = 'Số 431 Xô Viết Nghệ Tĩnh, Phường Bình Thạnh, TP. Hồ Chí Minh'
MST = '0316137610'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
UPR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
CHEV = '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m2 4 4 4 4-4"/></svg>'

NAV = [
    ('Trang chủ', 'index.html', None),
    ('Real M&amp;E', None, [('Về Real M&amp;E', 've-real-me.html'), ('Lĩnh vực hoạt động', 'linh-vuc-hoat-dong.html'), ('Chính sách hoạt động', 'chinh-sach-hoat-dong.html')]),
    ('Giải pháp', None, [('Giải pháp MEPF dân dụng', 'giai-phap-mepf-dan-dung.html'), ('Giải pháp MEPF công nghiệp', 'giai-phap-mepf-cong-nghiep.html'), ('Tin tức trong ngành', 'tin-tuc-trong-nganh.html'), ('Video thi công', 'video-thi-cong.html')]),
    ('Công trình tiêu biểu', 'cong-trinh-tieu-bieu.html', None),
    ('Tin tức', 'tin-tuc.html', None),
    ('Tư vấn', 'tu-van.html', None),
]

SYS = [
    ('M', 'm', 'Cơ: điều hòa, thông gió, kho lạnh', 'Điều hòa không khí, thông gió và làm mát cho nhà xưởng, văn phòng, nhà hàng; kho lạnh, kho mát và kho đông cho chuỗi bảo quản.',
     ['Điều hòa trung tâm VRV/VRF, chiller', 'Thông gió và hút khói', 'Làm mát nhà xưởng bằng cooling pad, quạt công nghiệp', 'Kho lạnh, kho mát, kho đông', 'Ống gió và phụ kiện', 'Bảo trì, sửa chữa, thay thế thiết bị'], False),
    ('E', 'e', 'Điện', 'Cấp nguồn và phân phối điện cho công trình, đồng bộ với tải của các hệ cơ ngay từ bản vẽ phối hợp.',
     ['Điện động lực và chiếu sáng', 'Tủ phân phối, tủ điều khiển', 'Thang máng cáp và dây dẫn', 'Cấp nguồn cho thiết bị cơ', 'Điện nhẹ: mạng, camera, báo động', 'Tiếp địa và chống sét'], True),
    ('P', 'p', 'Cấp thoát nước', 'Cấp nước, thoát nước và bơm cho nhà xưởng, văn phòng và công trình thương mại.',
     ['Cấp nước sinh hoạt và sản xuất', 'Thoát nước thải, nước mưa', 'Bơm và trạm bơm tăng áp', 'Nước nóng trung tâm', 'Thiết bị vệ sinh', 'Đấu nối tới hệ xử lý nước thải'], True),
    ('F', 'f', 'Phòng cháy chữa cháy', 'Báo cháy, chữa cháy và hút khói, phối hợp với hệ thông gió và hệ điện của công trình.',
     ['Báo cháy tự động', 'Chữa cháy sprinkler và vách tường', 'Bơm chữa cháy, bể nước', 'Hút khói, tăng áp cầu thang', 'Phương tiện chữa cháy tại chỗ', 'Kiểm tra, bảo trì định kỳ'], True),
]
LIFE = [
    ('Thi công', 'Khảo sát, thiết kế, shop drawing, combine, cung cấp vật tư và lắp đặt hoàn thiện.'),
    ('Bảo trì', 'Kiểm tra, vệ sinh và hiệu chỉnh định kỳ theo lịch thỏa thuận với chủ đầu tư.'),
    ('Bảo hành', 'Xử lý sự cố trong thời hạn bảo hành ghi trong hợp đồng.'),
    ('Nâng cấp', 'Thay thiết bị cũ, tăng công suất, cải thiện hiệu suất vận hành.'),
    ('Mở rộng', 'Nối thêm hệ thống khi nhà xưởng hoặc mặt bằng tăng diện tích.'),
]
PROJ = [
    dict(id='alexandra-home', name='Văn phòng nhà máy Alexandra Home', c='m', where='Cụm công nghiệp Tân Tiến 2, Đồng Phú, Bình Phước',
         what='Thi công trọn gói điều hòa không khí và thông gió cho khối văn phòng của nhà máy nội thất gỗ: cung cấp vật tư, nhân lực, shop drawing, combine và lắp đặt hoàn thiện.',
         spec=[('476 kW', 'Tổng công suất lạnh'), ('56', 'Dàn lạnh'), ('4', 'Tổ máy VRF')],
         facts=[('Hệ thống', 'Điều hòa trung tâm VRF Midea, 4 tổ máy'), ('Công suất', '476 kW, khoảng 170 HP'), ('Dàn lạnh', '56 dàn: âm trần nối ống gió cho sảnh, phòng họp, phòng khách; cassette cho khu làm việc'), ('Phạm vi', 'Vật tư, nhân lực, shop drawing, combine, thi công trọn gói')],
         img=['image-4.png', 'image-1-3.png']),
    dict(id='nox-asean', name='Nhà máy NOX Asean Nhơn Trạch', c='m', where='KCN Nhơn Trạch 6, Nhơn Trạch, Đồng Nai',
         what='Làm mát ba chuyền sản xuất của nhà máy sàn vinyl bằng hệ cooling pad, ống gió và quạt công nghiệp cỡ lớn.',
         spec=[('100.000 m²', 'Diện tích nhà máy'), ('3', 'Chuyền được làm mát'), ('7,2 m', 'Sải cánh quạt big-fan')],
         facts=[('Hệ thống', 'Làm mát cooling pad cho 3 chuyền sản xuất'), ('Ống gió', 'Khoảng 450 m²'), ('Quạt', '2 quạt big-fan, sải cánh 7,2 m'), ('Phạm vi', 'Cung cấp vật tư, nhân lực và thi công')],
         img=['image.png', 'image-1-2.png']),
    dict(id='ogawa-long-an', name='Nhà máy Ogawa Long An', c='f', where='KCN Phú An Thạnh, Bến Lức, Long An',
         what='Thiết kế, cung cấp vật tư và thi công trọn gói hệ thống lạnh và hệ thống hút khói cho nhà máy và khối văn phòng.',
         spec=[], facts=[('Hệ thống', 'Hệ thống lạnh, hệ thống hút khói'), ('Thiết kế', 'Điều hòa và thông gió cho các nhà xưởng và khu văn phòng'), ('Phạm vi', 'Thiết kế, cung cấp vật tư, thi công trọn gói')],
         img=['2-Ogawa.jpg', '1-Ogawa.jpg']),
    dict(id='an-nam-food', name='Nhà máy thực phẩm An Nam Food', c='p', where='KCN Trà Nóc 2, Ô Môn, Cần Thơ',
         what='Thầu phụ cơ điện trong dự án thiết kế và thi công của tổng thầu Ánh Dương Building: thông gió, hút khói cho nhà máy và dây chuyền, kho lạnh, thay thiết bị kho mát.',
         spec=[('20.000 m²', 'Diện tích xây dựng')], facts=[('Tổng thầu', 'Công ty Cổ phần Xây dựng Ánh Dương'), ('Hệ thống', 'Thông gió, hút khói, kho lạnh; thay thế thiết bị kho mát'), ('Quy mô', '20.000 m² xây dựng: sản xuất, bảo quản, đóng gói, vận chuyển'), ('Phạm vi', 'Cung cấp vật tư, thiết bị, shop combine, thi công')],
         img=['image-2-6.png', 'image-3-5.png']),
    dict(id='kuaijiezhao-q3', name='Nhà hàng lẩu KuaiJieZhao Quận 3', c='e', where='40 Võ Văn Tần, Quận 3, TP. Hồ Chí Minh',
         what='Tư vấn thiết kế và thi công trọn gói điều hòa trung tâm và thông gió cho nhà hàng, kèm hợp đồng bảo trì định kỳ.',
         spec=[('160 kW', 'Công suất lạnh'), ('28', 'Dàn lạnh'), ('2 lần/năm', 'Bảo trì')],
         facts=[('Hệ thống', 'Điều hòa trung tâm GREE, 2 tổ máy, điều khiển trung tâm'), ('Công suất', '160 kW, khoảng 57 HP'), ('Dàn lạnh', '28 dàn âm trần nối ống gió'), ('Sau bàn giao', 'Bảo trì hệ thống 2 lần mỗi năm'), ('Phạm vi', 'Tư vấn thiết kế, vật tư, shop combine, thi công trọn gói')],
         img=['image-2-5.png', 'image-3-4.png']),
]
ARTS = [
    ('cooling-pad', 'Cooling pad và quạt big-fan: làm mát nhà xưởng không cần điều hòa',
     'Vì sao nhà xưởng lớn thường chọn làm mát bay hơi, và hệ này hợp với loại dây chuyền nào.',
     ['Nhà xưởng vài nghìn mét vuông, mái tôn, cửa mở liên tục thì điều hòa nén khí gần như không khả thi về chi phí điện. Giải pháp phổ biến là làm mát bay hơi: không khí ngoài trời được hút qua tấm cooling pad ướt, nước bay hơi lấy bớt nhiệt, rồi luồng khí mát đi theo ống gió tới từng vị trí làm việc.',
      'Hệ này hạ nhiệt tốt nhất khi trời nóng và khô. Vào mùa ẩm, mức giảm nhiệt thấp hơn, nên thiết kế cần tính theo điều kiện xấu nhất của địa phương chứ không theo ngày đẹp trời.',
      'Quạt trần công nghiệp cỡ lớn, thường gọi là big-fan, không làm lạnh không khí. Quạt tạo luồng gió chậm trên diện rộng, giúp người lao động thấy mát hơn và đẩy khí nóng ra khỏi vùng làm việc. Hai thiết bị thường đi cùng nhau: cooling pad cấp khí mát, big-fan phân phối đều.',
      'Điểm cần chốt sớm là đường thoát khí. Cấp bao nhiêu gió vào thì phải có lối cho bấy nhiêu gió ra, nếu không nhà xưởng sẽ bí và ẩm.']),
    ('vrf-van-phong-nha-may', 'VRF cho văn phòng nhà máy: khi nào nên chọn',
     'So sánh nhanh VRF với máy cục bộ và chiller cho khối văn phòng vài chục phòng.',
     ['VRF, còn gọi là VRV, là hệ điều hòa trung tâm dùng môi chất lạnh: một tổ máy ngoài trời nối với nhiều dàn lạnh trong nhà, mỗi phòng chỉnh nhiệt độ riêng. Máy nén biến tần chạy theo tải thực, nên tiết kiệm điện khi các phòng không dùng cùng lúc.',
      'Hệ này hợp với khối văn phòng có nhiều phòng nhỏ, giờ sử dụng lệch nhau, cần mặt tiền gọn vì chỉ có vài tổ máy đặt trên mái. Sảnh, phòng họp, phòng khách thường dùng dàn âm trần nối ống gió để giấu thiết bị; khu làm việc mở dùng cassette để dễ bảo trì.',
      'Máy cục bộ rẻ hơn lúc đầu nhưng mỗi phòng một dàn nóng, khó quản lý khi vượt quá vài chục phòng. Chiller hợp với tải rất lớn và chạy liên tục, đổi lại cần phòng máy, bơm và người vận hành.',
      'Với VRF, chiều dài ống gas và chênh cao giữa dàn nóng với dàn lạnh có giới hạn theo từng hãng. Vị trí đặt tổ máy vì thế phải được chốt cùng lúc với mặt bằng kiến trúc.']),
    ('shop-drawing-combine', 'Shop drawing và combine MEPF: vì sao phải làm trước khi thi công',
     'Bản vẽ phối hợp giúp phát hiện va chạm giữa các hệ khi còn trên giấy.',
     ['Bản vẽ thiết kế cho biết hệ thống cần gì. Shop drawing cho biết lắp như thế nào: cao độ từng đoạn ống, vị trí giá đỡ, kích thước thật của thiết bị sẽ mua, chi tiết xuyên sàn và xuyên tường.',
      'Combine là bước chồng shop drawing của các hệ lên nhau và lên kết cấu. Trần kỹ thuật là nơi ống gió, ống nước, ống chữa cháy và máng cáp tranh nhau từng centimet. Va chạm phát hiện trên bản vẽ chỉ tốn một buổi họp. Va chạm phát hiện ngoài công trường tốn vật tư, nhân công và tiến độ.',
      'Bản vẽ combine tốt còn chừa đủ khoảng trống để bảo trì: mở được nắp thăm, rút được phin lọc, thay được van mà không phải tháo hệ khác.',
      'Khi một nhà thầu làm cả bốn hệ, việc phối hợp diễn ra trong cùng một đội và cùng một bộ bản vẽ, không phải chờ nhiều bên gửi qua lại.']),
]
STATS = ['Năm hoạt động', 'Công trình đã thi công', 'Kỹ sư và kỹ thuật viên', 'Tỉnh thành đã thi công']


def attrs(i=None, r='up'):
    return f' data-r="{r}"' + (f' style="--i:{i}"' if i else '')


def header():
    li = []
    for label, href, sub in NAV:
        if sub:
            items = ''.join(f'<li><a href="{h}">{l}</a></li>' for l, h in sub)
            li.append(f'<li><button type="button" aria-expanded="false">{label}{CHEV}</button><ul class="sub">{items}</ul></li>')
        else:
            li.append(f'<li><a href="{href}">{label}</a></li>')
    return f'''<a class="skip" href="#main">Bỏ qua, tới nội dung</a>
<header class="hdr"><div class="wrap hdr__in glass">
  <a class="logo" href="index.html" aria-label="Cơ Điện REAL, về trang chủ"><span class="logo__slot" aria-hidden="true">LOGO</span><span class="logo__txt">REAL <b>M&amp;E</b></span></a>
  <div class="navbox" id="navbox">
    <nav aria-label="Chính"><ul class="nav">{''.join(li)}</ul></nav>
    <a class="btn btn--sm" href="tu-van.html#gui-yeu-cau">Gửi yêu cầu tư vấn{ARROW}</a>
  </div>
  <button class="burger" type="button" aria-label="Mở hoặc đóng menu" aria-expanded="false" aria-controls="navbox"><i></i></button>
</div></header>'''


def footer():
    col = lambda t, links: f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{h}">{l}</a></li>' for l, h in links) + '</ul></div>'
    return f'''<footer class="ftr"><div class="wrap">
  <div class="ftr__top">
    <div>
      <a class="logo" href="index.html" aria-label="Cơ Điện REAL, về trang chủ"><span class="logo__slot" aria-hidden="true">LOGO</span><span class="logo__txt">REAL <b>M&amp;E</b></span></a>
      <address>Cơ Điện REAL (Real M&amp;E)<br>{ADDR}<br>Điện thoại: <a href="tel:{TEL}">{PHONE}</a><br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Mã số thuế: {MST}</address>
    </div>
    {col('Real M&amp;E', NAV[1][2])}
    {col('Giải pháp', NAV[2][2])}
    {col('Liên kết', [('Công trình tiêu biểu', 'cong-trinh-tieu-bieu.html'), ('Tin tức', 'tin-tuc.html'), ('Tư vấn', 'tu-van.html'), ('Gửi yêu cầu tư vấn', 'tu-van.html#gui-yeu-cau')])}
  </div>
  <div class="ftr__bot"><p>© 2026 Cơ Điện REAL. Nhà thầu thi công cơ điện MEPF.</p><div class="codes" aria-hidden="true"><i class="c-m"></i><i class="c-e"></i><i class="c-p"></i><i class="c-f"></i></div></div>
</div></footer>'''


def rfq(title='Gửi yêu cầu tư vấn'):
    chips = ''.join(f'<label><input type="checkbox" name="sys" value="{k} · {n}"><span class="dot c-{c}"></span>{k} · {n.split(":")[0]}</label>' for k, c, n, *_ in SYS)
    return f'''<section class="sec dark g3" id="gui-yeu-cau"><div class="wrap rfq">
  <div class="rfq__side">
    <h2{attrs(r='wipe')}>{title}</h2>
    <p class="lead"{attrs(1)}>Cho chúng tôi biết loại công trình và hệ cần làm. Kỹ sư Real M&amp;E sẽ liên hệ lại để trao đổi phạm vi công việc và hẹn khảo sát.</p>
    <dl class="contact"{attrs(2)}>
      <div><dt>Điện thoại</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Địa chỉ</dt><dd>{ADDR}</dd></div>
    </dl>
  </div>
  <div{attrs(1)}>
    <form class="form glass js-rfq" novalidate>
      <h3>Thông tin công trình</h3>
      <p class="mute">Ô có dấu * là bắt buộc.</p>
      <div class="fgrid">
        <div class="f f--full"><label for="f-kind">Loại công trình</label>
          <select id="f-kind" name="kind"><option>Nhà máy, khu công nghiệp</option><option>Công trình dân dụng, thương mại</option><option>Gói thầu phụ MEPF cho tổng thầu</option><option>Khác</option></select></div>
        <fieldset class="f f--full"><legend>Hệ cần làm <span class="opt">(chọn một hoặc nhiều)</span></legend><div class="chips">{chips}</div></fieldset>
        <div class="f"><label for="f-name">Họ tên *</label><input id="f-name" name="name" autocomplete="name" required aria-describedby="f-name-err"><span class="err" id="f-name-err" aria-live="polite"></span></div>
        <div class="f"><label for="f-phone">Điện thoại *</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="f-phone-err"><span class="err" id="f-phone-err" aria-live="polite"></span></div>
        <div class="f f--full"><label for="f-email">Email <span class="opt">(không bắt buộc)</span></label><input id="f-email" name="email" type="email" autocomplete="email" aria-describedby="f-email-err"><span class="err" id="f-email-err" aria-live="polite"></span></div>
        <div class="f f--full"><label for="f-note">Mô tả ngắn <span class="opt">(địa điểm, diện tích, tiến độ mong muốn)</span></label><textarea id="f-note" name="note"></textarea></div>
      </div>
      <div class="form__foot"><button class="btn" type="submit">Gửi yêu cầu{ARROW}</button><p>Bản xem thử: form chưa nối với hộp thư công ty. Sau khi bấm, nội dung hiện ra để bạn gửi qua email.</p></div>
    </form>
    <div class="result glass" hidden tabindex="-1" role="status">
      <h3>Yêu cầu chưa được gửi đi</h3>
      <p>Form trên bản xem thử chưa nối với hộp thư của công ty. Hãy gửi nội dung dưới đây tới {MAIL}, hoặc gọi {PHONE}.</p>
      <pre></pre>
      <div class="row"><a class="btn btn--sm js-mail" href="mailto:{MAIL}">Soạn email</a><button class="btn btn--sm btn--line js-copy" type="button">Sao chép nội dung</button></div>
    </div>
  </div>
</div></section>'''


def ph(p, n=0, cls=''):
    return f'<div class="ph c-{p["c"]} {cls}"><div class="ph__lbl"><b>Ảnh công trình</b><span>Chờ ảnh gốc từ công ty</span></div><img src="{OLD}{p["img"][n]}" alt="Hình ảnh công trình {p["name"]}" loading="lazy" onerror="this.remove()"></div>'


def spec(p):
    if not p['spec']:
        return ''
    return '<dl class="spec">' + ''.join(f'<div><dt>{l}</dt><dd>{v}</dd></div>' for v, l in p['spec']) + '</dl>'


def phead(title, lead, crumbs):
    c = '<li><a href="index.html">Trang chủ</a></li>' + ''.join(f'<li>{x}</li>' for x in crumbs)
    lines = ''.join(f'<i class="c-{k}" style="--i:{i}"></i>' for i, k in enumerate('mepf'))
    art = scene(['office', 'factory', 'plant', 'cold', 'shop'][len(title) % 5])
    return f'''<section class="phead dark"><div class="phead__art" data-par="-0.05">{art}</div><div class="wrap">
  <nav aria-label="Vị trí"><ol class="crumb glass">{c}</ol></nav>
  <h1>{title}</h1><p class="lead">{lead}</p>
</div><div class="phead__lines" aria-hidden="true">{lines}</div></section>'''


def page(file, title, desc, body):
    doc = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#0B0D16">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='3' fill='%230B0D16'/%3E%3Ccircle cx='16' cy='16' r='7' fill='%238C9BFF'/%3E%3C/svg%3E">
<link rel="preload" href="assets/fonts/be-vietnam-pro-vietnamese-200-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/fonts.css">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
{header()}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/lenis.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, file), 'w', encoding='utf-8') as f:
        f.write(doc)


# ---------- Minh họa và icon khối 3D nét, vẽ bằng code ----------
import re


def _iso(x, y, z=0):
    return ((x - y) * 8.66, (x + y) * 5 - z * 10)


def _pts(ps):
    return ' '.join(f'{a:.1f},{b:.1f}' for a, b in ps)


def box(x, y, z, w, d, h):
    P = _iso
    top = [P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)]
    left = [P(x, y + d, z + h), P(x + w, y + d, z + h), P(x + w, y + d, z), P(x, y + d, z)]
    right = [P(x + w, y, z + h), P(x + w, y + d, z + h), P(x + w, y + d, z), P(x + w, y, z)]
    return f'<polygon class="l" points="{_pts(left)}"/><polygon class="r" points="{_pts(right)}"/><polygon class="t" points="{_pts(top)}"/>'


def ln(p3, c='', i=0):
    cc = f' class="c-{c}"' if c else ''
    return f'<polyline{cc} pathLength="1" style="--i:{i}" points="{_pts([_iso(*p) for p in p3])}"/>'


def svg(inner, cls='iso', label=''):
    nums = [float(n) for n in re.findall(r'-?\d+\.\d', ' '.join(re.findall(r'points="([^"]+)"', inner)))]
    xs, ys = nums[0::2], nums[1::2]
    vb = f'{min(xs) - 5:.0f} {min(ys) - 5:.0f} {max(xs) - min(xs) + 10:.0f} {max(ys) - min(ys) + 10:.0f}'
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="{vb}" {a}>{inner}</svg>'


ICON = {k: svg(v, 'iso ico') for k, v in {
    'm': box(0, 0, 0, 5, 3, 1.2) + box(1.5, .5, 1.2, 2, 2, 1.4) + ln([(1.7, 2.5, 2.2), (3.3, 2.5, 2.2)], 'm') + ln([(1.7, 2.5, 1.7), (3.3, 2.5, 1.7)], 'm'),
    'e': box(0, 0, 0, 2.4, 2, 5) + ln([(1.6, 2, 4.2), (.8, 2, 2.6), (1.6, 2, 2.6), (.9, 2, 1)], 'e'),
    'p': box(0, 0, 0, 3, 3, 3) + ln([(3, 1.5, 2.2), (5, 1.5, 2.2), (5, 1.5, 0), (5, 4, 0)], 'p'),
    'f': box(-.8, 2.2, 0, 1.6, 1.6, 1.4) + ln([(0, 3, 1.4), (0, 3, 4), (5, 3, 4)], 'f') + ln([(1.5, 3, 4), (1.5, 3, 3.2)], 'f') + ln([(3, 3, 4), (3, 3, 3.2)], 'f') + ln([(4.5, 3, 4), (4.5, 3, 3.2)], 'f'),
    'factory': box(0, 0, 0, 6, 4, 2) + box(.5, .5, 2, 2, 3, .8) + box(3.2, .5, 2, 2, 3, .8) + ln([(6, 1, 1.2), (6, 3, 1.2)], 'm'),
    'shop': box(0, 0, 0, 4, 4, 3) + box(4, .4, 1.8, 1, 3.2, .15) + ln([(1, 4, 0), (1, 4, 1.8), (3, 4, 1.8), (3, 4, 0)], 'e'),
    'tower': box(0, 0, 0, 4, 4, 1) + box(0, 0, 1.5, 4, 4, 1) + box(0, 0, 3, 4, 4, 1) + ln([(4, 4, 0), (4, 4, 4)], 'f'),
}.items()}


def scene(kind):
    if kind == 'office':
        s = ''.join(box(0, 0, z, 8, 6, .25) for z in (0, 2.5, 5)) + box(1, 1, 5.25, 2.5, 2, 1) + box(4.5, 1, 5.25, 2.5, 2, 1) + ln([(8, 6, 0), (8, 6, 5.25), (5.7, 6, 5.25), (5.7, 3, 5.25)], 'm')
    elif kind == 'factory':
        s = box(0, 0, 0, 10, 6, 2) + box(10, 1, 0, .8, 1.5, 1.6) + box(10, 3.5, 0, .8, 1.5, 1.6) + ln([(9, 1, 2), (1, 1, 2)], 'm') + ln([(3, 1, 2), (3, 5, 2)], 'm', 1) + ln([(6, 1, 2), (6, 5, 2)], 'm', 2)
    elif kind == 'plant':
        s = box(0, 0, 0, 7, 5, 2.2) + box(7.6, .5, 0, 3, 3, 3.2) + ln([(1, 5, 2.2), (6, 5, 2.2), (6, 1, 2.2)], 'f') + ln([(10.6, 2, 0), (10.6, 2, 3.2), (8.6, 2, 3.2)], 'm', 1)
    elif kind == 'cold':
        s = box(0, 0, 0, 9, 6, 2) + box(9.6, 1, 0, 3, 4, 2.6) + ln([(1, 6, 2), (8, 6, 2)], 'p') + ln([(12.6, 2, 0), (12.6, 2, 2.6), (10.6, 2, 2.6), (10.6, 4, 2.6)], 'm', 1)
    else:
        s = box(0, 0, 0, 6, 5, 2.2) + box(0, 0, 2.4, 6, 5, 2.2) + box(6, .5, 1.4, 1, 4, .15) + box(1, 1, 4.6, 1.8, 1.5, .9) + box(3.4, 1, 4.6, 1.8, 1.5, .9) + ln([(6, 5, 0), (6, 5, 4.6), (4.3, 5, 4.6), (4.3, 2.5, 4.6)], 'm')
    return svg(s)


def building():
    risers = [(1, 1, 'e'), (11, 1, 'm'), (1, 8, 'p'), (11, 8, 'f')]
    floors = [
        box(2, 5.5, .25, 2.5, 2.5, 2) + box(5.5, 6.5, .25, 1.2, 1.2, 1) + ln([(1, 8, .25), (8, 8, .25), (8, 3, .25)], 'p', 1),
        box(1.5, 1, 4.25, 1.5, 1, 1.8) + ln([(1, 1, 4.25), (1, 6, 4.25), (9, 6, 4.25)], 'e', 3),
        ln([(11, 8, 8.25), (2, 8, 8.25)], 'f', 5) + ''.join(ln([(x, 8, 8.25), (x, 2, 8.25)], 'f', 6 + n) for n, x in enumerate((3, 6, 9))),
        box(3, 2, 12.25, 2.5, 2.5, 1.2) + box(7, 2, 12.25, 3, 2.5, 1.2) + ln([(11, 1, 12.25), (8.5, 1, 12.25), (8.5, 2, 12.25)], 'm', 9) + ln([(8.5, 4.5, 12.25), (8.5, 7, 12.25), (4.2, 7, 12.25), (4.2, 4.5, 12.25)], 'm', 10),
    ]
    out = ''
    for i, fl in enumerate(floors):
        z = i * 4
        up = ''.join(ln([(x, y, z + .25), (x, y, z + 4.25)], c, i * 2) for x, y, c in risers) if i < 3 else ''
        out += f'<g class="lay" style="--l:{i}" data-par="{-0.014 * i:.3f}">{box(0, 0, z, 12, 9, .25)}{fl}{up}</g>'
    return svg(out, 'iso', 'Minh họa: tòa nhà bốn tầng cắt lớp, mỗi tầng một hệ cơ điện, bốn trục đứng màu chạy xuyên suốt')


_T = [('m', 'M760 30H520a16 16 0 0 0-16 16v24a16 16 0 0 1-16 16H312', 0), ('e', 'M760 110H640a16 16 0 0 0-16 16v0a16 16 0 0 1-16 16H312', .08),
      ('p', 'M760 250H600a16 16 0 0 1-16-16v-20a16 16 0 0 0-16-16H312', .16), ('f', 'M760 320H470a16 16 0 0 1-16-16v-34a16 16 0 0 0-16-16H312', .24)]
TUYEN = ('<svg class="tuyen" data-draw viewBox="0 0 760 350" preserveAspectRatio="xMaxYMid meet" role="img" aria-label="Bốn tuyến hệ thống gom về một đầu mối">'
         + ''.join(f'<path data-d="{a}" pathLength="1" stroke="var(--{k})" d="{p}"/>' for k, p, a in _T)
         + '<path class="trunk" data-d=".45" pathLength="1" d="M312 86V254M312 170H40"/><circle data-d=".8" cx="28" cy="170" r="12"/></svg>')
KIND = {'alexandra-home': 'office', 'nox-asean': 'factory', 'ogawa-long-an': 'plant', 'an-nam-food': 'cold', 'kuaijiezhao-q3': 'shop'}

# ---------- Thành phần dùng lại ----------
def sec(inner, cls='', sid=''):
    i = f' id="{sid}"' if sid else ''
    return f'<section class="sec {cls}"{i}><div class="wrap">{inner}</div></section>'


def shead(h, p=''):
    pp = f'<p{attrs(1)}>{p}</p>' if p else ''
    return f'<div class="shead"><h2{attrs(r="wipe")}>{h}</h2>{pp}</div>'


def vals(items, n=3, tag='h3'):
    return f'<div class="grid{n}">' + ''.join(f'<div class="val glass"{attrs(i % n)}><{tag}>{t}</{tag}><p>{d}</p></div>' for i, (t, d) in enumerate(items)) + '</div>'


def ticks(items):
    return f'<ul class="ticks"{attrs(1)}>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def defs(items):
    return '<dl class="defs">' + ''.join(f'<div{attrs(i % 3)}><dt>{t}</dt><dd>{d}</dd></div>' for i, (t, d) in enumerate(items)) + '</dl>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li{attrs(i % 3)}><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items)) + '</ol>'


def faq(items):
    return f'<div class="faq"{attrs(1)}>' + ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'


def table(cap, head, rows):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    tr = ''.join('<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    return f'<div class="tblwrap"{attrs()}><table class="tbl"><caption class="vh">{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def stmt(text):
    return f'<p class="stmt"{attrs(r="wipe")}>{text}</p>'


def note(text):
    return f'<p class="note"{attrs()}>{text}</p>'


def cols(h, inner, cls=''):
    return sec(f'<div class="cols"><h2{attrs(r="wipe")}>{h}</h2>{inner}</div>', cls)


def prose(*ps):
    return f'<div class="prose"{attrs(1)}>' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'


def band(text):
    return f'<section class="sec sec--tight dark g2"><div class="wrap"><div class="band glass"><h2{attrs(r="wipe")}>{text}</h2><a class="btn" href="tu-van.html#gui-yeu-cau">Gửi yêu cầu tư vấn{ARROW}</a></div></div></section>'


def more(label, href):
    return f'<a class="more" href="{href}">{label}{ARROW}</a>'


# Dữ liệu công trình: mọi con số lấy từ hồ sơ đã công bố trên site cũ
PROJ = [
    dict(id='alexandra-home', short='Alexandra Home', name='Văn phòng nhà máy Alexandra Home', c='m', prov='Bình Phước', kind='Điều hòa trung tâm cho khối văn phòng nhà máy', fig='476 kW',
         where='Cụm công nghiệp Tân Tiến 2, Đồng Phú, Bình Phước',
         what='Thi công trọn gói điều hòa không khí và thông gió cho khối văn phòng của nhà máy nội thất gỗ: cung cấp vật tư, nhân lực, shop drawing, combine và lắp đặt hoàn thiện.',
         facts=[('Hệ thống', 'Điều hòa trung tâm VRF Midea, 4 tổ máy'), ('Công suất', '476 kW, khoảng 170 HP'), ('Dàn lạnh', '56 dàn: âm trần nối ống gió cho sảnh, phòng họp, phòng khách; cassette cho khu làm việc'), ('Phạm vi', 'Vật tư, nhân lực, bản vẽ thi công, phối hợp các hệ, lắp đặt trọn gói')],
         img='image-4.png'),
    dict(id='nox-asean', short='NOX Asean', name='Nhà máy NOX Asean Nhơn Trạch', c='m', prov='Đồng Nai', kind='Làm mát bay hơi cho ba chuyền sản xuất', fig='100.000 m²',
         where='KCN Nhơn Trạch 6, Nhơn Trạch, Đồng Nai',
         what='Làm mát ba chuyền sản xuất của nhà máy sàn vinyl bằng hệ cooling pad, ống gió và quạt công nghiệp cỡ lớn.',
         facts=[('Quy mô nhà máy', '100.000 m², sản xuất sàn vinyl'), ('Hệ thống', 'Cooling pad cấp gió mát cho 3 chuyền'), ('Ống gió', 'Khoảng 450 m²'), ('Quạt', '2 quạt big-fan, sải cánh 7,2 m'), ('Phạm vi', 'Cung cấp vật tư, nhân lực và thi công')],
         img='image.png'),
    dict(id='ogawa-long-an', short='Ogawa Long An', name='Nhà máy Ogawa Long An', c='f', prov='Long An', kind='Hệ thống lạnh và hút khói', fig='Có thiết kế',
         where='KCN Phú An Thạnh, Bến Lức, Long An',
         what='Thiết kế, cung cấp vật tư và thi công trọn gói hệ thống lạnh và hệ thống hút khói cho nhà máy và khối văn phòng.',
         facts=[('Hệ thống', 'Hệ thống lạnh, hệ thống hút khói'), ('Thiết kế', 'Điều hòa và thông gió cho các nhà xưởng và khu văn phòng'), ('Phạm vi', 'Thiết kế, cung cấp vật tư, thi công')],
         img='2-Ogawa.jpg'),
    dict(id='an-nam-food', short='An Nam Food', name='Nhà máy thực phẩm An Nam Food', c='p', prov='Cần Thơ', kind='Thầu phụ cơ điện cho tổng thầu', fig='20.000 m²',
         where='KCN Trà Nóc 2, Ô Môn, Cần Thơ',
         what='Thầu phụ cơ điện trong dự án thiết kế và thi công của tổng thầu Ánh Dương Building: thông gió, hút khói cho nhà máy và dây chuyền, kho lạnh, thay thiết bị kho mát.',
         facts=[('Tổng thầu', 'Công ty Cổ phần Xây dựng Ánh Dương'), ('Hệ thống', 'Thông gió, hút khói, kho lạnh; thay thế thiết bị kho mát'), ('Quy mô xây dựng', '20.000 m²: sản xuất, bảo quản, đóng gói, vận chuyển'), ('Phạm vi', 'Cung cấp vật tư, thiết bị, bản vẽ phối hợp, thi công')],
         img='image-2-6.png'),
    dict(id='kuaijiezhao-q3', short='KuaiJieZhao', name='Nhà hàng lẩu KuaiJieZhao Quận 3', c='e', prov='TP. Hồ Chí Minh', kind='Điều hòa trung tâm cho nhà hàng, có bảo trì', fig='160 kW',
         where='40 Võ Văn Tần, Quận 3, TP. Hồ Chí Minh',
         what='Tư vấn thiết kế và thi công trọn gói điều hòa trung tâm và thông gió cho nhà hàng, kèm hợp đồng bảo trì định kỳ.',
         facts=[('Hệ thống', 'Điều hòa trung tâm GREE, 2 tổ máy, điều khiển trung tâm'), ('Công suất', '160 kW, khoảng 57 HP'), ('Dàn lạnh', '28 dàn âm trần nối ống gió'), ('Sau bàn giao', 'Bảo trì hệ thống 2 lần mỗi năm'), ('Phạm vi', 'Tư vấn thiết kế, vật tư, bản vẽ phối hợp, thi công')],
         img='image-2-5.png'),
]


def ph(p):
    return f'<div class="ph c-{p["c"]}">{scene(KIND[p["id"]])}<div class="ph__lbl">Minh họa {p["short"]}, chờ ảnh thật thay thế</div></div>'


# ---------- Trang chủ ----------
def home():
    legend = ''.join(f'<li class="chip glass"><span class="dot c-{c}"></span>{k} · {n.split(":")[0]}</li>' for k, c, n, *_ in SYS)
    routes = [('Tôi đang xây nhà máy', 'giai-phap-mepf-cong-nghiep.html'), ('Tôi sắp mở mặt bằng kinh doanh', 'giai-phap-mepf-dan-dung.html'), ('Tôi là tổng thầu', 'tu-van.html')]
    hero = f'''<section class="hero dark">
  <div class="wrap hero__in">
    <div class="hero__txt">
      <h1><span>Thi công cơ điện <b>MEPF</b> trọn gói.</span><span>Một đầu mối cho cả công trình.</span></h1>
      <p class="lead">Real M&amp;E thiết kế, cung cấp vật tư và thi công bốn hệ cơ, điện, cấp thoát nước, phòng cháy chữa cháy cho nhà máy và công trình dân dụng, rồi theo hệ thống qua bảo trì, bảo hành, nâng cấp và mở rộng.</p>
      <div class="hero__cta"><a class="btn" href="tu-van.html#gui-yeu-cau">Gửi yêu cầu tư vấn{ARROW}</a>{more('Xem công trình tiêu biểu', 'cong-trinh-tieu-bieu.html')}</div>
    </div>
    <div class="hero__art">{building()}<ul class="chips">{legend}</ul></div>
  </div>
  <nav class="routes" aria-label="Lối vào theo loại công trình"><div class="wrap"><ul>{''.join(f'<li><a class="glass" href="{h}">{l}{ARROW}</a></li>' for l, h in routes)}</ul></div></nav>
</section>'''

    hs = [('Giữ nhiệt độ, độ ẩm và không khí sạch cho người và hàng hóa. Cả năm công trình đã công bố của chúng tôi đều có hệ này.',
           ['Xưởng nóng, năng suất giảm vào buổi chiều', 'Văn phòng hoặc nhà hàng sắp đóng trần', 'Kho bảo quản cần giữ nhiệt độ ổn định']),
          ('Nguồn điện ổn định cho thiết bị cơ, chiếu sáng và sản xuất, được tính cùng lúc với phụ tải của ba hệ còn lại.',
           ['Thêm máy mới mà tủ điện cũ hết chỗ', 'Cần tách nguồn cho điều hòa và dây chuyền', 'Mặt bằng mới chưa có sơ đồ điện']),
          ('Nước sạch tới đúng điểm dùng, nước thải đi đúng đường, bơm đủ áp vào giờ cao điểm.',
           ['Áp lực nước yếu ở tầng trên hoặc cuối tuyến', 'Bếp và khu vệ sinh thoát chậm, có mùi', 'Khu sản xuất mới cần đường cấp nước riêng']),
          ('Phát hiện cháy sớm, dập cháy kịp và giữ lối thoát hiểm không có khói.',
           ['Công trình sắp tới kỳ nghiệm thu phòng cháy', 'Cải tạo làm thay đổi vị trí đầu phun, đầu báo', 'Hệ thống cũ lâu chưa được kiểm tra'])]
    size = ['bento__c--lg', '', 'bento__c--sm', 'bento__c--sm']
    arts = ''
    for i, ((k, c, n, *_), (dsc, calls)) in enumerate(zip(SYS, hs)):
        arts += f'''<article class="bento__c glass {size[i]} c-{c}"{attrs(i)}>{ICON[c]}
      <p class="bento__k"><span class="dot"></span>Hệ {k}</p><h3>{n.split(":")[0]}</h3><p>{dsc}</p>
      <ul class="items">{''.join(f'<li>{x}</li>' for x in (calls if i < 2 else calls[:2]))}</ul>
      {more('Hạng mục của hệ ' + k, 'linh-vuc-hoat-dong.html#he-' + c)}</article>'''
    systems = sec(shead('Bốn hệ cơ điện, <b>một nhà thầu</b>', 'Bốn hệ được phối hợp trên cùng một bộ bản vẽ, nên chủ đầu tư chỉ làm việc với một nhà thầu từ thiết kế tới bàn giao.') + f'<div class="bento">{arts}</div>', 'dark g2')

    aud = [('Nhà máy, khu công nghiệp', 'Làm mát dây chuyền, điều hòa văn phòng nhà máy, thông gió, hút khói, kho lạnh. Đã thi công tại Đồng Nai, Long An, Bình Phước và Cần Thơ.', 'giai-phap-mepf-cong-nghiep.html'),
           ('Công trình dân dụng, thương mại', 'Điều hòa trung tâm và thông gió cho nhà hàng, văn phòng và mặt bằng thương mại, kèm bảo trì định kỳ sau bàn giao.', 'giai-phap-mepf-dan-dung.html'),
           ('Tổng thầu cần thầu phụ MEPF', 'Nhận gói cơ điện trong dự án thiết kế và thi công: bản vẽ thi công, phối hợp các hệ, vật tư và lắp đặt hoàn thiện.', 'tu-van.html')]
    audience = sec(shead('Bạn đang làm <b>công trình nào?</b>', 'Ba nhóm khách chúng tôi phục vụ. Chọn đúng nhóm để xem giải pháp và công trình tương tự.') +
                   '<div class="aud">' + ''.join(f'<a class="glass" href="{h}"{attrs(i)}>{ICON[ic]}<h3>{t}</h3><p>{d}</p>{ARROW}</a>' for i, ((t, d, h), ic) in enumerate(zip(aud, ['factory', 'shop', 'tower']))) + '</div>')

    life = sec(shead('Một đầu mối cho cả vòng đời hệ thống', 'Hệ thống cơ điện không kết thúc ở ngày bàn giao. Cùng một nhà thầu đi tiếp các bước sau.') +
               '<ol class="life">' + ''.join(f'<li{attrs(i)}><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(LIFE)) + '</ol>', 'dark g3')

    why = sec(shead('Vì sao nên giao cả bốn hệ cho một nhà thầu', 'Phần lớn rắc rối trên công trường cơ điện nằm ở chỗ giáp ranh giữa các hệ.') + TUYEN + vals([
        ('Một bộ bản vẽ', 'Ống gió, ống nước, ống chữa cháy và máng cáp được xếp cao độ trong cùng một mô hình, không phải ghép từ bản vẽ của bốn bên.'),
        ('Một tiến độ', 'Thứ tự lắp đặt trên trần do một chỉ huy sắp xếp, hệ nào lên trước, hệ nào chờ, không ai giẫm chân ai.'),
        ('Một nơi chịu trách nhiệm', 'Khi có sự cố, chủ đầu tư gọi một số điện thoại. Không có chuyện bên điện đổ cho bên nước.')]))

    cards = ''.join(f'''<a class="pc glass c-{p['c']}" href="cong-trinh-tieu-bieu.html#{p['id']}"><div class="pc__art">{scene(KIND[p['id']])}<span class="pc__cap">{p['kind']}</span></div><div class="pc__txt"><div><h3>{p['short']}</h3><p class="where">{p['prov']}</p></div><b class="fig">{p['fig']}</b></div></a>''' for p in PROJ)
    projects = f'''<section class="hs dark" style="--n:{len(PROJ)}"><div class="hs__pin">
  <div class="wrap">{shead('Công trình <b>tiêu biểu</b>', 'Năm công trình Real M&amp;E đã thi công, từ nhà máy rộng mười héc-ta tới nhà hàng trong nội thành.')}</div>
  <div class="hs__track">{cards}</div><div class="hs__bar" aria-hidden="true"><i></i></div>
</div></section>'''
    agg = [('636 kW', 'Tổng công suất lạnh của hai công trình có công bố công suất'), ('84', 'Dàn lạnh đã lắp tại hai công trình đó'), ('6', 'Tổ máy điều hòa trung tâm'), ('5', 'Tỉnh thành có công trình')]
    stats = sec(shead('Cộng lại từ <b>năm hồ sơ</b>', 'Các con số này là phép cộng từ số liệu công trình đã công bố, không phải tổng năng lực của công ty.') +
                '<dl class="spec spec--lg">' + ''.join(f'<div{attrs(i)}><dt>{l}</dt><dd>{v}</dd></div>' for i, (v, l) in enumerate(agg)) + '</dl>' +
                '<ul class="stats">' + ''.join(f'<li class="glass"{attrs(i)}><span class="blank" aria-hidden="true"></span><b>{x}</b></li>' for i, x in enumerate(STATS)) + '</ul>' +
                note('Bốn ô trên và ô logo bên dưới đang chờ số liệu, file logo từ công ty. Chúng tôi không điền số ước lượng.') +
                f'<div class="slot" style="margin-top:28px"{attrs()}>Chỗ dành cho logo khách hàng và đối tác</div>')

    teasers = [('cooling-pad', 'Làm mát xưởng lớn mà không dùng điều hòa?', 'Cách hệ bay hơi hạ nhiệt cho dây chuyền với tiền điện thấp.'),
               ('vrf-van-phong-nha-may', 'Văn phòng vài chục phòng nên dùng hệ lạnh nào?', 'Ba phương án và điểm mạnh yếu của từng cái.'),
               ('shop-drawing-combine', 'Vì sao trần kỹ thuật hay phải tháo ra làm lại?', 'Câu trả lời nằm ở bước vẽ phối hợp trước khi thi công.'),
               ('kho-lanh', 'Kho mát, kho lạnh, kho đông khác nhau ở đâu?', 'Chọn sai dải nhiệt là trả tiền điện cho thứ không cần.'),
               ('nghiem-thu', 'Ngày nghiệm thu nên kiểm tra những gì?', 'Danh sách ngắn cho chủ đầu tư không chuyên kỹ thuật.')]
    news = sec(shead('Kiến thức <b>cơ điện</b>', 'Năm câu hỏi chủ đầu tư hay đặt ra, mỗi câu có một bài trả lời.') +
               '<div class="rows">' + ''.join(f'<a href="tin-tuc-trong-nganh.html#{a}"{attrs(n % 3)}><h3>{q}</h3><p>{e}</p>{UPR}</a>' for n, (a, q, e) in enumerate(teasers)) + '</div>', 'sec--white')
    page('index.html', 'Cơ Điện REAL (Real M&E) · Nhà thầu thi công cơ điện MEPF trọn gói',
         'Real M&E thi công trọn gói bốn hệ cơ, điện, cấp thoát nước, phòng cháy chữa cháy cho nhà máy và công trình dân dụng. Một đầu mối từ thiết kế tới bảo trì.',
         hero + systems + audience + life + why + projects + stats + news + band('Kể cho chúng tôi nghe về công trình của bạn'))


# ---------- Về Real M&E ----------
def about():
    body = phead('Về Real M&amp;E', 'Một nhà thầu cơ điện tại TP. Hồ Chí Minh, làm việc cho nhà máy và công trình thương mại ở khu vực phía Nam.', ['Real M&amp;E', 'Về Real M&amp;E'])
    body += cols('Chúng tôi là ai', prose(
        'Real M&amp;E là tên giao dịch của Cơ Điện REAL. Công việc của chúng tôi là đưa bốn hệ thống kỹ thuật vào một công trình: điều hòa và thông gió, điện, cấp thoát nước, phòng cháy chữa cháy.',
        'Điều hòa không khí và thông gió là mảng có nhiều công trình đã công bố nhất của chúng tôi. Ba hệ còn lại được nhận cùng, để chủ đầu tư không phải thuê nhiều nhà thầu cho cùng một trần kỹ thuật.',
        'Chúng tôi không bán lẻ thiết bị. Thiết bị chỉ đi kèm công trình mà chúng tôi thiết kế, lắp đặt hoặc bảo trì.'), 'sec--white')
    body += sec(shead('Thông tin doanh nghiệp', 'Những mục có ghi "đang chờ" sẽ được bổ sung khi công ty xác nhận.') + '<dl class="facts"' + attrs() + '>' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in [
        ('Tên giao dịch', 'Cơ Điện REAL, viết tắt Real M&amp;E'), ('Tên pháp nhân đầy đủ', 'Đang chờ công ty xác nhận'), ('Mã số thuế', MST),
        ('Trụ sở', 'Phường Bình Thạnh, TP. Hồ Chí Minh'), ('Lĩnh vực', 'Thiết kế, thi công, bảo trì hệ thống cơ điện MEPF'), ('Năm thành lập', 'Đang chờ'), ('Người đại diện', 'Đang chờ')]) + '</dl>')
    body += sec(vals([
        ('Tầm nhìn', 'Phát triển vững mạnh và lâu dài trong lĩnh vực cơ điện lạnh, đồng hành cùng khách hàng và đối tác để công trình nào cũng có môi trường làm việc, sinh hoạt tiện nghi.'),
        ('Sứ mệnh', 'Đưa vào công trình thiết bị và vật tư có nguồn gốc rõ ràng, chất lượng cao, tiết kiệm điện, lắp đặt bằng kỹ thuật cập nhật. Uy tín của chúng tôi gắn với sự an tâm của người vận hành hệ thống.')], 2, 'h2'), 'sec--white')
    body += sec(shead('Triết lý làm việc', 'Ba điều chúng tôi giữ trong mọi công trình, dù là nhà máy hay một nhà hàng.') + vals([
        ('Nhân sự là nền tảng', 'Mỗi người trong đội chủ động học hỏi, nâng cao tay nghề và cải tiến cách làm.'),
        ('Sự hài lòng của khách hàng là mục tiêu', 'Lắng nghe góp ý của chủ đầu tư và linh hoạt điều chỉnh theo thực tế công trình.'),
        ('Tôn trọng quyền lợi đối tác', 'Hợp tác sòng phẳng với tổng thầu, nhà cung cấp và các bên cùng thi công.')]))
    body += cols('Cam kết với chủ đầu tư', ticks([
        'Thiết bị, vật tư đúng chất lượng, đúng nguồn gốc, an toàn khi vận hành và thân thiện với môi trường.',
        'Dịch vụ chuyên nghiệp, phản hồi nhanh, hướng tới giảm chi phí vận hành cho công trình.',
        'Chịu trách nhiệm khi không thực hiện đúng điều đã cam kết.',
        'Tuân thủ pháp luật và chuẩn mực đạo đức nghề nghiệp.']), 'dark')
    body += sec(shead('Địa bàn đã thi công', 'Năm tỉnh thành, tính theo các công trình đã công bố.') + defs([
        ('Bình Phước', 'Điều hòa trung tâm và thông gió cho khối văn phòng của một nhà máy nội thất gỗ ở Đồng Phú.'),
        ('Đồng Nai', 'Hệ làm mát bay hơi phục vụ ba chuyền sản xuất sàn vinyl tại Nhơn Trạch.'),
        ('Long An', 'Thiết kế và lắp đặt hệ lạnh, hệ hút khói cho một nhà máy ở Bến Lức.'),
        ('Cần Thơ', 'Gói thông gió, hút khói và kho lạnh của một nhà máy thực phẩm ở Ô Môn, làm việc dưới quyền tổng thầu.'),
        ('TP. Hồ Chí Minh', 'Điều hòa trung tâm cho một nhà hàng lẩu ở Quận 3, tiếp tục bảo trì sau khai trương.')]), 'sec--white')
    body += sec(shead('Hồ sơ năng lực còn chờ bổ sung', 'Chúng tôi liệt kê rõ những gì chưa có, thay vì viết cho đủ trang.') + defs([
        ('Cột mốc phát triển', 'Các năm quan trọng từ ngày thành lập tới nay.'),
        ('Ban lãnh đạo', 'Họ tên, chức danh và ảnh chân dung.'),
        ('Sơ đồ tổ chức', 'Các phòng ban và đội thi công.'),
        ('Nguồn nhân lực', 'Số kỹ sư, kỹ thuật viên, công nhân lành nghề.'),
        ('Trang thiết bị thi công', 'Máy hàn ống, máy thử áp, thiết bị đo và dụng cụ chuyên dụng.'),
        ('Chứng chỉ và giấy phép', 'Chứng chỉ năng lực xây dựng, giấy xác nhận dịch vụ phòng cháy, chứng nhận quản lý chất lượng nếu có.')]))
    page('ve-real-me.html', 'Về Real M&E · Cơ Điện REAL', 'Giới thiệu Real M&E: tầm nhìn, sứ mệnh, triết lý làm việc, cam kết và địa bàn đã thi công.', body + band('Muốn nhận hồ sơ năng lực bản đầy đủ?'))


# ---------- Lĩnh vực hoạt động ----------
def fields():
    extra = ['Thường đi cùng hệ điện cấp nguồn và hệ hút khói của phòng cháy.', 'Mọi hệ khác đều lấy nguồn từ đây, nên bảng phụ tải được lập đầu tiên.',
             'Liên quan trực tiếp tới kết cấu: lỗ xuyên sàn, độ dốc ống, vị trí bể và phòng bơm.', 'Phải khớp với hồ sơ thẩm duyệt và được nghiệm thu bởi cơ quan có thẩm quyền.']
    blocks = ''
    for (k, c, n, dsc, items, draft), ex in zip(SYS, extra):
        blocks += f'''<article class="sysd c-{c}" id="he-{c}"><div class="sysd__k"{attrs()}><b>{k}</b>{ICON[c]}</div>
  <div{attrs(1)}><h2>{n}</h2><p>{dsc}</p><ul class="items">{''.join(f'<li>{x}</li>' for x in items)}</ul><p class="draft">{ex}</p></div></article>'''
    body = phead('Lĩnh vực hoạt động', 'Bốn hệ thống, bốn dịch vụ đi kèm và bốn cách hợp tác. Chọn phần bạn cần hoặc giao trọn.', ['Real M&amp;E', 'Lĩnh vực hoạt động'])
    body += sec(blocks + note('Hạng mục của ba hệ E, P, F trên trang này là bản đề xuất, đang chờ công ty xác nhận. Hạng mục hệ M lấy từ hồ sơ công ty.'), 'sec--white', 'he-thong')
    body = body.replace('<section class="sec sec--white" id="he-thong">', '<section class="sec sec--white" id="he-thong" style="padding-top:0">')
    body += sec(stmt('Một hệ chậm thì ba hệ còn lại cùng phải chờ.'))
    body += sec(shead('Bốn dịch vụ đi kèm', 'Dù bạn giao một hệ hay cả bốn, các dịch vụ này đều áp dụng.') + vals([
        ('Thiết kế', 'Tính tải, chọn phương án, lập thông số kỹ thuật và danh mục vật tư cho từng hệ.'),
        ('Quản lý dự án', 'Lập tiến độ, điều phối nhân lực, đặt hàng thiết bị và báo cáo định kỳ cho chủ đầu tư.'),
        ('Cung cấp và lắp đặt', 'Mua vật tư đúng chủng loại đã duyệt, gia công, lắp đặt và đấu nối tại công trường.'),
        ('Kiểm tra và vận hành', 'Thử áp, thử kín, đo đạc, cân chỉnh; sau đó vận hành thử cùng đội kỹ thuật của chủ đầu tư.')], 2), 'dark')
    body += sec(shead('Bốn cách hợp tác', 'Tùy vào việc bạn đã có thiết kế, đã có tổng thầu hay chưa.') + defs([
        ('Thiết kế và thi công trọn gói', 'Bạn đưa công năng và ngân sách. Chúng tôi lo từ bản vẽ tới bàn giao.'),
        ('Thi công theo thiết kế có sẵn', 'Bạn đã có hồ sơ thiết kế. Chúng tôi triển khai bản vẽ thi công rồi lắp đặt đúng theo đó.'),
        ('Thầu phụ cho tổng thầu', 'Chúng tôi nhận gói cơ điện, phối hợp tiến độ với phần xây dựng và kết cấu.'),
        ('Bảo trì theo hợp đồng', 'Hệ thống do bên khác lắp vẫn có thể giao cho chúng tôi kiểm tra và chăm sóc định kỳ.')]))
    body += cols('Phạm vi hoạt động của công ty', ticks([
        'Lắp đặt hệ thống cấp thoát nước, sưởi, điều hòa không khí, thông gió, kho lạnh và kho đông.',
        'Cung cấp, sửa chữa máy móc, thiết bị và phụ tùng cho hệ điều hòa, thông gió, kho mát, kho đông trong phạm vi công trình.',
        'Thiết kế và tư vấn giải pháp cơ điện, kho mát, kho đông.',
        'Bảo trì hệ thống điều hòa, thông gió, kho mát, kho đông cho công trình dân dụng và công nghiệp.']), 'sec--white')
    page('linh-vuc-hoat-dong.html', 'Lĩnh vực hoạt động · Cơ Điện REAL', 'Bốn hệ cơ điện M, E, P, F cùng các dịch vụ thiết kế, quản lý dự án, lắp đặt, kiểm tra vận hành của Real M&E.', body + band('Chưa rõ công trình cần những hệ nào?'))


# ---------- Chính sách hoạt động ----------
def policy():
    body = phead('Chính sách hoạt động', 'Bốn nguyên tắc của công ty, và cách chúng thành việc làm cụ thể với khách hàng, đối tác, người lao động và môi trường.', ['Real M&amp;E', 'Chính sách hoạt động'])
    body += sec(shead('Bốn nguyên tắc', 'Lấy từ định hướng hoạt động công ty đã công bố.') + vals([
        ('Trách nhiệm', 'Đặt trách nhiệm với xã hội, khách hàng, đối tác và nhà cung cấp lên hàng đầu.'),
        ('Nhiệt huyết', 'Làm việc tận tâm trong mọi điều kiện công trường và mọi quy mô dự án.'),
        ('Cải tiến', 'Luôn tìm cách làm tốt hơn để nâng chất lượng thi công và năng lực phục vụ.'),
        ('Dẫn dắt', 'Đào tạo thế hệ kỹ thuật trẻ, tạo môi trường cạnh tranh lành mạnh và có cơ hội phát triển.')], 2), 'sec--white')
    body += sec(stmt('Nguyên tắc chỉ có nghĩa khi nhìn thấy được ngoài công trường.') + note('Năm mục tiếp theo là bản soạn thảo đề xuất, diễn giải các nguyên tắc trên thành quy định làm việc. Công ty cần duyệt trước khi công bố chính thức.'))
    body += cols('Với chủ đầu tư', ticks([
        'Khối lượng và đơn giá được liệt kê theo từng hạng mục, không gộp thành một con số.',
        'Mọi thay đổi so với thiết kế đều có văn bản xác nhận trước khi làm.',
        'Tiến độ được báo cáo theo kỳ đã thống nhất, kèm hình ảnh hiện trường.',
        'Nghiệm thu theo từng giai đoạn, không dồn tới cuối.',
        'Hồ sơ hoàn công, hướng dẫn vận hành và danh sách vật tư dự phòng được bàn giao cùng công trình.']), 'sec--white')
    body += cols('Với tổng thầu và nhà cung cấp', ticks([
        'Tham gia họp phối hợp công trường đúng lịch và cập nhật bản vẽ sau mỗi lần điều chỉnh.',
        'Giữ gọn khu vực thi công để các đội khác vào làm được ngay.',
        'Đặt hàng theo đúng chủng loại đã được duyệt mẫu.',
        'Thanh toán cho nhà cung cấp theo điều khoản đã ký.']), 'dark')
    body += cols('Với người lao động', ticks([
        'Huấn luyện an toàn trước khi vào công trường và nhắc lại đầu mỗi ca.',
        'Trang bị bảo hộ đủ cho việc trên cao, hàn cắt và làm việc với điện.',
        'Việc sinh nhiệt, việc trong không gian kín chỉ làm khi đã có giấy phép của chỉ huy.',
        'Ai cũng có quyền dừng việc khi thấy không an toàn.',
        'Thợ trẻ được kèm bởi người có tay nghề cho tới khi làm độc lập.']))
    body += cols('Với môi trường', ticks([
        'Thu hồi môi chất lạnh khi tháo dỡ hoặc sửa chữa, không xả ra không khí.',
        'Phân loại phế liệu kim loại, bảo ôn, bao bì và đưa về nơi thu gom.',
        'Che chắn bụi và hạn chế tiếng ồn khi thi công trong công trình đang hoạt động.',
        'Ưu tiên thiết bị có hiệu suất năng lượng cao khi tư vấn phương án.']), 'sec--white')
    body += sec(shead('Khi có khiếu nại', 'Ba bước, áp dụng cho mọi công trình còn trong thời hạn hợp đồng.') + steps([
        ('Ghi nhận', 'Khiếu nại được lập thành phiếu, có người phụ trách và thời điểm tiếp nhận.'),
        ('Xác minh', 'Kỹ thuật viên tới hiện trường, đối chiếu với hồ sơ thi công và biên bản nghiệm thu.'),
        ('Trả lời bằng văn bản', 'Kết luận nguyên nhân, cách khắc phục và thời hạn hoàn thành được gửi cho chủ đầu tư.')]), 'dark')
    body += sec(shead('Văn bản chính thức đang chờ', 'Ba tài liệu công ty sẽ ban hành và đăng tại đây.') + defs([
        ('Chính sách chất lượng', 'Mục tiêu chất lượng thi công và cách đo lường.'),
        ('Chính sách an toàn lao động', 'Quy định bắt buộc trên mọi công trường của công ty.'),
        ('Chính sách môi trường', 'Cam kết về chất thải, môi chất lạnh và sử dụng năng lượng.')]))
    page('chinh-sach-hoat-dong.html', 'Chính sách hoạt động · Cơ Điện REAL', 'Nguyên tắc hoạt động của Real M&E với chủ đầu tư, tổng thầu, người lao động và môi trường.', body + band('Cần đối chiếu chính sách của chúng tôi với yêu cầu thầu?'))


# ---------- Giải pháp ----------
def civil():
    k = PROJ[4]
    body = phead('Giải pháp MEPF dân dụng', 'Cơ điện cho nhà hàng, văn phòng và mặt bằng thương mại: gọn trên trần, êm khi vận hành, dễ bảo trì.', ['Giải pháp', 'Dân dụng'])
    body += sec(shead('Mỗi loại mặt bằng một bài toán', 'Cùng là công trình dân dụng nhưng yêu cầu kỹ thuật rất khác nhau.') + defs([
        ('Nhà hàng, quán ăn', 'Bếp sinh nhiệt và mùi liên tục. Gió tươi cấp vào phải cân với gió hút ra, nếu không khu khách ngồi sẽ ám mùi hoặc cửa khó mở.'),
        ('Văn phòng', 'Mật độ người cao, phòng họp dùng theo giờ. Cần chia vùng điều khiển nhỏ để không làm lạnh phòng trống.'),
        ('Cửa hàng, phòng trưng bày', 'Cửa ra vào mở thường xuyên và đèn trưng bày tỏa nhiệt. Trần thường cao và lộ, nên thiết bị phải đẹp hoặc giấu kỹ.'),
        ('Lưu trú, căn hộ dịch vụ', 'Mỗi phòng một người dùng với thói quen riêng. Độ ồn ban đêm và nước nóng ổn định là hai điều khách nhớ nhất.'),
        ('Phòng khám, lớp học', 'Không khí phải được thay mới nhiều hơn mức thông thường, và tiếng quạt không được át tiếng nói.')]), 'sec--white')
    body += sec(shead('Bốn hệ trong một mặt bằng thương mại', 'Phần khách nhìn thấy chỉ là miệng gió và công tắc. Phần còn lại nằm trên trần.') + vals([
        ('Hệ cơ', 'Dàn lạnh giấu trần, ống gió bọc cách nhiệt, quạt cấp gió tươi và quạt hút. Tiếng ồn được xử lý bằng tiêu âm và chọn tốc độ gió thấp.'),
        ('Hệ điện', 'Tủ điện tầng, chiếu sáng theo kịch bản, ổ cắm cho quầy và bếp, đường mạng và camera đi chung máng với cáp động lực nhưng tách ngăn.'),
        ('Hệ nước', 'Cấp nước cho bếp và khu vệ sinh, bẫy mỡ, thoát sàn có ngăn mùi, bình nước nóng hoặc hệ trung tâm tùy quy mô.'),
        ('Hệ phòng cháy', 'Đầu báo và đầu phun phải dời theo trần mới sau khi cải tạo, giữ đúng khoảng cách tới vách và miệng gió.')], 2), 'dark')
    body += cols('Công trình tham chiếu: ' + k['short'], prose(
        'Nhà hàng lẩu là loại mặt bằng khó cho điều hòa: mỗi bàn là một nguồn hơi nước và nhiệt. Ở công trình này, toàn bộ dàn lạnh đi âm trần và nối ống gió, kiểu cho luồng lạnh tỏa đều thay vì thổi thẳng xuống bàn.',
        'Hai tổ máy trung tâm được gom về một bộ điều khiển, quản lý nhà hàng bật tắt theo khu vực thay vì đi từng phòng.',
        'Sau khai trương, hệ thống được bảo trì theo lịch cố định mỗi năm.')[:-6] + '<p>' + more('Số liệu đầy đủ của công trình', 'cong-trinh-tieu-bieu.html#' + k['id']) + '</p></div>', 'sec--white')
    body += sec(stmt('Khách không nhìn thấy trần kỹ thuật. Họ chỉ biết phòng có mát và yên tĩnh hay không.'), 'sec--white')
    body += sec(shead('Chọn kiểu dàn lạnh theo không gian', 'Bốn kiểu phổ biến trong công trình dân dụng.') + table('So sánh bốn kiểu dàn lạnh', ['Kiểu dàn lạnh', 'Hợp với', 'Điểm mạnh', 'Cần lưu ý'], [
        ('Âm trần nối ống gió', 'Sảnh, phòng ăn, phòng họp lớn', 'Giấu hoàn toàn, gió phân bố đều', 'Cần khoảng trần đủ cao và lối vào bảo trì'),
        ('Cassette âm trần', 'Khu làm việc mở, cửa hàng', 'Thổi bốn hướng, tháo lắp nhanh', 'Mặt nạ lộ trên trần'),
        ('Giấu trần mỏng', 'Phòng ngủ, hành lang', 'Chiếm ít chiều cao, chạy êm', 'Cột áp thấp, ống gió phải ngắn'),
        ('Treo tường', 'Phòng nhỏ, phòng kỹ thuật', 'Chi phí thấp, thay thế dễ', 'Lộ thiết bị, gió thổi tập trung')]))
    body += cols('Thi công khi tòa nhà đang có người', ticks([
        'Làm việc ngoài giờ kinh doanh hoặc theo khung giờ ban quản lý cho phép.',
        'Vận chuyển vật tư bằng thang hàng, có lót bảo vệ sàn và vách.',
        'Che phủ nội thất đã hoàn thiện trước khi khoan cắt.',
        'Không vô hiệu hóa đầu báo cháy của khu vực khác khi cô lập khu thi công.',
        'Dọn sạch và bàn giao mặt bằng mỗi cuối ca.']), 'sec--white')
    body += cols('Câu hỏi của chủ mặt bằng', faq([
        ('Trần thấp có làm điều hòa giấu trần được không?', 'Được trong nhiều trường hợp, bằng dàn lạnh loại mỏng và ống gió dẹt. Chúng tôi cần đo cao độ dầm và trần thực tế trước khi trả lời chắc chắn.'),
        ('Thuê mặt bằng trong tòa nhà thì đấu nối vào đâu?', 'Tùy tòa nhà: có nơi cấp sẵn nước lạnh hoặc chỗ đặt dàn nóng, có nơi không. Bạn nên xin bản hướng dẫn thi công nội thất của ban quản lý và gửi cho chúng tôi.'),
        ('Cải tạo nhỏ có cần làm lại phòng cháy không?', 'Nếu vách và trần thay đổi thì vị trí đầu phun, đầu báo gần như chắc chắn phải chỉnh. Mức độ thủ tục do quy định hiện hành và ban quản lý tòa nhà quyết định.'),
        ('Có nên giữ lại máy lạnh cũ của người thuê trước?', 'Nên kiểm tra trước khi quyết định. Máy còn tốt nhưng đặt sai vị trí so với mặt bằng mới thì chi phí dời có thể gần bằng lắp mới.'),
        ('Bao lâu nên bảo trì một lần?', 'Phụ thuộc cường độ sử dụng và môi trường. Bếp và nhà hàng cần dày hơn văn phòng. Lịch cụ thể được ghi trong hợp đồng bảo trì.')]))
    page('giai-phap-mepf-dan-dung.html', 'Giải pháp MEPF dân dụng · Cơ Điện REAL', 'Giải pháp cơ điện MEPF cho nhà hàng, văn phòng, cửa hàng và mặt bằng thương mại của Real M&E.', body + band('Sắp nhận mặt bằng mới?'))


def industrial():
    by = {p['id']: p for p in PROJ}
    body = phead('Giải pháp MEPF công nghiệp', 'Cơ điện cho nhà xưởng, kho và văn phòng nhà máy: làm mát dây chuyền, thông gió, hút khói, kho lạnh.', ['Giải pháp', 'Công nghiệp'])
    body += sec(shead('Mỗi loại nhà máy một ưu tiên', 'Điều chủ đầu tư quan tâm đầu tiên thay đổi theo ngành sản xuất.') + defs([
        ('Xưởng sinh nhiệt lớn', 'Máy ép, lò, dây chuyền cán tỏa nhiệt cả ngày. Ưu tiên là đưa gió mát tới chỗ người đứng và có đường cho khí nóng thoát lên mái.'),
        ('Nhà máy thực phẩm', 'Nhiệt độ và vệ sinh quyết định chất lượng hàng. Kho, phòng đệm và khu chế biến cần các dải nhiệt khác nhau, tách biệt bằng cửa và áp suất.'),
        ('Xưởng gỗ, xưởng có bụi', 'Bụi là rủi ro cháy và sức khỏe. Hút bụi tại nguồn và thông gió chung phải được tính cùng nhau.'),
        ('Kho và trung tâm phân phối', 'Trần cao, diện tích rộng, ít người. Thông gió tự nhiên kết hợp quạt cỡ lớn thường đủ, trừ khu hàng cần kiểm soát nhiệt.'),
        ('Khối văn phòng trong nhà máy', 'Nằm sát xưởng nhưng yêu cầu tiện nghi như cao ốc. Thường tách hẳn một hệ điều hòa riêng.')]), 'sec--white')
    body += sec(shead('Bốn hệ trong một nhà máy', 'Quy mô lớn hơn công trình dân dụng, và mọi thứ phải chạy liên tục.') + vals([
        ('Hệ cơ', 'Cấp gió mát, hút khí nóng, hút khói, kho bảo quản. Đường ống đi trên giàn mái nên tải treo phải được kết cấu chấp thuận.'),
        ('Hệ điện', 'Từ trạm biến áp tới tủ phân phối xưởng và tủ điều khiển thiết bị. Dự phòng công suất cho dây chuyền sẽ lắp thêm.'),
        ('Hệ nước', 'Nước cho sản xuất, sinh hoạt, làm mát; thoát nước mái diện tích lớn; đấu nối về trạm xử lý của nhà máy hoặc khu công nghiệp.'),
        ('Hệ phòng cháy', 'Trạm bơm, bể nước, mạng ống vòng quanh xưởng, đầu phun theo mức nguy hiểm cháy của hàng hóa.')], 2), 'dark')
    lessons = [(by['nox-asean'], 'Xưởng quá rộng để điều hòa. Gió mát bay hơi được dẫn bằng ống tới từng chuyền, còn hai quạt trần cỡ lớn khuấy đều không khí cả gian.'),
               (by['alexandra-home'], 'Khối văn phòng có hơn năm mươi dàn lạnh thuộc hai kiểu khác nhau, chọn theo công năng từng phòng thay vì dùng một kiểu cho tất cả.'),
               (by['ogawa-long-an'], 'Gói việc gồm cả thiết kế, nên không có khoảng hở giữa người vẽ và người lắp.'),
               (by['an-nam-food'], 'Vai trò thầu phụ: nhận gói cơ điện từ tổng thầu, trong đó có việc thay thiết bị cho kho mát.')]
    body += sec(shead('Bài học từ bốn nhà máy', 'Mỗi công trình để lại một điều đáng nhớ.') + '<div class="rows">' + ''.join(
        f'<a href="cong-trinh-tieu-bieu.html#{p["id"]}"{attrs(i % 3)}><h3>{p["short"]}</h3><p>{t}</p>{UPR}</a>' for i, (p, t) in enumerate(lessons)) + '</div>', 'sec--white')
    body += sec(shead('Chọn cách làm mát theo khu vực', 'Một nhà máy thường cần nhiều giải pháp cùng lúc.') + table('Giải pháp làm mát theo khu vực nhà máy', ['Khu vực', 'Giải pháp thường dùng', 'Lý do', 'Điểm cần tính kỹ'], [
        ('Xưởng sản xuất mở', 'Làm mát bay hơi, quạt công nghiệp', 'Diện tích lớn, cửa mở, chi phí điện thấp', 'Độ ẩm mùa mưa và lối thoát gió'),
        ('Văn phòng, phòng họp', 'Điều hòa trung tâm biến tần', 'Nhiều phòng, giờ dùng lệch nhau', 'Vị trí tổ máy và chiều dài ống'),
        ('Phòng tủ điện, phòng máy chủ', 'Điều hòa chạy liên tục, có dự phòng', 'Thiết bị tỏa nhiệt suốt ngày đêm', 'Máy dự phòng và cảnh báo nhiệt độ'),
        ('Kho bảo quản', 'Kho panel cách nhiệt với cụm máy lạnh', 'Cần giữ dải nhiệt cố định', 'Cửa kho, phòng đệm, xả đá')]))
    body += cols('Thi công trong nhà máy đang vận hành', ticks([
        'Lập biện pháp thi công riêng cho từng khu và trình ban an toàn của nhà máy duyệt.',
        'Hàn cắt chỉ làm khi có giấy phép, có người canh lửa và bình chữa cháy tại chỗ.',
        'Việc trên cao gần dây chuyền được che chắn để không rơi vật xuống khu sản xuất.',
        'Cắt điện, cắt nước theo lịch báo trước, ưu tiên ngày nghỉ của nhà máy.',
        'Mọi công nhân vào xưởng đều qua huấn luyện nội quy của chủ nhà máy.']), 'sec--white')
    body += cols('Câu hỏi của ban quản lý nhà máy', faq([
        ('Làm mát bay hơi có làm ẩm hàng hóa không?', 'Hệ này làm tăng độ ẩm trong xưởng. Với hàng nhạy ẩm, cần tính lưu lượng thoát gió kỹ hoặc chọn giải pháp khác cho khu đó.'),
        ('Có thể làm từng giai đoạn theo ngân sách không?', 'Được. Chúng tôi thiết kế tổng thể một lần, đặt sẵn chờ đấu nối, rồi lắp từng khu theo kế hoạch đầu tư.'),
        ('Nhà máy mở rộng thì hệ cũ có dùng tiếp được không?', 'Tùy công suất dự phòng của hệ hiện tại. Chúng tôi khảo sát, đo tải thực tế rồi đề xuất nối thêm hoặc lắp hệ độc lập.'),
        ('Ai chịu trách nhiệm hồ sơ nghiệm thu phòng cháy?', 'Phần hồ sơ thuộc hạng mục chúng tôi thi công do chúng tôi chuẩn bị. Việc nghiệm thu do cơ quan có thẩm quyền thực hiện với chủ đầu tư.')]))
    page('giai-phap-mepf-cong-nghiep.html', 'Giải pháp MEPF công nghiệp · Cơ Điện REAL', 'Giải pháp cơ điện MEPF cho nhà máy, kho và khu công nghiệp của Real M&E.', body + band('Nhà máy của bạn đang nóng ở khu nào?'))


# ---------- Tin tức trong ngành ----------
ARTS = [
    ('cooling-pad', 'Cooling pad và quạt big-fan: làm mát nhà xưởng không cần điều hòa',
     ['Nhà xưởng vài nghìn mét vuông, mái tôn, cửa mở liên tục thì điều hòa nén khí gần như không khả thi về tiền điện. Cách phổ biến là làm mát bay hơi: không khí ngoài trời được hút qua tấm cooling pad ướt, nước bay hơi lấy bớt nhiệt, rồi luồng khí mát theo ống gió tới từng vị trí làm việc.',
      'Hệ này hạ nhiệt tốt nhất khi trời nóng và khô. Vào mùa ẩm, mức giảm nhiệt thấp hơn, nên thiết kế cần tính theo điều kiện xấu nhất của địa phương chứ không theo ngày đẹp trời.',
      'Quạt trần công nghiệp cỡ lớn, thường gọi là big-fan, không làm lạnh không khí. Nó tạo luồng gió chậm trên diện rộng, giúp người lao động thấy mát hơn và đẩy khí nóng khỏi vùng làm việc.',
      'Điểm phải chốt sớm là đường thoát khí. Cấp bao nhiêu gió vào thì phải có lối cho bấy nhiêu gió ra, nếu không xưởng sẽ bí và ẩm.']),
    ('vrf-van-phong-nha-may', 'VRF cho văn phòng nhà máy: khi nào nên chọn',
     ['VRF, còn gọi là VRV, là hệ điều hòa trung tâm dùng môi chất lạnh: một tổ máy ngoài trời nối với nhiều dàn lạnh trong nhà, mỗi phòng chỉnh nhiệt độ riêng. Máy nén biến tần chạy theo tải thực, nên tiết kiệm điện khi các phòng không dùng cùng lúc.',
      'Hệ này hợp với khối văn phòng có nhiều phòng nhỏ và mặt tiền cần gọn, vì chỉ có vài tổ máy đặt trên mái.',
      'Máy cục bộ rẻ hơn lúc đầu nhưng mỗi phòng một dàn nóng, khó quản lý khi vượt quá vài chục phòng. Chiller hợp với tải rất lớn và chạy liên tục, đổi lại cần phòng máy, bơm và người vận hành.',
      'Với VRF, chiều dài ống gas và chênh cao giữa dàn nóng với dàn lạnh có giới hạn theo từng hãng. Chỗ đặt tổ máy vì thế phải được quyết định cùng lúc với mặt bằng kiến trúc.']),
    ('shop-drawing-combine', 'Shop drawing và combine: vì sao phải vẽ trước khi lắp',
     ['Bản vẽ thiết kế cho biết hệ thống cần gì. Shop drawing cho biết lắp như thế nào: cao độ từng đoạn ống, vị trí giá đỡ, kích thước thật của thiết bị sẽ mua, chi tiết xuyên sàn và xuyên tường.',
      'Combine là bước chồng shop drawing của các hệ lên nhau và lên kết cấu. Trần kỹ thuật là nơi ống gió, ống nước, ống chữa cháy và máng cáp tranh nhau từng centimet.',
      'Va chạm phát hiện trên bản vẽ chỉ tốn một buổi họp. Va chạm phát hiện ngoài công trường tốn vật tư, nhân công và tiến độ.',
      'Bản vẽ combine tốt còn chừa khoảng trống để bảo trì: mở được nắp thăm, rút được phin lọc, thay được van mà không phải tháo hệ khác.']),
    ('kho-lanh', 'Kho mát, kho lạnh, kho đông: ba dải nhiệt, ba cách đầu tư',
     ['Ba tên gọi này hay bị dùng lẫn. Cách phân biệt đơn giản nhất là nhìn vào nhiệt độ giữ trong kho và loại hàng bên trong.',
      'Kho mát thường giữ nhiệt độ trên 0 độ C, dùng cho rau quả, sữa, dược phẩm. Kho đông giữ sâu dưới 0 độ, phổ biến quanh âm 18 độ C hoặc thấp hơn, cho thịt, thủy sản và hàng đông lạnh. Kho lạnh là cách gọi chung cho cả hai, đôi khi chỉ riêng dải ở giữa.',
      'Nhiệt độ càng thấp thì vỏ kho càng dày, cụm máy càng lớn và tiền điện càng cao. Vì vậy câu hỏi đầu tiên luôn là hàng gì, giữ bao lâu, chứ chưa phải kho rộng bao nhiêu.',
      'Hai chi tiết nhỏ quyết định hóa đơn điện là cửa kho và phòng đệm. Cửa mở lâu hoặc không có phòng đệm thì hơi ẩm tràn vào, dàn lạnh đóng tuyết và máy phải xả đá liên tục.']),
    ('nghiem-thu', 'Nghiệm thu hệ cơ điện: chủ đầu tư nên xem gì',
     ['Bạn không cần là kỹ sư để nghiệm thu có trách nhiệm. Chỉ cần yêu cầu nhà thầu cho xem bằng chứng của từng bước dưới đây.',
      'Thứ nhất là biên bản thử: thử áp đường ống nước và chữa cháy, thử kín đường ống gas, đo điện trở cách điện của cáp. Mỗi biên bản có ngày, giá trị đo và chữ ký.',
      'Thứ hai là kết quả chạy thử có tải: nhiệt độ từng phòng sau một khoảng thời gian vận hành, lưu lượng gió tại miệng thổi, dòng điện của máy nén và bơm so với thông số nhà sản xuất.',
      'Thứ ba là bộ hồ sơ bàn giao: bản vẽ hoàn công đúng với thực tế, hướng dẫn vận hành, phiếu bảo hành thiết bị và lịch bảo trì đề nghị. Thiếu bộ này, người vận hành sau này sẽ phải đoán.']),
    ('hut-khoi', 'Thông gió và hút khói: hai hệ dễ nhầm với nhau',
     ['Cả hai đều có quạt và ống, nhưng mục đích khác hẳn. Thông gió chạy hằng ngày để đổi không khí cũ lấy không khí mới. Hút khói chỉ chạy khi có cháy, để kéo khói khỏi hành lang và lối thoát cho người kịp ra ngoài.',
      'Vì làm việc trong đám cháy, quạt và ống hút khói phải chịu được nhiệt độ cao trong một khoảng thời gian quy định. Nguồn điện cấp cho chúng cũng phải được ưu tiên, không cắt cùng nguồn sinh hoạt.',
      'Hệ hút khói thường đi kèm hệ cấp khí bù hoặc tăng áp cầu thang. Hút mà không bù thì cửa thoát hiểm sẽ bị hút chặt, rất khó mở.',
      'Trong một số thiết kế, hai hệ dùng chung đường ống và chuyển chế độ bằng van. Cách này tiết kiệm không gian trần nhưng chỉ hợp lệ khi đáp ứng quy định phòng cháy hiện hành, nên phải được thẩm duyệt.']),
    ('bao-tri-dieu-hoa', 'Một buổi bảo trì điều hòa trung tâm gồm những việc gì',
     ['Bảo trì không phải là xịt rửa cho sạch. Một buổi làm đúng gồm ba nhóm việc: làm sạch, đo đạc và ghi chép.',
      'Làm sạch là phần ai cũng thấy: lưới lọc, dàn trao đổi nhiệt, máng và ống nước ngưng. Ống nước ngưng tắc là nguyên nhân phổ biến nhất khiến trần bị ố.',
      'Đo đạc là phần quyết định tuổi thọ máy: áp suất môi chất, dòng điện máy nén, nhiệt độ gió vào và ra. Số đo lệch khỏi lần trước là dấu hiệu sớm của rò rỉ hoặc linh kiện sắp hỏng.',
      'Ghi chép biến mỗi buổi bảo trì thành dữ liệu. Sau vài kỳ, sổ theo dõi cho biết thiết bị nào xuống cấp nhanh và khi nào nên lên kế hoạch thay, thay vì chờ máy dừng giữa mùa nóng.']),
]


def knowledge():
    toc = shead('Đọc các bài này thế nào', 'Mỗi bài trả lời một câu hỏi, đọc riêng lẻ được.') + vals([('Dành cho người ra quyết định', 'Không công thức, không bảng tra. Chỉ có điều bạn cần biết để hỏi đúng nhà thầu.'), ('Viết từ loại việc đã làm', 'Chủ đề được chọn theo những hệ thống xuất hiện trong hồ sơ công trình của công ty.'), ('Không thay cho thiết kế', 'Mỗi công trình có điều kiện riêng. Con số cụ thể phải do kỹ sư tính.')])
    arts = ''.join(f'<article class="art" id="{i}"><h2{attrs(r="wipe")}>{t}</h2><div class="prose"{attrs(1)}>{"".join(f"<p>{p}</p>" for p in ps)}</div></article>' for i, t, ps in ARTS)
    body = phead('Tin tức trong ngành', 'Bảy bài kỹ thuật viết cho chủ đầu tư, không viết cho kỹ sư. Nội dung mang tính tham khảo chung, không thay cho thiết kế của từng công trình.', ['Giải pháp', 'Tin tức trong ngành'])
    body += sec(toc + arts + note('Các bài trên do đội nội dung soạn từ kiến thức phổ thông của ngành, chờ kỹ sư công ty rà soát trước khi công bố chính thức.'), 'sec--white')
    page('tin-tuc-trong-nganh.html', 'Tin tức trong ngành · Cơ Điện REAL', 'Bài viết kỹ thuật về làm mát nhà xưởng, điều hòa VRF, bản vẽ phối hợp, kho lạnh, nghiệm thu, hút khói và bảo trì.', body + band('Có câu hỏi kỹ thuật chưa thấy ở đây?'))


# ---------- Video thi công ----------
def video():
    body = phead('Video thi công', 'Trang này dành cho hình ảnh thật từ công trường. Hiện chưa có video nào, nên chúng tôi mô tả bằng chữ những gì bạn sẽ thấy.', ['Giải pháp', 'Video thi công'])
    body += sec(shead('Sáu loại video sẽ đăng', 'Mỗi loại trả lời một câu hỏi chủ đầu tư thường đặt ra.') + defs([
        ('Lắp ống gió', 'Ống được gia công, treo lên giá và bọc bảo ôn ra sao trước khi trần đóng lại.'),
        ('Hàn ống đồng và thử kín', 'Mối hàn có thổi ni-tơ, sau đó cả tuyến được nén áp và giữ qua đêm để tìm rò rỉ.'),
        ('Kéo cáp và đấu tủ điện', 'Cáp đi trên thang máng, đánh số hai đầu, đấu vào thiết bị đóng cắt theo sơ đồ.'),
        ('Chạy thử và cân chỉnh', 'Đo gió, đo nhiệt, chỉnh van cho tới khi từng phòng đạt thông số.'),
        ('Một buổi bảo trì định kỳ', 'Vệ sinh lưới lọc, kiểm tra áp suất gas, siết lại đầu cốt, ghi sổ theo dõi.'),
        ('Ngày bàn giao', 'Chủ đầu tư bật hệ thống lần đầu, nhận hồ sơ và nghe hướng dẫn vận hành.')]), 'sec--white')
    body += sec(stmt('Trần đóng lại rồi thì không ai thấy chất lượng nữa. Vì vậy cần quay lại trước lúc đó.'))
    body += sec(shead('Một công trình cơ điện qua tám cảnh', 'Thứ tự bạn sẽ thấy nếu đứng ở công trường từ ngày đầu tới ngày cuối.') + steps([
        ('Định vị', 'Mặt bằng còn trống. Thợ bắn mực lên sàn và trần để đánh dấu tuyến ống, vị trí thiết bị.'),
        ('Giá đỡ', 'Ty ren và thanh đỡ được khoan treo lên trần theo dấu đã bắn, cách đều nhau.'),
        ('Tuyến chính', 'Ống gió, ống nước và máng cáp cỡ lớn lên trước, chiếm tầng cao nhất của trần.'),
        ('Tuyến nhánh', 'Các ống nhỏ rẽ về từng phòng, luồn dưới tuyến chính theo cao độ đã thống nhất.'),
        ('Thiết bị', 'Dàn lạnh, quạt, bơm và tủ điện được đưa vào vị trí, cân chỉnh thăng bằng.'),
        ('Đấu nối', 'Ống nối vào thiết bị, cáp nối vào tủ. Mỗi điểm nối được dán nhãn.'),
        ('Thử nghiệm', 'Nước được bơm vào ống, khí được nén vào đường gas, đồng hồ được theo dõi nhiều giờ.'),
        ('Hoàn thiện', 'Trần đóng, miệng gió và mặt công tắc lắp vào. Hệ thống chạy lần đầu trước mặt chủ đầu tư.')]), 'sec--white')
    body += cols('Quy ước khi quay phim trên công trường', '<div>' + ticks([
        'Chỉ quay khi chủ đầu tư đồng ý bằng văn bản.',
        'Không ghi hình dây chuyền, sản phẩm hay tài liệu của chủ nhà máy.',
        'Người quay tuân thủ bảo hộ như mọi công nhân.',
        'Không dàn dựng: quay đúng việc đang làm, đúng tiến độ thật.']) + note('Bốn quy ước này là đề xuất, chờ công ty thông qua.') + '</div>')
    body += sec(shead('Trong lúc chờ video', 'Ba chỗ trên site có thông tin gần nhất với hình ảnh thật.') + '<div class="rows">' + ''.join(
        f'<a href="{h}"{attrs(i)}><h3>{t}</h3><p>{d}</p>{UPR}</a>' for i, (t, d, h) in enumerate([
            ('Hồ sơ công trình', 'Số liệu kỹ thuật của từng dự án và chỗ dành cho ảnh.', 'cong-trinh-tieu-bieu.html'),
            ('Bài viết kỹ thuật', 'Giải thích bằng lời các kỹ thuật sẽ xuất hiện trong video.', 'tin-tuc-trong-nganh.html'),
            ('Trang tư vấn', 'Quy trình làm việc và mẫu gửi yêu cầu.', 'tu-van.html')])) + '</div>', 'sec--white')
    body += cols('Hỏi nhanh về video', faq([
        ('Vì sao chưa có video nào?', 'Site mới vừa dựng và công ty chưa bàn giao tư liệu hình ảnh. Chúng tôi không dùng video minh họa lấy từ nguồn khác.'),
        ('Tôi có thể xin video riêng của một công trình tương tự không?', 'Hãy gửi yêu cầu và nói rõ loại công trình. Nếu chủ đầu tư bên đó đồng ý, chúng tôi sẽ chia sẻ.'),
        ('Video dài bao lâu?', 'Ngắn, mỗi đoạn tập trung vào một công đoạn để bạn xem được trên điện thoại.'),
        ('Video có thay được buổi tham quan thực tế không?', 'Không hẳn. Video cho thấy cách làm, còn đi thực tế cho bạn nghe độ ồn, cảm nhận luồng gió và hỏi trực tiếp người vận hành.')]))
    page('video-thi-cong.html', 'Video thi công · Cơ Điện REAL', 'Video thi công, chạy thử và bảo trì hệ thống cơ điện của Real M&E, cùng mô tả các giai đoạn trên công trường.', body + band('Muốn xem một công trình giống của bạn?'))


# ---------- Công trình tiêu biểu ----------
def projects():
    cs = ''
    for p in PROJ:
        facts = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['facts'])
        cs += f'''<article class="case c-{p['c']}" id="{p['id']}"><div class="case__ph"{attrs(r='shut')}>{ph(p)}</div>
  <div{attrs(1)}><h2>{p['name']}</h2><p class="where">{p['where']}</p><p class="what">{p['what']}</p><dl class="facts">{facts}</dl></div></article>'''
    body = phead('Công trình tiêu biểu', 'Hồ sơ năm công trình đã thi công, kèm số liệu kỹ thuật đã công bố.', ['Công trình tiêu biểu'])
    body += sec(cs, 'sec--white').replace('<section class="sec sec--white">', '<section class="sec sec--white" style="padding-top:0">', 1)
    body += sec(shead('Phân loại nhanh', 'Xem công trình nào gần với nhu cầu của bạn nhất.') + defs([
        ('Theo loại công trình', 'Bốn nhà máy trong khu, cụm công nghiệp và một nhà hàng trong nội thành.'),
        ('Có làm thiết kế', 'Hai công trình: một nhà máy ở Long An và nhà hàng ở Quận 3.'),
        ('Làm thầu phụ', 'Một công trình, nhà máy thực phẩm tại Cần Thơ.'),
        ('Có bảo trì sau bàn giao', 'Một công trình đã công bố lịch bảo trì: hai lần mỗi năm.'),
        ('Hãng thiết bị đã lắp', 'Midea và GREE cho điều hòa trung tâm. Hãng của các công trình còn lại chưa được công bố.')]), 'sec--white')
    body += sec(shead('Cách đọc các thông số', 'Vài thuật ngữ xuất hiện trong hồ sơ.') + defs([
        ('kW và HP', 'Hai đơn vị cùng chỉ công suất lạnh. Một HP lạnh xấp xỉ 2,8 kW.'),
        ('Tổ máy', 'Cụm máy nén và dàn trao đổi nhiệt đặt ngoài trời, thường trên mái.'),
        ('Dàn lạnh', 'Thiết bị thổi gió lạnh trong phòng. Một tổ máy kéo được nhiều dàn.'),
        ('Trọn gói', 'Nhà thầu lo cả vật tư, nhân công và bản vẽ, chủ đầu tư nhận hệ thống đã chạy.'),
        ('Big-fan', 'Quạt trần đường kính vài mét, quay chậm, đẩy gió cho cả gian xưởng.')]))
    page('cong-trinh-tieu-bieu.html', 'Công trình tiêu biểu · Cơ Điện REAL', 'Hồ sơ năm công trình cơ điện Real M&E đã thi công tại Bình Phước, Đồng Nai, Long An, Cần Thơ và TP. Hồ Chí Minh.', body + band('Công trình của bạn giống hồ sơ nào ở trên?'))


# ---------- Tin tức ----------
def news():
    briefs = [
        ('kuaijiezhao-q3', 'KuaiJieZhao: nhà hàng đã khai trương, hệ điều hòa bước sang giai đoạn bảo trì', ['Nhà hàng lẩu trên đường Võ Văn Tần khai trương vào tháng 7 năm 2024, với hệ điều hòa trung tâm và thông gió do Real M&amp;E tư vấn thiết kế và lắp đặt.', 'Theo hợp đồng, đội kỹ thuật trở lại hai lần mỗi năm để chăm sóc hệ thống.']),
        ('nox-asean', 'NOX Asean: ba chuyền sản xuất có gió mát', ['Tại nhà máy sàn vinyl ở Nhơn Trạch, hệ cấp gió mát bay hơi cho ba chuyền sản xuất đã lắp xong, cùng hai quạt trần sải cánh hơn bảy mét.', 'Trong các hồ sơ có ghi diện tích, đây là nhà máy rộng nhất.']),
        ('alexandra-home', 'Alexandra Home: khối văn phòng nhà máy hoàn tất điều hòa', ['Bốn tổ máy trung tâm đặt ngoài trời phục vụ toàn bộ sảnh, phòng họp và khu làm việc của khối văn phòng tại Đồng Phú.', 'Gói việc gồm cả bản vẽ thi công và phối hợp với các hệ khác trên trần.']),
        ('ogawa-long-an', 'Ogawa Long An: từ bản vẽ tới bàn giao', ['Ở Bến Lức, chúng tôi đảm nhận cả khâu thiết kế lẫn thi công cho hệ lạnh và hệ hút khói của nhà máy.', 'Phần thiết kế bao gồm điều hòa và thông gió cho xưởng lẫn văn phòng.']),
        ('an-nam-food', 'An Nam Food: phối hợp cùng tổng thầu tại Cần Thơ', ['Trong dự án nhà máy thực phẩm ở Ô Môn, Real M&amp;E làm thầu phụ cơ điện dưới sự điều hành của Ánh Dương Building.', 'Hạng mục gồm thông gió, hút khói, kho lạnh mới và thay thiết bị cho kho mát hiện hữu.'])]
    items = ''.join(f'<article class="art" id="tin-{i}"><h2{attrs(r="wipe")}>{t}</h2><div class="prose"{attrs(1)}>{"".join(f"<p>{p}</p>" for p in ps)}<p>{more("Hồ sơ " + n_, "cong-trinh-tieu-bieu.html#" + i)}</p></div></article>' for (i, t, ps), n_ in zip(briefs, ['KuaiJieZhao', 'NOX Asean', 'Alexandra Home', 'Ogawa Long An', 'An Nam Food']))
    body = phead('Tin tức', 'Tin về công trình và hoạt động của Real M&amp;E.', ['Tin tức'])
    body += cols('Website mới của Real M&amp;E', prose(
        'Trang web này thay cho trang cũ của công ty. Điểm khác lớn nhất: không còn danh mục sản phẩm và giá bán. Toàn bộ nội dung giờ nói về việc chúng tôi làm, tức thi công hệ thống cơ điện cho công trình.',
        'Một số mục còn để trống và ghi rõ đang chờ tư liệu. Chúng tôi chọn cách đó thay vì lấp bằng nội dung chưa kiểm chứng.'), 'sec--white')
    body += sec(items + note('Năm bản tin trên được viết lại từ hồ sơ công trình đã công bố, chưa có ngày đăng. Công ty cần duyệt và bổ sung mốc thời gian.'))
    body += sec(stmt('Tin đáng đăng là tin có số liệu kiểm chứng được.'), 'sec--white')
    body += cols('Cách chúng tôi viết tin', ticks([
        'Không dùng số ước lượng. Con số nào xuất hiện cũng có trong hồ sơ.',
        'Chỉ nêu tên chủ đầu tư khi họ đồng ý.',
        'Mỗi tin dẫn về hồ sơ công trình tương ứng để bạn đối chiếu.',
        'Tin sai được sửa công khai, có ghi ngày sửa.',
        'Không đăng bài quảng cáo sản phẩm.']), 'dark')
    body += sec(shead('Mục này sẽ đăng gì', 'Bốn loại tin bạn có thể chờ đợi.') + defs([
        ('Khởi công và bàn giao', 'Thông báo khi một công trình bắt đầu hoặc được đưa vào sử dụng.'),
        ('Hoạt động công ty', 'Đào tạo, hội thảo kỹ thuật, hợp tác với hãng thiết bị.'),
        ('Tuyển dụng', 'Vị trí đang mở cho kỹ sư và thợ lành nghề.'),
        ('Thông báo tới khách hàng', 'Lịch nghỉ lễ, thay đổi đầu mối liên hệ, lịch bảo trì tập trung.')]), 'sec--white')
    page('tin-tuc.html', 'Tin tức · Cơ Điện REAL', 'Tin tức về công trình và hoạt động của Real M&E.', body + band('Muốn công trình của bạn là bản tin tiếp theo?'))


# ---------- Tư vấn ----------
def consult():
    body = phead('Tư vấn', 'Hỏi đáp, quy trình làm việc và mẫu gửi yêu cầu. Một kỹ sư sẽ là đầu mối của bạn từ buổi khảo sát đầu tiên.', ['Tư vấn'])
    body += cols('Hỏi đáp về dịch vụ', faq([
        ('Real M&amp;E nhận thi công những hệ nào?', 'Bốn hệ cơ điện của công trình: cơ, điện, cấp thoát nước và phòng cháy chữa cháy. Bạn có thể giao cả bốn hoặc từng hệ riêng.'),
        ('Có nhận gói thầu phụ cho tổng thầu không?', 'Có. Chúng tôi từng là thầu phụ cơ điện cho một tổng thầu trong dự án nhà máy thực phẩm tại Cần Thơ.'),
        ('Công ty có làm thiết kế không, hay chỉ thi công theo bản vẽ có sẵn?', 'Cả hai. Nếu bạn đã có thiết kế, chúng tôi lập bản vẽ thi công và lắp đặt theo đó. Nếu chưa, chúng tôi thiết kế từ đầu.'),
        ('Sau khi bàn giao có bảo trì không?', 'Có. Tần suất bảo trì do hai bên thống nhất và ghi vào hợp đồng.'),
        ('Ngoài các tỉnh đã làm, công ty có nhận công trình ở nơi khác không?', 'Hãy gửi địa điểm cho chúng tôi. Mỗi trường hợp được trả lời riêng sau khi xem quy mô và tiến độ.'),
        ('Tôi chưa có bản vẽ thì bắt đầu từ đâu?', 'Từ một buổi khảo sát. Kỹ sư đo hiện trạng, ghi nhận nhu cầu, rồi dựng mặt bằng sơ bộ làm cơ sở cho thiết kế.')]), 'sec--white')
    body += sec(shead('Quy trình tư vấn và thi công', 'Sáu bước, từ cuộc gọi đầu tiên tới khi hệ thống chạy ổn định.') + steps([
        ('Khảo sát', 'Kỹ sư tới công trình hoặc làm việc trên bản vẽ để nắm công năng, tải và điều kiện lắp đặt.'),
        ('Thiết kế và dự toán', 'Đề xuất phương án kỹ thuật, chủng loại thiết bị và khối lượng vật tư cho từng hệ.'),
        ('Bản vẽ thi công và phối hợp', 'Vẽ chi tiết lắp đặt, chồng bản vẽ các hệ lên kết cấu để xử lý va chạm.'),
        ('Thi công', 'Đưa vật tư, nhân lực vào công trường và lắp đặt theo bản vẽ đã duyệt.'),
        ('Chạy thử và nghiệm thu', 'Vận hành thử, hiệu chỉnh, bàn giao hồ sơ và hướng dẫn sử dụng.'),
        ('Bảo trì và bảo hành', 'Chăm sóc định kỳ theo lịch, xử lý sự cố trong thời hạn bảo hành.')]))
    body += cols('Chuẩn bị gì trước buổi khảo sát', ticks([
        'Bản vẽ mặt bằng, mặt cắt, càng mới càng tốt.',
        'Công năng từng khu vực và số người sử dụng dự kiến.',
        'Danh sách máy móc sinh nhiệt hoặc cần cấp điện, cấp nước riêng.',
        'Ngày bạn cần hệ thống hoạt động.',
        'Yêu cầu riêng về hãng thiết bị, nếu có.',
        'Tên người có quyền quyết định về kỹ thuật phía bạn.']))
    body += sec(shead('Sau khi bạn gửi yêu cầu', 'Ba việc diễn ra trước khi có báo giá.') + defs([
        ('Gọi lại xác nhận', 'Một kỹ sư liên hệ để hỏi thêm về công năng và hẹn lịch.'),
        ('Xem hiện trạng', 'Tới công trình, hoặc đọc bản vẽ nếu công trình chưa xây.'),
        ('Gửi đề xuất', 'Phương án kỹ thuật, khối lượng và giá được gửi kèm tiến độ dự kiến.')]), 'dark')
    body += sec(shead('Quy trình bảo hành', 'Bốn bước khi hệ thống gặp sự cố trong thời hạn bảo hành.') + steps([
        ('Thời hạn theo hợp đồng', 'Thời hạn bảo hành thiết bị và phần lắp đặt được ghi rõ trong hợp đồng của từng công trình.'),
        ('Tiếp nhận sự cố', 'Bạn gọi điện hoặc gửi email, kèm tên công trình và mô tả hiện tượng.'),
        ('Kiểm tra tại chỗ', 'Kỹ thuật viên kiểm tra, xác định nguyên nhân và phạm vi bảo hành.'),
        ('Khắc phục và ghi nhận', 'Sửa chữa hoặc thay thế, chạy thử lại và lập biên bản cho chủ đầu tư.')]), 'sec--white')
    body = body.replace('<!--after-->', '')
    page('tu-van.html', 'Tư vấn · Cơ Điện REAL', 'Hỏi đáp về dịch vụ cơ điện MEPF, quy trình tư vấn, thi công, bảo hành và mẫu gửi yêu cầu tư vấn tới Real M&E.', body + rfq('Gửi yêu cầu tư vấn'))


if __name__ == '__main__':
    home(); about(); fields(); policy(); civil(); industrial(); knowledge(); video(); projects(); news(); consult()
    print('built', len([f for f in os.listdir(OUT) if f.endswith('.html')]), 'pages')
