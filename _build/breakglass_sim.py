# -*- coding: utf-8 -*-
"""Mo phong quy trinh truy cap khan cap (break-glass) de ghi nhan ket qua MH-06.
Chi la mo hinh quy tac, khong ket noi he thong that.
"""
from datetime import datetime, timedelta

REASON_CODES = {"CAP_CUU": "Cấp cứu, đe dọa tính mạng",
                "THIEU_DICH_VU": "Dịch vụ xác thực không khả dụng",
                "HOI_CHAN": "Hội chẩn ngoài giờ",
                "DA_TRA_CUU": "Tra cứu hành chính"}


class BreakGlass:
    def __init__(self):
        self.sessions = {}
        self.alerts = []
        self.audit = []
        self.counter = {}
        self.now = datetime(2026, 11, 20, 21, 10, 0)

    def request(self, user, reason_code, reason_text, ttl_min, scope,
                sso_available, has_care_relation):
        self.now += timedelta(minutes=1)
        rec = {"user": user, "time": self.now, "ttl": ttl_min, "scope": scope}
        # R7: chi dung khi SSO khong kha dung hoac co quan he cham soc
        if sso_available and has_care_relation:
            self.audit.append((self.now, user, "TU_CHOI", "SSO hoat dong binh thuong"))
            return ("TỪ CHỐI", "SSO khả dụng và đã có quan hệ chăm sóc: chuyển về quy trình thường")
        # R7b (bo sung sau vong kiem thu 1): SSO kha dung nhung khong co quan he cham soc
        # -> khong cap break-glass, phai xin uy quyen tu khoa dieu tri
        if sso_available and not has_care_relation:
            self.audit.append((self.now, user, "TU_CHOI", "R7b: phai xin uy quyen"))
            return ("TỪ CHỐI", "SSO khả dụng nhưng chưa có quan hệ chăm sóc: phải xin uỷ quyền "
                              "từ khoa điều trị, không dùng break-glass")
        # R1: ly do bat buoc
        if reason_code not in REASON_CODES or len(reason_text.strip()) < 10:
            self.audit.append((self.now, user, "TU_CHOI", "Thieu ly do"))
            return ("TỪ CHỐI", "Thiếu mã lý do hợp lệ hoặc mô tả lý do dưới 10 ký tự")
        # R3: chi cap quyen doc
        if scope != "READ":
            self.audit.append((self.now, user, "TU_CHOI", "Yeu cau quyen ghi"))
            return ("TỪ CHỐI", "Break-glass chỉ cấp quyền đọc (READ); yêu cầu ghi bị từ chối")
        # R2: TTL toi da 60 phut
        effective_ttl = min(ttl_min, 60)
        capped = ttl_min > 60
        self.sessions[user] = {"exp": self.now + timedelta(minutes=effective_ttl),
                               "scope": scope, "reviewed": False}
        self.counter[user] = self.counter.get(user, 0) + 1
        # R4: canh bao
        self.alerts.append((self.now, user, "CANH_BAO_BREAK_GLASS",
                            f"TTL={effective_ttl} phut, ly do={reason_code}"))
        self.audit.append((self.now, user, "CAP_QUYEN", f"TTL={effective_ttl}"))
        msg = (f"Cấp quyền đọc {effective_ttl} phút; đã phát cảnh báo tới trưởng khoa CNTT "
               f"và Ban giám đốc")
        if capped:
            msg = "TTL yêu cầu vượt 60 phút nên bị cắt về 60 phút; " + msg
        if self.counter[user] >= 3:
            msg += "; đã đủ 3 lần trong 30 ngày nên bắt buộc rà soát an ninh"
        return ("CHẤP NHẬN", msg)

    def read(self, user):
        if user not in self.sessions:
            return ("TỪ CHỐI", "Không có phiên hợp lệ")
        if self.now > self.sessions[user]["exp"]:
            del self.sessions[user]
            self.audit.append((self.now, user, "HET_HAN", "Phien tu dong thu hoi"))
            return ("TỪ CHỐI", "Phiên đã hết hạn, quyền tự động thu hồi")
        return ("CHẤP NHẬN", "Đọc hồ sơ thành công (đã ghi vết)")

    def revoke(self, user):
        self.sessions.pop(user, None)

    def review(self, user):
        if user in self.sessions:
            self.sessions[user]["reviewed"] = True


CASES = []


def case(code, desc, action):
    CASES.append((code, desc, action))


bg = BreakGlass()
r1 = bg.request("bs.pham.thi.d", "CAP_CUU", "Benh nhan sot cao, nghi soc phan ve", 30, "READ",
                sso_available=False, has_care_relation=False)
case("TC-01", "SSO không khả dụng, lý do hợp lệ, TTL 30 phút, chỉ đọc", r1)

r2 = bg.request("bs.le.thi.e", "CAP_CUU", "ngắn", 30, "READ",
                sso_available=False, has_care_relation=False)
case("TC-02", "Lý do mô tả quá ngắn (dưới 10 ký tự)", r2)

r3 = bg.request("bs.tran.van.a", "CAP_CUU", "Benh nhan dau nguc cap cuu tai khoa", 30, "READ",
                sso_available=True, has_care_relation=True)
case("TC-03", "SSO hoạt động bình thường và đã có quan hệ chăm sóc", r3)

r4 = bg.request("bs.nguyen.van.f", "CAP_CUU", "Hoi chan ca mo dem khoa ngoai", 180, "READ",
                sso_available=False, has_care_relation=False)
case("TC-04", "Yêu cầu TTL 180 phút, vượt mức tối đa", r4)

r5 = bg.request("dd.nguyen.thi.b", "CAP_CUU", "Can sua don thuoc cho benh nhan", 30, "WRITE",
                sso_available=False, has_care_relation=False)
case("TC-05", "Yêu cầu quyền GHI đối với đơn thuốc", r5)

bg.now += timedelta(minutes=61)
r6 = bg.read("bs.pham.thi.d")
case("TC-06", "Đọc hồ sơ sau khi TTL đã hết", r6)

r7 = bg.request("bs.pham.thi.d", "THIEU_DICH_VU", "Dich vu xac thuc treo 45 phut", 45, "READ",
                sso_available=False, has_care_relation=False)
case("TC-07", "Lần break-glass thứ 2 trong 30 ngày của cùng tài khoản", r7)

r8 = bg.request("bs.pham.thi.d", "HOI_CHAN", "Hoi chan voi bac si khoa ngoai gap", 20, "READ",
                sso_available=False, has_care_relation=False)
case("TC-08", "Lần break-glass thứ 3 trong 30 ngày của cùng tài khoản", r8)

# TC-09: SSO dang hoat dong (nguoi dung da co the dang nhap binh thuong) nhung chua co
# quan he cham soc -> quy tac hien tai van cho phep. Day la lo hong phat hien khi thiet ke test.
r9 = bg.request("dd.le.thi.g", "CAP_CUU", "Can xem ho so benh nhan khoa khac gap", 30, "READ",
                sso_available=True, has_care_relation=False)
case("TC-09", "SSO khả dụng nhưng chưa có quan hệ chăm sóc", r9)

lines = []
for code, desc, (res, msg) in CASES:
    lines.append(f"{code} | {desc} | {res} | {msg}")

print("\n".join(lines))
print()
print("So canh bao sinh ra:", len(bg.alerts))
for a in bg.alerts:
    print("  ", a[0].strftime("%Y-%m-%d %H:%M"), a[1], a[2], a[3])
print()
print("Nhat ky vet (audit trail):")
for a in bg.audit:
    print("  ", a[0].strftime("%Y-%m-%d %H:%M"), a[1], a[2], a[3])
