# -*- coding: utf-8 -*-
"""Doc nhat ky gia lap tu CSV va chay truy van de tai su dung trong bao cao (dam bao
so lieu trong bao cao trung khop voi tep minh chung).
"""
import csv
import os

CSV_PATH = os.path.join("minh_chung", "nhat_ky_gia_lap.csv")

with open(CSV_PATH, encoding="utf-8-sig") as f:
    _rows = list(csv.reader(f))
HEADER, ROWS = _rows[0], _rows[1:]


def get_con():
    import sqlite3
    con = sqlite3.connect(":memory:")
    con.execute("""CREATE TABLE nhat_ky (Thoi_diem TEXT, Tai_khoan TEXT, Vai_tro TEXT,
                   Khoa_nhan_vien TEXT, Ma_BN TEXT, Khoa_BN TEXT, Hanh_dong TEXT,
                   Ly_do TEXT, IP_nguon TEXT, Ket_qua TEXT)""")
    con.executemany("INSERT INTO nhat_ky VALUES (?,?,?,?,?,?,?,?,?,?)", ROWS)
    return con


Q1 = """SELECT Thoi_diem, Tai_khoan, Khoa_nhan_vien, Ma_BN, Khoa_BN, Hanh_dong
FROM nhat_ky
WHERE Khoa_BN <> Khoa_nhan_vien AND Ma_BN <> '-' AND Vai_tro <> 'Quản trị'
  AND Ket_qua = 'THÀNH CÔNG'
ORDER BY Thoi_diem;"""


def q1_rows():
    """Tra ve danh sach [(gio, tai_khoan, khoa_nv, ma_bn, khoa_bn, hanh_dong)] de dua vao bang."""
    con = get_con()
    out = []
    for r in con.execute(Q1):
        out.append([r[0][11:], r[1], r[2], r[3], r[4], r[5]])
    return out


def count(sql, params=()):
    con = get_con()
    return con.execute(sql, params).fetchone()[0]


if __name__ == "__main__":
    print("So dong nhat ky:", len(ROWS))
    for r in q1_rows():
        print(r)
    print("Thieu ly do:", count("SELECT SUM(CASE WHEN Ly_do = '' THEN 1 ELSE 0 END) FROM nhat_ky"))
    print("Tong ban ghi:", count("SELECT COUNT(*) FROM nhat_ky"))
