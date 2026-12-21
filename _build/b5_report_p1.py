# -*- coding: utf-8 -*-
"""Bao cao Case Study 1.1B -phan 1: bia, muc luc, muc dich & truong du lieu."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from docx_helpers import (add_figure, add_table, bullet, h, new_document, note, p,
                          page_break, setup_header_footer, add_toc, set_orientation,
                          _cell_margins, _fixed_layout, _set_cell)

DATA_PATH = os.path.join("minh_chung_1_1B", "du_lieu_gia_lap.json")
with open(DATA_PATH, encoding="utf-8") as f:
    D = json.load(f)
RAW, CLEAN = D["raw"], D["clean"]
RAW_FIELDS, CLEAN_FIELDS = D["raw_fields"], D["clean_fields"]

DOCX = "Bao_cao_Case_study_1.1B.docx"
doc = new_document()
setup_header_footer(doc, "An toàn thông tin - Case study 1.1B - Nhóm sinh viên")

# ------------------------------------------------------------------ BIA
for _ in range(2):
    p(doc, "", space_after=6)
p(doc, "TRƯỜNG ĐẠI HỌC", size=12.5, bold=True, align="center", space_after=0)
p(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=12.5, bold=True, align="center", space_after=0)
p(doc, "Học phần: An toàn thông tin", size=11.5, italic=True, align="center", space_after=0)
p(doc, "", space_after=14)
p(doc, "BÁO CÁO CASE STUDY", size=20, bold=True, align="center", space_after=2)
p(doc, "Case study 1.1B - Chương 1", size=13, bold=True, align="center", space_after=0)
p(doc, "Tổng quan về An toàn thông tin", size=12, align="center", space_after=16)
p(doc, "CÁ NHÂN HÓA DỊCH VỤ BẰNG DỮ LIỆU KHÁCH HÀNG", size=15, bold=True,
  align="center", space_after=4)
p(doc, "Giảm thiểu dữ liệu, quản trị vòng đời và trách nhiệm với nhà cung cấp AI",
  size=11.5, italic=True, align="center", space_after=20)

info = [("Nhóm thực hiện", "Nhóm 02 - Lớp ATTT"),
        ("Thành viên", "Nguyễn Văn A, Trần Thị B, Lê Văn C"),
        ("Giảng viên hướng dẫn", "Th.S ..."),
        ("Hình thức nộp", "Báo cáo Word, xuất kèm bản PDF"),
        ("Ngày hoàn thành", "21/12/2026")]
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
note(doc, "Cam kết: toàn bộ 30 bản ghi dùng trong báo cáo là dữ liệu giả lập. Nhóm không sử dụng "
          "thông tin khách hàng thật. Tập dữ liệu thô (“raw”) chỉ tồn tại trong phụ lục để phục vụ "
          "kiểm thử bộ lọc và không được đưa vào AI.", size=9.5)
page_break(doc)

# ------------------------------------------------------------------ MUC LUC
p(doc, "MỤC LỤC", size=14, bold=True, align="center", space_after=8)
add_toc(doc)
p(doc, "", space_after=6)
p(doc, "DANH MỤC HÌNH VÀ BẢNG", size=12.5, bold=True, space_after=4)
for line in [
    "Hình 1. Vòng đời dữ liệu khách hàng trong hệ thống AI, có prompt, log, embedding, sao lưu và môi trường thử nghiệm",
    "Bảng 6c. Quy trình kiểm tra đầu vào và đầu ra (5 điểm chặn)",
    "Bảng 1. Mục đích xử lý và danh mục trường dữ liệu (MH-02)",
    "Bảng 2. Biến đổi áp dụng cho từng trường trước khi chia sẻ",
    "Bảng 3. Phân loại dữ liệu, CIA, quyền riêng tư và thời hạn lưu giữ",
    "Bảng 4. Ma trận trách nhiệm giữa Minh Tâm và nhà cung cấp (MH-04)",
    "Bảng 5. Danh mục yêu cầu tối thiểu với nhà cung cấp",
    "Bảng 6. Kết quả kiểm thử phát hiện dữ liệu nhạy cảm (MH-05)",
    "Bảng 7. Chỉ số lưu giữ và bằng chứng xóa theo kho dữ liệu (MH-06)",
    "Bảng 8. Rủi ro còn lại và đánh đổi",
    "Bảng 9. Đối chiếu minh chứng bắt buộc",
]:
    p(doc, line, size=10, space_after=1, left_indent=0.4)
page_break(doc)

# ------------------------------------------------------------------ 1
h(doc, "1. Bối cảnh, vấn đề và nguyên tắc tiếp cận", 1)
h(doc, "1.1. Tình huống", 2)
p(doc, "Công ty bán lẻ Minh Tâm muốn dùng lịch sử mua hàng, phản hồi chăm sóc khách hàng và hành vi "
       "trên ứng dụng để huấn luyện hệ thống AI gợi ý sản phẩm. Nhóm kinh doanh đề nghữ giữ toàn bộ "
       "dữ liệu vô thời hạn vì “có thể hữu ích trong tương lai”. Nhà cung cấp AI yêu cầu một bản sao "
       "dữ liệu đặt tại môi trường thử nghiệm nằm ngoài tài khoản đám mây do doanh nghiệp quản lý, "
       "đồng thời muốn lưu prompt và đầu ra để cải thiện dịch vụ.", indent_first=0.6)
p(doc, "Dữ liệu hiện có nhiều trường không phục vụ cá nhân hóa. Một số phản hồi văn bản chứa số "
       "điện thoại và thông tin thanh toán. Ban lãnh đạo cần một phương án vừa khai thác được giá "
       "trị dữ liệu, vừa duy trì bí mật, toàn vẹn, sẵn sàng và quyền riêng tư của khách hàng.",
  indent_first=0.6)

h(doc, "1.2. Vấn đề cốt lõi", 2)
for txt in [
    "Giá trị kinh doanh không đồng nghĩa với quyền sử dụng: dữ liệu có thể có ích trong tương lai, "
    "nhưng điều đó không tạo ra quyền dùng nó cho mục đích khác.",
    "Bảo mật khác quyền riêng tư: mã hóa tốt vẫn có thể dùng sai mục đích. Một hệ thống “được mã "
    "hóa” nhưng huấn luyện trên dữ liệu thu thập cho mục đích khác vẫn vi phạm quyền riêng tư.",
    "Bản sao không chỉ nằm trong cơ sở dữ liệu: còn có prompt, đầu ra, embedding, nhật ký, sao lưu "
    "và môi trường thử nghiệm của nhà cung cấp.",
    "Ranh giới trách nhiệm không rõ: nhà cung cấp nằm ngoài tài khoản đám mây của doanh nghiệp, nên "
    "không thể chỉ dựa vào cấu hình mặc định của họ.",
]:
    bullet(doc, txt)

h(doc, "1.3. Nguyên tắc thiết kế", 2)
for txt in [
    "Mục đích xác định (purpose specification): chỉ xử lý dữ liệu cho “gợi ý sản phẩm theo phân khúc "
    "hành vi”, không dùng cho chấm điểm tín dụng, định giá khác biệt hay bán lại cho bên thứ ba.",
    "Giảm thiểu dữ liệu (data minimisation): chỉ giữ trường có liên quan trực tiếp đến mục đích; "
    "mọi trường còn lại phải loại bỏ hoặc biến đổi.",
    "Giảm thiểu theo vòng đời: kiểm soát từ lúc thu thập đến lúc xóa, kể cả các bản sao trung gian.",
    "Chứng minh được: mỗi yêu cầu với nhà cung cấp đều có bằng chứng kiểm tra (nhật ký, báo cáo xóa, "
    "kết quả kiểm thử định kỳ).",
]:
    bullet(doc, txt)

# ------------------------------------------------------------------ 2
h(doc, "2. Mục đích xử lý và trường dữ liệu (MH-01, MH-02)", 1)
p(doc, "Mục đích được phê duyệt: “Cá nhân hóa gợi ý sản phẩm dựa trên nhóm hành vi mua và tương "
       "tác, không nhằm nhận dạng từng cá nhân”. Từ mục đích này, 17 trường gốc được rà soát; "
       "12 trường giữ lại sau biến đổi, 5 trường bị loại bỏ hoàn toàn.", indent_first=0.6)
add_table(doc, ["Trường gốc", "Mục đích đề xuất", "Quyết định", "Lý do"],
          [["ho_ten", "Không cần", "LOẠI BỎ", "Định danh trực tiếp; không ảnh hưởng chất lượng gợi ý"],
           ["email", "Không cần", "LOẠI BỎ", "Định danh trực tiếp; có thể chứa trong phản hồi"],
           ["dien_thoai", "Không cần", "LOẠI BỎ", "Định danh trực tiếp; thường lẫn trong văn bản"],
           ["customer_id (KH-xxxx)", "Cần đối chiếu nội bộ", "BIẾN ĐỔI",
            "Thay bằng mã giả PSD-... (hash có salt); không gửi mã gốc cho NCC"],
           ["vi_do, kinh_do", "Chỉ cần khu vực", "BIẾN ĐỔI",
            "Tọa độ chính xác → tên thành phố; tránh nhận dạng vị trí"],
           ["phan_hoi (văn bản)", "Cần cho phân tích cảm xúc", "BIẾN ĐỔI",
            "Quét và che số điện thoai/email/số thẻ bằng bộ lọc P1-P6"],
           ["lich_su_mua", "Cần", "GIỮ", "Tín hiệu trực tiếp cho mô hình gợi ý"],
           ["so_lan_mua_12th, gia_tri_mua_12th", "Cần", "GIỮ",
            "Phản ánh mức độ giao dịch; dùng để phân khúc"],
           ["hanh_vi_app", "Cần", "GIỮ", "Tín hiệu hành vi trên ứng dụng"],
           ["nhan_chien_dich", "Cần", "GIỮ", "Nhãn chiến dịch phục vụ đánh giá"],
           ["ngay giao dịch cụ thể", "Không cần mức ngày", "BIẾN ĐỔI", "Đổi thành ngày tương đối T1…T30"],
           ["kenh, phan_loai_vung", "Cần", "GIỮ", "Dùng cho phân khúc và đo lường"]],
          widths=[3.5, 3.2, 2.0, 7.5], font_size=7.9, center_cols=(2,),
          cap="Bảng 1. Mục đích xử lý và danh mục trường dữ liệu (MH-02)")

h(doc, "2.1. Biến đổi dữ liệu trước khi chia sẻ", 2)
add_table(doc, ["Nhóm trường", "Phép biến đổi", "Kết quả trên tập 30 bản ghi"],
          [["Định danh trực tiếp (ho_ten, email, dien_thoai)", "Xóa hoàn toàn",
            "0 giá trị còn lại trong tập clean"],
           ["Mã khách hàng", "Hash SHA-256 có salt cố định, cắt 12 ký tự → PSD-...",
            "30/30 mã được thay thế"],
           ["Vị trí (vi_do, kinh_do)", "Generalize thành tên thành phố",
            "30/30 tọa độ bị loại bỏ"],
           ["Phản hồi văn bản", "Quét 6 luật P1-P6, thay bằng nhãn [*_DA_XOA]",
            "10/30 phản hồi gốc chứa dữ liệu nhạy cảm; 0 còn lại sau lọc"],
           ["Ngày giao dịch", "Đổi thành chỉ số ngày tương đối", "30/30 bản ghi"]],
          widths=[4.0, 5.9, 6.3], font_size=8.0,
          cap="Bảng 2. Biến đổi áp dụng cho từng trường trước khi chia sẻ")
p(doc, "Tập dữ liệu gồm 30 bản ghi: 17 trường ở dạng gốc và 12 trường sau tẩy định danh. Tập gốc "
       "chỉ dùng để kiểm thử bộ lọc; tập sạch mới là đầu vào duy nhất được phép rời khỏi doanh "
       "nghiệp (xem Phụ lục A và B).", indent_first=0.6)
