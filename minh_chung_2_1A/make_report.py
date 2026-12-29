# -*- coding: utf-8 -*-
"""Bao cao danh gia rui ro Case Study 2.1A - Sao Viet (Word)."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_build"))
from docx.enum.section import WD_SECTION
from docx.shared import Cm

import docx_helpers as DH
from docx_helpers import (add_figure, add_table, bullet, h, new_document, note, p,
                          page_break, setup_header_footer, add_toc, set_orientation,
                          _cell_margins, _fixed_layout, _set_cell)

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "ket_qua_phan_tich.json"), encoding="utf-8") as f:
    D = json.load(f)

ASSETS, FINDINGS, RANKING, SCENARIOS, PLAN, TIMELINE = (
    D["assets"], D["findings"], D["ranking"], D["scenarios"], D["plan"], D["timeline"])
OUT = os.path.join(os.path.dirname(BASE), "Bao_cao_Case_study_2.1A.docx")


def risk_level(r):
    if r <= 4: return "Thấp"
    if r <= 9: return "Trung bình"
    if r <= 14: return "Cao"
    return "Rất cao"


doc = new_document()
setup_header_footer(doc, "An toàn thông tin - Case study 2.1A - Nhóm đánh giá rủi ro")

# =============================================================== BIA
for _ in range(2):
    p(doc, "", space_after=6)
p(doc, "TRƯỜNG ĐẠI HỌC", size=12.5, bold=True, align="center", space_after=0)
p(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=12.5, bold=True, align="center", space_after=0)
p(doc, "Học phần: An toàn thông tin", size=11.5, italic=True, align="center", space_after=0)
p(doc, "", space_after=14)
p(doc, "BÁO CÁO ĐÁNH GIÁ RỦI RO", size=20, bold=True, align="center", space_after=2)
p(doc, "Case study 2.1A - Chương 2", size=13, bold=True, align="center", space_after=0)
p(doc, "Nền tảng tư duy và quản trị rủi ro An toàn thông tin", size=12, align="center", space_after=16)
p(doc, "ỨNG PHÓ MÃ ĐỘC TỐNG TIỀN", size=17, bold=True, align="center", space_after=0)
p(doc, "TẠI DOANH NGHIỆP BÁN LẺ SAO VIỆT", size=17, bold=True, align="center", space_after=4)
p(doc, "Phân tích CIA và Parkerian Hexad, sổ đăng ký rủi ro, ưu tiên lỗ hổng và phục hồi 24 giờ",
  size=11.5, italic=True, align="center", space_after=20)

info = [("Nhóm thực hiện", "Tổ đánh giá rủi ro - Nhóm 03 / Lớp ATTT"),
        ("Thành viên", "Nguyễn Văn A, Trần Thị B, Lê Văn C"),
        ("Giảng viên hướng dẫn", "Th.S ..."),
        ("Hình thức nộp", "Báo cáo Word, xuất kèm bản PDF"),
        ("Ngày hoàn thành", "29/12/2026")]
t = doc.add_table(rows=0, cols=2)
t.style = "Table Grid"
t.alignment = 1
_fixed_layout(t)
_cell_margins(t, 0.15, 0.15, 0.06, 0.06)
for label, value in info:
    row = t.add_row()
    row.cells[0].width, row.cells[1].width = Cm(4.6), Cm(8.4)
    _set_cell(row.cells[0], label, 10.5, bold=True)
    _set_cell(row.cells[1], value, 10.5)
p(doc, "", space_after=8)
note(doc, "Cam kết: toàn bộ dữ liệu quét, nhật ký, tài sản và kịch bản trong báo cáo là dữ liệu giả lập "
          "do nhóm xây dựng theo 15 phát hiện của đề bài; không sử dụng dữ liệu thật của doanh nghiệp.",
     size=9.5)
page_break(doc)

# =============================================================== MUC LUC
p(doc, "MỤC LỤC", size=14, bold=True, align="center", space_after=8)
add_toc(doc)
p(doc, "", space_after=6)
p(doc, "DANH MỤC HÌNH VÀ BẢNG", size=12.5, bold=True, space_after=4)
for line in [
    "Hình 1. Sơ đồ phụ thuộc dịch vụ của Sao Việt (MH-01)",
    "Hình 2. Dòng thời gian 24 giờ đầu và lộ trình 30/60/90 ngày (MH-06)",
    "Bảng 1. Tài sản trọng yếu, chủ sở hữu, RTO/RPO (MH-01)  |  Bảng 2. Ma trận phụ thuộc dịch vụ",
    "Bảng 3. Sáu thuộc tính Parkerian Hexad  |  Bảng 4. Phân biệt bốn trạng thái mất mát",
    "Bảng 5. Thang điểm rủi ro  |  Bảng 6. Sổ đăng ký 10 rủi ro: vốn có và còn lại (MH-02)",
    "Bảng 7. Đối chiếu CVSS và ưu tiên bối cảnh  |  Bảng 8. 15 phát hiện quét (MH-03)",
    "Bảng 9. Năm ưu tiên cao nhất (MH-03)  |  Bảng 10. Kế hoạch xử lý (MH-04)",
    "Bảng 11. Kiểm thử khôi phục từ bản sao cách ly (MH-05)",
    "Bảng 12. Dòng thời gian 24 giờ đầu (MH-06)  |  Bảng 13. Đối chiếu minh chứng",
]:
    p(doc, line, size=10, space_after=1, left_indent=0.4)
page_break(doc)

# =============================================================== 1
h(doc, "1. Bối cảnh, mục tiêu và nguyên tắc đánh giá", 1)
h(doc, "1.1. Tóm tắt tình huống", 2)
p(doc, "Doanh nghiệp bán lẻ Sao Việt vận hành 35 cửa hàng kết nối về trung tâm dữ liệu với 12 máy chủ, "
       "420 máy trạm và 35 thiết bị cửa hàng. Cuối tuần, một tài khoản quản trị bị chiếm đoạt và nhiều "
       "máy chủ bị mã hóa. Hệ thống bán hàng vẫn hoạt động cục bộ trong sáu giờ, nhưng đồng bộ tồn "
       "kho, báo cáo tài chính và cổng thương mại điện tử bị dừng. Đối tượng tấn công tuyên bố đã lấy "
       "dữ liệu khách hàng, nhưng doanh nghiệp chưa có bằng chứng xác nhận.", indent_first=0.6)
p(doc, "Nhóm đóng vai tổ đánh giá rủi ro, có nhiệm vụ xác định ưu tiên phục hồi và kế hoạch xử lý rủi ro "
       "có thể kiểm chứng, trả lời đầy đủ sáu yêu cầu và sáu minh chứng MH-01 đến MH-06 của đề bài.",
  indent_first=0.6)

h(doc, "1.2. Năm dữ kiện then chốt và hệ quả đánh giá", 2)
add_table(doc, ["Dữ kiện đề bài", "Hệ quả trực tiếp đối với đánh giá"],
          [["Danh mục tài sản chưa cập nhật 6 tháng; 12 máy chủ, 420 máy trạm, 35 TB cửa hàng",
            "Không thể chứng minh phạm vi ảnh hưởng; phải lập lại danh mục và gắn chủ sở hữu, RTO/RPO"],
           ["Sao lưu trực tuyến dùng cùng miền quản trị; bản ngoại tuyến gần nhất cách 7 ngày",
            "Sao lưu trực tuyến KHÔNG đủ tư cách là kiểm soát hiệu quả; RPO thực tế 7 ngày, không đáp ứng nghiệp vụ"],
           ["MFA mới áp dụng cho VPN, chưa áp dụng cho tài khoản quản trị nội bộ",
            "Kiểm soát bù cho mạng không bù được cho chiếm đoạt danh tính đặc quyền"],
           ["15 phát hiện quét, CVSS 4,3 đến 9,8; 3 phát hiện trên tài sản công khai Internet",
            "Không được xếp ưu tiên theo CVSS đơn thuần; phải cộng phơi bày, giá trị tài sản và kiểm soát bù"],
           ["Đối tượng tuyên bố đã lấy dữ liệu khách hàng, chưa có bằng chứng",
            "Ghi nhận là GIẢ THUYẾT, không kết luận rò rỉ; xác định log egress/DNS cần điều tra"]],
          widths=[7.4, 8.8], font_size=8.0,
          cap="Bảng 0. Dữ kiện và hệ quả đánh giá")

h(doc, "1.3. Nguyên tắc phương pháp", 2)
for txt in [
    "Phân biệt rõ sự kiện đã xác nhận, giả thuyết và nội dung cần kiểm chứng ở mọi bảng và dòng thời gian.",
    "Ưu tiên phục hồi theo tác động nghiệp vụ (RTO/RPO), không theo thứ tự bật nguồn kỹ thuật.",
    "Tách riêng bốn luồng hành động: cô lập, bảo toàn bằng chứng, phục hồi và truyền thông, để việc khôi phục không làm mất dấu vết điều tra.",
    "Bản sao lưu chỉ được coi là kiểm soát hiệu quả khi có bằng chứng cách ly danh tính và kết quả kiểm thử khôi phục (MH-05).",
]:
    bullet(doc, txt)
note(doc, "Mọi con số CVSS, kịch bản và nhật ký trong báo cáo là dữ liệu giả lập do nhóm xây dựng nhất quán "
          "với 15 phát hiện của đề bài; file nguồn nằm trong thư mục minh_chung_2_1A/raw.")

# =============================================================== 2
h(doc, "2. Danh mục tài sản trọng yếu và phụ thuộc dịch vụ (MH-01)", 1)
h(doc, "2.1. Tiêu chí xác định RTO và RPO", 2)
p(doc, "RTO (Recovery Time Objective) là thời gian tối đa được phép gián đoạn dịch vụ; RPO (Recovery Point "
       "Objective) là lượng dữ liệu tối đa được phép mất. Nhóm gắn RTO/RPO với tác động nghiệp vụ: bán "
       "hàng tại cửa hàng còn chạy cục bộ nên RTO 60 phút nhưng RPO 15 phút để đồng bộ đơn hàng; tài "
       "chính không chấp nhận mất bút toán nên RPO = 0; danh tính là nút thắt của mọi dịch vụ nên RTO 30 "
       "phút. Các giá trị này là đề xuất cần Ban Giám đốc phê duyệt.", indent_first=0.6)

add_table(doc, ["ID", "Tài sản / dịch vụ", "Chủ sở hữu", "Ưu tiên CIA", "RTO", "RPO", "Phụ thuộc trực tiếp"],
          [[a[0], a[1].replace("\n", " "), a[3], a[6], f"{a[7]} phút", f"{a[8]} phút", a[9]]
           for a in ASSETS],
          widths=[1.0, 4.4, 2.8, 1.7, 1.5, 1.5, 3.3], font_size=7.3, center_cols=(0, 3, 4, 5),
          cap="Bảng 1. Danh mục 12 tài sản trọng yếu, chủ sở hữu, RTO/RPO đề xuất (MH-01)")

h(doc, "2.2. Sơ đồ phụ thuộc dịch vụ", 2)
p(doc, "Hình 1 thể hiện ba tầng: dịch vụ nghiệp vụ, dữ liệu và danh tính, hạ tầng/sao lưu/nhật ký. Mũi tên "
       "chỉ từ dịch vụ tới thành phần nó phụ thuộc. Điểm đỏ tập trung ở S05 (danh tính), S06 (12 máy chủ) "
       "và S07 (sao lưu trực tuyến) — chính là nguyên nhân một tài khoản quản trị bị chiếm làm dừng cùng "
       "lúc bốn dịch vụ.", indent_first=0.6, keep_with_next=True)
land = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(land, landscape=True)
add_figure(doc, "_build/c21a_dependency.png", 25.7,
           "Hình 1. Sơ đồ phụ thuộc dịch vụ của doanh nghiệp Sao Việt (MH-01)")
port = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(port, landscape=False)

add_table(doc, ["Nhóm dịch vụ", "Phụ thuộc vào", "Hệ quả khi nút phụ thuộc dừng"],
          [["Bán hàng (S01)", "S09 CSDL, S06 máy chủ, S05 danh tính",
            "Vẫn bán cục bộ 6 giờ nhưng không đối soát được tồn kho và đơn"],
           ["Tồn kho (S02)", "S09, S04 dữ liệu bán hàng, S06, S05",
            "Dừng đồng bộ; phát sinh lệch tồn kho sau 6 giờ"],
           ["TMDT (S03)", "S09, S02, S06, S05, S10 thanh toán",
            "Dừng toàn bộ; mất doanh thu trực tiếp"],
           ["Tài chính (S04)", "S09, S06, S05",
            "Dừng báo cáo; rủi ro mất toàn vẹn số liệu cuối tháng"],
           ["Danh tính (S05)", "S06 hạ tầng, S11 nhật ký",
            "Nút thắt đơn lẻ: chặn đăng nhập của mọi dịch vụ"],
           ["Sao lưu (S07/S08)", "S05 (S07 cùng miền AD), S06",
            "S07 mất độc lập; chỉ S08 còn là hy vọng phục hồi nhưng RPO 7 ngày"],
           ["Nhật ký (S11)", "S06 hạ tầng",
            "Nếu không tách WORM, kẻ tấn công có quyền xóa vết"]],
          widths=[2.8, 5.2, 8.2], font_size=7.8,
          cap="Bảng 2. Ma trận phụ thuộc giữa các nhóm dịch vụ")

# =============================================================== 3
h(doc, "3. Phân tích tác động theo sáu thuộc tính Parker (MH-01)", 1)
p(doc, "Parkerian Hexad mở rộng bộ ba CIA bằng ba thuộc tính: quyền kiểm soát (Possession/Control), xác thực "
       "(Authenticity) và hữu dụng (Utility). Dùng sáu thuộc tính giúp thấy rõ vì sao “máy chủ bị mã hóa” "
       "không chỉ là mất sẵn sàng, và vì sao tuyên bố rò rỉ dù chưa chứng minh vẫn làm suy giảm niềm tin.",
  indent_first=0.6)
add_table(doc, ["Thuộc tính", "Biểu hiện trong sự cố Sao Việt", "Mức độ", "Bằng chứng / cần xác minh"],
          [["Confidentiality\n(Bí mật)",
            "Tài khoản quản trị bị chiếm; dữ liệu khách hàng nằm trong CSDL bị mã hóa. Đối tượng tuyên bố "
            "đã lấy dữ liệu nhưng CHƯA có bằng chứng.",
            "Nghi ngờ cao,\nchưa xác nhận",
            "Cần log egress/DNS/proxy, lưu lượng ra, danh sách file đọc hàng loạt trong 7 ngày"],
           ["Integrity\n(Toàn vẹn)",
            "Dữ liệu bị mã hóa làm thay đổi nội dung; đồng bộ tồn kho gián đoạn có thể gây lệch số liệu; "
            "báo cáo tài chính dừng.",
            "Cao",
            "Đối chiếu bản ghi giao dịch POS 6 giờ với CSDL; kiểm tra hash sau khôi phục"],
           ["Availability\n(Sẵn sàng)",
            "TMDT, tồn kho, tài chính dừng; POS chạy cục bộ 6 giờ. IdP và 12 máy chủ là nút thắt.",
            "Rất cao",
            "Thời gian dừng thực tế từng dịch vụ; RTO/RPO trong Bảng 1"],
           ["Possession / Control\n(Quyền kiểm soát)",
            "Doanh nghiệp mất quyền kiểm soát tài khoản quản trị và một phần máy chủ; bản sao trực tuyến "
            "cùng miền AD nên cũng nằm trong tầm tay kẻ tấn công.",
            "Rất cao",
            "Danh sách tài khoản đặc quyền, phiên đăng nhập, quyền trên NAS sao lưu"],
           ["Authenticity\n(Xác thực)",
            "Lệnh đăng nhập/quản trị từ tài khoản bị chiếm không còn phản ánh đúng người dùng hợp pháp; "
            "thông báo của đối tượng tấn công không được coi là nguồn xác thực về rò rỉ.",
            "Cao",
            "Đối chiếu IP, thiết bị, thời điểm với lịch công tác; xác thực tuyên bố bằng log"],
           ["Utility\n(Hữu dụng)",
            "Dữ liệu khách hàng và tồn kho vẫn còn trên đĩa nhưng KHÔNG thể sử dụng được khi bị mã hóa; "
            "mất hữu dụng không đồng nghĩa mất bí mật.",
            "Rất cao",
            "Thử đọc bản sao ngoại tuyến trong sandbox (MH-05)"]],
          widths=[2.3, 5.9, 2.0, 6.0], font_size=7.4, center_cols=(2,),
          cap="Bảng 3. Phân tích tác động theo sáu thuộc tính Parkerian Hexad")

p(doc, "Phân biệt bốn trạng thái dễ nhầm: (1) mất sẵn sàng — dịch vụ không truy cập được nhưng dữ liệu "
       "chưa hỏng (TMDT dừng); (2) mất quyền kiểm soát — kẻ khác nắm giữ khóa hoặc tài khoản đặc quyền "
       "(admin AD, sao lưu trực tuyến); (3) mất hữu dụng — dữ liệu còn đó nhưng không đọc được nếu không "
       "có khóa giải mã (máy chủ bị mã hóa); (4) khả năng vi phạm bí mật — chưa được chứng minh, chỉ là "
       "giả thuyết cần điều tra log. Nhầm lẫn giữa (3) và (4) dễ dẫn tới thông báo rò rỉ sai sự thật.",
  indent_first=0.6)
add_table(doc, ["Trạng thái", "Câu hỏi kiểm chứng", "Kết luận hiện tại"],
          [["Mất sẵn sàng", "Dịch vụ nào không phục vụ được và mất bao lâu?", "XÁC NHẬN: TMDT, tồn kho, tài chính dừng"],
           ["Mất quyền kiểm soát", "Ai đang giữ tài khoản đặc quyền và khóa sao lưu?", "XÁC NHẬN: tài khoản admin bị chiếm; S07 cùng miền AD"],
           ["Mất hữu dụng", "Có đọc được dữ liệu không? Có bản sao dùng được không?", "XÁC NHẬN: dữ liệu bị mã hóa; S08 cần kiểm thử (MH-05)"],
           ["Vi phạm bí mật", "Có bằng chứng sao chép hoặc truyền dữ liệu ra ngoài?", "CHƯA XÁC NHẬN: chỉ có tuyên bố, đang điều tra log"]],
          widths=[3.2, 6.5, 6.5], font_size=7.9,
          cap="Bảng 4. Phân biệt mất sẵn sàng, quyền kiểm soát, hữu dụng và bí mật")

# =============================================================== 4
h(doc, "4. Sổ đăng ký rủi ro và thang chấm (MH-02)", 1)
h(doc, "4.1. Thang điểm do nhóm định nghĩa", 2)
p(doc, "Rủi ro được chấm theo công thức R = L × I, với L là khả năng xảy ra và I là mức tác động, cả hai "
       "trên thang 1 đến 5. Điểm từ 1 đến 25 được chia thành bốn mức. Việc chấm dựa trên dữ kiện đề bài "
       "và bối cảnh kiểm soát hiện có, không suy diễn từ tuyên bố chưa kiểm chứng.", indent_first=0.6)
add_table(doc, ["Điểm", "Khả năng L", "Tác động I (nghiệp vụ, pháp lý, uy tín)", "Mức rủi ro R = L×I"],
          [["1", "Hiếm: cần nhiều điều kiện cùng lỗi", "Không đáng kể, tự phục hồi", "1 - 4: Thấp"],
           ["2", "Thấp: có kiểm soát bù nhưng chưa đầy đủ", "Gián đoạn cục bộ vài giờ", "5 - 9: Trung bình"],
           ["3", "Trung bình: tồn tại lỗ hổng đã biết và có đường đi", "Dừng một dịch vụ trọng yếu", "10 - 14: Cao"],
           ["4", "Cao: lỗ hổng dễ khai thác, phơi bày rộng", "Dừng nhiều dịch vụ, mất dữ liệu"],
           ["5", "Rất cao: đã xảy ra hoặc không có kiểm soát", "Ảnh hưởng toàn doanh nghiệp / pháp lý"]],
          widths=[1.2, 5.0, 5.6, 4.4], font_size=7.9, center_cols=(0,),
          cap="Bảng 5. Thang điểm khả năng, tác động và ngưỡng mức rủi ro")
p(doc, "Ma trận 5×5: R = L×I. Ví dụ R-01 có L=4 (admin không MFA, đường RDP mở, đã bị chiếm) và I=5 "
       "(mã hóa toàn hệ thống, dừng 4 dịch vụ) → R = 20 (Rất cao). Sau khi áp dụng MFA admin, tách "
       "đặc quyền, JIT bastion, EDR và sao lưu immutable, L giảm còn 2 còn I vẫn 4 → R còn lại = 8 "
       "(Trung bình).", indent_first=0.6)

h(doc, "4.2. Sổ đăng ký 10 kịch bản rủi ro", 2)
add_table(doc, ["Mã", "Tài sản", "Đe dọa / kịch bản", "Lỗ hổng", "L×I\n(vốn có)",
                "Chiến lược", "L'×I'\n(còn lại)"],
          [[s[0], s[1], s[2], s[3], f"{s[4]}×{s[5]}={s[4]*s[5]}\n{risk_level(s[4]*s[5])}",
            s[7].split("(")[0].strip(), f"{s[8]}×{s[9]}={s[8]*s[9]}\n{risk_level(s[8]*s[9])}"]
           for s in SCENARIOS],
          widths=[1.1, 2.6, 4.4, 3.1, 1.9, 2.3, 1.8], font_size=6.8, center_cols=(0, 4, 6),
          cap="Bảng 6. Sổ đăng ký 10 kịch bản rủi ro: vốn có và còn lại (MH-02)")
note(doc, "R-03 (nghi ngờ rò rỉ dữ liệu khách hàng) cố tình GIỮ NGUYÊN mức rủi ro còn lại 3×5=15 cho đến "
          "khi có kết quả điều tra log egress. Đây là điểm bất định bắt buộc: không hạ mức rủi ro chỉ vì "
          "chưa tìm thấy bằng chứng, cũng không kết luận đã rò rỉ chỉ vì đối tượng tuyên bố.")

# =============================================================== 5
h(doc, "5. Ưu tiên 15 phát hiện quét (MH-03)", 1)
h(doc, "5.1. Công thức chấm theo bối cảnh", 2)
p(doc, "CVSS chỉ phản ánh mức nghiêm trọng kỹ thuật. Nhóm bổ sung ba yếu tố bối cảnh để tính điểm ưu tiên:",
  indent_first=0.6)
p(doc, "P = 0,40 × (CVSS/9,8×10) + 0,25 × Phơi_bày + 0,20 × Giá_trị_tài_sản + 0,15 × (5 − Kiểm_soát_bù)",
  size=10.5, align="center", bold=True, space_after=4)
p(doc, "Trong đó Phơi_bày: 5 = Internet, 3 = nội bộ có đường đi, 1 = nội bộ sâu/cách ly; Giá_trị_tài_sản: "
       "5 = trọng yếu (S05, S07, S08, S09, S11), 4 = cao (S01-S04, S06), 3 = trung bình; Kiểm_soát_bù: "
       "5 = không có, 4 = yếu, 3 = trung bình, 2 = mạnh, 1 = hiệu quả. Ngưỡng: P ≥ 8 P1 khẩn cấp; "
       "7 ≤ P < 8 P2 cao; 5,5 ≤ P < 7 P3 trung bình; P < 5,5 P4 thấp.", indent_first=0.6)
add_table(doc, ["So sánh", "Thứ tự mã phát hiện", "Nhận xét"],
          [["Top 5 theo CVSS thuần", ", ".join(D["cvss_top5"]),
            "V05 (8,6) và V03 (9,0) xếp cao dù nằm nội bộ và có lớp kiểm soát bù"],
           ["Top 5 theo bối cảnh", ", ".join(D["priority_top5"]),
            "V04 (SQLi Internet) và V06 (RCE TMDT) vượt lên; V02 (admin không MFA) thay V05"]],
          widths=[3.4, 5.0, 7.8], font_size=7.9,
          cap="Bảng 7. Đối chiếu xếp hạng CVSS và ưu tiên bối cảnh")

h(doc, "5.2. Diễn giải đầy đủ 15 phát hiện", 2)
add_table(doc, ["Mã", "Tài sản", "Lỗ hổng (giả lập)", "CVSS", "Phơi bày", "Kiểm soát bù",
                "Điểm P", "Ưu tiên"],
          [[f[0], f[1], f[2], str(f[4]), f"({f[5]}/5) {f[6]}", f"({f[7]}/5) {f[8]}",
            str(next(x["score"] for x in RANKING if x["id"] == f[0])),
            next(x["level"] for x in RANKING if x["id"] == f[0])]
           for f in FINDINGS],
          widths=[1.0, 1.2, 4.5, 1.0, 3.0, 3.6, 1.0, 1.9], font_size=6.6, center_cols=(0, 1, 3, 6, 7),
          cap="Bảng 8. Diễn giải 15 phát hiện quét theo tài sản, khả năng khai thác, phơi bày, kiểm soát bù (MH-03)")

h(doc, "5.3. Năm ưu tiên cao nhất", 2)
TOP5 = RANKING[:5]
REASONS = {
    "V01": "RCE trên IdP tiếp xúc Internet, CVSS 9,8, không có kiểm soát bù và không MFA admin — đúng chuỗi khởi đầu của sự cố.",
    "V04": "SQLi trên API đồng bộ tồn kho công khai Internet; WAF chỉ ở mức cơ bản, đe dọa trực tiếp toàn vẹn CSDL S09.",
    "V06": "RCE trên cổng TMDT công khai Internet, đang dừng doanh thu; ưu tiên cao hơn V05 dù CVSS thấp hơn vì phơi bày rộng hơn.",
    "V02": "Admin nội bộ không MFA là nguyên nhân gốc làm lây lan sau khi chiếm được tài khoản; VPN MFA không bù được lỗ hổng này.",
    "V03": "Sao lưu trực tuyến chia sẻ miền AD biến lớp phục hồi thành điểm bị tấn công; quyết định khả năng sống sót của toàn hệ thống.",
}
add_table(doc, ["Hạng", "Mã", "Điểm P", "Lý do chọn vào top 5"],
          [[str(x["rank"]), x["id"], str(x["score"]), REASONS[x["id"]]] for x in TOP5],
          widths=[1.1, 1.2, 1.4, 12.5], font_size=7.9, center_cols=(0, 1, 2),
          cap="Bảng 9. Năm ưu tiên cao nhất và căn cứ bối cảnh (MH-03)")
note(doc, "V05 (RDP/WinRM mở, CVSS 8,6) xếp thứ 6 vì nằm nội bộ sau VPN đã có MFA và là hệ quả của "
          "V01/V02; xử lý V01/V02 đồng thời thu hẹp đáng kể đường khai thác V05.")

# =============================================================== 6
h(doc, "6. Chiến lược xử lý, trách nhiệm và bằng chứng (MH-04)", 1)
p(doc, "Bốn chiến lược được áp dụng có chủ đích: Giảm (kiểm soát kỹ thuật/quản trị cho rủi ro có thể bịt), "
       "Chuyển giao (bảo hiểm an ninh mạng cho tổn thất tài chính còn lại), Chấp nhận có điều kiện (rủi ro "
       "danh tiếng/bất định sau khi đã có quy trình truyền thông), và Làm rõ/Điều tra (không hạ mức rủi ro "
       "rò rỉ khi chưa có dữ liệu). Mỗi hành động đều có người phụ trách, thời hạn và bằng chứng đóng.",
  indent_first=0.6)
add_table(doc, ["Mã", "Hành động", "Liên kết", "Chiến lược", "Người phụ trách", "Thời hạn",
                "Bằng chứng hoàn thành"],
          PLAN, widths=[0.9, 4.4, 1.7, 1.6, 2.7, 1.7, 3.2], font_size=6.6,
          center_cols=(0, 2, 3, 5),
          cap="Bảng 10. Kế hoạch xử lý có trách nhiệm, thời hạn và bằng chứng đóng rủi ro (MH-04)")

# =============================================================== 7
h(doc, "7. Kiểm thử khôi phục từ bản sao cách ly (MH-05)", 1)
p(doc, "Bản sao ngoại tuyến S08 gần nhất cách sự cố 7 ngày, do đó ngay cả khi khôi phục thành công vẫn "
       "mất tối đa 7 ngày dữ liệu — vượt xa RPO đề xuất (15–30 phút). Nhóm thiết kế kịch bản kiểm thử "
       "trong sandbox tách biệt, KHÔNG kết nối về miền sản xuất, nhằm chứng minh bản sao đọc được, toàn "
       "vẹn và không chứa mã độc trước khi đưa vào phục hồi.", indent_first=0.6)
add_table(doc, ["Bước", "Hành động kiểm thử", "Điều kiện / đầu vào", "Kết quả mong đợi", "Bằng chứng ghi nhận"],
          [["TC-01", "Xác nhận cách ly danh tính", "S08 nằm ngoài miền AD, tài khoản truy cập riêng",
            "Không có tài khoản AD nào đọc/ghi được S08", "Log từ chối từ IdP; sơ đồ miền riêng"],
           ["TC-02", "Khôi phục CSDL mẫu vào sandbox", "Bản S08 cách 7 ngày, sandbox không route về sản xuất",
            "Khởi tạo thành công, không phát hiện kết nối ra ngoài", "Log phục hồi + sơ đồ mạng sandbox"],
           ["TC-03", "Kiểm tra toàn vẹn dữ liệu", "So sánh số bản ghi và hash với manifest sao lưu",
            "Khớp 100% manifest; không có file bị mã hóa", "Bảng đối chiếu hash SHA-256"],
           ["TC-04", "Quét mã độc trước khi phục hồi", "EDR/Antivirus quét toàn bộ tập khôi phục",
            "0 phát hiện ransomware và IOC đã biết", "Báo cáo quét + danh sách IOC"],
           ["TC-05", "Đo RTO/RPO thực tế", "Đồng hồ từ lúc bắt đầu đến lúc CSDL truy vấn được",
            "Ghi nhận số phút thực tế; nêu rõ RPO = 7 ngày", "Biên bản đo thời gian + chênh lệch dữ liệu"],
           ["TC-06", "Đối chiếu dữ liệu POS 6 giờ", "Nhật ký bán hàng cục bộ tại 35 cửa hàng",
            "Lập danh sách giao dịch cần nhập bù sau phục hồi", "File đối soát POS-CSDL có chữ ký 2 bên"]],
          widths=[1.1, 3.9, 3.9, 4.0, 3.3], font_size=7.2, center_cols=(0,),
          cap="Bảng 11. Kịch bản kiểm thử khôi phục từ bản sao cách ly (MH-05)")
note(doc, "Điểm mấu chốt: kiểm thử thành công CHỨNG MINH bản sao dùng được, nhưng KHÔNG xóa được khoảng "
          "mất dữ liệu 7 ngày. Vì vậy TC-05 và TC-06 bắt buộc phải đi kèm để Ban Giám đốc thấy rõ cái giá "
          "của việc trì hoãn sao lưu ngoại tuyến, từ đó phê duyệt lịch 4h và immutable ở A05.")

# =============================================================== 8
h(doc, "8. Trình tự phục hồi 24 giờ đầu và lộ trình 90 ngày (MH-06)", 1)
p(doc, "Thứ tự hành động tuân thủ nguyên tắc: cô lập và bảo toàn bằng chứng trước, khôi phục sau, truyền "
       "thông có kiểm soát song song. Bảng 12 gắn nhãn trạng thái cho từng mốc để tránh nhầm tuyên bố của "
       "đối tượng tấn công thành sự kiện đã xác nhận.", indent_first=0.6)
add_table(doc, ["Thời điểm", "Trạng thái", "Sự kiện", "Đơn vị"],
          TIMELINE, widths=[1.9, 2.5, 9.6, 2.2], font_size=7.3, center_cols=(0, 1),
          cap="Bảng 12. Dòng thời gian 24 giờ đầu: đã xác nhận / giả thuyết / cần kiểm chứng (MH-06)")
p(doc, "Lộ trình cải tiến 30 / 60 / 90 ngày (Hình 2): 0–30 ngày bịt lỗ hổng trọng yếu, tách miền sao lưu, "
       "bật MFA quản trị, log WORM và cập nhật danh mục tài sản; 31–60 ngày hoàn thiện runbook, diễn tập "
       "đo RTO/RPO, mua bảo hiểm an ninh mạng và kết thúc điều tra rò rỉ; 61–90 ngày phân vùng mạng cửa "
       "hàng, EDR toàn bộ 420 máy trạm, ký biên bản chấp nhận rủi ro còn lại và thiết lập rà soát định kỳ.",
  indent_first=0.6)
land = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(land, landscape=True)
add_figure(doc, "_build/c21a_timeline.png", 25.7,
           "Hình 2. Dòng thời gian ứng phó 24 giờ đầu và lộ trình cải tiến 30/60/90 ngày (MH-06)")
port = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(port, landscape=False)

# =============================================================== 9
h(doc, "9. Rủi ro còn lại, bất định và kết luận", 1)
add_table(doc, ["Nội dung bất định / rủi ro còn lại", "Cách xử lý và giới hạn chấp nhận"],
          [["Chưa có bằng chứng xác nhận dữ liệu khách hàng bị lấy",
            "Giữ nguyên R-03 = 15; điều tra log egress/DNS/proxy 7 ngày; chỉ thông báo cơ quan quản lý và khách hàng khi có kết luận hoặc theo yêu cầu pháp lý"],
           ["Mất dữ liệu 7 ngày do bản ngoại tuyến cũ",
            "Không thể khôi phục bằng kỹ thuật; bù bằng đối soát POS 6 giờ và chuyển sang sao lưu 4h + immutable trong 30 ngày"],
           ["Sao lưu trực tuyến chia sẻ miền AD",
            "Coi là KHÔNG hiệu quả đến khi tách miền và có bằng chứng MH-05 vòng sau"],
           ["Tài khoản đặc quyền có thể còn session/ticket chưa thu hồi",
            "Reset KRBTGT hai lần, thu hồi token/session, xoay vòng mọi secret trong 24h đầu"],
           ["Chi phí hạ tầng dự phòng và bảo hiểm",
            "Cân bằng bằng chuyển giao rủi ro tài chính (A11) và chấp nhận có điều kiện (A12) dưới phê duyệt Ban Giám đốc"]],
          widths=[6.4, 9.8], font_size=7.9,
          cap="Bảng 12b. Rủi ro còn lại và mức độ bất định")

p(doc, "Kết luận: nguyên nhân gốc không nằm ở một lỗ hổng CVSS cao nhất mà ở sự kết hợp giữa tài khoản "
       "quản trị không MFA, sao lưu dùng chung miền danh tính và danh mục tài sản không được cập nhật. "
       "Ưu tiên phục hồi phải đi từ danh tính (S05) đến dữ liệu (S09), nhật ký (S11), rồi mới đến bán "
       "hàng, tồn kho, TMDT và tài chính. Việc tách biệt cô lập, bảo toàn bằng chứng, phục hồi và truyền "
       "thông giúp doanh nghiệp vừa đứng dậy trong 24 giờ đầu, vừa không làm mất cơ sở để trả lời câu hỏi "
       "quan trọng nhất: dữ liệu khách hàng thực sự có bị lấy hay không.", indent_first=0.6)

# =============================================================== 10
h(doc, "10. Tài liệu tham khảo", 1)
refs = [
    "Tài liệu đề bài: Case study 2.1A - Ứng phó mã độc tống tiền tại doanh nghiệp bán lẻ, Chương 2 "
    "Nền tảng tư duy và quản trị rủi ro An toàn thông tin, mục 2.2 đến 2.5.",
    "Parker, D. B. (2002). Six Atomic Elements of Information, Parkerian Hexad.",
    "NIST SP 800-30 Rev. 1 - Guide for Conducting Risk Assessments.",
    "NIST SP 800-61 Rev. 2 - Computer Security Incident Handling Guide.",
    "NIST CSF 2.0 - Cybersecurity Framework: Govern, Identify, Protect, Detect, Respond, Recover.",
    "NIST SP 800-53 Rev. 5 - Security and Privacy Controls for Information Systems and Organizations.",
    "FIRST.org - CVSS v3.1 Specification and Environmental/Contextual Metrics.",
    "ISO/IEC 27005:2022 - Information security, cybersecurity and privacy protection - Guidance on "
    "managing information security risks.",
    "CISA #StopRansomware Guide và CISA Secure Your Backups Guidance.",
]
for i, r in enumerate(refs, 1):
    p(doc, f"[{i}] {r}", size=10.5, align="justify", space_after=2, left_indent=0.7, line_spacing=1.05)

# =============================================================== PHU LUC
page_break(doc)
p(doc, "PHỤ LỤC", size=14, bold=True, align="center", space_after=8)
h(doc, "Phụ lục A. Phụ lục dữ liệu quét giả lập 15 phát hiện", 1)
p(doc, "Dữ liệu hoàn toàn giả lập do nhóm xây dựng theo đúng 15 phát hiện, thang CVSS 4,3–9,8 và 3 phát "
       "hiện trên tài sản công khai Internet (V01, V04, V06). File gốc: minh_chung_2_1A/raw/quet_15_phat_hien.csv.",
  indent_first=0.6)
add_table(doc, ["Mã", "Tài sản", "CVSS", "Phơi bày", "Kiểm soát bù", "P", "Xếp hạng"],
          [[x["id"], x["asset"], str(x["cvss"]), f"{x['exposure']}/5", f"{x['comp']}/5",
            str(x["score"]), f"#{x['rank']} {x['level']}"] for x in RANKING],
          widths=[1.3, 1.6, 1.3, 2.0, 2.4, 1.3, 6.3], font_size=8.0, center_cols=(0, 1, 2, 3, 4, 5),
          cap="Bảng A.1. Bảng xếp hạng 15 phát hiện theo điểm ưu tiên bối cảnh")

h(doc, "Phụ lục B. Bảng đối chiếu minh chứng bắt buộc và phân công", 1)
add_table(doc, ["Mã", "Yêu cầu minh chứng", "Vị trí trong báo cáo", "Trạng thái"],
          [["MH-01", "Bảng tài sản & sơ đồ phụ thuộc có chủ sở hữu, RTO, RPO đề xuất",
            "Mục 2.1-2.2, Bảng 1-2, Hình 1", "Đạt"],
           ["MH-02", "Sổ đăng ký tối thiểu 8 rủi ro, công thức chấm, rủi ro còn lại",
            "Mục 4, Bảng 5-6 (10 rủi ro)", "Đạt"],
           ["MH-03", "Bảng diễn giải 15 phát hiện và lý do chọn 5 ưu tiên",
            "Mục 5, Bảng 7-9, Phụ lục A", "Đạt"],
           ["MH-04", "Kế hoạch xử lý có người phụ trách, thời hạn, bằng chứng đóng",
            "Mục 6, Bảng 10 (A01-A12)", "Đạt"],
           ["MH-05", "Kịch bản kiểm thử khôi phục từ bản sao cách ly",
            "Mục 7, Bảng 11 (TC-01...TC-06)", "Đạt"],
           ["MH-06", "Dòng thời gian phân biệt sự kiện đã xác nhận với giả thuyết",
            "Mục 8, Bảng 12, Hình 2", "Đạt"]],
          widths=[1.4, 6.6, 5.8, 1.4], font_size=8.0, center_cols=(0, 3),
          cap="Bảng B.1. Đối chiếu minh chứng bắt buộc MH-01 ... MH-06")

add_table(doc, ["Thành viên", "Phần đảm nhận"],
          [["Nguyễn Văn A", "Bối cảnh, tài sản RTO/RPO, sơ đồ phụ thuộc (Mục 1-2)"],
           ["Trần Thị B", "Parkerian Hexad, sổ đăng ký rủi ro (Mục 3-4)"],
           ["Lê Văn C", "15 phát hiện, kế hoạch xử lý, kiểm thử khôi phục, 24h/90 ngày (Mục 5-8), phụ lục"],
           ["Cả nhóm", "Rà soát chéo, rủi ro còn lại, kết luận (Mục 9)"]],
          widths=[4.2, 12.0], font_size=8.4,
          cap="Bảng B.2. Phân công thực hiện")

doc.save(OUT)
print("saved", OUT)
