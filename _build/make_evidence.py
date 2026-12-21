# -*- coding: utf-8 -*-
"""Sinh nhat ky gia lap + chay truy van that (SQLite) cho muc MH-05.
Du lieu hoan toan gia lap, khong dung thong tin benh nhan that.
"""
import csv
import io
import os
import sqlite3

OUT = os.path.join("minh_chung")
os.makedirs(OUT, exist_ok=True)

HEADER = ["Thoi_diem", "Tai_khoan", "Vai_tro", "Khoa_nhan_vien", "Ma_BN",
          "Khoa_BN", "Hanh_dong", "Ly_do", "IP_nguon", "Ket_qua"]

D = "2026-11-20 "
ROWS = [
    [D + "20:42:11", "bs.tran.van.a", "Bác sĩ", "Cấp cứu", "BN-10432", "Cấp cứu", "XEM_HO_SO", "Cấp cứu", "10.20.3.14", "THÀNH CÔNG"],
    [D + "20:47:03", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-10777", "Sản", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "20:51:40", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-10812", "Ngoại", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "20:56:12", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-10812", "Ngoại", "XUAT_PDF", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "21:00:20", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-10901", "Sản", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "21:03:30", "qt.le.van.c", "Quản trị", "CNTT", "-", "-", "DANG_NHAP", "", "10.10.0.9", "THẤT BẠI"],
    [D + "21:04:20", "bs.tran.van.a", "Bác sĩ", "Cấp cứu", "-", "-", "DANG_NHAP", "", "10.20.3.14", "THẤT BẠI"],
    [D + "21:08:15", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-10901", "Sản", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "21:12:31", "bs.pham.thi.d", "Bác sĩ", "Cấp cứu", "-", "-", "DANG_NHAP", "", "172.16.8.44", "THẤT BẠI"],
    [D + "21:14:08", "bs.pham.thi.d", "Bác sĩ", "Cấp cứu", "BN-10455", "Cấp cứu", "TRUY_CAP_KHAN_CAP", "Bệnh nhân sốt cao, nghi sốc", "172.16.8.44", "THÀNH CÔNG"],
    [D + "21:22:10", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-11013", "Sản", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "21:29:36", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-11013", "Sản", "XUAT_PDF", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "21:34:02", "bs.pham.thi.d", "Bác sĩ", "Cấp cứu", "BN-10455", "Cấp cứu", "TRUY_CAP_KHAN_CAP", "Cần kết quả xét nghiệm", "172.16.8.44", "THÀNH CÔNG"],
    [D + "21:41:19", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-11120", "Sản", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "21:48:30", "qt.le.van.c", "Quản trị", "CNTT", "-", "-", "PHUC_HOI_DICH_VU", "Khởi động lại cụm SSO-02", "10.10.0.9", "THÀNH CÔNG"],
    [D + "21:55:12", "bs.tran.van.a", "Bác sĩ", "Cấp cứu", "BN-10432", "Cấp cứu", "XEM_HO_SO", "Cấp cứu", "10.20.3.14", "THÀNH CÔNG"],
    [D + "22:31:08", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "BN-11200", "Nhi", "XEM_HO_SO", "", "10.20.5.22", "THÀNH CÔNG"],
    [D + "22:33:51", "dd.nguyen.thi.b", "Điều dưỡng", "Nội", "-", "-", "DANG_XUAT", "", "10.20.5.22", "THÀNH CÔNG"],
]

csv_path = os.path.join(OUT, "nhat_ky_gia_lap.csv")
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(HEADER)
    w.writerows(ROWS)

# ---------------- Truy van that tren SQLite ----------------
con = sqlite3.connect(":memory:")
con.execute("""CREATE TABLE nhat_ky (Thoi_diem TEXT, Tai_khoan TEXT, Vai_tro TEXT,
               Khoa_nhan_vien TEXT, Ma_BN TEXT, Khoa_BN TEXT, Hanh_dong TEXT,
               Ly_do TEXT, IP_nguon TEXT, Ket_qua TEXT)""")
con.executemany("INSERT INTO nhat_ky VALUES (?,?,?,?,?,?,?,?,?,?)", ROWS)

Q1 = """SELECT Thoi_diem AS "Thời điểm", Tai_khoan AS "Tài khoản",
       Khoa_nhan_vien AS "Khoa NV", Ma_BN AS "Mã BN", Khoa_BN AS "Khoa BN",
       Hanh_dong AS "Hành động"
FROM nhat_ky
WHERE Khoa_BN <> Khoa_nhan_vien AND Ma_BN <> '-' AND Vai_tro <> 'Quản trị'
  AND Ket_qua = 'THÀNH CÔNG'
ORDER BY Thoi_diem;"""

Q2 = """SELECT Tai_khoan AS "Tài khoản", Hanh_dong AS "Hành động", COUNT(*) AS "Số lần"
FROM nhat_ky
WHERE Ma_BN <> '-' AND Khoa_BN <> Khoa_nhan_vien
GROUP BY Tai_khoan, Hanh_dong
ORDER BY Tai_khoan, Hanh_dong;"""

Q3 = """SELECT Tai_khoan AS "Tài khoản", COUNT(*) AS "Số lần break-glass"
FROM nhat_ky WHERE Hanh_dong = 'TRUY_CAP_KHAN_CAP'
GROUP BY Tai_khoan;"""

Q4 = """SELECT COUNT(*) AS "Tổng bản ghi",
       SUM(CASE WHEN Ly_do = '' THEN 1 ELSE 0 END) AS "Thiếu lý do"
FROM nhat_ky;"""

Q5 = """SELECT MIN(Thoi_diem) AS "Lỗi đầu tiên", MAX(Thoi_diem) AS "Lỗi cuối cùng"
FROM nhat_ky
WHERE Ket_qua = 'THẤT BẠI' AND Thoi_diem < '2026-11-20 21:49';"""

Q6 = """SELECT MIN(CASE WHEN Ket_qua = 'THẤT BẠI' THEN Thoi_diem END) AS "Lỗi đầu tiên",
       MAX(CASE WHEN Hanh_dong = 'PHUC_HOI_DICH_VU' THEN Thoi_diem END) AS "Khôi phục",
       ROUND((julianday(MAX(CASE WHEN Hanh_dong = 'PHUC_HOI_DICH_VU' THEN Thoi_diem END))
            - julianday(MIN(CASE WHEN Ket_qua = 'THẤT BẠI' THEN Thoi_diem END))) * 24 * 60)
            AS "Gián đoạn (phút)"
FROM nhat_ky;"""

buf = io.StringIO()


def run(title, sql):
    cur = con.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    width = [len(c) for c in cols]
    for r in rows:
        for i, v in enumerate(r):
            width[i] = max(width[i], len(str(v)))
    line = "  ".join(c.ljust(width[i]) for i, c in enumerate(cols))
    buf.write(f"--- {title} ---\n")
    buf.write(line + "\n")
    buf.write("-" * len(line) + "\n")
    for r in rows:
        buf.write("  ".join(str(v).ljust(width[i]) for i, v in enumerate(r)) + "\n")
    buf.write(f"({len(rows)} dòng kết quả)\n\n")


run("Q1  Truy cập hồ sơ ngoài phạm vi khoa (thành công)", Q1)
run("Q2  Tổng hợp theo tài khoản và hành động", Q2)
run("Q3  Sử dụng truy cập khẩn cấp", Q3)
run("Q4  Bản ghi thiếu lý do truy cập", Q4)
run("Q5  Khung thời gian lỗi xác thực", Q5)
run("Q6  Thời lượng gián đoạn dịch vụ xác thực", Q6)

sql_path = os.path.join(OUT, "truy_van_mh05.sql")
with open(sql_path, "w", encoding="utf-8") as f:
    f.write("-- Truy vấn MH-05 trên bảng nhat_ky (dữ liệu giả lập)\n\n")
    for t, q in [("Q1", Q1), ("Q2", Q2), ("Q3", Q3), ("Q4", Q4), ("Q5", Q5), ("Q6", Q6)]:
        f.write(f"-- {t}\n{q}\n\n")

out_path = os.path.join(OUT, "ket_qua_truy_van.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(buf.getvalue())

print(buf.getvalue())
