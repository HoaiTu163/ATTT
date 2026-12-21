# -*- coding: utf-8 -*-
"""In tom tat tung trang PDF: so dong, dong dau, cac tieu de muc cap 1 xuat hien."""
import re
import sys

import pymupdf

PDF = sys.argv[1] if len(sys.argv) > 1 else "Bao_cao_Case_study_1.1A.pdf"
doc = pymupdf.open(PDF)

HEAD = re.compile(r"^(\d+\.\s+[A-ZĐ].{3,80}|PHỤ LỤC.*)$")
for i, page in enumerate(doc, 1):
    lines = [l.strip() for l in page.get_text().splitlines() if l.strip()]
    heads = [l for l in lines if HEAD.match(l) and len(l) < 90]
    imgs = len(page.get_images(full=True))
    first = lines[0][:60] if lines else ""
    print(f"--- Trang {i}: {len(lines)} dong, {imgs} anh | dau: {first}")
    for hd in heads[:4]:
        print(f"      > {hd}")
