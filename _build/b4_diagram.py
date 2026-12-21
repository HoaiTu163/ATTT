# -*- coding: utf-8 -*-
"""So do vong doi du lieu Case Study 1.1B.
Yo cau: hien duoc 7 giai doan + cac vi tri ban sao (prompt, log, embedding, backup,
moi truong thu nghiem) + chu the kiem soat + ranh gioi to chuc.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib import font_manager
from matplotlib.transforms import Bbox

font_manager.fontManager.addfont("C:/Windows/Fonts/arial.ttf")
font_manager.fontManager.addfont("C:/Windows/Fonts/arialbd.ttf")
plt.rcParams["font.family"] = "Arial"

FIG_W, FIG_H = 15.0, 9.0
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

BLUE, RED, GREEN, BROWN, PURPLE = "#1f4e79", "#b3261e", "#2f6b33", "#8a5a12", "#6b3fa0"
NODE_FC, VAULT_FC = "#eaf2fb", "#fdf3e0"
NODES = []
LABELS = []
OBSTACLES = []


def node(x, y, w, h, text, fc=NODE_FC, ec=BLUE, fs=7.0):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                               boxstyle="round,pad=0,rounding_size=1.0",
                               facecolor=fc, edgecolor=ec, linewidth=1.0, zorder=4))
    t = ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=6)
    NODES.append((t, x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    OBSTACLES.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))


def vault(x, y, w, h, text, fs=6.6):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, facecolor=VAULT_FC,
                          edgecolor=BROWN, linewidth=1.0, zorder=4))
    t = ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=6)
    NODES.append((t, x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    OBSTACLES.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))


def zone(x0, y0, x1, y1, label, color=GREEN):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=color,
                          linewidth=1.2, linestyle=(0, (6, 4)), zorder=2))
    t = ax.text(x0 + 0.9, y1 - 1.1, label, fontsize=7.0, color=color,
                fontweight="bold", ha="left", va="top", zorder=7)
    LABELS.append([t, x0 + 0.9, y1 - 1.1, color, True])


def arrow(p0, p1, label, lxy=None, color=BLUE, ls="-", rad=0.0, fs=6.2):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=9,
                                linewidth=0.95, color=color, linestyle=ls,
                                connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0, zorder=3))
    if label:
        t = ax.text(lxy[0], lxy[1], label, fontsize=fs, color=color, ha="center", va="center", zorder=8)
        LABELS.append([t, lxy[0], lxy[1], color, False])


# ---------------- Vung ----------------
zone(2.0, 40, 98.0, 95, "VUNG A - DOANH NGHIEP MINH TAM KIEM SOAT", GREEN)
zone(2.0, 7, 46.0, 37, "VUNG B - NHA CUNG CAP AI (NGOAI TAI KHOAN DAM MAY CTY)", RED)

# ---------------- Giai doan ----------------
node(9.5, 83, 12, 8, "1. THU THAP\nWeb / App / CSKH\n30 ban ghi gia lap", fs=6.6)
node(26.5, 83, 13, 8, "2. LAM SACH + TACH DANH\nXoa ten, email, SD,\nthe, toa do", fs=6.4)
node(45.0, 83, 13, 8, "3. HUAN LUYEN\n(chi du lieu da loc)\nMinh Tam / NCC", fs=6.4)
node(64.0, 83, 13, 8, "4. SUY LUAN\nGoi y san pham\ntheo phan khuc", fs=6.4)
node(83.0, 83, 12, 8, "5. PHAN PHUC / LUONG\nTra ket qua cho khach\n(da kiem tra dau ra)", fs=6.2)

# duong chinh
arrow((15.5, 83), (19.8, 83), "F1 goc", (17.6, 84.3))
arrow((33.0, 83), (38.0, 83), "F2 sach", (35.5, 84.3))
arrow((51.5, 83), (57.5, 83), "F3 mo hinh", (54.5, 84.3))
arrow((70.5, 83), (76.8, 83), "F4 goi y", (73.6, 84.3))

# ---------------- Cac vi tri ban sao trong vung A ----------------
vault(8.5, 55, 13, 8, "B1 Kho goc RAW\n(chi noi bo)\nTTL 90 ngay")
vault(26.5, 55, 13, 8, "B2 Tap CLEAN\n(duoc chia se)\nTTL 180 ngay")
vault(45.0, 55, 13, 8, "B3 PROMPT + OUTPUT\n(luu co chep)\nTTL 30 ngay", fs=6.3)
vault(64.0, 55, 13, 8, "B4 EMBEDDING + INDEX\n(ttl 30 ngay)", fs=6.3)
vault(83.0, 55, 13, 8, "B5 LOG truy cap/suy luan\n(TTL 90 ngay)", fs=6.3)

arrow((9.5, 79), (8.5, 59.2), "", None, color=BROWN, ls="--", rad=0.05)
arrow((26.5, 79), (26.5, 59.2), "", None, color=BROWN, ls="--")
arrow((45.0, 79), (45.0, 59.2), "", None, color=BROWN, ls="--")
arrow((64.0, 79), (64.0, 59.2), "", None, color=BROWN, ls="--")
arrow((83.0, 79), (83.0, 59.2), "", None, color=BROWN, ls="--")

# ---------------- Sao luu va xoa ----------------
vault(26.5, 42, 17, 6, "B6 SAO LUU tap clean (ngoai tuyen) - TTL 180 ngay", fs=6.3)
arrow((18.0, 55), (20.0, 45), "F5 backup", (18.2, 49.0), color=BROWN, ls="--")

node(9.5, 42, 13, 6, "7. XOA + CAP NHAT\n Deletion Certificate", fc="#fdeceb", ec=RED, fs=6.4)
arrow((24.0, 42), (16.2, 42), "F6 het han", (20.0, 43.4), color=RED)

# ---------------- Vung nha cung cap ----------------
node(13.0, 28, 16, 8, "6. MOI TRUONG THU NGHIEM\n(cua NCC, ngoai tai khoan CTY)\n ban sao clean + embedding", fc="#fdeceb", ec=RED, fs=6.2)
vault(36.0, 28, 15, 8, "B7 ban sao tai NCC\nTTL 45 ngay\n(hoan tra + xoa)", fs=6.3)
arrow((33.0, 83), (13.0, 32.2), "F7 gui ban sao da loc", (20.0, 60.0), color=RED, ls="--", rad=0.25)
arrow((21.0, 28), (28.2, 28), "F8 copy", (24.6, 29.3), color=RED)
arrow((13.0, 24), (7.5, 19), "F9 delete cert", (9.0, 21.0), color=RED, ls="--", rad=0.1)

# ---------------- Chu the kiem soat ----------------
ax.text(4.0, 97.0, "Chu the kiem soat: Minh Tam (M) | Nha cung cap AI (N) | Dong kiem soat (M+N)",
        fontsize=7.0, color=BLUE, fontweight="bold")
ax.text(4.0, 92.0, "M = to chuc chiu trach nhiem chinh  |  N = nha cung cap thuc hien theo hop dong",
        fontsize=6.3, color="#595959")

# ---------------- Chu giai ----------------
ax.text(52.0, 19, "Chu giai:", fontsize=7.0, fontweight="bold")
ax.text(52.0, 15.2, "[] khoi = giai doan xu ly   |   [nau] = vi tri ton tai ban sao / kho du lieu",
        fontsize=6.2)
ax.text(52.0, 11.4, "--- maiden/den = luong du lieu qua ranh gioi to chuc (can kiem soat)",
        fontsize=6.2)
ax.text(52.0, 7.6, "M: Minh Tam chiu trach nhiem; N: nha cung cap; TTL = thoi han luu giu",
        fontsize=6.2)

fig.subplots_adjust(left=0.004, right=0.996, top=0.996, bottom=0.004)

# auto resolve labels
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
    offsets = [(0, 0), (0, 1.2), (0, -1.2), (1.6, 0), (-1.6, 0),
               (0, 2.4), (0, -2.4), (2.2, 1.2), (-2.2, 1.2), (2.2, -1.2), (-2.2, -1.2)]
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
fig.savefig("_build/b_lifecycle.png", dpi=300)
print("saved _build/b_lifecycle.png")
