# -*- coding: utf-8 -*-
"""Ve so do luong du lieu (DFD) co ranh gioi tin cay - Case study 1.1A.
Thiet ke o kich thuoc dung bang in (10.5 x 6.9 in) de nhan khong bi thu nho.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib import font_manager
from matplotlib.transforms import Bbox

FONT = "C:/Windows/Fonts/arial.ttf"
FONT_B = "C:/Windows/Fonts/arialbd.ttf"
font_manager.fontManager.addfont(FONT)
font_manager.fontManager.addfont(FONT_B)
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 7.4

FIG_W, FIG_H = 10.5, 6.9
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(4, 76)
ax.axis("off")

ENT_FC, PROC_FC, STORE_FC = "#e9eef5", "#eaf5ea", "#fdf3e0"
BLUE, RED, GREEN, BROWN = "#1f4e79", "#b3261e", "#2f6b33", "#8a5a12"

OBSTACLES = []   # vung khong dat nhan (hop, khoi, tieu de ranh gioi)
LABELS = []      # [text_obj, x, y, color, fixed]
NODES = []       # (text_obj, x0, y0, x1, y1)

NODE_FS = 7.2
FLOW_FS = 6.2


def entity(x, y, w, h, text):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, facecolor=ENT_FC,
                          edgecolor="#33475b", linewidth=1.0, zorder=4))
    t = ax.text(x, y, text, ha="center", va="center", fontsize=NODE_FS, zorder=6)
    OBSTACLES.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    NODES.append((t, x - w / 2, y - h / 2, x + w / 2, y + h / 2))


def process(x, y, w, h, text, fc=PROC_FC, ec=GREEN):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                               boxstyle="round,pad=0.0,rounding_size=1.2",
                               facecolor=fc, edgecolor=ec, linewidth=1.0, zorder=4))
    t = ax.text(x, y, text, ha="center", va="center", fontsize=NODE_FS, zorder=6)
    OBSTACLES.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    NODES.append((t, x - w / 2, y - h / 2, x + w / 2, y + h / 2))


def store(x, y, w, text):
    ax.add_patch(Rectangle((x - w / 2, y - 1.6), w, 3.2, facecolor=STORE_FC,
                          edgecolor=BROWN, linewidth=0.9, zorder=4))
    ax.plot([x - w / 2, x + w / 2], [y + 1.6, y + 1.6], color=BROWN, linewidth=1.4, zorder=5)
    t = ax.text(x, y, text, ha="center", va="center", fontsize=NODE_FS, zorder=6)
    OBSTACLES.append((x - w / 2, y - 1.6, x + w / 2, y + 1.6))
    NODES.append((t, x - w / 2, y - 1.6, x + w / 2, y + 1.6))


def boundary(x0, y0, x1, y1, label):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=RED,
                          linewidth=1.2, linestyle=(0, (6, 4)), zorder=2))
    t = ax.text(x0 + 0.8, y1 - 1.3, label, ha="left", va="top", fontsize=6.6,
                color=RED, fontweight="bold", zorder=7)
    LABELS.append([t, x0 + 0.8, y1 - 1.3, RED, True])


def arrow(p0, p1, color=BLUE, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=9,
                                linewidth=0.9, color=color, linestyle=ls,
                                connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0,
                                zorder=3))


def path_flow(points, color=BLUE, ls="-"):
    for a, b in zip(points[:-2], points[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, linestyle=ls,
                linewidth=0.9, zorder=3)
    arrow(points[-2], points[-1], color, ls)


def flow(p0, p1, label, lxy, color=BLUE, ls="-", rad=0.0):
    arrow(p0, p1, color, ls, rad)
    t = ax.text(lxy[0], lxy[1], label, ha="center", va="center", fontsize=FLOW_FS,
                color=color, zorder=8)
    LABELS.append([t, lxy[0], lxy[1], color, False])


# ---------------- Ranh gioi tin cay ----------------
boundary(2.5, 12, 31.0, 71.5, "TB-1  Vùng người dùng & thiết bị đầu cuối")
boundary(34.0, 12, 49.5, 71.5, "TB-2  DMZ / Xác thực")
boundary(52.5, 12, 71.0, 71.5, "TB-3  Vùng ứng dụng (nội bộ)")
boundary(74.0, 12, 98.0, 71.5, "TB-4  Vùng dữ liệu & sao lưu")

# ---------------- Tac nhan ngoai ----------------
entity(9.0, 66, 11, 5.4, "E1 Bác sĩ trực\ncấp cứu")
entity(9.0, 52, 11, 5.4, "E2 Điều dưỡng\nkhoa")
entity(9.0, 30, 11, 5.4, "E3 Quản trị\nhệ thống")
entity(9.0, 17, 11, 5.4, "E4 Người bệnh /\nnhân viên khác")

# ---------------- Tien trinh ----------------
process(23.5, 66, 12, 6.4, "P1 Máy trạm &\ntablet cấp cứu")
process(23.5, 52, 12, 6.4, "P2 Cổng từ xa\n(VPN + WAF)")

process(41.7, 62, 14, 7.2, "P3 DỊCH VỤ XÁC THỰC\nTRUNG TÂM (SSO+MFA)")
process(41.7, 24, 14, 7.2, "P8 Truy cập khẩn cấp\n(break-glass)", fc="#fdeceb", ec=RED)

process(61.7, 65, 15, 7.2, "P4 Ứng dụng bệnh án\nđiện tử (API)")
process(61.7, 50, 15, 7.2, "P5 Phân quyền\nRBAC / ABAC")
process(61.7, 35, 15, 7.2, "P6 Nhật ký tập trung\n+ cảnh báo (SIEM)")

# ---------------- Kho du lieu ----------------
store(86.0, 66, 20, "D1 CSDL hồ sơ bệnh án")
store(86.0, 52, 20, "D2 CSDL danh tính & vai trò")
store(86.0, 38, 20, "D3 Kho nhật ký truy cập")
store(86.0, 18, 20, "D4 Sao lưu ngoại tuyến")

# ---------------- Luong du lieu ----------------
flow((14.5, 66), (17.5, 66), "F1", (16.0, 67.5))
flow((14.5, 52), (17.5, 52), "F2", (16.0, 53.5))
flow((14.5, 30), (54.2, 30), "F3 truy vấn nhật ký", (26.0, 31.4))
path_flow([(14.5, 17), (27.0, 17), (27.0, 48.8)])
flow((29.5, 64.5), (34.7, 60.5), "F5", (31.6, 63.9), rad=-0.12)
flow((29.5, 54.0), (34.7, 59.0), "F6", (31.8, 52.6), rad=0.12)
flow((39.0, 58.4), (39.0, 27.6), "F7 yêu cầu khẩn cấp", (39.0, 51.0), ls="--")
flow((44.4, 27.6), (45.5, 58.4), "F8 cấp quyền TTL", (45.0, 36.0), ls="--")
flow((48.7, 63.0), (54.2, 64.8), "F9", (51.6, 62.2), rad=-0.1)
flow((61.7, 61.4), (61.7, 53.6), "F10", (63.6, 57.5))
flow((61.7, 46.4), (61.7, 38.6), "F11", (63.6, 42.5))
flow((69.2, 66.8), (76.0, 66.8), "F12", (72.6, 68.0))
flow((76.0, 64.8), (69.2, 64.8), "F13", (72.6, 63.4))
flow((69.2, 51.2), (76.0, 51.2), "F14", (72.6, 52.4))
flow((76.0, 49.6), (69.2, 49.6), "F15", (72.6, 48.2))
flow((69.2, 36.0), (76.0, 37.4), "F16", (72.6, 35.2))
flow((90.0, 36.4), (90.0, 19.6), "F17 sao lưu", (93.8, 28.0), ls="--")
flow((48.7, 26.2), (54.2, 33.5), "F18", (51.6, 28.4), rad=0.1)
flow((48.7, 28.0), (54.2, 60.5), "F19", (51.2, 46.0), rad=-0.35, ls="--")
flow((54.2, 67.2), (29.5, 67.6), "F20", (41.8, 66.4), rad=-0.06)
flow((54.2, 32.0), (14.5, 27.2), "F21 cảnh báo bất thường", (26.0, 23.6), rad=-0.12, color=RED)
flow((23.5, 62.8), (23.5, 55.4), "F22", (25.2, 59.0), ls=":")

t = ax.text(28.6, 20.0, "F4", ha="center", va="center", fontsize=FLOW_FS, color=BLUE, zorder=8)
LABELS.append([t, 28.6, 20.0, BLUE, False])

# ---------------- Chu giai ----------------
LFS = 6.4


def legend_entity(x, y):
    ax.add_patch(Rectangle((x, y - 0.7), 2.0, 1.4, facecolor=ENT_FC, edgecolor="#33475b"))
    ax.text(x + 2.6, y, "Tác nhân ngoài", fontsize=LFS, va="center")


def legend_process(x, y):
    ax.add_patch(FancyBboxPatch((x, y - 0.7), 2.0, 1.4,
                                boxstyle="round,pad=0,rounding_size=0.4",
                                facecolor=PROC_FC, edgecolor=GREEN))
    ax.text(x + 2.6, y, "Tiến trình xử lý", fontsize=LFS, va="center")


def legend_store(x, y):
    ax.add_patch(Rectangle((x, y - 0.7), 2.0, 1.4, facecolor=STORE_FC, edgecolor=BROWN))
    ax.text(x + 2.6, y, "Kho dữ liệu", fontsize=LFS, va="center")


def legend_flow(x, y):
    arrow((x, y), (x + 3.2, y))
    ax.text(x + 4.0, y, "Luồng dữ liệu, có số thứ tự Fn", fontsize=LFS, va="center")


def legend_boundary(x, y):
    ax.add_patch(Rectangle((x, y - 0.7), 2.0, 1.4, fill=False, edgecolor=RED,
                          linewidth=1.2, linestyle=(0, (5, 3))))
    ax.text(x + 2.6, y, "Ranh giới tin cậy TB-1 ... TB-4", fontsize=LFS, va="center", color=RED)


def legend_dashed(x, y):
    ax.plot([x, x + 3.2], [y, y], color=BLUE, linestyle="--", linewidth=1.0)
    ax.text(x + 4.0, y, "Luồng sự kiện / cảnh báo / dự phòng", fontsize=LFS, va="center")


def legend_dotted(x, y):
    ax.plot([x, x + 3.2], [y, y], color=BLUE, linestyle=":", linewidth=1.1)
    ax.text(x + 4.0, y, "Kết nối nội bộ máy trạm - cổng từ xa", fontsize=LFS, va="center")


legend_entity(3.0, 9.8)
legend_process(24.0, 9.8)
legend_store(45.0, 9.8)
legend_flow(64.0, 9.8)
legend_boundary(3.0, 6.5)
legend_dashed(38.0, 6.5)
legend_dotted(68.0, 6.5)

fig.subplots_adjust(left=0.004, right=0.996, top=0.996, bottom=0.004)


# ---------------- Tu dong giai chong lan cho nhan luong ----------------
def resolve():
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    placed = []
    for item in LABELS:
        t, x, y, color, fixed = item
        if fixed:
            placed.append(t.get_window_extent(renderer=r))
    obstacles = []
    for (x0, y0, x1, y1) in OBSTACLES:
        p0 = ax.transData.transform((x0, y0))
        p1 = ax.transData.transform((x1, y1))
        obstacles.append(Bbox([[min(p0[0], p1[0]), min(p0[1], p1[1])],
                               [max(p0[0], p1[0]), max(p0[1], p1[1])]]))
    offsets = [(0, 0), (0, 1.6), (0, -1.6), (2.0, 0), (-2.0, 0), (0, 3.2), (0, -3.2),
               (2.6, 1.6), (-2.6, 1.6), (2.6, -1.6), (-2.6, -1.6), (0, 4.8), (0, -4.8),
               (3.6, 0), (-3.6, 0), (0, 6.4), (0, -6.4)]
    for item in LABELS:
        t, x, y, color, fixed = item
        if fixed:
            continue
        for dx, dy in offsets:
            t.set_position((x + dx, y + dy))
            fig.canvas.draw()
            bb = t.get_window_extent(renderer=r)
            if any(bb.overlaps(p) for p in placed):
                continue
            if any(bb.overlaps(o) for o in obstacles):
                continue
            placed.append(bb)
            break


resolve()
fig.savefig("_build/dfd.png", dpi=300)
print("saved _build/dfd.png", FIG_W, FIG_H)
