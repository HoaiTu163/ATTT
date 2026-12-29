# -*- coding: utf-8 -*-
"""Dong thoi gian 24 gio dau va lo trinh cai tien 30/60/90 ngay - Case Study 2.1A."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import font_manager

font_manager.fontManager.addfont("C:/Windows/Fonts/arial.ttf")
font_manager.fontManager.addfont("C:/Windows/Fonts/arialbd.ttf")
plt.rcParams["font.family"] = "Arial"

fig, ax = plt.subplots(figsize=(15.0, 8.2))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

BLUE, RED, ORANGE, GREEN, GRAY = "#1f4e79", "#b3261e", "#c26a10", "#2f6b33", "#595959"

ax.text(2, 98, "DONG THOI GIAN 24 GIO DAU (MH-06) - PHAN BIET SU KIEN XAC NHAN VOI GIA THUYET",
        fontsize=8.2, color=BLUE, fontweight="bold")
ax.plot([6, 94], [84, 84], color=BLUE, linewidth=1.5, zorder=1)

EVENTS = [
    (6,  "T+0:00",  "Phát hiện mã hóa\n(kích hoạt IRC)", "XAC NHAN", RED),
    (17, "T+0:45",  "Cách ly 12 máy chủ\n+ cắt VPN 35 CH", "XAC NHAN", RED),
    (28, "T+1:15",  "Vô hiệu hóa admin\n+ thu hồi session", "XAC NHAN", RED),
    (39, "T+2:30",  "Đối phương tuyên bố\nđã lấy DL khách hàng", "GIA THUYET\nCHUA CO BANG CHUNG", ORANGE),
    (50, "T+3:00",  "Bảo toàn bằng chứng\ndump + hash SHA-256", "XAC NHAN", BLUE),
    (61, "T+6:00",  "Bắt MFA toàn bộ\ntài khoản quản trị", "XAC NHAN", GREEN),
    (72, "T+8:00",  "Kiểm thử khôi phục\ntừ bản cách ly (MH-05)", "XAC NHAN", GREEN),
    (83, "T+18:00", "Phục hồi IdP\nreset KRBTGT 2 lần", "XAC NHAN", GREEN),
    (94, "T+24:00", "Báo cáo Ban GD:\nchưa đủ căn cứ rò rỉ", "XAC NHAN", BLUE),
]
for i, (x, tm, desc, tag, col) in enumerate(EVENTS):
    ax.plot([x], [84], "o", markersize=7, color=col, zorder=4)
    up = (i % 2 == 0)
    y0 = 86 if up else 60
    ax.plot([x, x], [84 if up else 84, y0], color=col, linewidth=0.8, linestyle="--", zorder=2)
    box_y = 86 if up else 44
    ax.add_patch(FancyBboxPatch((x - 5.0, box_y - 9), 10.0, 17.5,
                                boxstyle="round,pad=0.2,rounding_size=0.6",
                                facecolor="#fff8f0" if tag.startswith("GIA") else "#f2f7fc",
                                edgecolor=col, linewidth=0.9, zorder=3))
    ax.text(x, box_y + 5.2, tm, fontsize=6.6, fontweight="bold", color=col, ha="center", zorder=5)
    ax.text(x, box_y - 0.5, desc, fontsize=5.8, ha="center", va="center", zorder=5)
    ax.text(x, box_y - 6.0, tag, fontsize=5.4, fontweight="bold", color=col, ha="center", zorder=5)

# ---------------- Lo trinh 30/60/90 ----------------
ax.text(2, 38, "LO TRINH CAI TIEN 30 / 60 / 90 NGAY", fontsize=8.2, color=BLUE, fontweight="bold")
STAGES = [
    (2, 30, "0-30 NGÀY\nỔn định & bịt lỗ hổng trọng yếu",
     "• Tách miền AD cho sao lưu, bật immutable + lịch 4h\n• MFA 100% admin, tách tài khoản đặc quyền\n• Patch V01/V04/V06; log WORM riêng miền\n• Cập nhật danh mục tài sản, chủ sở hữu, RTO/RPO",
     RED),
    (35, 30, "31-60 NGÀY\nPhục hồi có kiểm chứng",
     "• Runbook phục hồi 7 dịch vụ trọng yếu\n• 2 lần diễn tập đo RTO/RPO thực tế\n• Mua bảo hiểm an ninh mạng (chuyển giao)\n• Kết thúc điều tra exfiltration, báo cáo cơ quan quản lý",
     ORANGE),
    (68, 30, "61-90 NGÀY\nChuẩn hóa & duy trì",
     "• Phân vùng mạng / JIT bastion cho 35 cửa hàng\n• Patch POS, EDR toàn bộ 420 máy trạm\n• Ký biên bản chấp nhận rủi ro còn lại\n• Rà soát định kỳ 6 tháng, diễn tập ransomware",
     GREEN),
]
for x, w, title, body, col in STAGES:
    ax.add_patch(FancyBboxPatch((x, 6), w, 27,
                                boxstyle="round,pad=0.2,rounding_size=0.8",
                                facecolor="#f7fafd", edgecolor=col, linewidth=1.2, zorder=3))
    ax.text(x + 1.0, 30.5, title, fontsize=6.8, fontweight="bold", color=col,
            ha="left", va="top", zorder=5)
    ax.text(x + 1.0, 22.5, body, fontsize=6.0, color="#262626",
            ha="left", va="top", linespacing=1.4, zorder=5)

ax.text(2, 2.0, "Nguyên tắc: cô lập & bảo toàn bằng chứng TRƯỚC, khôi phục SAU; mọi mốc đều gắn trạng thái đã xác nhận / giả thuyết / cần kiểm chứng.",
        fontsize=6.2, color=GRAY)
fig.subplots_adjust(left=0.004, right=0.996, top=0.996, bottom=0.004)
fig.savefig("_build/c21a_timeline.png", dpi=300)
print("saved _build/c21a_timeline.png")
