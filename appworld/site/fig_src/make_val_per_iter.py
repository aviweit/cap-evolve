"""Write val_per_iter.html: val score per iteration, direct vs blackbox, AppWorld rand10 (Nov 29 runs).
Numbers: mean of per-task means over 10 tasks x 10 trials, error bars = 1 SE across tasks
(from each run folder's eval_index.jsonl, via ~/aw_eval/plain/iter_scores.py)."""
from pathlib import Path

DATA = {
    "direct approach": ("#5a2fc9", [(0.450, 0.089), (0.860, 0.050), (0.850, 0.054), (0.800, 0.065)]),
    "blackbox approach": ("#c98a2e", [(0.610, 0.113), (0.830, 0.079), (0.960, 0.016), (0.960, 0.022)]),
}
# label offsets (dx, dy) per series per point, to keep the numbers apart
OFF = {"direct approach": [(14, 26), (-52, -10), (10, 26), (14, 30)],
       "blackbox approach": [(-52, -8), (14, 20), (14, -14), (14, -14)]}
XS = ["seed", "iter 1", "iter 2", "iter 3"]
W, H, L, R, T, B = 760, 440, 70, 30, 50, 50
pw, ph = W - L - R, H - T - B


def x(i): return L + 50 + i * (pw - 100) / 3
def y(v): return T + ph * (1 - v / 1.05)


s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="-apple-system, Segoe UI, Inter, Helvetica, Arial, sans-serif">']
s.append(f'<text x="{L + pw / 2}" y="26" text-anchor="middle" font-size="15" fill="#1f2328">Direct and blackbox, round by round (val), AppWorld</text>')
for v in [0, .2, .4, .6, .8, 1.0]:
    s.append(f'<line x1="{L}" x2="{L + pw}" y1="{y(v)}" y2="{y(v)}" stroke="#ececec"/>')
    s.append(f'<text x="{L - 8}" y="{y(v) + 4}" text-anchor="end" font-size="11" fill="#333">{v:.1f}</text>')
for i, lab in enumerate(XS):
    s.append(f'<line x1="{x(i)}" x2="{x(i)}" y1="{T}" y2="{T + ph}" stroke="#f2f2f2"/>')
    s.append(f'<text x="{x(i)}" y="{T + ph + 20}" text-anchor="middle" font-size="12" fill="#333">{lab}</text>')
s.append(f'<line x1="{L}" x2="{L}" y1="{T}" y2="{T + ph}" stroke="#333"/>')
s.append(f'<line x1="{L}" x2="{L + pw}" y1="{T + ph}" y2="{T + ph}" stroke="#333"/>')
s.append(f'<text transform="translate(22,{T + ph / 2}) rotate(-90)" text-anchor="middle" font-size="11" fill="#333">val reward (10 tasks × 10 trials)</text>')
for k, (name, (col, pts)) in enumerate(DATA.items()):
    dx = -4 if k == 0 else 4   # nudge the error bars apart
    path = " ".join(f"{'M' if i == 0 else 'L'}{x(i) + dx},{y(m)}" for i, (m, _) in enumerate(pts))
    s.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="2.6"/>')
    for i, (m, se) in enumerate(pts):
        cx = x(i) + dx
        s.append(f'<line x1="{cx}" x2="{cx}" y1="{y(min(m + se, 1.05))}" y2="{y(m - se)}" stroke="{col}" stroke-width="1.6"/>')
        for v in (min(m + se, 1.05), m - se):
            s.append(f'<line x1="{cx - 5}" x2="{cx + 5}" y1="{y(v)}" y2="{y(v)}" stroke="{col}" stroke-width="1.6"/>')
        s.append(f'<circle cx="{cx}" cy="{y(m)}" r="4.5" fill="{col}"/>')
        ox, oy = OFF[name][i]
        s.append(f'<text x="{cx + ox}" y="{y(m) + oy}" font-size="11.5" font-weight="700" fill="{col}">{m:.3f}</text>')
lx, ly = L + pw - 170, T + ph - 52
for k, (name, (col, _)) in enumerate(DATA.items()):
    yy = ly + k * 22
    s.append(f'<line x1="{lx}" x2="{lx + 28}" y1="{yy}" y2="{yy}" stroke="{col}" stroke-width="2.6"/>')
    s.append(f'<circle cx="{lx + 14}" cy="{yy}" r="4" fill="{col}"/>')
    s.append(f'<text x="{lx + 38}" y="{yy + 4}" font-size="12" fill="#1f2328">{name}</text>')
s.append("</svg>")

html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;background:#fff}} .shot{{width:760px;padding:12px 20px;zoom:2}}
.frame{{border:1px solid #e3e5ea;border-radius:10px;padding:8px 10px}} svg{{display:block;width:100%;height:auto}}
</style></head><body><div class="shot"><div class="frame">{''.join(s)}</div></div></body></html>"""
Path(__file__).with_name("val_per_iter.html").write_text(html, encoding="utf-8")
print("wrote val_per_iter.html")
