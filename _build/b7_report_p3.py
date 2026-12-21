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
