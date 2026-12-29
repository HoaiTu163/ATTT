# -*- coding: utf-8 -*-
"""So do phu thuoc dich vu Case Study 2.1A (MH-01)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib import font_manager

font_manager.fontManager.addfont("C:/Windows/Fonts/arial.ttf")
font_manager.fontManager.addfont("C:/Windows/Fonts/arialbd.ttf")
plt.rcParams["font.family"] = "Arial"

FIG_W, FIG_H = 15.0, 8.6
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

BLUE, RED, GREEN, BROWN, ORANGE = "#1f4e79", "#b3261e", "#2f6b33", "#8a5a12", "#c26a10"
NODE_FC, VAULT_FC, IMPACT_FC = "#eaf2fb", "#fdf3e0", "#fdeceb"


def zone(x0, y0, x1, y1, label, color=GREEN):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=color,
                           linewidth=1.2, linestyle=(0, (6, 4)), zorder=1))
    ax.text(x0 + 0.8, y1 - 1.0, label, fontsize=7.4, color=color,
            fontweight="bold", ha="left", va="top", zorder=7)


def node(x, y, w, h, text, fc=NODE_FC, ec=BLUE, fs=6.4, bold=False):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.8",
                                facecolor=fc, edgecolor=ec, linewidth=1.1, zorder=4))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=6,
            fontweight="bold" if bold else "normal")


def arrow(p0, p1, label, lxy, color=BLUE, ls="-", rad=0.0, fs=6.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=9,
                                 linewidth=1.0, color=color, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0, zorder=3))
    if label:
        ax.text(lxy[0], lxy[1], label, fontsize=fs, color=color,
                ha="center", va="center", zorder=8,
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=0.3))


# ---------------- Vung ----------------
zone(1.5, 56, 98.5, 95, "TANG DICH VU NGHIEP VU (bi dung trong su co)", RED)
zone(1.5, 33, 98.5, 53, "TANG DU LIEU & DANH TINH (nút thắt / diem chiem doat)", ORANGE)
zone(1.5, 6, 98.5, 30, "TANG HA TANG, NHAT KY & SAO LUU (phuc hoi / bao toan)", GREEN)

# ---------------- Tang nghiep vu ----------------
node(11, 84, 16, 9, "S01 POS / BAN HANG\n35 cua hang\nRTO 60p | RPO 15p\nDONG CUC BO 6 GIO", fs=6.3)
node(33, 84, 17, 9, "S02 DONG BO TON KHO\nRTO 240p | RPO 30p\nDUNG TOAN PHAN", fc=IMPACT_FC, ec=RED, fs=6.3)
node(57, 84, 18, 9, "S03 CONG TMDT\nRTO 120p | RPO 15p\nDUNG", fc=IMPACT_FC, ec=RED, fs=6.3)
node(82, 84, 18, 9, "S04 TAI CHINH / ERP\nRTO 480p | RPO 0p\nDUNG", fc=IMPACT_FC, ec=RED, fs=6.3)
node(70, 68, 16, 7, "S10 THANH TOAN ONLINE\nRTO 180p | RPO 15p", fs=6.2)

# ---------------- Tang du lieu & danh tinh ----------------
node(13, 44, 18, 10, "S05 DANH TINH / IdP (AD)\nRTO 30p | RPO 15p\nTAI KHOAN ADMIN BI CHIEM\nKhong MFA noi bo",
     fc=IMPACT_FC, ec=RED, fs=6.3, bold=True)
node(40, 44, 18, 9, "S09 CSDL CHINH (SQL)\nRTO 120p | RPO 15p\nDon hang / ton kho / KH", fs=6.3)
node(66, 44, 18, 9, "S06 12 MAY CHU TRUNG TAM\nRTO 120p | RPO 30p\nNHIEU MAY BI MA HOA",
     fc=IMPACT_FC, ec=RED, fs=6.3)
node(89, 44, 14, 9, "S12 MANG / VPN\n35 CHI NHANH\nRTO 120p", fs=6.2)

# ---------------- Tang ha tang ----------------
node(12, 18, 19, 10, "S07 SAO LUU TRUC TUYEN\nCUNG MIEN AD\nRPO 60p (nghi bi ma hoa)",
     fc=IMPACT_FC, ec=RED, fs=6.2)
node(37, 18, 20, 10, "S08 SAO LUU NGOAI TUYEN\nBAN GAN NHAT: -7 NGAY\nRPO THUC TE 1440p",
     fc=VAULT_FC, ec=BROWN, fs=6.2)
node(64, 18, 19, 10, "S11 NHAT KY / SIEM\nRTO 60p | RPO 15p\nBAO TOAN TRUOC PHUC HOI",
     fc=VAULT_FC, ec=BROWN, fs=6.2)
node(88, 18, 16, 10, "THU TU PHUC HOI\n1.S05 -> 2.S09\n3.S11 -> 4.S01/S02\n5.S03 -> 6.S04",
     fc="#e8f3e8", ec=GREEN, fs=6.2)

# ---------------- Mui ten phu thuoc (tu dich vu -> nguon phu thuoc) ----------------
arrow((11, 79.2), (13, 49.2), "S09, S06", (11.0, 64.0), color=BLUE, rad=0.05)
arrow((33, 79.2), (40, 49.2), "S09,S06", (34.5, 64.0), color=BLUE, rad=0.03)
arrow((57, 79.2), (55, 49.2), "S09,S06", (56.0, 64.0), color=RED, rad=-0.02)
arrow((82, 79.2), (68, 49.2), "S09,S06", (76.5, 64.0), color=RED, rad=-0.05)
arrow((70, 64.2), (62, 49.2), "S03,S09", (66.5, 57.0), color=ORANGE, rad=0.05)

# tang du lieu -> tang ha tang
arrow((13, 38.8), (12, 23.2), "cung mien AD", (11.0, 31.0), color=RED, ls="--")
arrow((66, 38.8), (64, 23.2), "gui log", (65.0, 31.0), color=BROWN, ls="--")
arrow((40, 38.8), (37, 23.2), "backup 4h (de xuat)", (38.0, 31.0), color=GREEN, ls="--")
arrow((13, 44), (30, 44), "chiem admin ->", (21.5, 45.4), color=RED)
arrow((49, 44), (56.5, 44), "ma hoa", (52.7, 45.4), color=RED)
arrow((75, 44), (81.5, 44), "VPN", (78.2, 45.4), color=ORANGE)

# ---------------- Chu giai ----------------
ax.text(2.0, 98.2, "SO DO PHU THUOC DICH VU - DOANH NGHIEP SAO VIET (35 cua hang, 12 may chu, 420 may tram)",
        fontsize=8.0, color=BLUE, fontweight="bold")
ax.text(2.0, 3.0, "Chu giai: [] xanh = dich vu con hoat dong | [] do = dich vu dung / bi anh huong | [] nau = sao luu & log | mui ten = phu thuoc truc tiep | net dut = lien ket danh tinh/sao luu",
        fontsize=6.2, color="#404040")
ax.text(2.0, 0.8, "RTO/RPO la gia de xuat theo tac dong nghiep vu; su co cho thay RPO thuc te cua sao luu ngoai tuyen la 7 ngay va sao luu truc tuyen khong doc lap danh tinh.",
        fontsize=6.2, color="#404040")

fig.subplots_adjust(left=0.004, right=0.996, top=0.996, bottom=0.004)
fig.savefig("_build/c21a_dependency.png", dpi=300)
print("saved _build/c21a_dependency.png")
