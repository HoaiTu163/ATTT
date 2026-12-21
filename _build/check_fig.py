# -*- coding: utf-8 -*-
"""Kiem tra chong lan nhan cho mot hinh bat ky (import module ve)."""
import importlib.util
import itertools

spec = importlib.util.spec_from_file_location("mod", "_build/breakglass_flow.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

fig, ax = m.fig, m.ax
fig.canvas.draw()
r = fig.canvas.get_renderer()
W, H = fig.canvas.get_width_height()

boxes = [(t.get_text().replace("\n", " | "), t.get_window_extent(renderer=r))
         for t in ax.texts if t.get_text().strip()]
bad = 0
for (t1, b1), (t2, b2) in itertools.combinations(boxes, 2):
    if b1.overlaps(b2):
        ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
        oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
        if ox > 2 and oy > 2:
            bad += 1
            print(f"CHONG LAN: [{t1}] <-> [{t2}]")
print("So cap chong lan:", bad)

out = 0
for t in ax.texts:
    bb = t.get_window_extent(renderer=r)
    if bb.x0 < 0 or bb.y0 < 0 or bb.x1 > W or bb.y1 > H:
        out += 1
        print("NGOAI KHUNG:", t.get_text().replace("\n", " | "))
print("So nhan ngoai khung:", out)
