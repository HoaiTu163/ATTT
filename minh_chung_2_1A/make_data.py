# -*- coding: utf-8 -*-
"""Dữ liệu giả lập và tính toán minh chứng cho Case Study 2.1A.
Mô hình: 12 máy chủ, 420 máy trạm, 35 thiết bị cửa hàng, 35 cửa hàng của Sao Việt.
Mọi số liệu là GIẢ LẬP phục vụ phân tích, không phải dữ liệu thật của doanh nghiệp.
"""
import csv
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(BASE, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

# 1. DANH MỤC TÀI SẢN / DỊCH VỤ TRỌNG YẾU (MH-01)
# id, tên, loại, chủ sở hữu, quy mô, ưu tiên CIA, RTO(phút), RPO(phút), phụ thuộc, ghi chú
ASSETS = [
    ["S01", "Dịch vụ bán hàng tại cửa hàng (POS chịu lỗi cục bộ)", "Ứng dụng",
     "Giám đốc Bán hàng", "35 cửa hàng / 35 TB", "A > I > C", 60, 15, "S09, S06",
     "Đã chạy cục bộ 6 giờ trong sự cố; cần đồng bộ lại tồn kho và đơn hàng"],
    ["S02", "Đồng bộ tồn kho trung tâm", "Ứng dụng",
     "Giám đốc Chuỗi cung ứng", "2 node", "I > A > C", 240, 30, "S09, S04, S06",
     "Dừng toàn phần; lệch tồn kho sau 6 giờ bán hàng cục bộ"],
    ["S03", "Cổng thương mại điện tử (Web/API đặt hàng)", "Ứng dụng",
     "Giám đốc TMĐT", "2 node + CDN", "A > C > I", 120, 15, "S09, S02, S06, S10",
     "Ngừng hoạt động; mất đơn hàng trực tiếp"],
    ["S04", "Báo cáo tài chính / Kế toán / ERP", "Ứng dụng",
     "Giám đốc Tài chính", "2 node", "I > C > A", 480, 0, "S09, S06",
     "Dừng; yêu cầu RPO = 0 vì không chấp nhận mất bút toán"],
    ["S05", "Dịch vụ danh tính & xác thực (AD / IdP)", "Danh tính",
     "Trưởng phòng CNTT", "2 DC + 12 máy chủ", "A > C > I", 30, 15, "S06, S11",
     "Tài khoản quản trị bị chiếm đoạt; MFA chưa áp dụng cho quản trị nội bộ"],
    ["S06", "Máy chủ ứng dụng trung tâm (12 máy chủ)", "Hạ tầng",
     "Trưởng phòng CNTT", "12 máy chủ", "A > I > C", 120, 30, "S11, S07",
     "Nhiều máy chủ bị mã hóa trong sự cố"],
    ["S07", "Sao lưu trực tuyến (cùng miền quản trị)", "Sao lưu",
     "Trưởng phòng CNTT", "1 cụm NAS", "A > I > C", 240, 60, "S05, S06",
     "KHÔNG được coi là kiểm soát hiệu quả: chia sẻ miền AD, nghi ngờ bị mã hóa"],
    ["S08", "Sao lưu ngoại tuyến / bất biến (offline, immutable)", "Sao lưu",
     "Trưởng phòng CNTT", "1 băng từ dùng riêng", "A > I > C", 480, 1440, "S11",
     "Bản gần nhất cách sự cố 7 ngày ⇒ RPO thực tế 7 ngày, vượt xa mục tiêu"],
    ["S09", "Cơ sở dữ liệu quản trị (SQL chính)", "Dữ liệu",
     "Quản trị CSDL", "2 node (1 bị mã hóa)", "I > A > C", 120, 15, "S06, S11",
     "Chứa đơn hàng, tồn kho, khách hàng, tài chính"],
    ["S10", "Cổng thanh toán trực tuyến", "Ứng dụng",
     "Giám đốc Tài chính", "1 cụm", "C > I > A", 180, 15, "S03, S09, S06",
     "Liên kết TMĐT và đối tác thanh toán"],
    ["S11", "Nhật ký tập trung / SIEM (log trực quan lý)", "Nhật ký",
     "Phụ trách ATTT", "1 cụm + WORM", "I > C > A", 60, 15, "S06",
     "Cần bảo toàn trước khi phục hồi để phục vụ điều tra rò rỉ"],
    ["S12", "Quản trị thiết bị cửa hàng / mạng chi nhánh", "Hạ tầng",
     "Trưởng phòng Hạ tầng", "35 cửa hàng", "A > I > C", 120, 30, "S05, S06",
     "VPN cửa hàng đã bật MFA; tương lai cần tách mạng và cấp quyền riêng"],
]

# 2. 15 PHÁT HIỆN QUÉT GIẢ LẬP (MH-03)
# CVSS 4,3 - 9,8; 3 phát hiện trên tài sản công khai Internet (V01, V04, V06)
# f = [mã, tài sản, tên tài sản, mô tả lỗ hổng, CVSS, phơi_bày_điểm, phơi_bày,
#      kiểm_soát_bù_điểm, kiểm_soát_bù, ảnh_hưởng_nghiệp_vụ, khả_năng_khai_thác]
FINDINGS = [
    ["V01", "S05", "IdP/AD (tài khoản quản trị)", "CVE-2026-xxxx1: RCE không xác thực trên dịch vụ AD Federation",
     9.8, 5, "Internet (VPN/IdP công khai)", 5, "Không có; MFA chưa áp dụng cho tài khoản quản trị nội bộ",
     "Chiếm đoạt toàn quyền → mã hóa 12 máy chủ, dừng cả 4 dịch vụ", "Cao - có exploit công khai"],
    ["V02", "S05", "IdP/AD", "Tài khoản quản trị dùng mật khẩu tĩnh, không MFA, không tách quyền",
     9.1, 3, "Nội bộ (qua VPN có MFA)", 5, "Không có; VPN MFA không bảo vệ đăng nhập AD nội bộ",
     "Leo thang đặc quyền và di chuyển ngang không bị nhận thấy", "Cao - tái sử dụng thông tin xác thực"],
    ["V03", "S07", "Sao lưu trực tuyến", "Sao lưu chia sẻ cùng miền AD, tài khoản backup có quyền ghi/xóa",
     9.0, 3, "Nội bộ (cùng miền AD)", 5, "Không có; không có bản immutable, cùng danh tính bị chiếm",
     "Mất toàn bộ bản sao gần nhất → buộc dùng bản 7 ngày trước", "Cao - sau khi có admin AD"],
    ["V04", "S09", "CSDL chính", "CVE-2026-xxxx2: SQL injection trên API đồng bộ tồn kho",
     8.8, 5, "Internet (API công khai)", 3, "Trung bình: WAF có rules cơ bản, chưa validate tham số",
     "Đọc/sửa đơn hàng, tồn kho, dữ liệu khách hàng", "Cao - dễ khai thác từ xa"],
    ["V05", "S06", "Máy chủ trung tâm (12 máy chủ)", "Dịch vụ quản trị từ xa (RDP/WinRM) mở rộng với tài khoản admin",
     8.6, 3, "Nội bộ (qua VPN)", 4, "Yếu: chỉ có VPN MFA, không có JIT / bastion",
     "Triển khai ransomware trực tiếp lên 12 máy chủ", "Cao - sau khi có tài khoản admin"],
    ["V06", "S03", "Cổng TMĐT", "CVE-2026-xxxx3: lỗi deserialization trên API đặt hàng",
     8.2, 5, "Internet (cổng public)", 3, "Trung bình: WAF + rate limit, chưa patch",
     "Dừng cổng bán hàng, nguy cơ đọc dữ liệu đơn hàng", "Trung bình-cao - có thể khai thác"],
    ["V07", "S11", "SIEM / nhật ký", "Nhật ký không được gửi sang kho WORM, admin AD có thể xóa log",
     7.8, 3, "Nội bộ", 4, "Yếu: có log cục bộ nhưng không bất biến",
     "Kẻ tấn công xóa vết, cản trở điều tra rò rỉ", "Trung bình - cần quyền admin"],
    ["V08", "S08", "Sao lưu ngoại tuyến", "Chưa kiểm thử khôi phục và không có bản sao gần nhất (< 7 ngày)",
     7.5, 1, "Nội bộ sâu / ngoại tuyến", 5, "Không có; RPO thực tế 1440 phút",
     "Mất dữ liệu 7 ngày nếu phải phục hồi từ bản ngoại tuyến", "Không cần khai thác - là lỗ hổng vận hành"],
    ["V09", "S01", "POS cửa hàng (35 thiết bị)", "Hệ điều hành POS hết hỗ trợ, chưa áp dụng bản vá 6 tháng",
     7.3, 3, "Nội bộ chi nhánh / VPN", 3, "Trung bình: phân vùng mạng, POS chạy chế độ cục bộ",
     "Làm lây lan sang cửa hàng nếu đồng bộ lại", "Trung bình"],
    ["V10", "S04", "Báo cáo tài chính / ERP", "Tài khoản dịch vụ dùng chung, không xoay vòng mật khẩu",
     6.9, 3, "Nội bộ", 4, "Yếu: có phân quyền ứng dụng nhưng tài khoản dịch vụ chia sẻ",
     "Sửa báo cáo tài chính, mất toàn vẹn bút toán", "Trung bình"],
    ["V11", "S12", "Mạng chi nhánh / VPN", "Thiết bị VPN cửa hàng chưa cập nhật firmware, có CVE TLS",
     6.5, 3, "Nội bộ / DMZ VPN", 3, "Trung bình: đã bật MFA cho VPN, phân vùng VLAN",
     "Mất kết nối cửa hàng hoặc nghe lén lưu lượng", "Thấp-trung bình"],
    ["V12", "S10", "Cổng thanh toán", "Khóa API thanh toán lưu trong cấu hình không mã hóa",
     6.4, 3, "Nội bộ", 2, "Mạnh: giới hạn IP, xoay vòng 90 ngày, log truy cập",
     "Giả mạo đơn thanh toán nếu lộ khóa", "Thấp"],
    ["V13", "S02", "Đồng bộ tồn kho", "Thiếu kiểm tra toàn vẹn dữ liệu giữa POS và kho trung tâm",
     5.9, 3, "Nội bộ", 3, "Trung bình: có đối soát hàng ngày, không realtime",
     "Lệch tồn kho sau 6 giờ bán hàng cục bộ", "Không cần khai thác - sai sót vận hành"],
    ["V14", "S01", "Máy trạm văn phòng (420 máy)", "Chưa bật mã hóa ổ đĩa trên một số máy trạm",
     5.4, 3, "Nội bộ", 3, "Trung bình: EDR cơ bản, phân vùng mạng",
     "Lộ dữ liệu nếu thiết bị bị mất / bị chiếm", "Thấp"],
    ["V15", "S06", "Máy chủ không dùng (legacy)", "Dịch vụ cũ còn bật, không có chủ sở hữu và không được quét",
     4.3, 1, "Nội bộ sâu", 4, "Yếu: có ACL mạng nhưng chưa có danh mục",
     "Điểm nóng khai thác ngang nếu bị bỏ qua", "Thấp"],
]


def priority(f):
    """P = 0,40*(CVSS/9,8*10) + 0,25*Phơi_bày + 0,20*Giá_trị_TS + 0,15*(5-Kiểm_soát_bù)."""
    cvss, ex, comp = f[4], f[5], f[7]
    val = 5 if f[1] in ("S05", "S07", "S08", "S09", "S11") else (
        4 if f[1] in ("S01", "S02", "S03", "S04", "S06") else 3)
    return round(0.40 * (cvss / 9.8 * 10) + 0.25 * ex + 0.20 * val + 0.15 * (5 - comp), 2)


def priority_level(score):
    if score >= 8.0: return "P1 - Khẩn cấp"
    if score >= 7.0: return "P2 - Cao"
    if score >= 5.5: return "P3 - Trung bình"
    return "P4 - Thấp"


RANKED = sorted(enumerate(FINDINGS, 1), key=lambda x: -priority(x[1]))
CVSS_ORDER = sorted(FINDINGS, key=lambda x: -x[4])

# 3. 10 KỊCH BẢN RỦI RO (MH-02): R = L × I, L/I ∈ 1..5
def risk_level(r):
    if r <= 4: return "Thấp"
    if r <= 9: return "Trung bình"
    if r <= 14: return "Cao"
    return "Rất cao"


# [mã, tài sản, đe dọa, lỗ hổng, L, I, kiểm soát hiện có, chiến lược, L', I', ghi chú]
SCENARIOS = [
    ["R-01", "S05 IdP/AD, S06 12 máy chủ",
     "Ransomware mã hóa toàn bộ hệ thống sau khi chiếm tài khoản quản trị",
     "V02: admin không MFA; V05: RDP/WinRM mở; V01: IdP RCE",
     4, 5, "VPN có MFA; không có MFA admin; không có JIT",
     "Giảm (MFA admin, tách tài khoản, JIT bastion, EDR, phân vùng, bản immutable)",
     2, 4, "Vốn có 20 (Rất cao); còn lại 8 (Trung bình)"],
    ["R-02", "S07 Sao lưu trực tuyến, S08 Sao lưu ngoại tuyến",
     "Mất toàn bộ bản sao gần nhất do backup chia sẻ miền AD và bị mã hóa",
     "V03: backup cùng miền AD; V08: RPO 7 ngày, chưa kiểm thử khôi phục",
     4, 5, "Có bản ngoại tuyến nhưng cách 7 ngày; trực tuyến cùng AD",
     "Giảm (tách danh tính backup, immutable/air-gap, lịch 4h, kiểm thử định kỳ)",
     2, 4, "Vốn có 20; còn lại 8"],
    ["R-03", "Dữ liệu khách hàng (S09, S03)",
     "Rò rỉ dữ liệu khách hàng (tuyên bố của kẻ tấn công, CHƯA có bằng chứng)",
     "Chưa xác định; cần điều tra log egress/DNS/API",
     3, 5, "Chưa có kiểm chứng exfiltration; SIEM có thể bị xóa (V07)",
     "Giảm + Chuyển giao (bảo toàn log WORM, điều tra DLP/Forensic, báo cơ quan quản lý nếu xác nhận)",
     3, 5, "Vốn có 15 (Rất cao); GIỮ NGUYÊN đến khi có kết quả điều tra"],
    ["R-04", "S03 TMĐT, S10 Thanh toán",
     "Gián đoạn bán hàng online, mất đơn hàng và doanh thu trong 24-48 giờ",
     "V06: RCE API công khai; V12: khóa API; phụ thuộc S05/S09",
     4, 4, "WAF cơ bản, CDN, không có chế độ suy giảm an toàn",
     "Giảm (patch V06, trang thái bảo trì có kiểm soát, thanh toán dự phòng, RTO 120p)",
     2, 3, "Vốn có 16; còn lại 6"],
    ["R-05", "S02 Đồng bộ tồn kho, S01 POS",
     "Lệch tồn kho và đơn hàng sau 6 giờ bán hàng cục bộ",
     "V13: thiếu kiểm tra toàn vẹn; V09: POS hết hỗ trợ",
     4, 3, "Đã bán cục bộ, có đối soát hàng ngày",
     "Giảm (đối chiếu giao dịch/ton kho trước đồng bộ lại, patch POS, RPO 30p)",
     2, 2, "Vốn có 12 (Cao); còn lại 4"],
    ["R-06", "S04 Báo cáo tài chính / ERP",
     "Mất toàn vẹn số liệu tài chính, không thể kết toán cuối tháng",
     "V10: tài khoản dịch vụ chia sẻ; phụ thuộc S05/S09",
     3, 4, "Phân quyền ứng dụng, chưa có tài khoản riêng",
     "Giảm (tách tài khoản dịch vụ, ký tên bút toán, RPO = 0 qua log giao dịch)",
     2, 3, "Vốn có 12 (Cao); còn lại 6"],
    ["R-07", "S11 SIEM / nhật ký",
     "Kẻ tấn công xóa/sửa nhật ký làm mất khả năng điều tra",
     "V07: log không WORM, admin AD có thể xóa",
     3, 4, "Có log cục bộ, không bất biến",
     "Giảm (forward sang WORM riêng miền, đồng bộ NTP, hash chain)",
     2, 2, "Vốn có 12; còn lại 4"],
    ["R-08", "S01 POS, S12 mạng 35 cửa hàng",
     "Lây lan mã độc từ trung tâm xuống 35 cửa hàng qua đồng bộ/VPN",
     "V09: POS hết hỗ trợ; V11: firmware VPN cũ",
     3, 4, "Đã cắt VPN khi sự cố; phân vùng VLAN",
     "Giảm (patch, phân vùng mạng, allowlist, EDR các thiết bị cửa hàng)",
     2, 3, "Vốn có 12; còn lại 6"],
    ["R-09", "S05 danh tính / S06 máy chủ",
     "Đăng nhập lại bằng tài khoản đã bị chiếm đoạt sau khi phục hồi",
     "V01/V02 chưa xóa sạch session/token; không thu hồi Kerberos ticket",
     3, 5, "Chưa có quy trình thu hồi toàn diện",
     "Giảm (reset AD KRBTGT 2 lần, thu hồi token/session, xoay vòng mọi secret)",
     1, 4, "Vốn có 15; còn lại 4"],
    ["R-10", "Toàn doanh nghiệp (uy tín, pháp lý)",
     "Thông tin sai lệch về rò rỉ dữ liệu gây hoang mang và chế tài",
     "Chưa có bằng chứng; tăng báo chí/khách hàng do tuyên bố của kẻ tấn công",
     3, 3, "Chưa có kế hoạch truyền thông khủng hoảng",
     "Chấp nhận có điều kiện + Giảm (thông báo theo kịch bản đã duyệt, khẳng định điều tra)",
     2, 2, "Vốn có 9 (Trung bình); còn lại 4"],
]
SCENARIOS[4][7] = "Giảm (đối chiếu giao dịch/tồn kho trước đồng bộ lại, patch POS, RPO 30p)"

# 4. KẾ HOẠCH XỬ LÝ (MH-04)
PLAN = [
    ["A01", "Cách ly 12 máy chủ, cắt VPN cửa hàng, vô hiệu hóa tài khoản admin bị chiếm, thu hồi session",
     "R-01, R-09", "Giảm / Chữa", "Trưởng ban ATTT (Incident Commander)", "T+0 đến T+2h",
     "Lệnh cách ly số 21-12-2026-01; bản ghi firewall/EDR; danh sách tài khoản đã vô hiệu hóa"],
    ["A02", "Bảo toàn bằng chứng: ảnh RAM/ổ đĩa 3 máy chủ đầu tiên, WORM log SIEM, hash toàn bộ file log",
     "R-03, R-07", "Giảm", "Điều tra số ATTT", "T+1h đến T+6h",
     "Biên bản bảo toàn + mã băm SHA-256; log forward thành công sang WORM"],
    ["A03", "Bật MFA bắt buộc cho toàn bộ tài khoản quản trị nội bộ + tách tài khoản admin/power user",
     "R-01, V02", "Giảm", "Quản trị danh tính", "T+24h (trong 24h đầu)",
     "Báo cáo 100% admin có MFA; ảnh chụp chính sách; kết quả đăng nhập thất bại không MFA"],
    ["A04", "Kiểm thử khôi phục từ bản sao ngoại tuyến cách ly trong môi trường sandbox",
     "R-02, MH-05", "Giảm", "Quản trị sao lưu + ATTT", "T+8h đến T+20h",
     "Biên bản MH-05: log khôi phục, mã băm dữ liệu, kết quả truy vấn mẫu, thời gian RTO/RPO"],
    ["A05", "Tách miền danh tính sao lưu, bật immutable/air-gap, lịch sao lưu 4h (RPO ≤ 30p)",
     "R-02, V03, V08", "Giảm", "Quản trị sao lưu", "Ngày 1-30",
     "Sơ đồ miền riêng; chính sách retention/WORM; 7 ngày log sao lưu liên tục"],
    ["A06", "Patch V01 (IdP), V04 (SQLi), V06 (RCE TMĐT); tăng cường WAF cho API công khai",
     "R-01, R-04", "Giảm", "Quản trị hệ thống + Phòng ứng dụng", "Ngày 1-14",
     "Báo cáo quét lại 0/3 phát hiện Internet; bảng catalogue phiên bản; kết quả pentest"],
    ["A07", "Điều tra khả năng rò rỉ dữ liệu: log egress/DNS/proxy, lưu lượng ra, đối chiếu tuyên bố",
     "R-03", "Giảm / Làm rõ", "Đơn vị điều tra số (có thể thuê bên thứ 3)", "Ngày 1-14",
     "Báo cáo điều tra có kết luận có/không có bằng chứng; danh sách log và IP đã kiểm tra"],
    ["A08", "Chuyển nhật ký sang kho WORM riêng miền, đồng bộ NTP, hash chain",
     "R-07, V07", "Giảm", "Phụ trách SIEM", "Ngày 1-30",
     "Cấu hình forward; thử nghiệm xóa log bị từ chối; báo cáo đối chiếu hash"],
    ["A09", "Xây dựng và kiểm thử quy trình phục hồi RTO/RPO cho 7 dịch vụ trọng yếu",
     "R-04, R-05, R-06", "Giảm", "Ban phục hồi (CNTT + nghiệp vụ)", "Ngày 15-60",
     "Tài liệu runbook; kết quả 2 lần diễn tập; bảng so sánh RTO/RPO mục tiêu vs thực tế"],
    ["A10", "Cập nhật danh mục tài sản, chủ sở hữu, RTO/RPO; rà soát 6 tháng/lần",
     "R-08, MH-01", "Giảm", "Giám đốc CNTT", "Ngày 15-30",
     "Bàn giao danh mục 12 dịch vụ có chủ sở hữu ký duyệt; lịch rà soát"],
    ["A11", "Mua bảo hiểm an ninh mạng / ransomware và thỏa thuận đối tác phản ứng khẩn cấp",
     "R-03, R-04", "Chuyển giao", "Giám đốc Tài chính", "Ngày 30-60",
     "Hợp đồng bảo hiểm; số hotline IR 24/7; điều khoản bồi hoàn"],
    ["A12", "Chấp nhận rủi ro còn lại sau khi đã áp dụng kiểm soát, có rà soát định kỳ",
     "R-03, R-10", "Chấp nhận có điều kiện", "Ban Giám đốc", "Ngày 60-90",
     "Biên bản chấp nhận rủi ro có chữ ký; lịch rà soát 90 ngày"],
]

# 5. DÒNG THỜI GIAN 24 GIỜ ĐẦU (MH-06)
TIMELINE = [
    ["T+00:00", "XÁC NHẬN", "Phát hiện nhiều máy chủ bị mã hóa; thông báo báo động (cảnh báo EDR/SIEM)", "SOC / CNTT"],
    ["T+00:20", "XÁC NHẬN", "Kích hoạt IRC; xác nhận POS vẫn chạy cục bộ, TMDT/tồn kho/tài chính dừng", "Incident Commander"],
    ["T+00:45", "XÁC NHẬN", "Lệnh cách ly: cắt VPN 35 cửa hàng, ngăn kết nối giữa 12 máy chủ và mạng sản xuất", "Quản trị mạng"],
    ["T+01:15", "XÁC NHẬN", "Vô hiệu hóa tài khoản quản trị nghi bị chiếm; thu hồi session/token đang hoạt động", "Quản trị danh tính"],
    ["T+02:00", "XÁC NHẬN", "Xác nhận sao lưu trực tuyến cùng miền AD → nghi ngờ bị ảnh hưởng; khóa không cho ghi/xóa", "Quản trị sao lưu"],
    ["T+02:30", "GIẢ THUYẾT", "Kẻ tấn công tuyên bố đã lấy dữ liệu khách hàng → CHƯA CÓ BẰNG CHỨNG, mở điều tra", "IC + Pháp chế"],
    ["T+03:00", "XÁC NHẬN", "Bảo toàn: dump 3 máy chủ đầu tiên, forward log sang WORM, tính SHA-256", "Điều tra số"],
    ["T+04:00", "CẦN KIỂM CHỨNG", "Kiểm tra log egress/DNS/proxy 7 ngày gần nhất để xác nhận có/không có truyền dữ liệu ra", "Điều tra số"],
    ["T+06:00", "XÁC NHẬN", "Bật MFA bắt buộc cho toàn bộ tài khoản quản trị nội bộ; tách tài khoản dịch vụ", "Quản trị danh tính"],
    ["T+08:00", "XÁC NHẬN", "Khởi tạo khôi phục thử nghiệm từ bản ngoại tuyến trong sandbox (MH-05)", "Quản trị sao lưu"],
    ["T+10:30", "XÁC NHẬN", "Thử nghiệm thành công một máy chủ CSDL mẫu; đối chiếu mã băm và số bản ghi", "Nhóm khôi phục"],
    ["T+12:00", "CẦN KIỂM CHỨNG", "Đối chiếu đơn hàng POS cục bộ 6 giờ với CSDL để lập kế hoạch đồng bộ lại", "Bán hàng + CNTT"],
    ["T+14:00", "XÁC NHẬN", "Thông báo kịch bản cho khách hàng/nhân sự: hệ thống đang xử lý, chưa khẳng định rò rỉ", "Truyền thông"],
    ["T+18:00", "XÁC NHẬN", "Phục hồi dịch vụ danh tính và xác thực; reset KRBTGT 2 lần; xoay vòng secret", "Quản trị danh tính"],
    ["T+20:00", "XÁC NHẬN", "Kết thúc kiểm thử MH-05; lập biên bản đề xuất phục hồi các dịch vụ theo thứ tự ưu tiên", "IC"],
    ["T+24:00", "XÁC NHẬN", "Báo cáo tình hình 24h cho Ban Giám đốc; vẫn giữ kết luận 'chưa có bằng chứng rò rỉ'", "IC + Ban GD"],
]

CSV_FILES = {
    "tai_san_rto_rpo.csv": (["ID", "Tên dịch vụ/tài sản", "Loại", "Chủ sở hữu", "Quy mô",
                             "Ưu tiên CIA", "RTO_phút", "RPO_phút", "Phụ thuộc trực tiếp", "Ghi chú"], ASSETS),
    "quet_15_phat_hien.csv": (["Mã", "Tài sản", "Tên tài sản", "Mô tả lỗ hổng", "CVSS",
                               "Phơi_bày_điểm", "Phơi_bày", "Kiểm_soát_bù_điểm", "Kiểm_soát_bù",
                               "Ảnh hưởng nghiệp vụ", "Khả năng khai thác"], FINDINGS),
    "kich_ban_rui_ro.csv": (["Mã", "Tài sản", "Đe dọa", "Lỗ hổng", "L", "I", "R_vốn_có",
                             "Mức_vốn_có", "Kiểm soát hiện có", "Chiến lược xử lý",
                             "L'_còn_lại", "I'_còn_lại", "R_còn_lại", "Mức_còn_lại", "Ghi chú"],
                            [[s[0], s[1], s[2], s[3], s[4], s[5], s[4]*s[5], risk_level(s[4]*s[5]),
                              s[6], s[7], s[8], s[9], s[8]*s[9], risk_level(s[8]*s[9]), s[10]]
                             for s in SCENARIOS]),
    "ke_hoach_xu_ly.csv": (["Mã", "Hành động", "Liên kết", "Chiến lược", "Người phụ trách",
                            "Thời hạn", "Bằng chứng hoàn thành"], PLAN),
    "dong_thoi_gian_24h.csv": (["Thời điểm", "Trạng thái", "Sự kiện", "Đơn vị thực hiện"], TIMELINE),
}

for name, (hdr, rows) in CSV_FILES.items():
    with open(os.path.join(RAW_DIR, name), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(hdr)
        w.writerows(rows)

SUMMARY = [{"rank": rank, "id": f[0], "asset": f[1], "cvss": f[4],
            "exposure": f[5], "comp": f[7], "score": priority(f),
            "level": priority_level(priority(f)), "vuln": f[2]}
           for rank, (_, f) in enumerate(RANKED, 1)]

with open(os.path.join(BASE, "ket_qua_phan_tich.json"), "w", encoding="utf-8") as f:
    json.dump({"assets": ASSETS, "findings": FINDINGS, "ranking": SUMMARY,
               "cvss_top5": [x[0] for x in CVSS_ORDER[:5]],
               "priority_top5": [x["id"] for x in SUMMARY[:5]],
               "scenarios": SCENARIOS, "plan": PLAN, "timeline": TIMELINE},
              f, ensure_ascii=False, indent=2)

print("Top 5 ưu tiên bối cảnh:", [x["id"] for x in SUMMARY[:5]],
      "điểm:", [x["score"] for x in SUMMARY[:5]])
print("Top 5 theo CVSS:", [x[0] for x in CVSS_ORDER[:5]])
print("Đã tạo", len(CSV_FILES), "file CSV trong", RAW_DIR)
