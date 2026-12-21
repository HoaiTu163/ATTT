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
