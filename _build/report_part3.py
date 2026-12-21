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
