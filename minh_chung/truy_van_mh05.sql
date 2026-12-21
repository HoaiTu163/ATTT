-- Truy vấn MH-05 trên bảng nhat_ky (dữ liệu giả lập)

-- Q1
SELECT Thoi_diem AS "Thời điểm", Tai_khoan AS "Tài khoản",
       Khoa_nhan_vien AS "Khoa NV", Ma_BN AS "Mã BN", Khoa_BN AS "Khoa BN",
       Hanh_dong AS "Hành động"
FROM nhat_ky
WHERE Khoa_BN <> Khoa_nhan_vien AND Ma_BN <> '-' AND Vai_tro <> 'Quản trị'
  AND Ket_qua = 'THÀNH CÔNG'
ORDER BY Thoi_diem;

-- Q2
SELECT Tai_khoan AS "Tài khoản", Hanh_dong AS "Hành động", COUNT(*) AS "Số lần"
FROM nhat_ky
WHERE Ma_BN <> '-' AND Khoa_BN <> Khoa_nhan_vien
GROUP BY Tai_khoan, Hanh_dong
ORDER BY Tai_khoan, Hanh_dong;

-- Q3
SELECT Tai_khoan AS "Tài khoản", COUNT(*) AS "Số lần break-glass"
FROM nhat_ky WHERE Hanh_dong = 'TRUY_CAP_KHAN_CAP'
GROUP BY Tai_khoan;

-- Q4
SELECT COUNT(*) AS "Tổng bản ghi",
       SUM(CASE WHEN Ly_do = '' THEN 1 ELSE 0 END) AS "Thiếu lý do"
FROM nhat_ky;

-- Q5
SELECT MIN(Thoi_diem) AS "Lỗi đầu tiên", MAX(Thoi_diem) AS "Lỗi cuối cùng"
FROM nhat_ky
WHERE Ket_qua = 'THẤT BẠI' AND Thoi_diem < '2026-11-20 21:49';

-- Q6
SELECT MIN(CASE WHEN Ket_qua = 'THẤT BẠI' THEN Thoi_diem END) AS "Lỗi đầu tiên",
       MAX(CASE WHEN Hanh_dong = 'PHUC_HOI_DICH_VU' THEN Thoi_diem END) AS "Khôi phục",
       ROUND((julianday(MAX(CASE WHEN Hanh_dong = 'PHUC_HOI_DICH_VU' THEN Thoi_diem END))
            - julianday(MIN(CASE WHEN Ket_qua = 'THẤT BẠI' THEN Thoi_diem END))) * 24 * 60)
            AS "Gián đoạn (phút)"
FROM nhat_ky;

