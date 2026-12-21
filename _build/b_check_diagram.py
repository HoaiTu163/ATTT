# -*- coding: utf-8 -*-
"""Kiem tra hinh b_lifecycle: nhan khong chong/tran hop/ra ngoai khung."""
import importlib.util
import itertools
from matplotlib.transforms import Bbox

spec = importlib.util.spec_from_file_location("m", "_build/b4_diagram.py")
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
            print("CHONG LAN:", t1, "<->", t2)
print("1) cap chong lan:", bad)

over = 0
for (t, x0, y0, x1, y1) in m.NODES:
    p0 = ax.transData.transform((x0, y0))
    p1 = ax.transData.transform((x1, y1))
    box = Bbox([[min(p0[0], p1[0]), min(p0[1], p1[1])],
                [max(p0[0], p1[0]), max(p0[1], p1[1])]])
    tb = t.get_window_extent(renderer=r)
    if tb.x0 < box.x0 - 1 or tb.x1 > box.x1 + 1 or tb.y0 < box.y0 - 1 or tb.y1 > box.y1 + 1:
        over += 1
        print("TRAN HOP:", t.get_text().replace("\n", " | "))
print("2) nhan tran hop:", over)

out = 0
for t in ax.texts:
    bb = t.get_window_extent(renderer=r)
    if bb.x0 < 0 or bb.y0 < 0 or bb.x1 > W or bb.y1 > H:
        out += 1
        print("NGOAI KHUNG:", t.get_text().replace("\n", " | "))
print("3) nhan ngoai khung:", out)
