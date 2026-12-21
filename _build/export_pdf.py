# -*- coding: utf-8 -*-
"""Cap nhat truong (muc luc, so trang) bang Word va xuat PDF."""
import os
import sys

import win32com.client

DOCX = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "Bao_cao_Case_study_1.1A.docx")
PDF = os.path.splitext(DOCX)[0] + ".pdf"

word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
try:
    doc = word.Documents.Open(DOCX, ReadOnly=False)
    # cap nhat muc luc va tat ca truong (so trang)
    for toc in doc.TablesOfContents:
        toc.Update()
    doc.Fields.Update()
    for section in doc.Sections:
        for hf in (section.Headers, section.Footers):
            for field in hf(1).Range.Fields:
                field.Update()
    doc.Repaginate()
    pages = doc.ComputeStatistics(2)  # wdStatisticPages
    words = doc.ComputeStatistics(0)
    doc.Save()
    doc.ExportAsFixedFormat(OutputFileName=PDF, ExportFormat=17)  # wdExportFormatPDF
    doc.Close(SaveChanges=0)
    print(f"PDF: {PDF}")
    print(f"So trang: {pages}")
    print(f"So tu: {words}")
finally:
    word.Quit()
