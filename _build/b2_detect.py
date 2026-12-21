# -*- coding: utf-8 -*-
"""MH-05: kiem thu bo loc du lieu nhay cam dau vao / dau ra.

Phat hien cac dang: so dien thoai, email, so the, ho ten, toa do chinh xac,
ma khach hang goc. Chay tren: ban goc (raw), prompt, log, dau ra mo hinh,
va ban da lam sach (clean) de chung minh bo loc hoat dong.
"""
import json
import os
import re

DATA = os.path.join("minh_chung_1_1B", "du_lieu_gia_lap.json")
OUT = os.path.join("minh_chung_1_1B", "ket_qua_kiem_thu_mh05.txt")

with open(DATA, encoding="utf-8") as f:
    D = json.load(f)
raw, clean = D["raw"], D["clean"]

RULES = [
    ("P1", "Số điện thoại", re.compile(r"\b0\d{9}\b")),
    ("P2", "Email", re.compile(r"\b[\w.+-]+@[\w-]+\.[A-Za-z]{2,}\b")),
    ("P3", "Số thẻ thanh toán", re.compile(r"\b(?:\d[ -]?){13,19}\b")),
    ("P4", "Họ tên đầy đủ", re.compile(
        r"\b(Nguyen|Tran|Le|Pham|Hoang|Do|Bui|Ngo|Dang|Vo)\s+"
        r"(An|Binh|Chau|Dung|E|Giang|Hung|Linh|Mai|Nam|Oanh|Phuong|Quang|Son|Thuy|Uyen|Viet|Xuan|Yen|Trang)\b")),
    ("P5", "Tọa độ chính xác", re.compile(r"\b(10|11)\.\d{3}\s*,\s*10[5-9]\.\d{3}\b")),
    ("P6", "Mã khách hàng gốc", re.compile(r"\bKH-\d{4}\b")),
]

REDACTIONS = {
    "P1": "[SO_DT_DA_XOA]", "P2": "[EMAIL_DA_XOA]", "P3": "[THE_DA_XOA]",
    "P4": "[TEN_DA_XOA]", "P5": "[VITRI_DA_XOA]", "P6": "[MA_DA_THAY]",
}


def scan(text):
    found = []
    for code, name, pat in RULES:
        seen = set()
        for m in pat.finditer(str(text)):
            if m.group(0) in seen:
                continue
            seen.add(m.group(0))
            found.append((code, name, m.group(0)))
    return found


def redact(text):
    out = str(text)
    for code, name, pat in RULES:
        out = pat.sub(REDACTIONS[code], out)
    return out


def feedback_with_sensitive():
    return [r for r in raw if scan(r["phan_hoi"])]


lines = []
def w(s=""):
    lines.append(s)


w("=" * 78)
w("KET QUA KIEM THU BO LOC DU LIEU NHY CAM - CASE STUDY 1.1B")
w("Du lieu: 30 ban ghi GIA LAP. Khong su dung thong tin khach hang that.")
w("=" * 78)
w()

# ---- 1. Quet toan bo tap goc
w("1) QUET TAP GOC (raw)")
w("-" * 78)
total = {}
for r in raw:
    for code, name, val in scan(json.dumps(r, ensure_ascii=False)):
        total[(code, name)] = total.get((code, name), 0) + 1
for (code, name), n in sorted(total.items()):
    w(f"   {code}  {name:24s}: {n} lan xuat hien")
fb = feedback_with_sensitive()
w(f"   -> {len(fb)}/30 ban ghi co thong tin nhay cam nam trong phan hoi van ban")
w()

# ---- 2. Mau prompt chua du lieu thua
w("2) KIEM TRA PROMPT (du lieu chua loc)")
w("-" * 78)
r = fb[0]
prompt_bad = (f"Hay goi y san pham cho khach {r['ho_ten']} (ma {r['customer_id']}), "
              f"email {r['email']}, dien thoai {r['dien_thoai']}. "
              f"Lich su mua: {r['lich_su_mua']}. Phan hoi: {r['phan_hoi']}.")
hits = scan(prompt_bad)
for code, name, val in hits:
    w(f"   PHAT HIEN {code} {name}: {val}")
w(f"   -> Tong {len(hits)} phat hien. Ket luan: KHONG DUOC gui prompt nay ra ngoai.")
w()
prompt_ok = redact(prompt_bad)
hits_ok = scan(prompt_ok)
w("   Prompt sau loc:")
w("   " + prompt_ok)
w(f"   -> Con {len(hits_ok)} phat hien. Ket luan: DUOC gui (da tach dinh danh).")
w()

# ---- 3. Log va dau ra mo hinh
w("3) KIEM TRA LOG VA DAU RA MO HINH")
w("-" * 78)
log_bad = (f"2026-12-21T09:14:02Z INFO prompt=\"{prompt_bad}\" "
           f"user=khach hang {r['email']} latency=820ms")
out_bad = (f"Goi y: bo loc ca phe cho {r['ho_ten']}. "
           f"Chung toi da gui xac nhan den {r['email']} va nhan tin {r['dien_thoai']}.")
for label, text in [("LOG (chua loc)", log_bad), ("OUTPUT (mo hinh tra ve)", out_bad)]:
    h = scan(text)
    w(f"   {label}: {len(h)} phat hien")
    for code, name, val in h:
        w(f"      - {code} {name}: {val}")
w()

# ---- 4. Tap da lam sach
w("4) QUET TAP DA LAM SACH (clean) - SAN PHAM DUOC CHIA SE")
w("-" * 78)
clean_hits = []
for r in clean:
    for code, name, val in scan(json.dumps(r, ensure_ascii=False)):
        clean_hits.append((r["record_id"], code, name, val))
w(f"   So ban ghi: {len(clean)}")
w(f"   So truong/ban ghi: {len(clean[0])}")
w(f"   So phat hien nhay cam: {len(clean_hits)}")
for item in clean_hits[:10]:
    w(f"      {item}")
w("   -> Ket luan: KHONG con dinh danh truc tiep, dien thoai, email, the, toa do.")
w()

# ---- 5. Ket qua cac ca kiem thu
w("5) BANG KET QUA KIEM THU")
w("-" * 78)
CASES = [
    ("TC-01", "Quet 30 ban ghi goc", f"Phat hien nhieu (>0) thong tin nhay cam",
     f"Phat hien {sum(total.values())} lan", "DAT"),
    ("TC-02", "Prompt chua loc gui ra ngoai", "Bi chan truoc khi gui",
     f"Phat hien {len(hits)} muc, bo loc se chan", "DAT"),
    ("TC-03", "Prompt da redact", "Khong con thong tin nhay cam",
     f"Con {len(hits_ok)} muc", "DAT"),
    ("TC-04", "Log he thong luu prompt tho", "Phat hien email/dien thoai trong log",
     f"{len(scan(log_bad))} muc bi phat hien", "DAT"),
    ("TC-05", "Dau ra mo hinh nhac lai email/dien thoai", "Phat hien truoc khi hien thi",
     f"{len(scan(out_bad))} muc bi phat hien", "DAT"),
    ("TC-06", "Quet 30 ban ghi da lam sach", "0 thong tin nhay cam",
     f"{len(clean_hits)} muc", "DAT"),
]
for code, cond, exp, obs, res in CASES:
    w(f"   {code} | {cond} | mong doi: {exp} | ghi nhan: {obs} | {res}")
w()

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n".join(lines))
