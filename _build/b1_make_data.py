# -*- coding: utf-8 -*-
"""Tao 30 ban ghi khach hang GIA LAP cho Case Study 1.1B.

Co 2 tap:
  raw/    - du lieu goc co cac dia chi email, so dien thoai, the thanh toan duoc cay
            vao de kiem thu bo loc (KHONG BAO GIO dua vao AI)
  clean/  - ban da loai bo dinh danh truc tiep va thong tin thanh toan, dung de chia se

Khong su dung thong tin khach hang that.
"""
import csv
import hashlib
import json
import os
import random

random.seed(20261221)

RAW = os.path.join("minh_chung_1_1B", "raw")
CLEAN = os.path.join("minh_chung_1_1B", "clean")
os.makedirs(RAW, exist_ok=True)
os.makedirs(CLEAN, exist_ok=True)

# ---------------------------------------------------------------- source data
HO = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Do", "Bui", "Ngo", "Dang", "Vo"]
TEN = ["An", "Binh", "Chau", "Dung", "E", "Giang", "Hung", "Linh", "Mai", "Nam",
      "Oanh", "Phuong", "Quang", "Son", "Thuy", "Uyen", "Viet", "Xuan", "Yen", "Trang"]
CITY = ["Ha Noi", "TP HCM", "Da Nang", "Can Tho", "Hai Phong"]
CHANNEL = ["Web", "App", "Store"]
CATEGORY = ["do uong", "an nhanh", "gia dung", "my pham", "van phong pham"]
CAMPAIGN = ["T11-KM1", "T11-KM2", "T11-VIP", "T12-TET", ""]
FEEDBACK = [
    "Giao hang nhanh, dong goi tot",
    "San pham ok nhung mau sac khong dung nhu anh",
    "Nhan vien tu van nhiet tinh, se mua tiep",
    "Gia cao hon mong doi mot chut",
    "Dat hang luc 9h sang, nhan luc 15h cung ngay",
    "Co ma giam gia nen mua them 2 mon",
    "Ve sinh cua hang can cai thien",
    "Thich vi ngot vua phai",
    "Gui hang nham size, doi tra de dang",
    "Dung thu on dinh, van de lau hon",
]
WEB_EVENTS = ["view:P001", "view:P014", "cart:P007", "view:P022", "checkout", "search:ca phe"]


def make_raw():
    rows = []
    for i in range(1, 31):
        name = f"{random.choice(HO)} {random.choice(TEN)}"
        local = random.choice(["nguyen.van", "tran.thi", "le.van", "pham.thi"])
        email = f"{local}{i:03d}@{random.choice(['gmail.com', 'yahoo.com', 'outlook.com'])}"
        phone = f"09{random.randint(10, 99)}{random.randint(100000, 999999)}"
        card = f"4242 {random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"
        feedback = random.choice(FEEDBACK)
        # cay thong tin nhay cam vao 6 ban ghi feedback (de kiem thu phat hien)
        if i in (3, 7, 11, 16, 23, 28):
            feedback += f"; lien he {phone} hoac {email} de xu ly"
        if i in (5, 12, 19, 26):
            feedback += f"; da thanh toan bang the {card}"
        rows.append({
            "record_id": f"R{i:03d}",
            "customer_id": f"KH-{i:04d}",
            "ho_ten": name,
            "email": email,
            "dien_thoai": phone,
            "ma_khach_hang_thay_the": "",  # se dien o ban sach
            "lich_su_mua": ";".join(random.sample(CATEGORY, random.randint(1, 4))),
            "so_lan_mua_12th": random.randint(1, 18),
            "gia_tri_mua_12th": random.randint(120, 4900),
            "vi_do": f"{10 + random.random() * 10:.3f}",
            "kinh_do": f"{105 + random.random() * 6:.3f}",
            "thanh_pho": random.choice(CITY),
            "phan_hoi": feedback,
            "hanh_vi_app": ";".join(random.sample(WEB_EVENTS, random.randint(1, 3))),
            "nhan_chien_dich": random.choice(CAMPAIGN),
            "kenh": random.choice(CHANNEL),
            "phan_loai_vung": random.choice(["A", "B", "C"]),
        })
    return rows


def pseudonymize(value, salt="minhtam-1.1B-2026"):
    return "PSD-" + hashlib.sha256((salt + str(value)).encode("utf-8")).hexdigest()[:12].upper()


def clean_row(r, i):
    """Ap dung: xoa dinh danh truc tiep, bo the thanh toan, generalize vi tri.
    Gi lai: ma gia lap, hanh vi mua,phan loai vung, thoi gian tuong doi, nhan chien dich,
    va feedback da loai bo so dien thoai/email/the."""
    fb = r["phan_hoi"]
    # xoa bo moi chi tiet co dang so dien thoai, email, so the (ke ca da duoc cay trong feedback)
    import re
    fb = re.sub(r"\b09\d{8}\b", "[SO_DT_DA_XOA]", fb)
    fb = re.sub(r"\b[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}\b", "[EMAIL_DA_XOA]", fb)
    fb = re.sub(r"\b(?:\d[ -]*?){13,19}\b", "[THE_DA_XOA]", fb)
    fb = re.sub(r";\s*(lien he|da thanh toan)[^;]*", "", fb)
    fb = re.sub(r"\s{2,}", " ", fb).strip(" ;")

    # chuyen toa do chinh xac -> ten thanh pho (khong giu toa do)
    return {
        "record_id": r["record_id"],
        "ma_khach_hang_an_danh": pseudonymize(r["customer_id"]),
        "ma_vai_tro": f"SEG-{r['phan_loai_vung']}",
        "lich_su_mua": r["lich_su_mua"],
        "so_lan_mua_12th": r["so_lan_mua_12th"],
        "gia_tri_mua_12th": r["gia_tri_mua_12th"],
        "thanh_pho": r["thanh_pho"],          # thay the vi do/kinh do
        "phan_hoi_da_loc": fb,
        "hanh_vi_app": r["hanh_vi_app"],
        "nhan_chien_dich": r["nhan_chien_dich"],
        "kenh": r["kenh"],
        "ngay_tuong_doi": f"T{(i % 30) + 1}",   # thay ngay thang that bang ngay tuong doi
    }


raw = make_raw()
for i, r in enumerate(raw, 1):
    r["ma_khach_hang_thay_the"] = pseudonymize(r["customer_id"])

RAW_FIELDS = ["record_id", "customer_id", "ho_ten", "email", "dien_thoai",
              "ma_khach_hang_thay_the", "lich_su_mua", "so_lan_mua_12th", "gia_tri_mua_12th",
              "vi_do", "kinh_do", "thanh_pho", "phan_hoi", "hanh_vi_app", "nhan_chien_dich",
              "kenh", "phan_loai_vung"]
CLEAN_FIELDS = list(clean_row(raw[0], 1).keys())


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


write_csv(os.path.join(RAW, "khach_hang_goc_that_khong_dung.csv"), RAW_FIELDS, raw)
clean = [clean_row(r, i) for i, r in enumerate(raw, 1)]
write_csv(os.path.join(CLEAN, "khach_hang_da_tay_dinh_danh.csv"), CLEAN_FIELDS, clean)

with open(os.path.join("minh_chung_1_1B", "du_lieu_gia_lap.json"), "w", encoding="utf-8") as f:
    json.dump({"raw": raw, "clean": clean,
               "raw_fields": RAW_FIELDS, "clean_fields": CLEAN_FIELDS},
              f, ensure_ascii=False, indent=2)

print("Da tao", len(raw), "ban ghi goc va", len(clean), "ban ghi sach")
print("Truong goc:", len(RAW_FIELDS), "-> truong sach:", len(CLEAN_FIELDS))
print("So feedback co cay thong tin nhay cam:",
      sum(1 for r in raw if any(x in r["phan_hoi"] for x in ["@09", "@gmail", "@yahoo", "@outlook", "the 4242"])))
