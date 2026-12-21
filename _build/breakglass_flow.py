# -*- coding: utf-8 -*-
"""So do quy trinh truy cap khan cap (break-glass) - 6 buoc, co diem quyet dinh."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib import font_manager

font_manager.fontManager.addfont("C:/Windows/Fonts/arial.ttf")
font_manager.fontManager.addfont("C:/Windows/Fonts/arialbd.ttf")
plt.rcParams["font.family"] = "Arial"

fig, ax = plt.subplots(figsize=(7.2, 5.6))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

BLUE, RED, GREEN, GREY = "#1f4e79", "#b3261e", "#2f6b33", "#595959"


def box(x, y, w, h, text, fc="#eaf5ea", ec=GREEN, fs=6.8):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                               boxstyle="round,pad=0,rounding_size=1.4",
                               facecolor=fc, edgecolor=ec, linewidth=0.9))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=5)


def diamond(x, y, w, h, text, fs=6.4):
    ax.plot([x, x + w / 2, x, x - w / 2, x], [y + h / 2, y, y - h / 2, y, y + h / 2],
            color=RED, linewidth=0.9)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=RED, zorder=5)


def arr(p0, p1, label="", lxy=None, color=GREY, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=8,
                                linewidth=0.8, color=color, linestyle=ls,
                                connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))
    if label:
        ax.text(lxy[0], lxy[1], label, fontsize=5.9, color=color, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none"))


# cot trai: quy trinh
box(17, 93, 30, 8, "1. Phát hiện nhu cầu truy cập\nkhẩn cấp (SSO lỗi / đe dọa tính mạng)")
diamond(17, 75, 32, 14, "2. Kiểm tra điều kiện\nvào (SSO không khả dụng?)")
box(17, 57, 30, 8, "3. Khai báo mã lý do + mô tả,\nchọn phạm vi hồ sơ, TTL ≤ 60'")
diamond(17, 39, 32, 14, "4. Hệ thống kiểm tra\nquy tắc R1-R7?")
box(17, 21, 30, 8, "5. Cấp quyền đọc tạm thời\n+ ghi vết + phát cảnh báo")
box(17, 6, 30, 7, "6. Rà soát sau sự kiện\n(trong 24h / 7 ngày)")

arr((17, 89), (17, 82))
arr((17, 68), (17, 61), "Có", (19.6, 64.5))
arr((17, 50), (17, 46), "Hợp lệ", (20.4, 48))
arr((17, 32), (17, 25), "Đạt", (19.6, 28.5))
arr((17, 17), (17, 9.5))

# nhanh tu choi
box(58, 75, 30, 9, "Dùng quy trình thường\n(đã có quan hệ chăm sóc)", fc="#eef1f6", ec=BLUE)
arr((33.2, 75), (42.8, 75), "Không có lý do\nkhẩn cấp", (38.0, 80.5))

box(58, 39, 30, 9, "TỪ CHỐI + ghi vết lý do\n(từ chối vẫn phải ghi nhật ký)", fc="#fdeceb", ec=RED)
arr((33.2, 39), (42.8, 39), "Không đạt", (38.0, 42.5))

# vung canh bao
ax.add_patch(Rectangle((74, 12), 24, 26, fill=False, edgecolor=RED, linewidth=1.0,
                       linestyle=(0, (4, 3))))
ax.text(76, 35.5, "Cảnh báo đồng thời", fontsize=6.4, color=RED, fontweight="bold")
ax.text(76, 31.0, "• Trưởng khoa CNTT\n• Trưởng khoa điều trị\n• Ban giám đốc\n• SIEM / SOC",
        fontsize=6.0, va="top", linespacing=1.5)
arr((32.2, 21), (73.6, 24), "cảnh báo", (52.0, 18.0), color=RED, rad=-0.06)

# vong lap thu hoi
arr((31.6, 6), (72.8, 13.4), "", None, color=BLUE, ls="--", rad=0.12)
ax.text(52.0, 5.0, "TTL hết hạn → tự động thu hồi quyền", fontsize=6.1, color=BLUE,
        ha="center", bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none"))

fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
fig.savefig("_build/breakglass_flow.png", dpi=300)
print("saved _build/breakglass_flow.png")
