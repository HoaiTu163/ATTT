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
