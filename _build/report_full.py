# -*- coding: utf-8 -*-
"""Tao bao cao Word cho Case study 1.1A - Ho so benh an dien tu trong cap cuu."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

import evidence_data as EV

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from docx_helpers import (add_figure, add_table, bullet, caption, h, new_document,
                          note, p, page_break, rich, setup_header_footer, add_toc,
                          set_orientation, _set_run_font)
from docx.enum.section import WD_SECTION

OUT_DOCX = "Bao_cao_Case_study_1.1A.docx"

doc = new_document()
setup_header_footer(doc, "An toàn thông tin - Case study 1.1A - Nhóm sinh viên")

# ============================================================== TRANG BIA
for _ in range(2):
    p(doc, "", space_after=6)
p(doc, "TRƯỜNG ĐẠI HỌC", size=12.5, bold=True, align="center", space_after=0)
p(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=12.5, bold=True, align="center", space_after=0)
p(doc, "Học phần: An toàn thông tin", size=11.5, italic=True, align="center", space_after=0)
p(doc, "", space_after=14)
p(doc, "BÁO CÁO CASE STUDY", size=20, bold=True, align="center", space_after=2)
p(doc, "Case study 1.1A - Chương 1", size=13, bold=True, align="center", space_after=0)
p(doc, "Tổng quan về An toàn thông tin", size=12, align="center", space_after=16)
p(doc, "HỒ SƠ BỆNH ÁN ĐIỆN TỬ", size=17, bold=True, align="center", space_after=0)
p(doc, "TRONG TÌNH HUỐNG CẤP CỨU", size=17, bold=True, align="center", space_after=4)
p(doc, "Phân tích tài sản, CIA và đề xuất phương án bảo vệ nhiều lớp",
  size=11.5, italic=True, align="center", space_after=20)

info_rows = [
    ["Nhóm thực hiện", "Nhóm 01 - Lớp ATTT"],
    ["Thành viên", "Nguyễn Văn A, Trần Thị B, Lê Văn C"],
    ["Giảng viên hướng dẫn", "Th.S ..."],
    ["Hình thức nộp", "Báo cáo Word, xuất kèm bản PDF"],
    ["Ngày hoàn thành", "21/12/2026"],
]
t = doc.add_table(rows=0, cols=2)
t.style = "Table Grid"
t.alignment = 1
from docx_helpers import _cell_margins, _fixed_layout, _set_cell
_fixed_layout(t)
_cell_margins(t, 0.15, 0.15, 0.06, 0.06)
for label, value in info_rows:
    row = t.add_row()
    row.cells[0].width = Cm(4.6)
    row.cells[1].width = Cm(8.4)
    _set_cell(row.cells[0], label, 10.5, bold=True, align="left")
    _set_cell(row.cells[1], value, 10.5, align="left")
p(doc, "", space_after=10)
note(doc, "Cam kết: Toàn bộ dữ liệu bệnh nhân trong báo cáo này là dữ liệu giả lập. Nhóm không "
          "sử dụng dữ liệu bệnh nhân thật theo yêu cầu của đề bài.", size=9.5)
page_break(doc)

# ============================================================== MUC LUC
p(doc, "MỤC LỤC", size=14, bold=True, align="center", space_after=8)
add_toc(doc)
p(doc, "", space_after=10)
p(doc, "DANH MỤC HÌNH VÀ BẢNG", size=12.5, bold=True, align="left", space_after=4)
for line in ["Hình 1. Sơ đồ luồng dữ liệu và ranh giới tin cậy của hệ thống hồ sơ bệnh án điện tử",
             "Hình 2. Quy trình truy cập khẩn cấp (break-glass) có phê duyệt và ghi vết",
             "Bảng 1. Danh mục tài sản thông tin và tiêu chí phân loại (MH-01)",
             "Bảng 2. Các bên liên quan và lợi ích",
             "Bảng 3. Chú giải luồng dữ liệu và ranh giới tin cậy (MH-02)",
             "Bảng 4. Phân tích CIA: sự kiện đã biết, giả định, cần xác minh (MH-03)",
             "Bảng 5. Bốn nhóm hậu quả và mức độ tác động",
             "Bảng 6. Phân biệt phạm vi an toàn thông tin, an ninh mạng, an toàn dữ liệu và quyền riêng tư",
             "Bảng 7. Ma trận kiểm soát theo năm nhóm biện pháp (MH-04)",
             "Bảng 8. Quy tắc cấp quyền khẩn cấp",
             "Bảng 9. Kịch bản kiểm thử truy cập khẩn cấp và kết quả ghi nhận (MH-06)",
             "Bảng 10. Rủi ro còn lại, đánh đổi và thứ tự triển khai",
             "Bảng 11. Đối chiếu minh chứng bắt buộc MH-01 ... MH-06"]:
    p(doc, line, size=10.5, align="left", space_after=1, left_indent=0.4)
page_break(doc)

# ============================================================== 1. MO DAU
h(doc, "1. Bối cảnh, mục tiêu và phương pháp", 1)
h(doc, "1.1. Tóm tắt tình huống", 2)
p(doc, "Bệnh viện Hòa Bình vận hành hệ thống hồ sơ bệnh án điện tử (EMR) phục vụ khoảng 500 "
       "nhân viên và gần 80.000 hồ sơ. Hệ thống được dùng từ mạng nội bộ, máy tính bảng và kết "
       "nối từ xa khi trực cấp cứu. Một buổi tối, dịch vụ xác thực trung tâm ngừng hoạt động "
       "trong 45 phút, bác sĩ không mở được hồ sơ dị ứng thuốc của người bệnh. Sau khi dịch vụ "
       "phục hồi, bộ phận kỹ thuật phát hiện một tài khoản điều dưỡng đã xem nhiều hồ sơ ngoài "
       "khoa phụ trách, nhưng chưa xác định dữ liệu có bị sao chép hay không.",
  indent_first=0.6)
p(doc, "Ban giám đốc yêu cầu phân tích giá trị thông tin, tác động của sự cố và đề xuất phương "
       "án bảo vệ cân bằng giữa bí mật, toàn vẹn và sẵn sàng. Báo cáo này trả lời sáu yêu cầu "
       "của đề bài và cung cấp đầy đủ sáu minh chứng MH-01 đến MH-06.", indent_first=0.6)

h(doc, "1.2. Năm dữ kiện chính của tình huống", 2)
for txt in [
    "Dữ liệu gồm hồ sơ định danh, chẩn đoán, dị ứng, đơn thuốc, kết quả xét nghiệm, nhật ký truy "
    "cập và bản sao lưu.",
    "Hệ thống chưa có cơ chế truy cập khẩn cấp được giám sát; mọi người dùng phụ thuộc cùng một "
    "dịch vụ xác thực.",
    "Tài khoản điều dưỡng có quyền đọc hồ sơ rộng hơn phạm vi khoa; nhật ký chỉ ghi tài khoản và "
    "thời điểm, chưa ghi lý do truy cập.",
    "Chưa xác định dữ liệu có bị sao chép hay không - không được kết luận đã rò rỉ khi chưa có "
    "bằng chứng.",
    "Dịch vụ xác thực ngừng hoạt động 45 phút, xảy ra ngoài giờ hành chính, khi đang trực cấp cứu.",
]:
    bullet(doc, txt)

h(doc, "1.3. Câu hỏi phân tích và cách tiếp cận", 2)
p(doc, "Nhóm tiếp cận theo hướng từ giá trị sử dụng của hồ sơ trong cấp cứu rồi mới chọn biện "
       "pháp kỹ thuật: (1) liệt kê tài sản và mức nhạy cảm; (2) vẽ luồng dữ liệu để thấy nơi nào "
       "dữ liệu đi qua; (3) phân tích sự cố theo bộ ba CIA, tách rõ điều đã biết, giả định và "
       "điều cần xác minh; (4) đề xuất kiểm soát nhiều lớp theo phòng thủ chiều sâu, mỗi kiểm "
       "soát gắn với một rủi ro cụ thể; (5) thiết kế và kiểm thử quy trình truy cập khẩn cấp "
       "có giám sát.", indent_first=0.6)
note(doc, "Nguyên tắc ghi nhận mức độ bất định: mọi nhận định chưa có bằng chứng đều được ghi ở "
          "dạng giả định hoặc câu hỏi cần điều tra, không được trình bày như kết luận.")

# ============================================================== 2. TAI SAN
h(doc, "2. Tài sản thông tin và các bên liên quan (MH-01)", 1)
h(doc, "2.1. Tiêu chí phân loại", 2)
p(doc, "Mỗi tài sản được chấm theo bốn tiêu chí độc lập, sau đó lấy mức cao nhất để quyết định "
       "nhãn phân loại tổng hợp:", indent_first=0.6)
for txt in [
    "Mức nhạy cảm (S): S1 công khai - S2 nội bộ - S3 bí mật (hồ sơ bệnh án) - S4 tối mật "
    "(bí mật xác thực, khoá mã hoá, sao lưu).",
    "Giá trị sử dụng trong cấp cứu (V): V1 có thể chậm - V2 cần trong giờ - V3 cần ngay lập tức "
    "(dị ứng, chẩn đoán, đơn thuốc).",
    "Mức ảnh hưởng khi mất toàn vẹn (I): I1 tự phát hiện được - I2 phát hiện qua đối chiếu - "
    "I3 nguy hiểm tới tính mạng nếu sai lệch.",
    "Ràng buộc pháp lý (L): L1 không có - L2 thông thường - L3 bắt buộc lưu vết, bảo vệ dữ liệu "
    "cá nhân ngành y tế.",
]:
    bullet(doc, txt)
p(doc, "Thời hạn cần bảo vệ được hiểu là thời gian tối thiểu mà tài sản phải còn khả dụng, còn "
       "toàn vẹn và còn được bảo vệ bí mật. Hồ sơ bệnh án cần giữ theo thời hạn lưu trữ pháp lý "
       "của hồ sơ y tế; khoá và bí mật xác thực cần thu hồi ngay khi hết hiệu lực.",
  indent_first=0.6)

ASSETS = [
    ["A01", "Hồ sơ định danh người bệnh (họ tên, ngày sinh, số định danh)\n(D1)", "Phòng Hồ sơ - Ban Giám đốc",
     "S4 / V3 / I3 / L3", "Rất cao", "Theo thời hạn lưu trữ hồ sơ y tế; mã hoá khi lưu trữ"],
    ["A02", "Thông tin dị ứng thuốc, nhóm máu", "Bác sĩ điều trị - Trưởng khoa Dược",
     "S3 / V3 / I3 / L3", "Rất cao", "Luôn sẵn sàng 24/7; bản in dự phòng được kiểm soát"],
    ["A03", "Chẩn đoán, bệnh án, diễn biến điều trị", "Trưởng khoa điều trị",
     "S3 / V2 / I3 / L3", "Cao", "Theo thời hạn lưu trữ; đọc ghi có lưu vết"],
    ["A04", "Đơn thuốc điện tử và lịch sử cấp phát", "Khoa Dược",
     "S3 / V3 / I3 / L3", "Rất cao", "Theo thời hạn lưu trữ; không được sửa sau khi ký"],
    ["A05", "Kết quả xét nghiệm, hình ảnh chẩn đoán", "Khoa Xét nghiệm - Chẩn đoán hình ảnh",
     "S2 / V2 / I2 / L2", "Trung bình", "Theo thời hạn lưu trữ"],
    ["A06", "CSDL danh tính, vai trò, quan hệ chăm sóc (D2)", "Phòng CNTT - Quản trị hệ thống",
     "S4 / V3 / I3 / L3", "Rất cao", "Cập nhật realtime; rà soát quyền 6 tháng/lần"],
    ["A07", "Bí mật xác thực: mật khẩu băm, khoá MFA, token phiên", "Quản trị hệ thống",
     "S4 / V3 / I3 / L3", "Rất cao", "Xoay vòng 90 ngày; thu hồi ngay khi nghi lộ"],
    ["A08", "Nhật ký truy cập và vết kiểm toán (D3)", "Trưởng khoa CNTT - Phụ trách an ninh",
     "S3 / V2 / I3 / L3", "Cao", "Lưu tối thiểu 12 tháng, chỉ ghi thêm (write-once)"],
    ["A09", "Bản sao lưu toàn bộ và nhật ký sao lưu (D4)", "Phòng CNTT",
     "S4 / V2 / I3 / L3", "Rất cao", "Theo thời hạn lưu trữ; kiểm thử khôi phục hằng quý"],
    ["A10", "Hồ sơ truy cập khẩn cấp (break-glass)", "Phụ trách an ninh thông tin",
     "S3 / V2 / I3 / L3", "Cao", "Rà soát bắt buộc trong 24 giờ"],
    ["A11", "Cấu hình hệ thống, bản vá, khoá mã hoá (KMS)", "Quản trị hệ thống",
     "S4 / V2 / I3 / L3", "Rất cao", "Kiểm soát thay đổi; khoá xoay vòng hằng năm"],
    ["A12", "Hạ tầng mạng, thiết bị đầu cuối, tablet trực cấp cứu", "Phòng CNTT - Phòng Vật tư",
     "S2 / V3 / I2 / L2", "Trung bình", "Vòng đời thiết bị; mã hoá đĩa"],
]
add_table(doc, ["ID", "Tài sản thông tin", "Chủ sở hữu", "Phân loại\nS/V/I/L", "Mức nhạy cảm",
                "Thời hạn cần bảo vệ"],
          ASSETS, widths=[1.1, 4.3, 3.3, 2.2, 1.7, 3.6], font_size=7.8, center_cols=(0, 3, 4),
          cap="Bảng 1. Danh mục tài sản thông tin và tiêu chí phân loại (MH-01) - 12 tài sản")

h(doc, "2.2. Các bên liên quan", 2)
add_table(doc, ["Bên liên quan", "Lợi ích chính", "Điều họ cần từ hệ thống"],
          [["Người bệnh", "Được điều trị an toàn, dữ liệu không bị lộ", "Hồ sơ đúng, sẵn sàng, riêng tư"],
           ["Bác sĩ, điều dưỡng", "Ra quyết định nhanh và đúng", "Truy cập kịp thời, phân quyền hợp lý"],
           ["Ban Giám đốc", "Tin cậy, chi phí hợp lý", "Chỉ số rủi ro và bằng chứng kiểm soát"],
           ["Phòng CNTT / an ninh", "Hệ thống ổn định, dễ giám sát", "Nhật ký đủ, cảnh báo rõ"],
           ["Khoa Dược, Xét nghiệm", "Dữ liệu đơn thuốc, kết quả chính xác", "Toàn vẹn dữ liệu"],
           ["Cơ quan quản lý y tế, Bộ Y tế", "Tuân thủ quy định bảo vệ dữ liệu", "Lưu vết, báo cáo sự cố"],
           ["Nhà cung cấp, đối tác kết nối", "Vận hành đúng cam kết", "Kênh kết nối được xác thực"]],
          widths=[3.6, 5.2, 7.4], font_size=8.2,
          cap="Bảng 2. Các bên liên quan và lợi ích")

# ============================================================== 3. DFD
h(doc, "3. Luồng thông tin và ranh giới tin cậy (MH-02)", 1)
p(doc, "Hình 1 mô tả đường đi của dữ liệu từ người dùng tới ứng dụng, cơ sở dữ liệu, dịch vụ xác "
       "thực, nhật ký và sao lưu. Bốn vùng tin cậy được đánh dấu bằng đường viền đứt nét: mỗi lần "
       "dữ liệu đi qua đường viền là một điểm cần kiểm soát và cần ghi nhật ký.", indent_first=0.6,
  keep_with_next=True)
# --- section ngang de so do du rong, chu khong bi thu nho ---
land = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(land, landscape=True)
add_figure(doc, "_build/dfd.png", 25.7,
           "Hình 1. Sơ đồ luồng dữ liệu và ranh giới tin cậy của hệ thống hồ sơ bệnh án điện tử")
port = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(port, landscape=False)

h(doc, "3.1. Chú giải luồng dữ liệu", 2)
add_table(doc, ["Luồng", "Nội dung", "Qua ranh giới", "Kiểm soát cần có"],
          [["F1, F2", "Đăng nhập từ máy trạm nội bộ và từ xa", "TB-1 → TB-2", "MFA, giới hạn số lần thử, ghi nhật ký"],
           ["F3", "Quản trị truy vấn nhật ký", "TB-1 → TB-3", "Tách nhiệm vụ, chỉ đọc, lưu vết"],
           ["F4", "Người bệnh / nhân viên khác truy cập qua cổng từ xa", "TB-1 → TB-2", "Xác thực thiết bị, WAF"],
           ["F5, F6", "Chuyển yêu cầu xác thực tới SSO + MFA", "TB-1 → TB-2", "TLS, chống replay"],
           ["F7, F8", "Yêu cầu và cấp quyền truy cập khẩn cấp (TTL)", "TB-2 nội bộ", "Lý do bắt buộc, phê duyệt, cảnh báo"],
           ["F9", "Token phiên sau xác thực gửi tới API", "TB-2 → TB-3", "Token ngắn hạn, ràng buộc vai trò"],
           ["F10", "Kiểm tra quyền theo vai trò, khoa, quan hệ chăm sóc", "TB-3 nội bộ", "RBAC + ABAC"],
           ["F11", "Ghi sự kiện truy cập sang SIEM", "TB-3 nội bộ", "Chỉ ghi thêm, không sửa được"],
           ["F12, F13", "Đọc / ghi hồ sơ bệnh án", "TB-3 → TB-4", "Mã hoá, phân quyền, lưu vết"],
           ["F14, F15", "Tra cứu và cập nhật danh tính, vai trò", "TB-3 → TB-4", "Bốn mắt khi cấp quyền"],
           ["F16", "Chuyển nhật ký vào kho lưu trữ", "TB-3 → TB-4", "Đồng bộ thời gian, toàn vẹn log"],
           ["F17", "Sao lưu định kỳ ra ngoại tuyến", "TB-4 nội bộ", "Mã hoá, kiểm thử khôi phục"],
           ["F18, F19", "Break-glass ghi vết và chuyển quyền tạm thời", "TB-2 → TB-3", "TTL, rà soát sau 24 giờ"],
           ["F20", "Phản hồi hồ sơ về máy trạm", "TB-3 → TB-1", "Giảm dữ liệu hiển thị"],
           ["F21", "Cảnh báo bất thường về quản trị", "TB-3 → TB-1", "Kênh ngoài luồng, không tắt được"],
           ["F22", "Kết nối máy trạm - cổng từ xa", "TB-1 nội bộ", "VPN, quản lý thiết bị đầu cuối"]],
          widths=[1.6, 5.4, 2.5, 6.7], font_size=7.9, center_cols=(0, 2),
          cap="Bảng 3. Chú giải luồng dữ liệu và ranh giới tin cậy (MH-02)")

p(doc, "Nhận xét từ sơ đồ: dịch vụ xác thực P3 là nút thắt đơn lẻ - mọi người dùng (kể cả bác sĩ "
       "trực cấp cứu) đều đi qua P3 trước khi chạm tới hồ sơ. Đường F7/F8 cho thấy truy cập khẩn "
       "cấp cũng phụ thuộc P3 nếu không có cơ chế dự phòng riêng, đây chính là điểm cần sửa.",
  indent_first=0.6)

page_break(doc)
# ============================================================== 4. CIA
h(doc, "4. Phân tích sự cố theo CIA, phạm vi và hậu quả (MH-03)", 1)
h(doc, "4.1. Phân tích CIA", 2)
p(doc, "Bảng 4 tách riêng ba loại thông tin: điều đã biết từ dữ kiện đề bài, điều đang phải giả "
       "định, và điều cần xác minh trước khi kết luận. Cách tách này tránh việc kết luận đã rò rỉ "
       "dữ liệu khi chưa có bằng chứng sao chép hoặc truyền ra ngoài.", indent_first=0.6)
add_table(doc, ["Yếu tố", "Đã biết (bằng chứng hiện có)", "Giả định", "Cần xác minh"],
          [["Bí mật\n(C)",
            "Tài khoản điều dưỡng đọc hồ sơ của nhiều khoa khác phạm vi; nhật ký thiếu lý do truy "
            "cập; quyền đọc rộng hơn phạm vi khoa.",
            "Chưa có bằng chứng dữ liệu bị sao chép hay truyền ra ngoài; người dùng có thể chỉ "
            "thao tác nhầm hoặc vì lý do chuyên môn hợp lý.",
            "Có xuất PDF hay truyền file ra ngoài không? Thiết bị đầu cuối có phần mềm sao lưu "
            "tự động không? Tài khoản có bị chia sẻ hoặc bị chiếm dụng không?"],
           ["Toàn vẹn\n(I)",
            "Không có báo cáo hồ sơ bị sửa; nhật ký chỉ ghi tài khoản và thời điểm.",
            "Hồ sơ hiện không bị sửa đổi, vì hành động ghi nhận được trong nhật ký là thao tác "
            "đọc và xuất.",
            "Có thao tác ghi nào trong khoảng thời gian sự cố không? Nhật ký có bị sửa được "
            "không? Có đối chiếu được với bản sao lưu không?"],
           ["Sẵn sàng\n(A)",
            "Dịch vụ xác thực ngừng 45 phút; bác sĩ không mở được hồ sơ dị ứng; mọi người dùng "
            "phụ thuộc một dịch vụ xác thực.",
            "Sự cố do lỗi dịch vụ xác thực hoặc quá tải, không phải tấn công từ chối dịch vụ có "
            "chủ đích.",
            "Nguyên nhân gốc là gì? Có nút thắt đơn lẻ hay cấu hình sai? Có bản ghi lỗi của máy chủ "
            "xác thực không? Có thành phần dự phòng chưa được kích hoạt không?"],
           ["Quyền riêng tư\n(P)",
            "Hồ sơ bệnh án là dữ liệu cá nhân nhạy cảm; truy cập ngoài phạm vi có thể ảnh hưởng "
            "tới quyền riêng tư người bệnh.",
            "Chưa có dấu hiệu dữ liệu bị công bố ra ngoài bệnh viện.",
            "Có bao nhiêu người bệnh bị ảnh hưởng? Có cần thông báo cho người bệnh và cơ quan "
            "quản lý theo quy định không?"]],
          widths=[1.9, 4.9, 4.6, 4.8], font_size=7.8, center_cols=(0,),
          cap="Bảng 4. Phân tích CIA: sự kiện đã biết, giả định, cần xác minh (MH-03)")

h(doc, "4.2. Trường hợp không có bằng chứng rò rỉ", 2)
p(doc, "Yêu cầu đề bài nêu rõ: không kết luận đã rò rỉ dữ liệu nếu chưa có bằng chứng. Nhóm xếp "
       "mức kết luận hiện tại là “nghi ngờ truy cập trái phép, chưa đủ căn cứ kết luận rò rỉ” "
       "(độ chắc chắn thấp), đồng thời đề nghị các bước điều tra cụ thể ở mục 4.4.",
  indent_first=0.6)

h(doc, "4.3. Bốn nhóm hậu quả", 2)
add_table(doc, ["Nhóm hậu quả", "Tác động trực tiếp", "Tác động thứ cấp", "Ưu tiên xử lý"],
          [["1. Người bệnh",
            "Chậm cấp cứu, không có thông tin dị ứng có thể dẫn tới dùng sai thuốc; lộ thông tin "
            "nhạy cảm.",
            "Mất niềm tin vào bệnh viện; ảnh hưởng điều trị lâu dài và tâm lý.",
            "Ưu tiên 1 - xử lý ngay trong 24 giờ"],
           ["2. Bệnh viện",
            "Gián đoạn 45 phút, quá tải cấp cứu, sai sót điều trị có thể phát sinh.",
            "Rủi ro pháp lý và bồi thường, chi phí khắc phục, ảnh hưởng uy tín.",
            "Ưu tiên 1 - khôi phục dịch vụ và điều tra"],
           ["3. Nhân viên",
            "Điều dưỡng bị nghi vấn; bác sĩ bị chặn quyền truy cập khi đang làm việc.",
            "Áp lực tâm lý, nguy cơ kỷ luật sai người, quy trình bị “lách” nhiều hơn.",
            "Ưu tiên 2 - rà soát minh bạch, đào tạo lại"],
           ["4. Cơ quan quản lý",
            "Hồ sơ lưu vết không đầy đủ, khó chứng minh tuân thủ khi bị thanh tra.",
            "Yêu cầu giải trình, chế tài hành chính, bắt buộc khắc phục có thời hạn.",
            "Ưu tiên 2 - hoàn thiện nhật ký và báo cáo"]],
          widths=[2.5, 4.6, 4.4, 3.7], font_size=7.9,
          cap="Bảng 5. Bốn nhóm hậu quả và mức độ tác động")

h(doc, "4.4. Câu hỏi cần điều tra thêm", 2)
for txt in [
    "Đối chiếu nhật ký ứng dụng, nhật ký hệ điều hành, nhật ký tường lửa và nhật ký VPN theo cùng "
    "một trục thời gian đã đồng bộ.",
    "Kiểm tra xem tài khoản dd.nguyen.thi.b có bị chia sẻ giữa nhiều người hoặc được đăng nhập từ "
    "nhiều địa chỉ IP khác nhau không.",
    "Rà soát lịch công tác của điều dưỡng trong ca trực để xác định đó là truy cập hợp lý hay không.",
    "Kiểm tra dung lượng và danh sách file đã xuất (XUAT_PDF) trên máy trạm và trên máy in.",
    "Xác định nguyên nhân gốc của sự cố xác thực và xem có dấu hiệu tấn công hay chỉ là lỗi kỹ thuật.",
]:
    bullet(doc, txt)

page_break(doc)
# ============================================================== 5. PHAM VI
h(doc, "5. Phân biệt phạm vi: an toàn thông tin, an ninh mạng, an toàn dữ liệu và quyền riêng tư", 1)
p(doc, "Sự cố trong đề bài chạm tới bốn khái niệm khác nhau. Phân biệt đúng giúp chọn đúng người "
       "chịu trách nhiệm và đúng biện pháp:", indent_first=0.6)
add_table(doc, ["Khái niệm", "Trọng tâm", "Biểu hiện trong tình huống này", "Ai chịu trách nhiệm"],
          [["An toàn thông tin", "Bảo vệ toàn bộ tài sản thông tin của bệnh viện (hồ sơ, nhật ký, "
                                 "sao lưu, con người, quy trình).",
            "Cả sự cố xác thực lẫn sự kiện truy cập ngoài phạm vi đều thuộc phạm vi này.",
            "Ban Giám đốc, Trưởng khoa CNTT"],
           ["An ninh mạng", "Bảo vệ hạ tầng kết nối: mạng, thiết bị, đường truyền, tường lửa, VPN.",
            "Kết nối từ xa của bác sĩ trực, cổng VPN bị ảnh hưởng khi xác thực lỗi.",
            "Quản trị mạng, bộ phận SOC"],
           ["An toàn dữ liệu", "Bảo vệ dữ liệu trong suốt vòng đời: nhập, lưu, xử lý, chia sẻ, "
                               "sao lưu, huỷ.",
            "Bản sao lưu, khoá mã hoá, nhật ký và bản xuất PDF của hồ sơ.",
            "Quản trị CSDL, phụ trách sao lưu"],
           ["Quyền riêng tư", "Bảo vệ quyền của cá nhân đối với dữ liệu của chính mình: mục đích "
                              "thu thập, sự đồng ý, tối thiểu dữ liệu.",
            "Điều dưỡng đọc hồ sơ ngoài phạm vi khoa là vấn đề quyền riêng tư của người bệnh.",
            "Phụ trách bảo vệ dữ liệu cá nhân"]],
          widths=[2.6, 4.3, 5.4, 2.9], font_size=7.9,
          cap="Bảng 6. Phân biệt phạm vi bốn khái niệm")
p(doc, "Cách hiểu đúng: an toàn thông tin là khái niệm rộng nhất, bao trùm cả ba khái niệm còn "
       "lại; an ninh mạng tập trung vào hạ tầng kết nối; an toàn dữ liệu tập trung vào dữ liệu; "
       "quyền riêng tư tập trung vào quyền của chủ thể dữ liệu. Một biện pháp có thể phục vụ "
       "nhiều phạm vi, nhưng khi bị sự cố cần xác định rõ vấn đề thuộc phạm vi nào để báo cáo "
       "đúng người.", indent_first=0.6)

# ============================================================== 6. KIEM SOAT
h(doc, "6. Ma trận kiểm soát và phòng thủ chiều sâu (MH-04)", 1)
p(doc, "Mười hai kiểm soát dưới đây trải đều trên năm nhóm biện pháp. Mỗi dòng gắn một rủi ro cụ "
       "thể với một kiểm soát, nêu mục tiêu CIA, vị trí thực thi, bằng chứng dùng để kiểm tra và "
       "rủi ro còn lại sau khi áp dụng. Ký hiệu: Q = quản trị, K = kỹ thuật, P = vật lý, "
       "M = mật mã, C = con người.", indent_first=0.6)

CONTROLS = [
    ["R1. Một tài khoản đọc được hồ sơ mọi khoa",
     "K1. Phân quyền theo vai trò + khoa điều trị + quan hệ chăm sóc (RBAC/ABAC)  [K]",
     "C (chính), A", "P5, API P4",
     "Ảnh chụp bảng quyền; ca kiểm thử đọc hồ sơ khác khoa bị từ chối (TC-03, TC-09)",
     "Thấp - cần rà soát quyền định kỳ"],
    ["R2. Nhật ký không có lý do truy cập",
     "K2. Bắt buộc trường lý do + mã lý do, chặn nếu để trống  [K]",
     "I, C", "P4, P6",
     "Bản ghi nhật ký có cột Lý do; truy vấn Q4 (13/18 bản ghi thiếu lý do ở dữ liệu ban đầu)",
     "Trung bình - người dùng có thể nhập lý do máy móc"],
    ["R3. Không xác định được ai đã xem gì",
     "K3. Ghi nhật ký chỉ-thêm (write-once) + đồng bộ thời gian NTP + chuyển ngay sang kho lưu trữ  [K]",
     "I, C, A", "P6, D3",
     "So khớp mã băm log; truy vấn Q1 liệt kê được 9 lượt truy cập ngoài khoa",
     "Thấp"],
    ["R4. Mất quyền truy cập khi xác thực lỗi",
     "K4. Dự phòng xác thực: cụm SSO dự phòng, chế độ hoạt động suy giảm an toàn  [K]",
     "A (chính)", "P3, TB-2",
     "Bài kiểm thử ngắt một nút; thời gian chuyển đổi; truy vấn Q6 (gián đoạn 45 phút)",
     "Trung bình - phụ thuộc chi phí hạ tầng"],
    ["R5. Không có đường truy cập khẩn cấp được giám sát",
     "K5. Quy trình break-glass có lý do, TTL ≤ 60 phút, cảnh báo, rà soát sau sự kiện  [K+Q]",
     "A, C, I", "P8, P6",
     "Nhật ký break-glass; kết quả 9 kịch bản kiểm thử (Bảng 9)",
     "Trung bình - cần kỷ luật rà soát"],
    ["R6. Tài khoản bị chiếm dụng",
     "K6. MFA bắt buộc, khoá sau 5 lần sai, phát hiện đăng nhập bất thường  [K]",
     "C", "P3, P2",
     "Tỷ lệ tài khoản bật MFA; số lần khoá tài khoản; cảnh báo SIEM",
     "Thấp"],
    ["R7. Dữ liệu lộ khi lưu trữ hoặc sao lưu",
     "K7. Mã hoá dữ liệu khi lưu (AES-256) và khi truyền (TLS 1.3); quản lý khoá tập trung  [M]",
     "C, I", "D1-D4, P4",
     "Cấu hình mã hoá; kiểm tra bản sao lưu không đọc được nếu không có khoá",
     "Thấp - còn rủi ro quản lý khoá"],
    ["R8. Sao lưu hỏng hoặc không khôi phục được",
     "K8. Sao lưu 3-2-1, một bản ngoại tuyến, kiểm thử khôi phục hằng quý  [K+Q]",
     "A, I", "D4",
     "Biên bản kiểm thử khôi phục; RTO/RPO thực tế",
     "Trung bình - phụ thuộc kỷ luật kiểm thử"],
    ["R9. Nhân viên dùng sai quyền",
     "K9. Đào tạo phân biệt mục đích sử dụng, cam kết bảo mật, ký nhận quy chế  [C]",
     "C", "Toàn bệnh viện",
     "Danh sách đã ký; điểm kiểm tra sau đào tạo",
     "Trung bình - yếu tố con người"],
    ["R10. Thiết bị đầu cuối bị mất hoặc bị chiếm",
     "K10. Mã hoá đĩa, khoá màn hình, quản lý thiết bị di động, thu hồi từ xa  [K+M]",
     "C, A", "P1, tablet",
     "Báo cáo thiết bị đã mã hoá; thử thu hồi từ xa",
     "Thấp"],
    ["R11. Truy cập vật lý trái phép vào phòng máy",
     "K11. Kiểm soát ra vào thẻ, camera, tủ khoá thiết bị sao lưu  [P]",
     "C, I, A", "Phòng máy, D4",
     "Nhật ký ra vào; hình ảnh camera",
     "Thấp"],
    ["R12. Sự cố kéo dài do thiếu người có thẩm quyền",
     "K12. Trực an ninh 24/7, quy trình leo thang, diễn tập tình huống  [Q+C]",
     "A", "Ban chỉ đạo, SOC",
     "Lịch trực; biên bản diễn tập; thời gian phản hồi",
     "Trung bình - cần diễn tập đều"],
]

add_table(doc, ["Rủi ro", "Kiểm soát (nhóm)", "Mục tiêu CIA", "Vị trí thực thi", "Bằng chứng kiểm tra",
                "Rủi ro còn lại"],
          CONTROLS, widths=[2.8, 4.0, 1.5, 1.9, 3.9, 2.1], font_size=7.5,
          center_cols=(2,),
          cap="Bảng 7. Ma trận kiểm soát theo năm nhóm biện pháp (MH-04) - 12 kiểm soát")

p(doc, "Phân bố theo nhóm: quản trị - K5 (phần quy trình), K8, K12; kỹ thuật - K1, K2, K3, K4, "
       "K5 (phần kỹ thuật), K6, K10, K12; vật lý - K11; mật mã - K7, K10; con người - K9, K12. "
       "Không có lớp nào một mình đủ để xử lý sự cố: ví dụ K1 giảm phạm vi đọc nhưng chỉ K3 mới "
       "chứng minh được điều gì đã xảy ra, và chỉ K9 mới giảm được lý do truy cập sai.",
  indent_first=0.6)

# ============================================================== 7. BREAK-GLASS
h(doc, "7. Quy trình truy cập khẩn cấp có phê duyệt, ghi vết, cảnh báo và rà soát", 1)
p(doc, "Mục tiêu: vẫn cấp cứu được khi dịch vụ xác thực lỗi, nhưng không biến thành “cửa sau” "
       "không kiểm soát. Quy trình dựa trên bốn nguyên tắc: (1) chỉ dùng khi quy trình thường "
       "không khả dụng; (2) quyền tối thiểu và có thời hạn; (3) mọi hành động đều để lại vết; "
       "(4) luôn có người rà soát sau sự kiện.", indent_first=0.6)
add_figure(doc, "_build/breakglass_flow.png", 11.6,
           "Hình 2. Quy trình truy cập khẩn cấp (break-glass) có phê duyệt và ghi vết")

h(doc, "7.1. Quy tắc cấp quyền", 2)
add_table(doc, ["Mã", "Quy tắc", "Lý do thiết kế"],
          [["R1", "Bắt buộc mã lý do (CAP_CUU, THIEU_DICH_VU, HOI_CHAN) và mô tả ≥ 10 ký tự.",
            "Lý do là bằng chứng để rà soát sau sự kiện."],
           ["R2", "TTL tối đa 60 phút, tự động thu hồi khi hết hạn; yêu cầu vượt sẽ bị cắt về 60.",
            "Giảm thiểu thời gian phơi bày nếu phiên bị chiếm dụng."],
           ["R3", "Chỉ cấp quyền đọc (READ); mọi thao tác ghi phải dùng quy trình thường.",
            "Ghi dữ liệu là rủi ro toàn vẹn cao hơn nhiều so với đọc."],
           ["R4", "Phát cảnh báo đồng thời tới trưởng khoa CNTT, trưởng khoa điều trị, Ban giám "
                  "đốc và SOC.", "Không ai được dùng break-glass mà không bị biết."],
           ["R5", "Ghi vết cả khi bị từ chối, kèm lý do từ chối.",
            "Hành vi dò tìm (thử nhiều lần) cũng là dấu hiệu cần điều tra."],
           ["R6", "Rà soát bắt buộc trong 24 giờ; từ 3 lần trở lên trong 30 ngày thì rà soát "
                  "an ninh.", "Phát hiện lạm dụng lặp lại."],
           ["R7", "Chỉ dùng khi SSO không khả dụng hoặc khi đã có quan hệ chăm sóc.",
            "Ưu tiên quy trình thường để giảm lạm dụng."],
           ["R7b", "Khi SSO vẫn khả dụng nhưng chưa có quan hệ chăm sóc: từ chối, yêu cầu uỷ "
                   "quyền từ khoa điều trị.",
            "Bổ sung sau vòng kiểm thử 1, khi TC-09 phát hiện khoảng trống của quy tắc R7."]],
          widths=[1.2, 8.6, 6.4], font_size=7.9, center_cols=(0,),
          cap="Bảng 8. Quy tắc cấp quyền khẩn cấp")

h(doc, "7.2. Vai trò và trách nhiệm", 2)
for txt in [
    "Người yêu cầu (bác sĩ / điều dưỡng trực): khai báo lý do đúng sự thật, chỉ xem phần hồ sơ cần thiết.",
    "Hệ thống break-glass (P8): kiểm tra quy tắc, cấp quyền có TTL, ghi vết, phát cảnh báo.",
    "Trưởng khoa CNTT: xác nhận nguyên nhân dịch vụ, khôi phục SSO, theo dõi cảnh báo trong giờ sự cố.",
    "Trưởng khoa điều trị: xác nhận quan hệ chăm sóc và tính hợp lý về chuyên môn.",
    "Phụ trách an ninh thông tin: rà soát nhật ký trong 24 giờ, lập biên bản, đề xuất biện pháp.",
    "Ban giám đốc: phê duyệt khi yêu cầu mở rộng phạm vi hoặc khi có lần lặp lại.",
]:
    bullet(doc, txt)

h(doc, "7.3. Kịch bản kiểm thử và kết quả ghi nhận (MH-06)", 2)
p(doc, "Các kịch bản dưới đây được kiểm thử trên mô hình quy tắc của quy trình. Kết quả ghi nhận "
       "là kết quả chạy thực tế của mô hình, không phải dự đoán.", indent_first=0.6)
add_table(doc, ["Mã", "Điều kiện vào", "Kết quả mong đợi", "Kết quả ghi nhận", "Đạt?"],
          [["TC-01", "SSO không khả dụng, lý do hợp lệ, TTL 30 phút, chỉ đọc",
            "Chấp nhận, cảnh báo được gửi",
            "CHẤP NHẬN - “Cấp quyền đọc 30 phút; đã phát cảnh báo tới trưởng khoa CNTT và Ban giám đốc”",
            "Đạt"],
           ["TC-02", "Mô tả lý do quá ngắn (dưới 10 ký tự)",
            "Từ chối", "TỪ CHỐI - “Thiếu mã lý do hợp lệ hoặc mô tả lý do dưới 10 ký tự”", "Đạt"],
           ["TC-03", "SSO hoạt động bình thường, đã có quan hệ chăm sóc",
            "Từ chối, chuyển về quy trình thường",
            "TỪ CHỐI - “SSO khả dụng và đã có quan hệ chăm sóc: chuyển về quy trình thường”", "Đạt"],
           ["TC-04", "Yêu cầu TTL 180 phút", "Cắt về 60 phút, cảnh báo",
            "CHẤP NHẬN - “TTL yêu cầu vượt 60 phút nên bị cắt về 60 phút; Cấp quyền đọc 60 phút…”",
            "Đạt"],
           ["TC-05", "Yêu cầu quyền GHI đơn thuốc", "Từ chối",
            "TỪ CHỐI - “Break-glass chỉ cấp quyền đọc (READ); yêu cầu ghi bị từ chối”", "Đạt"],
           ["TC-06", "Đọc hồ sơ sau khi TTL đã hết", "Từ chối, tự thu hồi phiên",
            "TỪ CHỐI - “Phiên đã hết hạn, quyền tự động thu hồi”", "Đạt"],
           ["TC-07", "Lần thứ 2 trong 30 ngày của cùng tài khoản", "Chấp nhận, cảnh báo",
            "CHẤP NHẬN - cấp 45 phút, có cảnh báo", "Đạt"],
           ["TC-08", "Lần thứ 3 trong 30 ngày của cùng tài khoản",
            "Chấp nhận nhưng buộc rà soát an ninh",
            "CHẤP NHẬN - “...đã đủ 3 lần trong 30 ngày nên bắt buộc rà soát an ninh”", "Đạt"],
           ["TC-09", "SSO vẫn khả dụng nhưng chưa có quan hệ chăm sóc",
            "Từ chối (theo quy tắc bổ sung R7b)",
            "Vòng 1: CHẤP NHẬN (sai) → bổ sung R7b → Vòng 2: TỪ CHỐI - “phải xin uỷ quyền từ khoa "
            "điều trị”", "Đạt\n(vòng 2)"]],
          widths=[1.2, 4.2, 3.3, 6.3, 1.2], font_size=7.6, center_cols=(0, 4),
          cap="Bảng 9. Kịch bản kiểm thử truy cập khẩn cấp và kết quả ghi nhận (MH-06)")

note(doc, "Điểm quan trọng: TC-09 là một ca kiểm thử “thất bại có ích”. Ở vòng 1, mô hình vẫn cấp "
          "quyền dù SSO đang hoạt động bình thường, tức là người dùng có thể lạm dụng break-glass để "
          "vượt qua kiểm soát thường. Nhóm đã bổ sung quy tắc R7b và chạy lại vòng 2 để xác nhận. "
          "Đây là minh chứng cho việc kiểm thử tìm ra lỗi thiết kế trước khi triển khai.")

# ============================================================== 8. RUI RO CON LAI
h(doc, "8. Đánh giá, rủi ro còn lại và thứ tự triển khai", 1)
h(doc, "8.1. Rủi ro còn lại và đánh đổi", 2)
add_table(doc, ["Rủi ro còn lại", "Vì sao còn", "Đánh đổi", "Giới hạn mức chấp nhận"],
          [["Truy cập ngoài phạm vi vẫn có thể xảy ra",
            "Phân quyền theo quan hệ chăm sóc không thể xét hết mọi tình huống lâm sàng.",
            "Siết quyền quá mức làm tăng thời gian cấp cứu.",
            "Chấp nhận mức thấp, bù bằng giám sát và rà soát 24 giờ"],
           ["Break-glass bị lạm dụng",
            "Con người vẫn có thể khai lý do không trung thực.",
            "Quá nhiều lớp xác nhận gây chậm cấp cứu.",
            "Mỗi lần đều có cảnh báo và rà soát bắt buộc"],
           ["Nhật ký vẫn thiếu dữ kiện",
            "Hệ thống cũ chưa ghi lý do; một số thiết bị không đồng bộ giờ.",
            "Ghi quá nhiều thì tốn dung lượng và chứa dữ liệu nhạy cảm.",
            "Bắt buộc tối thiểu các trường cốt lõi, giảm dữ liệu nhạy cảm"],
           ["Sự cố xác thực lặp lại",
            "Dự phòng SSO vẫn dùng chung hạ tầng mạng hoặc cùng lỗi cấu hình.",
            "Chi phí đầu tư hạ tầng dự phòng.",
            "Mục tiêu RTO ≤ 15 phút, kiểm thử mỗi quý"],
           ["Sao lưu chưa được kiểm thử đủ",
            "Kiểm thử khôi phục tốn thời gian và cần môi trường riêng.",
            "Thời gian dừng để kiểm thử.",
            "Bắt buộc hằng quý, có biên bản"]],
          widths=[3.4, 4.6, 3.9, 4.3], font_size=7.9,
          cap="Bảng 10. Rủi ro còn lại, đánh đổi và giới hạn")

h(doc, "8.2. Thứ tự triển khai theo tác động", 2)
for txt in [
    "Ngay lập tức (0-2 tuần): thu hẹp quyền đọc của tài khoản điều dưỡng theo khoa; bắt buộc lý do truy cập; "
    "bật MFA toàn bộ; cấu hình cảnh báo SIEM cho truy cập ngoài phạm vi.",
    "Ngắn hạn (1-3 tháng): triển khai break-glass có TTL và rà soát; dự phòng xác thực; đồng bộ thời gian; "
    "kiểm thử khôi phục sao lưu lần đầu.",
    "Trung hạn (3-12 tháng): phân quyền ABAC theo quan hệ chăm sóc; mã hoá toàn diện; đào tạo toàn nhân viên; "
    "diễn tập sự cố định kỳ.",
]:
    bullet(doc, txt)
p(doc, "Ưu tiên này xuất phát từ tác động: hai việc đầu vừa rẻ vừa giảm ngay rủi ro quyền riêng tư, "
       "trong khi hạ tầng dự phòng tốn kém hơn nhưng cần thiết cho khả năng sẵn sàng.",
  indent_first=0.6)

# ============================================================== 9. KET LUAN
h(doc, "9. Kết luận", 1)
p(doc, "Sự cố tại Bệnh viện Hòa Bình cho thấy: (1) tài sản quan trọng nhất trong cấp cứu không "
       "chỉ là CSDL mà còn là khả năng sẵn sàng của dịch vụ xác thực và độ tin cậy của nhật ký; "
       "(2) một sự cố có thể vừa là vấn đề sẵn sàng (A) vừa là vấn đề bí mật (C), nên ưu tiên "
       "phục hồi phải tách khỏi ưu tiên điều tra; (3) không đủ căn cứ để kết luận rò rỉ dữ liệu, "
       "nhưng đủ căn cứ để coi đây là truy cập cần rà soát; và (4) biện pháp bền vững là phòng thủ "
       "chiều sâu, trong đó quy trình break-glass được giám sát là mắt xích bắt buộc.",
  indent_first=0.6)

# ============================================================== 10. TAI LIEU THAM KHAO
h(doc, "10. Tài liệu tham khảo", 1)
refs = [
    "Tài liệu đề bài: Case study 1.1A - Hồ sơ bệnh án điện tử trong tình huống cấp cứu, Chương 1 "
    "Tổng quan về An toàn thông tin, mục 1.1 đến 1.6.",
    "NIST SP 800-66 Rev. 2 - Implementing the HIPAA Security Rule: A Cybersecurity Resource Guide, "
    "National Institute of Standards and Technology.",
    "NIST SP 800-53 Rev. 5 - Security and Privacy Controls for Information Systems and Organizations.",
    "NIST Cybersecurity Framework (CSF) 2.0 - Govern, Identify, Protect, Detect, Respond, Recover.",
    "ISO/IEC 27001:2022 - Information security, cybersecurity and privacy protection - "
    "Information security management systems - Requirements.",
    "ISO 27799 - Health informatics - Information security management in health using ISO/IEC 27002.",
    "Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân.",
    "Luật Khám bệnh, chữa bệnh và các quy định về hồ sơ bệnh án điện tử của Bộ Y tế.",
    "Shostack, A. (2014). Threat Modeling: Designing for Security. Wiley.",
    "OWASP Application Security Verification Standard (ASVS), phiên bản 4.0.3.",
]
for i, r in enumerate(refs, 1):
    p(doc, f"[{i}] {r}", size=10.5, align="justify", space_after=2, left_indent=0.7,
      line_spacing=1.05)

page_break(doc)
# ============================================================== PHU LUC A
p(doc, "PHỤ LỤC", size=14, bold=True, align="center", space_after=8)
h(doc, "Phụ lục A. Nhật ký giả lập và kết quả truy vấn (MH-05)", 1)
p(doc, "Dữ liệu hoàn toàn giả lập, mã bệnh nhân dạng BN-xxxxx, tên tài khoản dạng vai trò. Nhật ký "
       "có 18 dòng, mỗi dòng là một sự kiện truy cập. Trường Lý do để trống đúng như hiện trạng mô "
       "tả trong đề bài (nhật ký chưa ghi lý do truy cập).", indent_first=0.6)

LOG_HEADERS = ["#", "Thời điểm", "Tài khoản", "Khoa NV", "Mã BN", "Khoa BN", "Hành động",
               "Lý do", "IP", "Kết quả"]
LOG_ROWS = []
for i, r in enumerate(EV.ROWS, 1):
    LOG_ROWS.append([str(i), r[0][11:], r[1], r[3], r[4], r[5], r[6], r[7], r[8],
                     "OK" if r[9] == "THÀNH CÔNG" else "LỖI"])
add_table(doc, LOG_HEADERS, LOG_ROWS,
          widths=[0.7, 1.5, 2.4, 1.4, 1.5, 1.3, 2.4, 2.5, 1.6, 0.9], font_size=7.0,
          center_cols=(0, 1, 3, 4, 5, 8, 9),
          cap=f"Bảng A.1. Nhật ký truy cập giả lập ({len(LOG_ROWS)} dòng, ngày 20/11/2026)")

h(doc, "A.1. Truy vấn và kết quả", 2)
p(doc, "Truy vấn Q1 tìm các lượt truy cập hồ sơ ngoài phạm vi khoa đã thành công:", indent_first=0.6)
p(doc, "SELECT Thoi_diem, Tai_khoan, Khoa_nhan_vien, Ma_BN, Khoa_BN, Hanh_dong\n"
       "FROM nhat_ky\n"
       "WHERE Khoa_BN <> Khoa_nhan_vien AND Ma_BN <> '-' AND Vai_tro <> 'Quản trị'\n"
       "  AND Ket_qua = 'THÀNH CÔNG'\n"
       "ORDER BY Thoi_diem;", size=9.5, align="left", space_after=4)
add_table(doc, ["Thời điểm", "Tài khoản", "Khoa NV", "Mã BN", "Khoa BN", "Hành động"],
          EV.q1_rows(),
          widths=[2.2, 3.8, 2.0, 2.4, 2.2, 3.6], font_size=7.8, center_cols=(0, 3, 4, 5),
          cap=f"Bảng A.2. Kết quả Q1 - {len(EV.q1_rows())} dòng kết quả")
p(doc, "Kết quả Q1 xác nhận: tài khoản dd.nguyen.thi.b thuộc khoa Nội nhưng đã truy cập hồ sơ của "
       "khoa Sản, Ngoại và Nhi - tổng cộng 9 lượt, trong đó 2 lượt là xuất PDF. Đây là bằng chứng "
       "về truy cập ngoài phạm vi khoa, nhưng chưa là bằng chứng về việc dữ liệu đã bị truyền ra "
       "ngoài bệnh viện.", indent_first=0.6)

_n = len(EV.ROWS)
_miss = EV.count("SELECT SUM(CASE WHEN Ly_do = '' THEN 1 ELSE 0 END) FROM nhat_ky")
_bg = EV.count("SELECT COUNT(*) FROM nhat_ky WHERE Hanh_dong = 'TRUY_CAP_KHAN_CAP'")
_min = EV.count("""SELECT ROUND((julianday(MAX(CASE WHEN Hanh_dong = 'PHUC_HOI_DICH_VU'
        THEN Thoi_diem END)) - julianday(MIN(CASE WHEN Ket_qua = 'THẤT BẠI'
        THEN Thoi_diem END))) * 24 * 60) FROM nhat_ky""")
add_table(doc, ["Mã truy vấn", "Mục đích", "Kết quả"],
          [["Q1", "Truy cập hồ sơ ngoài phạm vi khoa (thành công)",
            f"{len(EV.q1_rows())} lượt, tất cả từ dd.nguyen.thi.b"],
           ["Q2", "Tổng hợp theo tài khoản và hành động",
            "dd.nguyen.thi.b: 7 lượt XEM_HO_SO, 2 lượt XUAT_PDF"],
           ["Q3", "Sử dụng truy cập khẩn cấp", f"bs.pham.thi.d: {_bg} lần TRUY_CAP_KHAN_CAP"],
           ["Q4", "Bản ghi thiếu lý do truy cập",
            f"{_miss}/{_n} bản ghi thiếu lý do ({_miss / _n * 100:.0f}%)"],
           ["Q5", "Khung thời gian lỗi xác thực", "Từ 21:03:30 đến 21:12:31"],
           ["Q6", "Thời lượng gián đoạn dịch vụ",
            f"{_min:.1f}".replace(".", ",") + " phút (từ lỗi đầu tiên đến khi khôi phục 21:48:30)"]],
          widths=[2.0, 6.4, 7.8], font_size=7.9, center_cols=(0,),
          cap="Bảng A.3. Tổng hợp kết quả sáu truy vấn")
note(doc, "Cảnh báo về diễn giải Q6: khoảng 45 phút tính từ lỗi đăng nhập đầu tiên (21:03:30) đến "
          "thời điểm ghi nhận khôi phục (21:48:30) khớp với mô tả của đề bài. Tuy vậy, nhật ký ghi "
          "thời điểm hành động của người dùng, không phải thời điểm dịch vụ ngừng hẳn; cần đối chiếu "
          "thêm nhật ký của máy chủ SSO trước khi công bố con số chính thức.")

page_break(doc)
# ============================================================== PHU LUC B
h(doc, "Phụ lục B. Mẫu biên bản rà soát truy cập khẩn cấp", 1)
p(doc, "Mẫu dưới đây điền sẵn ví dụ minh hoạ (dữ liệu giả lập) để thấy cách sử dụng.", indent_first=0.6)
add_table(doc, ["Mục", "Nội dung"],
          [["Mã biên bản", "BB-RS-2026-11-20-01"],
           ["Ngày rà soát", "21/11/2026, 09:15"],
           ["Người rà soát", "Phụ trách an ninh thông tin (đã ký)"],
           ["Sự kiện", "Gián đoạn dịch vụ xác thực 45 phút, tối 20/11/2026"],
           ["Các lần break-glass", "2 lần, đều của bs.pham.thi.d lúc 21:14:08 và 21:34:02"],
           ["Lý do khai báo", "“Bệnh nhân sốt cao, nghi sốc”; “Cần kết quả xét nghiệm”"],
           ["Hồ sơ đã xem", "BN-10455 (khoa Cấp cứu) - cùng khoa với nhân viên"],
           ["Đối chiếu quan hệ chăm sóc", "Có - bệnh nhân nằm khoa Cấp cứu trong ca trực"],
           ["Thời lượng phiên", "30 phút (lần 1), 20 phút (lần 2) - trong hạn TTL"],
           ["Có xuất dữ liệu?", "Không ghi nhận thao tác xuất trong thời gian phiên"],
           ["Đánh giá", "Hợp lý về chuyên môn và trong phạm vi quan hệ chăm sóc"],
           ["Kết luận", "KHÔNG có dấu hiệu lạm dụng; chấp nhận và lưu hồ sơ"],
           ["Đề xuất", "Bổ sung cảnh báo tự động khi break-glass lặp lại quá 2 lần/30 ngày "
                       "(đã có ở R6); đề nghị ghi rõ mã lý do thay vì mô tả tự do"],
           ["Hạn rà soát lần sau", "21/12/2026"]],
          widths=[4.6, 11.6], font_size=8.2,
          cap="Bảng B.1. Biên bản rà soát truy cập khẩn cấp (mẫu điền minh hoạ)")
p(doc, "Quy trình lập biên bản: (1) trích xuất nhật ký break-glass trong 24 giờ; (2) đối chiếu lịch "
       "trực và quan hệ chăm sóc; (3) kiểm tra thao tác xuất / in / truyền file; (4) phỏng vấn người "
       "dùng khi cần; (5) kết luận có / không có dấu hiệu lạm dụng; (6) lưu hồ sơ tối thiểu 12 tháng.",
  size=10.5)

page_break(doc)
# ============================================================== PHU LUC C
h(doc, "Phụ lục C. Đối chiếu minh chứng và phân công", 1)
add_table(doc, ["Mã", "Yêu cầu minh chứng", "Vị trí trong báo cáo", "Trạng thái"],
          [["MH-01", "Bảng tài sản ≥ 10 dòng và giải thích tiêu chí phân loại",
            "Mục 2.1, Bảng 1 (12 tài sản)", "Đạt"],
           ["MH-02", "Sơ đồ luồng dữ liệu có chú giải, ranh giới tin cậy, số thứ tự luồng",
            "Hình 1, Bảng 3 (F1-F22, TB-1...TB-4)", "Đạt"],
           ["MH-03", "Bảng CIA tách sự kiện đã biết, giả định, cần xác minh",
            "Mục 4.1, Bảng 4", "Đạt"],
           ["MH-04", "Ma trận kiểm soát: mỗi đề xuất xử lý một rủi ro cụ thể",
            "Mục 6, Bảng 7 (R1-R12 → K1-K12)", "Đạt"],
           ["MH-05", "Nhật ký giả lập và kết quả truy vấn chỉ ra truy cập ngoài phạm vi khoa",
            "Phụ lục A, Bảng A.1-A.3", "Đạt"],
           ["MH-06", "Kịch bản kiểm thử break-glass: điều kiện vào, kết quả mong đợi, kết quả ghi nhận",
            "Mục 7.3, Bảng 9 (TC-01...TC-09)", "Đạt"]],
          widths=[1.4, 6.4, 5.6, 1.8], font_size=8.2, center_cols=(0, 3),
          cap="Bảng 11. Đối chiếu minh chứng bắt buộc MH-01 ... MH-06")

h(doc, "Phân công thực hiện", 2)
add_table(doc, ["Thành viên", "Phần đảm nhận"],
          [["Nguyễn Văn A", "Bối cảnh, tài sản (Mục 1-2), tổng hợp báo cáo"],
           ["Trần Thị B", "Sơ đồ luồng dữ liệu (Mục 3), phân tích CIA và hậu quả (Mục 4)"],
           ["Lê Văn C", "Ma trận kiểm soát (Mục 6), break-glass và kiểm thử (Mục 7), phụ lục"],
           ["Cả nhóm", "Rà soát chéo, đánh giá rủi ro còn lại (Mục 8), kết luận (Mục 9)"]],
          widths=[4.2, 12.0], font_size=8.4,
          cap="Bảng C.1. Phân công thực hiện")

doc.save(OUT_DOCX)
print("saved", OUT_DOCX)
