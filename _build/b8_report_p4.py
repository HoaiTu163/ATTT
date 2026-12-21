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
