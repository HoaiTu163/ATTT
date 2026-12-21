# -*- coding: utf-8 -*-
"""MH-06: mo phong lich luu giu va xoa theo thoi han cho cac kho du lieu.
Ghi nhan so ban ghi con ton tai tai moi moc thoi gian va tao ma xoa duoc ma hoa.
"""
import hashlib
import os
from datetime import datetime, timedelta

OUT = os.path.join("minh_chung_1_1B", "ket_qua_luu_giu_xoa_mh06.txt")

# (ten kho, so ban ghi, thoi han ngay, ngay bat dau)
STORES = [
    ("S1 Kho goc (raw) - noi bo", 30, 90, "2026-10-01"),
    ("S2 Tap da tach danh (clean)", 30, 180, "2026-10-01"),
    ("S3 Prompt/embedding gui NCC", 30, 30, "2026-11-01"),
    ("S4 Nhat ky truy cap va suy luan", 120, 90, "2026-11-01"),
    ("S5 Ban sao luu cua tap clean", 30, 180, "2026-10-01"),
    ("S6 Moi truong thu nghiem NCC", 30, 45, "2026-11-15"),
]

NOW = datetime(2026, 12, 21)


def days_since(start):
    return (NOW - datetime.strptime(start, "%Y-%m-%d")).days


def expiry_date(start, ttl):
    return (datetime.strptime(start, "%Y-%m-%d") + timedelta(days=ttl)).strftime("%Y-%m-%d")


lines = []
def w(s=""):
    lines.append(s)

w("=" * 92)
w("MH-06  CHI SO LUU GIU VA BANG CHUNG XOA - CASE STUDY 1.1B")
w(f"Thoi diem danh gia: {NOW.strftime('%Y-%m-%d')}. Du lieu GIA LAP.")
w("=" * 92)
w()
w(f"{'Kho':38s} {'SL':>4s} {'TTL':>6s} {'Da luu':>7s} {'Het han':>12s} {'Trang thai':>16s} {'Con (%)':>8s}")
w("-" * 92)

summary = []
for name, n, ttl, start in STORES:
    age = days_since(start)
    expired = age > ttl
    remaining = 0 if expired else n
    pct = 100 * remaining / n
    status = "DA DEN HAN XOA" if expired else "CON HAN"
    w(f"{name:38s} {n:4d} {ttl:4d}n {age:6d}n {expiry_date(start, ttl):>12s} {status:>16s} {pct:7.0f}%")
    summary.append((name, n, ttl, age, expiry_date(start, ttl), status, remaining, pct))

w()
w("CHI SO TONG HOP")
w("-" * 92)
total = sum(n for _, n, _, _, _, _, _, _ in summary)
remaining_total = sum(r for _, _, _, _, _, _, r, _ in summary)
w(f"  Tong ban ghi dem theo kho:              {total}")
w(f"  So ban ghi con trong han:               {remaining_total}")
w(f"  So ban ghi da den han xoa:              {total - remaining_total}")
w(f"  Ty le xoa dung han (ke hoach):          {100 * (total - remaining_total) / total:.1f}%")
w(f"  Ty le thong tin nhay cam con lai sau tach: 0% (xac nhan MH-05 TC-06)")
w()

w("BANG CHUNG XOA (ma xoa tao tu ten kho + ngay het han)")
w("-" * 92)
for name, n, ttl, age, exp, status, remaining, pct in summary:
    if status == "DA DEN HAN XOA":
        token = "DEL-" + hashlib.sha256((name + exp).encode("utf-8")).hexdigest()[:12].upper()
        w(f"  {name:38s} | xoa {n} ban ghi | {exp} | ma {token} | Phong du lieu")
    else:
        w(f"  {name:38s} | chua den han ({exp}) | auto xoa 00:00 ngay {exp}")
w()

w("BANG CHUNG CAN YEU CUA NHA CUNG CAP")
w("-" * 92)
w("  1. Deletion Certificate: ten kho, so ban ghi, thoi gian, chu ky so.")
w("  2. Nhat ky sao luu cho thay ban sao cu da bi ghi de/xoa.")
w("  3. Ket qua truy van xac nhan khong con tim thay ma PSD trong kho thu nghiem.")
w("  4. Xoa ca chi muc embedding va ban sao log, khong chi xoa bang chinh.")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n".join(lines))
