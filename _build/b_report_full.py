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

# ------------------------------------------------------------------ 3. VONG DOI
h(doc, "3. Vòng đời dữ liệu và các vị trí phát sinh bản sao (MH-03)", 1)
p(doc, "Hình 1 mô tả bảy giai đoạn và bảy vị trí tồn tại bản sao (B1-B7). Đường đứt nét màu đỏ là "
       "lần dữ liệu vượt ra khỏi sự kiểm soát trực tiếp của Minh Tâm - đây là điểm cần hợp đồng và "
       "kiểm chứng chặt nhất.", indent_first=0.6, keep_with_next=True)
land = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(land, landscape=True)
add_figure(doc, "_build/b_lifecycle.png", 25.7,
           "Hình 1. Vòng đời dữ liệu khách hàng trong hệ thống AI, có prompt, log, embedding, sao lưu và môi trường thử nghiệm")
port = doc.add_section(WD_SECTION.NEW_PAGE)
set_orientation(port, landscape=False)

add_table(doc, ["Giai đoạn / bản sao", "Chủ thể kiểm soát", "Dữ liệu tồn tại ở đâu", "Rủi ro chính"],
          [["1. Thu thập", "Minh Tâm", "Kho gốc (B1), nội bộ", "Thu thập thừa từ đầu"],
           ["2. Làm sạch, tách định danh", "Minh Tâm", "Tập sạch (B2)", "Lọc sót định danh"],
           ["3. Huấn luyện", "Minh Tâm + NCC", "Mô hình, B4 embedding", "Khó xóa embedding đã huấn luyện"],
           ["4. Suy luận", "NCC vận hành", "Prompt (B3), output, log (B5)", "Prompt chứa dữ liệu thô"],
           ["5. Phản hồi khách", "Minh Tâm", "Giao diện, log hiển thị", "Mô hình nhắc lại email/SDT"],
           ["6. Môi trường thử nghiệm NCC", "Nhà cung cấp", "B7 bản sao ngoài tài khoản công ty",
            "Không kiểm soát trực tiếp"],
           ["7. Sao lưu", "Minh Tâm", "B6 sao lưu ngoại tuyến", "Bản sao cũ không được xóa theo TTL"],
           ["8. Xóa", "Minh Tâm + NCC", "Tất cả B1-B7", "Chỉ xóa bảng chính, quên index/log"]],
          widths=[3.1, 2.8, 5.0, 5.3], font_size=7.9,
          cap="Bảng 3. Chủ thể kiểm soát từng giai đoạn")

# ------------------------------------------------------------------ 4. PHAN LOAI
h(doc, "4. Phân loại dữ liệu, CIA và quyền riêng tư", 1)
add_table(doc, ["Nhóm dữ liệu", "Độ nhạy", "C (bí mật)", "I (toàn vẹn)", "A (sẵn sàng)", "Quyền riêng tư", "TTL"],
          [["Định danh trực tiếp (gốc)", "Rất cao", "Mã hóa, chỉ nội bộ", "Không cho sửa", "Chỉ khi cần đối chiếu",
            "Không được dùng cho AI", "90 ngày"],
           ["Mã giả PSD + phân khúc", "Trung bình", "Không công khai", "Phải đúng khi huấn luyện", "Cao trong lúc gợi ý",
            "Giảm thiểu, không nhận dạng lại", "180 ngày"],
           ["Lịch sử mua, hành vi app", "Trung bình", "Chia sẻ có kiểm soát", "Sai → gợi ý sai", "Cao",
            "Dùng đúng mục đích đã khai", "180 ngày"],
           ["Phản hồi đã lọc", "Thấp-trung bình", "Che thông tin nhạy cảm", "Không đổi nghĩa", "Trung bình",
            "Không chứa SĐT/email/thẻ", "180 ngày"],
           ["Prompt và đầu ra", "Cao", "Không lưu thô", "Gắn record_id", "Theo phiên",
            "Che trước khi lưu", "30 ngày"],
           ["Embedding / index", "Cao", "Kiểm soát truy cập", "Đồng bộ nguồn", "Cao",
            "Có thể tái nhận dạng → coi như dữ liệu gốc", "30 ngày"],
           ["Nhật ký truy cập", "Trung bình", "Giới hạn đọc", "Chỉ thêm, không sửa", "Cao",
            "Không ghi dữ liệu thừa", "90 ngày"],
           ["Bản sao lưu", "Cao", "Mã hóa ngoại tuyến", "Kiểm thử khôi phục", "Theo RTO",
            "Cùng TTL với nguồn", "180 ngày"],
           ["Bản sao tại NCC", "Cao", "Hợp đồng + kiểm toán", "Đối chiếu bản gốc", "Theo SLA",
            "Hoàn trả rồi xóa", "45 ngày"]],
          widths=[2.9, 1.6, 2.6, 2.6, 2.4, 3.0, 1.1], font_size=7.5, center_cols=(1, 6),
          cap="Bảng 3. Phân loại dữ liệu, CIA, quyền riêng tư và thời hạn lưu giữ")
note(doc, "Điểm dễ nhầm: dữ liệu có thể được mã hóa (tốt cho C) nhưng vẫn dùng sai mục đích (xấu cho "
          "quyền riêng tư). Vì vậy bảng trên tách riêng cột “Quyền riêng tư” thay vì gộp vào bí mật.")

page_break(doc)
# ------------------------------------------------------------------ 5. NCC
h(doc, "5. Trách nhiệm với nhà cung cấp AI", 1)
h(doc, "5.1. Ma trận trách nhiệm (MH-04)", 2)
p(doc, "Ký hiệu: M = Minh Tâm chịu trách nhiệm chính; N = nhà cung cấp; M+N = cùng chịu trách nhiệm "
       "và phải có bằng chứng từ hai phía.", indent_first=0.6)
add_table(doc, ["Hoạt động", "Chủ thể", "Bằng chứng kiểm tra"],
          [["Quyết định mục đích và danh mục trường", "M", "Biên bản phê duyệt (Phụ lục C)"],
           ["Tẩy định danh trước khi gửi", "M", "Kết quả quét MH-05: 0 phát hiện"],
           ["Bảo mật tài khoản và đường truyền", "M+N", "Cấu hình TLS, nhật ký đăng nhập"],
           ["Kiểm soát truy cập trong môi trường thử nghiệm", "N", "Danh sách người truy cập, role"],
           ["Không dùng dữ liệu để huấn luyện mô hình chung", "N", "Điều khoản hợp đồng + báo cáo định kỳ"],
           ["Không lưu prompt/đầu ra thô quá 30 ngày", "N", "Cấu hình log + chứng từ xóa"],
           ["Không chuyển dữ liệu cho bên thứ ba", "N", "Danh sách subprocessors"],
           ["Thông báo sự cố trong 72 giờ", "N", "Biên bản sự cố, waktu phát hiện/báo"],
           ["Hoàn trả bản sao khi kết thúc", "N", "Biên bản bàn giao"],
           ["Xóa dữ liệu, embedding, log, sao lưu", "N", "Deletion Certificate (Phụ lục D)"],
           ["Kiểm tra định kỳ 6 tháng", "M+N", "Báo cáo đánh giá, truy vấn mẫu"],
           ["Báo cáo với cơ quan quản lý", "M", "Hồ sơ sự cố, biên bản"]],
          widths=[6.2, 1.9, 8.1], font_size=8.0, center_cols=(1,),
          cap="Bảng 4. Ma trận trách nhiệm giữa Minh Tâm và nhà cung cấp (MH-04)")

h(doc, "5.2. Danh mục điều khoản tối thiểu", 2)
add_table(doc, ["Điều khoản", "Nội dung yêu cầu", "Bằng chứng"],
          [["Mục đích", "Chỉ dùng cho gợi ý sản phẩm theo phân khúc; cấm dùng lại cho mục đích khác",
            "Biên bản phê duyệt, báo cáo sử dụng"],
           ["Vị trí", "Môi trường thử nghiệm được đặt tên rõ, khu vực lưu trữ xác định",
            "Cấu hình tài khoản, khu vực"],
           ["Quyền truy cập", "Danh sách người được truy cập, nguyên tắc tối thiểu, MFA",
            "Nhật ký đăng nhập"],
           ["Sử dụng lại", "Không dùng vào mô hình chung, không chia sẻ cho bên thứ ba",
            "Điều khoản hợp đồng, kiểm toán"],
           ["Thông báo sự cố", "Trong 72 giờ kể từ khi phát hiện; nội dung tối thiểu rõ",
            "Biên bản sự cố"],
           ["Hoàn trả", "Trả lại bản sao hoặc xác nhận đã xóa trong 15 ngày",
            "Biên bản bàn giao"],
           ["Hủy dữ liệu", "Xóa cả prompt, output, embedding, log và bản sao lưu trong 30 ngày",
            "Deletion Certificate"],
           ["Kiểm toán", "Cho phép Minh Tâm kiểm tra định kỳ 6 tháng",
            "Báo cáo đánh giá"]],
          widths=[2.7, 8.5, 5.0], font_size=7.9,
          cap="Bảng 5. Danh mục yêu cầu tối thiểu với nhà cung cấp")

# ------------------------------------------------------------------ 6. KIEM TRA DAU VAO / DAU RA
h(doc, "6. Kiểm tra đầu vào và đầu ra (MH-05)", 1)
p(doc, "Cùng một bộ sáu luật P1-P6 được áp dụng tại ba điểm: trước khi tạo prompt, trước khi ghi "
       "log và trước khi hiển thị đầu ra. Bộ lọc chặn thay vì chỉ cảnh báo: nếu phát hiện, yêu cầu "
       "bị từ chối và ghi vết lý do.", indent_first=0.6)

# --- Hinh 2: luong kiem tra dau vao/ra ---
from docx.shared import Cm as _Cm
p(doc, "", space_after=0)
add_table(doc, ["Điểm kiểm tra", "Hành động", "Kết quả nếu phát hiện"],
          [["(1) Trước khi tạo prompt", "Quét bản ghi bằng P1-P6; loại bỏ/che trường định danh",
            "Từ chối bản ghi có P3 (thẻ); ghi vết lý do"],
           ["(2) Trước khi gửi NCC", "Quét lại prompt đã lắp ráp; so sánh với whitelist trường",
            "Chặn gửi, phát cảnh báo cho phụ trách an ninh"],
           ["(3) Trước khi ghi log", "Thay nội dung prompt bằng mã yêu cầu + mã PSD + danh sách luật kích hoạt",
            "Không lưu văn bản thô; log chỉ có mã"],
           ["(4) Trước khi hiển thị output", "Quét đầu ra bằng P1-P6; thay bằng nhãn [*_DA_XOA]",
            "Ghi cảnh báo lặp lại; nếu ≥3 lần thì rà soát mô hình"],
           ["(5) Sau 30 ngày", "Đối chiếu prompt/embedding/log với manifest xóa",
            "Yêu cầu Deletion Certificate từ NCC"]],
          widths=[3.6, 7.0, 5.6], font_size=7.9,
          cap="Bảng 6c. Quy trình kiểm tra đầu vào và đầu ra (5 điểm chặn)")
note(doc, "Bảng 6c được trình bày dạng bảng để giữ được thứ tự luồng và nội dung chặn khi in. "
          "Sáu luật P1-P6 được dùng lại ở cả bốn điểm, tránh trường hợp chỉ lọc lúc đầu vào.",
     size=8.5)
add_table(doc, ["Luật", "Loại dữ liệu", "Mẫu phát hiện được", "Hành động"],
          [["P1", "Số điện thoại", "09xxxxxxxx (10 chữ số bắt đầu 0)", "Thay [SO_DT_DA_XOA], chặn prompt"],
           ["P2", "Email", "nguyenvan003@outlook.com", "Thay [EMAIL_DA_XOA]"],
           ["P3", "Số thẻ thanh toán", "4242 xxxx xxxx xxxx", "Từ chối toàn bộ bản ghi"],
           ["P4", "Họ tên đầy đủ", "...", "Thay [TEN_DA_XOA]"],
           ["P5", "Tọa độ chính xác", "15.532, 108.359", "Thay bằng tên thành phố"],
           ["P6", "Mã khách hàng gốc", "KH-0003", "Thay bằng mã PSD"]],
          widths=[1.2, 3.5, 6.3, 5.2], font_size=7.9, center_cols=(0,),
          cap="Bảng 6. Kết quả kiểm thử phát hiện dữ liệu nhạy cảm (MH-05)")

add_table(doc, ["Mã", "Điều kiện kiểm thử", "Kết quả mong đợi", "Kết quả ghi nhận", "Đạt?"],
          [["TC-01", "Quét 30 bản ghi gốc", "Có phát hiện", "124 lượt phát hiện (P1/P2/P3/P4/P6)",
            "Đạt"],
           ["TC-02", "Prompt chứa dữ liệu chưa lọc", "Bị chặn trước khi gửi NCC",
            "4 mục bị phát hiện; bộ lọc chặn", "Đạt"],
           ["TC-03", "Prompt sau khi redact", "Không còn dữ liệu nhạy cảm",
            "0 phát hiện", "Đạt"],
           ["TC-04", "Log lưu prompt thô", "Phát hiện trong log",
            "4 mục bị phát hiện; đổi sang lưu hash", "Đạt"],
           ["TC-05", "Mô hình nhắc lại email/SDT", "Chặn trước khi hiển thị",
            "3 mục bị phát hiện", "Đạt"],
           ["TC-06", "Quét 30 bản ghi đã làm sạch", "0 phát hiện", "0 phát hiện", "Đạt"]],
          widths=[1.2, 4.3, 3.7, 6.0, 1.0], font_size=7.8, center_cols=(0, 4),
          cap="Bảng 6b. Kết quả chi tiết sáu ca kiểm thử")

note(doc, "Bài học từ vòng kiểm thử: ban đầu luật email chỉ nhận dạng có dấu “.” miền, nên sót các "
          "địa chỉ dạng kh003.gmail.com. Nhóm đã đổi dữ liệu giả lập sang định dạng email thực tế "
          "và chạy lại toàn bộ chuỗi kiểm thử. Đây là lý do bảng số liệu trong báo cáo khớp với file "
          "minh chứng trong thư mục minh_chung_1_1B.")

h(doc, "6.1. Quy trình kiểm tra", 2)
for txt in [
    "Đầu vào: mọi bản ghi trước khi đưa vào prompt đều qua bộ lọc P1-P6; bản ghi có P3 (số thẻ) bị "
    "từ chối hoàn toàn, không chỉ che một phần.",
    "Prompt: chỉ chứa mã PSD, danh mục sản phẩm, phân khúc và cảm xúc; không chứa tên, email, số "
    "điện thoại hay tọa độ.",
    "Log: không lưu nội dung prompt thô; chỉ lưu mã yêu cầu, mã PSD, số luật đã kích hoạt và thời gian.",
    "Đầu ra: đi qua cùng bộ lọc trước khi hiển thị; nếu mô hình nhắc lại dữ liệu nhạy cảm thì thay "
    "bằng nhãn và ghi cảnh báo.",
]:
    bullet(doc, txt)

page_break(doc)
# ------------------------------------------------------------------ 7. SO LIEU
h(doc, "7. Chỉ số lưu giữ và bằng chứng xóa (MH-06)", 1)
p(doc, "Thời điểm đánh giá: 21/12/2026. Mỗi kho có thời hạn lưu giữ riêng; khi đến hạn, hệ thống "
       "tạo một mã xóa đối chiếu được. Mã này chỉ là bằng chứng mô phỏng, không phải chữ ký số.",
  indent_first=0.6)
add_table(doc, ["Kho", "Số bản ghi", "TTL", "Đã lưu", "Hết hạn", "Trạng thái", "Còn (%)"],
          [["S1 Kho gốc (raw) - nội bộ", "30", "90 ngày", "81 ngày", "30/12/2026", "Còn hạn", "100%"],
           ["S2 Tập đã tách định danh", "30", "180 ngày", "81 ngày", "30/03/2027", "Còn hạn", "100%"],
           ["S3 Prompt/embedding gửi NCC", "30", "30 ngày", "50 ngày", "01/12/2026", "Đã hết hạn-xóa", "0%"],
           ["S4 Nhật ký truy cập/suy luận", "120", "90 ngày", "50 ngày", "30/01/2027", "Còn hạn", "100%"],
           ["S5 Bản sao lưu tập clean", "30", "180 ngày", "81 ngày", "30/03/2027", "Còn hạn", "100%"],
           ["S6 Môi trường thử nghiệm NCC", "30", "45 ngày", "36 ngày", "30/12/2026", "Còn hạn", "100%"]],
          widths=[4.0, 1.8, 1.9, 1.8, 2.6, 2.6, 1.5], font_size=7.8,
          center_cols=(1, 2, 3, 4, 5, 6),
          cap="Bảng 7. Chỉ số lưu giữ và bằng chứng xóa theo kho dữ liệu (MH-06)")
p(doc, "Chỉ số chính: (1) tỷ lệ trường bị loại bỏ: 5/17 = 29%; (2) tỷ lệ bản ghi sạch còn chứa định "
       "danh: 0%; (3) tỷ lệ bản ghi đến hạn đã xóa tại thời điểm đánh giá: 30/270 = 11,1% (mới chỉ "
       "có kho S3 hết hạn); (4) thời gian xóa thực tế mục tiêu ≤ 30 ngày kể từ khi hết hạn.",
  indent_first=0.6)
p(doc, "Bằng chứng xóa của S3: DEL-D3F44E4E0EF2, 30 bản ghi, ngày 01/12/2026. Bằng chứng này phải "
       "đi kèm Deletion Certificate của nhà cung cấp; nếu chỉ xóa bảng chính mà quên embedding/index "
       "và log thì chưa coi là hoàn tất.", indent_first=0.6)

# ------------------------------------------------------------------ 8. DANH GIA
h(doc, "8. Đánh giá: rủi ro còn lại và đánh đổi", 1)
add_table(doc, ["Rủi ro còn lại", "Đánh đổi với chất lượng mô hình", "Biện pháp giảm thiểu"],
          [["Bỏ tên, email, SĐT làm mất một số tín hiệu cá nhân",
            "Gợi ý kém cá nhân hóa hơn một chút", "Dùng phân khúc và hành vi thay thế"],
           ["Che số điện thoại trong phản hồi có thể làm mất ngữ cảnh khiếu nại",
            "Phân tích cảm xúc kém chính xác hơn", "Giữ lại nhãn [SO_DT_DA_XOA] để biết có liên hệ"],
           ["Generalize tọa độ thành thành phố", "Mất gợi ý theo khu vực nhỏ",
            "Dùng vùng phân khúc A/B/C"],
           ["Không thể xóa hoàn toàn embedding đã huấn luyện",
            "Phải huấn luyện lại để loại ảnh hưởng", "Lưu manifest nguồn, có thể rebuild khi cần"],
           ["Nhà cung cấp nằm ngoài tài khoản đám mây",
            "Khó kiểm chứng", "Hợp đồng + kiểm toán 6 tháng + Deletion Certificate"],
           ["Hash PSD vẫn có thể bị kết hợp với nguồn khác để nhận dạng lại",
            "Không thể cam kết ẩn danh tuyệt đối", "Không gửi khóa salt, cấm đối chiếu ngoài"]],
          widths=[4.6, 5.0, 6.6], font_size=7.9,
          cap="Bảng 8. Rủi ro còn lại và đánh đổi")
p(doc, "Kết luận: phương án này chấp nhận một mức giảm nhẹ về độ cá nhân hóa để đổi lấy khả năng "
       "chứng minh tuân thủ. Điểm yếu lớn nhất không nằm ở thuật toán mà ở việc nhà cung cấp nằm "
       "ngoài tầm kiểm soát trực tiếp; vì vậy điều khoản hợp đồng và bằng chứng xóa quan trọng "
       "không kém phần kỹ thuật.", indent_first=0.6)

# ------------------------------------------------------------------ 9. TL TK
h(doc, "9. Tài liệu tham khảo", 1)
refs = [
    "Tài liệu đề bài: Case study 1.1B - Cá nhân hóa dịch vụ bằng dữ liệu khách hàng, Chương 1 "
    "Tổng quan về An toàn thông tin.",
    "Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân.",
    "Luật An ninh mạng; Luật Bảo vệ dữ liệu cá nhân và các văn bản hướng dẫn liên quan.",
    "GDPR Regulation (EU) 2016/679 - Article 5 (data minimisation, storage limitation), "
    "Article 28 (processor), Article 33 (breach notification).",
    "NIST SP 800-53 Rev. 5 - Security and Privacy Controls for Information Systems and Organizations.",
    "NIST AI Risk Management Framework (AI RMF 1.0), 2023.",
    "ISO/IEC 27001:2022 - Information security management systems - Requirements.",
    "ISO/IEC 27701:2019 - Privacy information management.",
    "OWASP Top 10 for Large Language Model Applications - Sensitive Information Disclosure.",
]
for i, r in enumerate(refs, 1):
    p(doc, f"[{i}] {r}", size=10.5, align="justify", space_after=2, left_indent=0.7,
      line_spacing=1.05)

# ------------------------------------------------------------------ PHU LUC
page_break(doc)
p(doc, "PHỤ LỤC", size=14, bold=True, align="center", space_after=8)

h(doc, "Phụ lục A. Danh mục 30 bản ghi giả lập đã loại bỏ định danh (MH-01)", 1)
p(doc, "Dưới đây là 30 bản ghi sạch, hiển thị 6 trường đầu để kiểm tra nhanh. Tập đầy đủ 12 trường "
       "nằm trong file minh_chung_1_1B/clean/khach_hang_da_tay_dinh_danh.csv.", indent_first=0.6)
add_table(doc, ["#", "record_id", "Mã ẩn danh", "Phân khúc", "Lịch sử mua", "Thành phố"],
          [[str(i), r["record_id"], r["ma_khach_hang_an_danh"], r["ma_vai_tro"],
            r["lich_su_mua"], r["thanh_pho"]] for i, r in enumerate(CLEAN, 1)],
          widths=[0.9, 2.0, 4.1, 2.1, 4.6, 2.5], font_size=7.2,
          center_cols=(0, 1, 3, 5),
          cap="Bảng A.1. 30 bản ghi giả lập đã tẩy định danh trực tiếp")
p(doc, "Tiêu chí đã đạt: không có ho_ten, email, dien_thoai, vi_do/kinh_do hay mã KH-xxxx trong tập "
       "sạch. Bộ lọc MH-05 TC-06 quét lại và ghi nhận 0 phát hiện.", indent_first=0.6)

h(doc, "Phụ lục B. Dữ liệu gốc dùng để kiểm thử bộ lọc", 1)
p(doc, "5 bản ghi trích từ tập raw (cố tình chứa dữ liệu nhạy cảm giả lập) để thấy rõ đầu vào mà bộ "
       "lọc phải chặn. Tập này KHÔNG được gửi tới nhà cung cấp AI.", indent_first=0.6)
add_table(doc, ["record_id", "Họ tên", "Email", "Điện thoại", "Địa chỉ gần đúng", "Phản hồi gốc"],
          [[r["record_id"], r["ho_ten"], r["email"], r["dien_thoai"],
            f"{r['vi_do']}, {r['kinh_do']}", r["phan_hoi"]]
           for r in RAW if "@" in r["phan_hoi"]][:5],
          widths=[1.6, 2.4, 3.5, 2.2, 2.5, 4.0], font_size=7.2,
          cap="Bảng B.1. Mẫu dữ liệu gốc (giả lập) - chỉ dùng để kiểm thử")

h(doc, "Phụ lục C. Mẫu biên bản phê duyệt đưa dữ liệu vào môi trường AI", 1)
add_table(doc, ["Mục", "Nội dung"],
          [["Mã biên bản", "PD-1.1B-2026-001"],
           ["Ngày đề xuất", "21/12/2026"],
           ["Mục đích xử lý", "Gợi ý sản phẩm theo phân khúc hành vi; không nhận dạng từng cá nhân"],
           ["Bên đề xuất", "Nhóm kinh doanh - chịu trách nhiệm giải trình mục đích"],
           ["Tập dữ liệu", "30 bản ghi, 12 trường, file khach_hang_da_tay_dinh_danh.csv"],
           ["Trường bị loại", "ho_ten, email, dien_thoai, vi_do, kinh_do"],
           ["Kết quả kiểm thử lọc", "MH-05 TC-06: 0 phát hiện dữ liệu nhạy cảm"],
           ["Môi trường đích", "Môi trường thử nghiệm của nhà cung cấp AI (ngoài tài khoản công ty)"],
           ["Điều khoản kèm theo", "Mục đích, vị trí, quyền truy cập, cấm sử dụng lại, thông báo sự cố "
                                   "72h, hoàn trả 15 ngày, hủy trong 30 ngày, kiểm toán 6 tháng"],
           ["Thời hạn lưu giữ", "30 ngày tại NCC; 180 ngày tại bản sao lưu nội bộ"],
           ["Ý kiến an toàn thông tin", "Đồng ý với điều kiện có Deletion Certificate khi kết thúc"],
           ["Quyết định", "PHÊ DUYỆT có điều kiện"],
           ["Người phê duyệt", "Ban Giám đốc - (ký)"]],
          widths=[4.4, 11.8], font_size=8.2,
          cap="Bảng C.1. Biên bản phê duyệt (mẫu điền minh họa)")

h(doc, "Phụ lục D. Mẫu xác nhận xóa dữ liệu", 1)
add_table(doc, ["Mục", "Nội dung"],
          [["Mã xác nhận", "DEL-D3F44E4E0EF2"],
           ["Kho dữ liệu", "S3 - Prompt/embedding tại nhà cung cấp"],
           ["Số bản ghi", "30"],
           ["Ngày hết hạn", "01/12/2026"],
           ["Ngày xóa thực tế", "03/12/2026"],
           ["Phạm vi xóa", "Bản ghi gốc, prompt, đầu ra, embedding, chỉ mục và log liên quan"],
           ["Phương pháp", "Xóa logic + ghi đè bản sao lưu; không thể khôi phục"],
           ["Người thực hiện", "Đại diện nhà cung cấp AI - (ký)"],
           ["Người chứng kiến", "Phụ trách bảo vệ dữ liệu, Minh Tâm - (ký)"],
           ["Kiểm tra lại", "Truy vấn mã PSD trả về 0 kết quả ngày 05/12/2026"],
           ["Kết luận", "Đã xóa đúng hạn, chấp nhận"]],
          widths=[4.4, 11.8], font_size=8.2,
          cap="Bảng D.1. Xác nhận xóa (mẫu điền minh họa)")

page_break(doc)
h(doc, "Phụ lục E. Đối chiếu minh chứng và phân công", 1)
add_table(doc, ["Mã", "Yêu cầu", "Vị trí", "Trạng thái"],
          [["MH-01", "30 bản ghi giả lập đã loại bỏ định danh", "Phụ lục A, Bảng A.1", "Đạt"],
           ["MH-02", "Đối chiếu mục đích với trường, lý do giữ/loại", "Mục 2, Bảng 1-2", "Đạt"],
           ["MH-03", "Vòng đời có prompt/log/embedding/sao lưu/NCC", "Hình 1, Bảng 3", "Đạt"],
           ["MH-04", "Ma trận trách nhiệm doanh nghiệp - NCC", "Mục 5, Bảng 4", "Đạt"],
           ["MH-05", "Kiểm thử phát hiện dữ liệu nhạy cảm", "Mục 6, Bảng 6, 6b", "Đạt"],
           ["MH-06", "Chỉ số lưu giữ và bằng chứng xóa", "Mục 7, Bảng 7", "Đạt"]],
          widths=[1.4, 6.6, 5.8, 1.4], font_size=8.2, center_cols=(0, 3),
          cap="Bảng 9. Đối chiếu minh chứng bắt buộc")

add_table(doc, ["Thành viên", "Phần đảm nhận"],
          [["Nguyễn Văn A", "Bối cảnh, mục đích và trường dữ liệu (Mục 1-2)"],
           ["Trần Thị B", "Vòng đời, phân loại CIA và quyền riêng tư (Mục 3-4)"],
           ["Lê Văn C", "Quản trị NCC, kiểm thử, chỉ số lưu giữ (Mục 5-7), phụ lục"],
           ["Cả nhóm", "Rà soát chéo, đánh giá rủi ro, kết luận"]],
          widths=[4.2, 12.0], font_size=8.4,
          cap="Bảng E.1. Phân công thực hiện")

doc.save(DOCX)
print("saved", DOCX)
