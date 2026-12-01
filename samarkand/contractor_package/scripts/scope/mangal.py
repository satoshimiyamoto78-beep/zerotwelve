import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
from matplotlib.backends.backend_pdf import PdfPages
plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42})
MM = 1 / 25.4; INK = '#111'; RED = '#b3261e'; BLUE = '#1f3f8a'; MUT = '#666'; GRN = '#0a7d55'
def page(vi, en, code, n, tot):
    fig = plt.figure(figsize=(420 * MM, 297 * MM)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis('off')
    ax.add_patch(Rectangle((8, 8), 404, 281, fc='none', ec=INK, lw=0.7))
    ax.text(13, 283.2, vi.upper(), fontweight='bold', fontsize=12.5, va='center'); ax.text(407, 283.2, en, fontsize=8, color=MUT, va='center', ha='right')
    ax.plot([8, 412], [278, 278], color=INK, lw=0.4); ax.plot([8, 412], [16, 16], color=INK, lw=0.4)
    ax.text(13, 12, 'SAMARKAND', fontweight='bold', fontsize=9, va='center')
    ax.text(42, 12, 'Đà Nẵng  ·  R12-v12.1  ·  12/2026  ·  kích thước mm / dimensions in mm  ·  cao độ m / levels in m', fontsize=5.6, color=MUT, va='center')
    ax.text(407, 12, f'{code}    {n}/{tot}', fontsize=10, fontweight='bold', ha='right', va='center')
    return fig, ax
def dim(ax, a, b, off, txt=None, fs=5.2):
    a = np.array(a, float); b = np.array(b, float); d = b - a; L = np.linalg.norm(d); t = d / L; n = np.array([-t[1], t[0]]); o = n * off; pa, pb = a + o, b + o
    ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=RED, lw=0.4)
    for p, q in ((a, pa), (b, pb)): ax.plot([p[0] + n[0] * np.sign(off) * 0.8, q[0] + n[0] * np.sign(off) * 1.0], [p[1] + n[1] * np.sign(off) * 0.8, q[1] + n[1] * np.sign(off) * 1.0], color=RED, lw=0.25)
    for p in (pa, pb):
        k = (t + n) / np.linalg.norm(t + n) * 0.9; ax.plot([p[0] - k[0], p[0] + k[0]], [p[1] - k[1], p[1] + k[1]], color=RED, lw=0.7)
    m = (pa + pb) / 2 + n * np.sign(off) * 1.5; ang = np.degrees(np.arctan2(t[1], t[0]))
    if ang > 90 or ang <= -90: ang += 180
    ax.text(m[0], m[1], txt, fontsize=fs, color=RED, ha='center', va='center', rotation=ang, bbox=dict(boxstyle='square,pad=0.05', fc='white', ec='none'))
def bub(ax, x, y, t, col=BLUE, r=2.6, fs=6):
    ax.add_patch(Circle((x, y), r, fc='white', ec=col, lw=0.7, zorder=8)); ax.text(x, y, t, fontsize=fs, fontweight='bold', color=col, ha='center', va='center', zorder=9)
def title(ax, x, y, n, vi, en, w=120):
    ax.add_patch(Circle((x + 4, y), 4, fc='white', ec=INK, lw=0.7)); ax.text(x + 4, y, str(n), fontsize=8, fontweight='bold', ha='center', va='center')
    ax.text(x + 10, y + 1.3, vi.upper(), fontsize=8, fontweight='bold', va='center'); ax.text(x + 10, y - 2.6, en, fontsize=5.6, color=MUT, va='center'); ax.plot([x + 10, x + w], [y - 0.6, y - 0.6], color=INK, lw=0.5)
import textwrap
def table(ax, x, y, cols, rows, widths, fs=4.9, rh=5.0, lines=1):
    yy = y; lh = fs * 0.47
    def wrap(c, w):
        out = []
        for ln in str(c).split('\n'): out += textwrap.wrap(ln, max(4, int((w - 2) / (fs * 0.185)))) or ['']
        return out
    def row(cells, head=False):
        nonlocal yy
        W = [wrap(c, w) for c, w in zip(cells, widths)]; h = max(rh, max(len(l) for l in W) * lh + 2.0)
        if head: ax.add_patch(Rectangle((x, yy - h), sum(widths), h, fc='#e8e8e8', ec='none'))
        cx = x
        for l, w in zip(W, widths):
            ax.text(cx + 1, yy - h / 2, '\n'.join(l), fontsize=fs, va='center', fontweight='bold' if head else 'normal', linespacing=1.3); cx += w
        ax.plot([x, x + sum(widths)], [yy - h, yy - h], color='#999', lw=0.25); yy -= h
    row(cols, True)
    for r in rows: row(r)
    ax.add_patch(Rectangle((x, yy), sum(widths), y - yy, fc='none', ec=INK, lw=0.35)); return yy
# ---------------- geometry (model mm: x from the building wall, y from the south terrace edge)
XW0, XW1 = 9370, 9650          # west wall
XF0, XF1 = 12160, 12290        # street firewall
Y0, Y1 = 3200, 8420            # clear inside
LINE = [('K', 'Kazan', 3330, 4130, 800, 750), ('M', 'Mangal', 4230, 6130, 800, 850), ('T', 'Tandoor', 6230, 7230, 1000, 950), ('D', 'Doner', 7330, 7930, 650, 850)]   # code, name, y0, y1, depth, top level
PREP = [('S', 5120, 5520, 450), ('F', 5620, 7120, 650), ('W', 7220, 8420, 650)]
with PdfPages('Samarkand_Mangal_Spec_R12-v12.1.pdf') as pdf:
    fig, ax = page('Khu mangal — mặt bằng thiết bị & mặt đứng dãy lò', 'Mangal (charcoal grill) — equipment plan & cook-line elevation', 'MG-01', 1, 2)
    S = 25.0; PX, PY = 24, 262
    def P(x, y): return PX + (y - 3050) / S, PY - (x - 9300) / S
    def R(x0, y0, x1, y1, **kw):
        a = P(x0, y0); b = P(x1, y1); ax.add_patch(Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(b[0] - a[0]), abs(b[1] - a[1]), **kw))
    
    R(XW0, 3150, XW1, 3780, fc='#cfcfcf', ec=INK, lw=0.8); R(XW0, 4920, XW1, 8420, fc='#cfcfcf', ec=INK, lw=0.8)             # west wall with the staff door
    R(XF0, 3150, XF1, 8990, fc='#cfcfcf', ec=INK, lw=0.8)                                                                   # firewall
    R(XW0, 3150, XF1, 3200, fc='#cfcfcf', ec=INK, lw=0.8)                                                                   # south return
    a = P(XW1, 3780); ax.plot([a[0], a[0] + 1140 / S * 0.72], [a[1], a[1] - 1140 / S * 0.69], color=INK, lw=0.6)
    R(9370, 8420, 12130, 9000, fc='#eef3f8', ec=INK, lw=0.8); c = P(9685, 8710); ax.text(*P(10750, 8710), 'V  Tủ trưng bày lạnh / chilled display 2760 × 580', fontsize=4.6, ha='center', va='center', rotation=90)
    R(XF0 - 114, 3230, XF0, 7950, fc='#e9c9a8', ec=INK, lw=0.4)                                                              # firebrick lining
    for code, nm, y0, y1, dp, top in LINE:
        R(XF0 - 114 - dp, y0, XF0 - 114, y1, fc='white', ec=INK, lw=0.9)
        cx, cy = P(XF0 - 114 - dp / 2, (y0 + y1) / 2)
        if code == 'K': ax.add_patch(Circle((cx, cy), 300 / S, fc='#f0f0f0', ec=INK, lw=0.6)); ax.add_patch(Circle((cx, cy), 250 / S, fc='none', ec=INK, lw=0.3))
        if code == 'T': ax.add_patch(Circle((cx, cy), 330 / S, fc='#f0f0f0', ec=INK, lw=0.6)); ax.add_patch(Circle((cx, cy), 175 / S, fc='#bbb', ec=INK, lw=0.4))
        if code == 'M':
            R(XF0 - 114 - 700, y0 + 50, XF0 - 114 - 100, y1 - 50, fc='#f0f0f0', ec=INK, lw=0.5)
            for yy in range(y0 + 150, y1 - 100, 100): a = P(XF0 - 114 - 720, yy); b = P(XF0 - 114 - 80, yy); ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=0.25)
        if code == 'D': ax.add_patch(Circle((cx, cy + 3), 110 / S, fc='#bbb', ec=INK, lw=0.5)); R(XF0 - 114 - 250, y0 + 75, XF0 - 114 - 150, y1 - 75, fc='#e9c9a8', ec=INK, lw=0.4)
        bub(ax, cx - (0 if code != 'D' else 0), cy if code not in ('K', 'T') else cy, code)
    a = P(XF0 - 114 - 1300, 3230); b = P(XF0 - 114, 7950); ax.add_patch(Rectangle((a[0], b[1]), b[0] - a[0], a[1] - b[1], fc='none', ec=BLUE, lw=0.7, ls=(0, (6, 3))))
    ax.text(*P(XF0 - 114 - 1375, 4700), 'H  mép chụp hút 4720 × 1300 (nét đứt) / hood outline', fontsize=4.6, color=BLUE, ha='center', va='center')
    a = P(11150, 5300); ax.add_patch(Rectangle((a[0], P(11650, 5300)[1]), 500 / S, 500 / S, fc='none', ec=BLUE, lw=0.7, hatch='xx')); ax.text(*P(11400, 5925), 'ống khói\n500×500', fontsize=4, color=BLUE, ha='left', va='center')
    for code, y0, y1, dp in PREP:
        R(XW1, y0, XW1 + dp, y1, fc='white', ec=INK, lw=0.9); cx, cy = P(XW1 + dp / 2, (y0 + y1) / 2); bub(ax, cx, cy, code)
        if code == 'W':
            for k in (0, 1): R(XW1 + 120, y0 + 120 + k * 520, XW1 + 530, y0 + 560 + k * 520, fc='#eee', ec=INK, lw=0.4)
    R(XW1, 3200, XW1 + 500, 3700, fc='white', ec=INK, lw=0.9); bub(ax, *P(XW1 + 250, 3450), 'C')
    bub(ax, *P(10700, 6700), 'FD', col=GRN, r=2.4, fs=5); bub(ax, *P(9820, 8250), 'N', col=GRN, r=2.0, fs=5); bub(ax, *P(9820, 5320), 'N', col=GRN, r=2.0, fs=5); bub(ax, *P(11000, 3420), 'N', col=GRN, r=2.0, fs=5)
    # dims
    yb = P(XF1, 0)[1]
    pts = [3230, 3330, 4130, 4230, 6130, 6230, 7230, 7330, 7930]
    for p, q in zip(pts[:-1], pts[1:]): dim(ax, (P(0, p)[0], yb), (P(0, q)[0], yb), -6, f'{q - p}')
    dim(ax, (P(0, 3200)[0], yb), (P(0, 8420)[0], yb), -13, '5.220 thông thuỷ / clear'); dim(ax, (P(0, 8420)[0], yb), (P(0, 9000)[0], yb), -13, '580')
    xl = P(0, 3150)[0]
    dim(ax, (xl, P(XW1, 0)[1]), (xl, P(XF0, 0)[1]), -9, '2.510 thông thuỷ / clear')
    xr = P(0, 7630)[0]
    dim(ax, (xr, P(XW1, 0)[1]), (xr, P(XW1 + 650, 0)[1]), 0, '650'); dim(ax, (xr, P(XW1 + 650, 0)[1]), (xr, P(XF0 - 114 - 650, 0)[1]), 0, '1.096'); 
    xt = P(0, 6730)[0]; dim(ax, (xt, P(XW1 + 650, 0)[1]), (xt, P(XF0 - 114 - 1000, 0)[1]), 0, '746 min')
    yt = P(XW0, 0)[1]; dim(ax, (P(0, 3780)[0], yt), (P(0, 4920)[0], yt), 5, '1.140 cửa NV / staff door')
    ax.text(*P(9250, 6200), 'SẢNH / HALL  (tường ốp gạch hazarbaf mặt sảnh)', fontsize=5, color=MUT, ha='center'); ax.text(*P(12480, 6000), 'PHỐ / STREET', fontsize=5, color=MUT, ha='center')
    ax.text(*P(10650, 3050), 'tường ranh nam / south wall', fontsize=4.4, color=MUT, ha='center', rotation=90)
    title(ax, 14, 112, 1, 'Mặt bằng thiết bị khu mangal', 'Equipment plan  ·  TL / Scale 1:25  ·  toạ độ: x từ tường toà nhà, y từ mép nam / coordinates as on KT-03A', w=150)
    # ---------------- elevation of the cook line, looking east (north on the left)
    S2 = 50.0; EX, EY = 246, 26
    def E(y, z): return EX + (9100 - y) / S2, EY + z / S2
    def RE(y0, z0, y1, z1, **kw):
        a = E(y0, z0); b = E(y1, z1); ax.add_patch(Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(b[0] - a[0]), abs(b[1] - a[1]), **kw))
    RE(3150, 0, 8990, 2400, fc='#f3f3f3', ec=INK, lw=0.6); RE(3230, 0, 7950, 1500, fc='#e9c9a8', ec=INK, lw=0.3)
    ax.text(*E(5600, 1330), 'gạch chịu lửa 114 đến +1.50 / firebrick lining to +1.50', fontsize=4.2, ha='center')
    RE(8420, 0, 9000, 1300, fc='#eef3f8', ec=INK, lw=0.7)
    for code, nm, y0, y1, dp, top in LINE:
        RE(y0, 0, y1, top, fc='#f1e4d6' if code != 'D' else 'white', ec=INK, lw=0.9); a = E((y0 + y1) / 2, top / 2); bub(ax, a[0], a[1], code)
        if code == 'D': RE(y0 + 150, top, y1 - 150, top + 900, fc='#ddd', ec=INK, lw=0.6)
        if code == 'K': a = E(y0 + 100, top); ax.add_patch(Polygon([E(y0 + 100, top), E(y1 - 100, top), E(y1 - 200, top - 250), E(y0 + 200, top - 250)], fc='#bbb', ec=INK, lw=0.5))
    RE(3230, 1950, 7950, 2450, fc='#dfe6f2', ec=BLUE, lw=0.9); ax.text(*E(5590, 2200), 'H  CHỤP HÚT INOX / ST. STEEL HOOD  4720 × 1300 × 500', fontsize=5, color=BLUE, ha='center', va='center', fontweight='bold')
    RE(3230, 2450, 7950, 3750, fc='#f6f1ea', ec=INK, lw=0.5); ax.text(*E(4300, 3100), 'tường chụp ốp gạch\nbrick-clad hood wall', fontsize=4.2, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=0.5))
    RE(5230, 2450, 5970, 5700, fc='#f6f1ea', ec=INK, lw=0.8); RE(5130, 5700, 6070, 5800, fc='#888', ec=INK, lw=0.5)
    a = E(9100, 3800 - 0.035 * 0); b = E(3000, 3800); ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.2); ax.text(a[0] + 1, a[1] + 1.5, 'mái tôn / roof ≈ +3.80', fontsize=4.4)
    for cd_, (y0_, y1_) in {'K': (3330, 4130), 'M': (4230, 6130), 'T': (6230, 7230), 'D': (7330, 7930)}.items(): dim(ax, E(y1_, 0), E(y0_, 0), -4, f'{y1_ - y0_}', fs=4.4)
    xl = E(8990, 0)[0] - 5
    for z, t in [(0, '±0.000'), (850, '+0.850'), (1950, '+1.950 đáy chụp / hood'), (2450, '+2.450'), (3750, '+3.750'), (5700, '+5.700 miệng ống khói / flue top')]:
        y = E(0, z)[1]; ax.plot([E(9000, 0)[0], E(3150, 0)[0] + 3], [y, y], color=BLUE, lw=0.2, ls=':'); ax.text(E(3150, 0)[0] + 4, y + 1.2, t, fontsize=4.4, color=BLUE, va='center')
    ax.text(E(9000, 0)[0], EY - 3, 'BẮC / N', fontsize=4.6, color=MUT, ha='left'); ax.text(E(3150, 0)[0], EY - 3, 'NAM / S', fontsize=4.6, color=MUT, ha='right')
    ax.plot([E(9100, 0)[0], E(3000, 0)[0]], [EY, EY], color=INK, lw=1.0)
    title(ax, 250, 152, 2, 'Mặt đứng dãy lò (nhìn về phía phố)', 'Cook-line elevation looking towards the street  ·  TL / Scale 1:50', w=120)
    ax.text(14, 100, 'Ống khói 500×500 lọt lòng, inox 304 2 lớp cách nhiệt, bọc gạch 740×740;\nxuyên mái có cổ chống dột; chụp chắn mưa + lưới chắn tia lửa.\nFlue 500×500 clear, twin-wall insulated st. steel, brick-clad 740×740;\nroof flashing collar; rain cap + spark arrestor.', fontsize=5.4, va='top', linespacing=1.4)
    ax.text(14, 76, '⚠ Miệng xả +5.70 thấp hơn toà nhà bên cạnh — vị trí / độ cao xả khói\nphải được ban quản lý toà nhà chấp thuận; có thể cần lọc tĩnh điện (ESP)\nhoặc kéo ống lên mái toà nhà.\n⚠ The +5.70 outlet is below the adjacent building — the discharge point\nmust be agreed with the building management; an ESP filter or a riser\nto the building roof may be required.', fontsize=5.4, va='top', color=RED, linespacing=1.4)
    # ---------------- equipment schedule
    ax.text(268, 272, 'BẢNG THIẾT BỊ & LÒ / EQUIPMENT & HEARTHS', fontsize=6.4, fontweight='bold')
    rows = [['K', 'Lò kazan (than / củi)\nKazan hearth', '800 × 800 × 750', 'Xây gạch chịu lửa, miệng Ø560 đỡ kazan gang Ø600 (≈50 L), cửa tro 250×200, ghi gang\nFirebrick hearth, Ø560 ring for a Ø600 cast-iron kazan, ash door, cast grate', 'NT xây · kazan: ?'],
            ['M', 'Mangal nướng xiên\nSkewer grill', '1900 × 800 × 850', 'Thân xây gạch + lót gạch chịu lửa; lòng than 1700×300 sâu 180 bằng thép 5 mm / inox 310S tháo được; kệ than dưới\nBrick body, firebrick-lined; removable 5 mm steel firebox 1700×300×180; charcoal shelf below', 'NT xây · lòng thép: ?'],
            ['T', 'Tandoor\nTandoor oven', '1000 × 1000 × 950', 'Chum đất nung Ø600 miệng Ø350, chèn cách nhiệt vermiculite / cát, vỏ xây gạch ốp men, nắp inox\nClay pot Ø600, mouth Ø350, vermiculite or sand insulation, glazed-brick casing, st. steel lid', 'NT xây · chum: ?'],
            ['D', 'Máy doner than\nCharcoal doner', '600 × 650 × 850+900', 'Bàn inox 600×650 cao 850 + máy doner đứng dùng than, mô-tơ quay 0,2 kW, khay hứng mỡ\nSt. steel stand + vertical charcoal doner grill, 0.2 kW rotisserie motor, drip tray', 'CĐT'],
            ['V', 'Tủ trưng bày lạnh\nChilled display', '2760 × 580 × 1300', 'Bệ xây ốp gạch cao 850 + tủ kính lạnh 0,8 kW trưng bày xiên; 4 đèn chiếu\nTiled base h 850 + refrigerated glass display 0.8 kW for skewers; 4 spot lamps', 'NT bệ · tủ: ?'],
            ['W', 'Chậu rửa đôi\nDouble sink', '1200 × 650 × 850', 'Inox 304, 2 hộc 450×450, nước nóng + lạnh, bẫy mỡ 40 L phía dưới\nSt. steel 304, 2 bowls, hot + cold, 40 L grease trap below', '?'],
            ['F', 'Bàn sơ chế có tủ mát\nPrep table with fridge', '1500 × 650 × 850', 'Bàn inox, tủ mát 2 cánh dưới bàn 0,4 kW\nSt. steel table with a 2-door under-counter fridge 0.4 kW', 'CĐT'],
            ['S', 'Chậu rửa tay\nHand sink', '400 × 450', 'Inox, vòi gạt gối / cảm ứng\nSt. steel, knee or sensor tap', '?'],
            ['C', 'Thùng than + thùng tro\nCharcoal + ash bins', '500 × 500', 'Thùng thép có nắp: than ≤ 50 kg, tro riêng\nLidded steel bins: charcoal ≤ 50 kg, separate ash bin', 'CĐT'],
            ['H', 'Chụp hút + quạt\nHood + fan', '4720 × 1300 × 500', 'Inox 304 dày 1,2; phin lọc mỡ baffle + lưới chắn tia lửa; ≈ 8.000–9.000 m³/h (SƠ BỘ); quạt ly tâm chịu nhiệt ≈ 3 kW 3P + biến tần\nSt. steel 1.2 mm, baffle grease filters + spark arrestor; ≈ 8,000–9,000 m³/h (PRELIMINARY); heat-rated fan ≈ 3 kW 3-ph + VSD', 'NT']]
    table(ax, 268, 268, ['#', 'Hạng mục / Item', 'D × S × C (mm)', 'Quy cách / Specification', 'Cấp'], rows, [6, 24, 19, 74, 16], fs=3.7, rh=6.0)
    ax.text(14, 44, 'NT = nhà thầu / contractor · CĐT = chủ đầu tư / owner · ? = chưa quyết định, báo giá tách riêng / not decided, price separately\nN = điểm cấp nước + thoát / water + drain point · FD = phễu thu sàn Ø110 / floor drain', fontsize=5.0, color=MUT, va='top', linespacing=1.5)
    ax.text(14, 32, 'Bố trí lò trên bản này THAY cho bố trí sơ bộ ở tờ CT-09 / ME-02.\nThis hearth layout SUPERSEDES the preliminary one on CT-09 / ME-02.', fontsize=5.2, color=RED, va='top', linespacing=1.4)
    pdf.savefig(fig); plt.close(fig)
    # ================= page 2
    fig, ax = page('Khu mangal — đặc tả thi công, cấp thoát nước, điện, an toàn cháy', 'Mangal — construction specification, water, power, fire safety', 'MG-02', 2, 2)
    ax.text(13, 272, '1. HẠNG MỤC XÂY DỰNG / BUILDING WORKS', fontsize=6.4, fontweight='bold')
    rows = [['1.1', 'Tường phố (tường lửa)\nStreet firewall', 'Gạch đặc 220 xây vữa M75, cao +2.40, dài 5.780; mặt trong lót gạch chịu lửa 114 + vữa chịu nhiệt sau dãy lò đến +1.50; trên chụp: tường chụp ốp gạch đến +3.75\nSolid brick 220, to +2.40, 5,780 long; inside lined with 114 firebrick in refractory mortar behind the hearths to +1.50; brick-clad hood wall above, to +3.75'],
            ['1.2', 'Tường tây (phía sảnh)\nWest wall (hall side)', 'Gạch block 200 + giằng BTCT, cao +3.20; mặt sảnh ốp gạch hazarbaf vàng + men lam (T4); cửa nhân viên 1.140 × 2.200 cánh thép chống cháy EI30 tự đóng\nBlock 200 with RC ties, to +3.20; hall face in hazarbaf patterned brick (T4); staff door 1,140 × 2,200, self-closing EI30 steel leaf'],
            ['1.3', 'Mặt tường trong\nInside wall faces', 'Ốp gạch men trắng 100×200 đến +2.00, ron epoxy — dễ vệ sinh; phía trên sơn chịu ẩm\nWhite glazed tile 100×200 to +2.00, epoxy grout — washable; moisture-resistant paint above'],
            ['1.4', 'Sàn F6\nFloor F6', 'Đá slate hoặc porcelain chống trơn R11 300×300, ron epoxy; vữa lót dốc 1,5 % về phễu thu FD; chống thấm PU lên chân tường 200\nSlate or anti-slip porcelain R11 300×300, epoxy grout; screed falling 1.5 % to the floor drain; PU membrane turned up 200 at the walls'],
            ['1.5', 'Trần khu mangal\nCeiling over the mangal', 'KHÔNG gỗ, KHÔNG vải: tấm Cemboard 12 sơn trên khung thép mạ, cao +3.30; bỏ dải nhung trang trí (mục C8 trong bảng khối lượng)\nNO timber, NO fabric: painted 12 cement board on galvanised framing at +3.30; omit the velvet strips (item C8 in the BOQ)'],
            ['1.6', 'Thân lò K, M, T\nHearth bodies K, M, T', 'Gạch đặc + lót gạch chịu lửa, vữa chịu nhiệt; mặt ngoài ốp gạch men / gạch thẻ đồng bộ; mặt bàn đá granite đen 30 quanh lò; khe co giãn 10 giữa lò và tường\nSolid brick with firebrick lining in refractory mortar; outside in matching glazed or brick tile; 30 black granite worktop around the hearths; 10 mm expansion gap to the wall'],
            ['1.7', 'Chụp hút, ống khói\nHood, flue', 'Xem bảng thiết bị (H) và mặt đứng; đáy chụp +1.95, nhô ra trước mép lò 250; ống khói xuyên mái có cổ chống dột; cửa thăm vệ sinh ống\nSee the schedule (H) and the elevation; hood underside +1.95, 250 overhang in front of the hearths; roof flashing collar; access door for duct cleaning'],
            ['1.8', 'Bệ tủ trưng bày\nDisplay counter base', 'Xây gạch ốp gạch men, 2.760 × 580 × 850, mặt đá; chừa hộc kỹ thuật cho tủ lạnh\nBrick with glazed tile, 2,760 × 580 × 850, stone top; service recess for the display fridge']]
    y = table(ax, 13, 268, ['#', 'Hạng mục / Item', 'Yêu cầu thi công / How to build'], rows, [8, 36, 196], fs=4.8, rh=6.4)
    ax.text(13, y - 7, '2. CẤP THOÁT NƯỚC / WATER & DRAINAGE', fontsize=6.4, fontweight='bold')
    rows = [['N1', 'Chậu rửa đôi W', 'Lạnh Ø21 + nóng Ø21 (bình nóng 30 L); thoát Ø60 → bẫy mỡ 40 L → Ø90 / cold + hot (30 L heater); drain Ø60 → 40 L grease trap → Ø90'],
            ['N2', 'Chậu rửa tay S', 'Lạnh Ø21; thoát Ø42 / cold; drain Ø42'], ['N3', 'Vòi cấp nước lò kazan K', 'Lạnh Ø21, vòi gắn tường +1.10 / cold, wall tap at +1.10'],
            ['FD', 'Phễu thu sàn', 'Inox Ø110 có rổ chắn rác, nối qua bẫy mỡ / st. steel Ø110 with basket, via the grease trap']]
    y2 = table(ax, 13, y - 11, ['#', 'Điểm / Point', 'Yêu cầu / Requirement'], rows, [8, 36, 196], fs=4.8, rh=5.2)
    ax.text(262, 272, '3. ĐIỆN / POWER  (than — KHÔNG có gas / charcoal — NO gas)', fontsize=6.4, fontweight='bold')
    rows = [['E1', 'Quạt hút khói / extraction fan', '≈ 3,0 kW · 3P', 'Biến tần, nút dừng khẩn / VSD, emergency stop'], ['E2', 'Máy doner / doner motor', '0,2 kW', 'Ổ IP44 +1.20'],
            ['E3', 'Tủ trưng bày lạnh / display', '0,8 kW', 'Ổ IP44 trong bệ / in the base'], ['E4', 'Tủ mát dưới bàn / fridge', '0,4 kW', 'Ổ IP44 +0.30'],
            ['E5', 'Bình nước nóng / water heater', '2,5 kW', 'ELCB riêng / own RCD'], ['E6', 'Ổ cắm bàn sơ chế ×2 / prep sockets', '2 × 16 A', 'IP44 +1.10'],
            ['E7', 'Đèn trong chụp ×4 / hood lights', '4 × 15 W', 'IP65 chịu nhiệt / heat-rated'], ['E8', 'Đèn chiếu tủ trưng bày ×4', '4 × 10 W', 'LED 3000K'], ['', 'TỔNG SƠ BỘ / PRELIMINARY TOTAL', '≈ 7,5 kW', 'RCBO 30 mA từng mạch / per circuit']]
    y3 = table(ax, 262, 268, ['#', 'Thiết bị / Load', 'Công suất', 'Ghi chú / Note'], rows, [8, 58, 26, 55], fs=4.4, rh=5.0)
    ax.text(262, y3 - 7, '4. AN TOÀN CHÁY / FIRE SAFETY', fontsize=6.4, fontweight='bold')
    L = ['• Khoảng cách từ lòng than đến gỗ / vải / rèm ≥ 500 mm; trong khu mangal không dùng gỗ và vải.', '  ≥ 500 mm from any firebox to timber, fabric or curtains; no timber or fabric inside the mangal zone.',
         '• Gạch chịu lửa + vữa chịu nhiệt cho mọi bề mặt tiếp xúc lửa; khe co giãn 10 mm.', '  Firebrick in refractory mortar on every surface exposed to fire; 10 mm expansion gaps.',
         '• Lưới chắn tia lửa trong chụp và ở miệng ống khói; vệ sinh phin lọc hằng tuần, ống khói 3 tháng / lần.', '  Spark arrestors in the hood and at the flue top; clean filters weekly, the duct every 3 months.',
         '• Bình chữa cháy: 1 × bọt / hoá chất ướt 6 L (dầu mỡ) + 1 × CO₂ 5 kg (điện) + chăn chữa cháy 1,8 × 1,8 — treo cạnh cửa nhân viên.', '  Extinguishers: 1 × 6 L foam / wet chemical (fat fires) + 1 × 5 kg CO₂ (electrical) + fire blanket 1.8 × 1.8 — by the staff door.',
         '• Than dự trữ ≤ 50 kg trong thùng thép có nắp; tro nóng vào thùng thép riêng, không đổ chung rác.', '  Charcoal store ≤ 50 kg in a lidded steel bin; hot ash into its own steel bin, never with general waste.',
         '• Nên có hệ thống dập lửa tự động trong chụp (tuỳ chọn, theo yêu cầu PCCC địa phương).', '  An automatic hood fire-suppression system is recommended (optional, per the local fire authority).']
    for i, t in enumerate(L): ax.text(262, y3 - 12 - i * 4.0, t, fontsize=4.7, va='top', color=INK if i % 2 == 0 else MUT)
    yq = y3 - 12 - len(L) * 4.0 - 6
    ax.text(262, yq, '5. CẦN XÁC NHẬN / TO BE CONFIRMED', fontsize=6.4, fontweight='bold', color=RED)
    Q = ['• Lưu lượng hút, kích thước ống, công suất quạt: SƠ BỘ — nhà thầu M&E tính toán.', '  Extraction rate, duct size and fan power are PRELIMINARY — M&E contractor to calculate.',
         '• Vị trí xả khói phải được ban quản lý toà nhà chấp thuận (xem MG-01).', '  The smoke discharge point needs the building management\'s approval (see MG-01).',
         '• Kích thước thật của kazan, chum tandoor, máy doner: theo model CĐT mua — chốt trước khi xây lò.', '  Actual sizes of the kazan, tandoor pot and doner machine follow the models the owner buys — fix before building the hearths.',
         '• Tường phố hiện trạng và điểm đấu nối cấp thoát nước: kiểm tra khi khảo sát.', '  Existing street-side wall and the water / drain connection points: check at the site survey.']
    for i, t in enumerate(Q): ax.text(262, yq - 5 - i * 4.0, t, fontsize=4.7, va='top', color=INK if i % 2 == 0 else MUT)
    pdf.savefig(fig); plt.close(fig)
print('ok')
