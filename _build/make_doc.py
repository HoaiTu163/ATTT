# -*- coding: utf-8 -*-
"""Ghep cac phan bao cao va chay de sinh file Word."""
import io
import runpy

PARTS = ["_build/build_report.py", "_build/report_part2.py", "_build/report_part3.py"]

source = "\n".join(io.open(p, encoding="utf-8").read() for p in PARTS)
io.open("_build/report_full.py", "w", encoding="utf-8").write(source)
runpy.run_path("_build/report_full.py", run_name="__main__")
