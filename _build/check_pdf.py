# -*- coding: utf-8 -*-
"""Kiem tra bo cuc PDF: dem trang, xac dinh trang bat dau phan than/ phu luc,
tim chu bi tran le, bang bi cat, chuoi bi thay the (tofu)."""
import re
import sys

import pymupdf

PDF = sys.argv[1] if len(sys.argv) > 1 else "Bao_cao_Case_study_1.1A.pdf"
doc = pymupdf.open(PDF)
print("Tong so trang:", len(doc))

MARK_BODY = "1. Bối cảnh"
MARK_REF = "10. Tài liệu tham khảo"
MARK_APP = "PHỤ LỤC"

first_body = first_ref = first_app = None
for i, page in enumerate(doc, 1):
    text = page.get_text()
    if first_body is None and MARK_BODY in text:
        first_body = i
    if first_ref is None and MARK_REF in text:
        first_ref = i
    if first_app is None and MARK_APP in text:
        first_app = i

print("Trang bat dau phan than (Muc 1):", first_body)
print("Trang bat dau tai lieu tham khao:", first_ref)
print("Trang bat dau phu luc:", first_app)
if first_body and first_ref:
    print("So trang phan than (khong tinh bia, muc luc, tham khao, phu luc):", first_ref - first_body)

# chu bi thay the (tofu) - font thieu glyph
tofu = 0
for i, page in enumerate(doc, 1):
    text = page.get_text()
    bad = [c for c in text if c in "\ufffd\u25a1"]
    if bad:
        tofu += len(bad)
        print(f"Trang {i}: co {len(bad)} ky tu khong hien thi duoc")
print("Tong ky tu loi hien thi:", tofu)

# kiem tra chu nam ngoai le phai
viol = 0
for i, page in enumerate(doc, 1):
    W = page.rect.width
    for block in page.get_text("blocks"):
        x0, y0, x1, y1 = block[:4]
        if x1 > W - 20:  # le phai 2cm ~ 57pt; cho phep sai so
            txt = block[4].strip().replace("\n", " ")[:60]
            viol += 1
            print(f"Trang {i}: khoi chu tran le phai (x1={x1:.0f}/{W:.0f}): {txt}")
print("So khoi chu tran le phai:", viol)

# anh
imgs = sum(len(page.get_images(full=True)) for page in doc)
print("So anh nhung trong PDF:", imgs)
