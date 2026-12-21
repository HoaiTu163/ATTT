# -*- coding: utf-8 -*-
"""Kiem tra docx 1.1B: so luong trang, bang, hinh, caption, truncated text."""
import sys
from collections import Counter

from docx import Document

DOCX = sys.argv[1] if len(sys.argv) > 1 else "Bao_cao_Case_study_1.1B.docx"
d = Document(DOCX)

captions = []
for p in d.paragraphs:
    t = p.text.strip()
    if t.startswith("Bảng ") or t.startswith("Hình "):
        captions.append(t)

print("So table doi tuong:", len(d.tables))
print("So caption:", len(captions))
dup = [x for x, n in Counter(captions).items() if n > 1]
print("Caption trung lap:", dup)
print("So anh inline:", len(d.inline_shapes))

# Gia tri he thong khong duoc lo ra
all_text = "\n".join(p.text for p in d.paragraphs)
for t in d.tables:
    for r in t.rows:
        for c in r.cells:
            all_text += "\n" + c.text
for bad in ["None", "nan", "{record_id", "TODO"]:
    n = all_text.count(bad)
    if n:
        print("XUAT HIEN", repr(bad), n)

# Kiem tra chieu rong bang
print("--- chieu rong bang ---")
for i, tb in enumerate(d.tables, 1):
    w = sum((c.width.cm if c.width else 0) for c in tb.rows[0].cells)
    if w > 16.3:
        print(f"VUOT bang {i}: {w:.2f} cm")
print("xong")
