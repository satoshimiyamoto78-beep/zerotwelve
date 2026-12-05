import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch
plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42})
MM = 1 / 25.4; INK = '#111'; MUT = '#666'; RED = '#b3261e'; BLUE = '#1f3f8a'
fig = plt.figure(figsize=(420 * MM, 297 * MM)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis('off')
ax.add_patch(Rectangle((8, 8), 404, 281, fc='none', ec=INK, lw=0.7))
ax.text(13, 283.2, 'САМАРКАНД ВНУТРИ ЗДАНИЯ — ЭСКИЗ ПЛАНИРОВКИ 1 ЭТАЖА И ТЕРРАСЫ', fontweight='bold', fontsize=12.5, va='center')
ax.text(407, 283.2, 'R13-v0.1 · первый набросок · масштаб 1:150', fontsize=8, color=MUT, va='center', ha='right')
ax.plot([8, 412], [278, 278], color=INK, lw=0.4); ax.plot([8, 412], [16, 16], color=INK, lw=0.4)
ax.text(13, 12, 'SAMARKAND', fontweight='bold', fontsize=9, va='center'); ax.text(42, 12, 'Дананг · 254 Võ Nguyên Giáp · основа: исполнительный чертёж здания 10.07.2024 · размеры проверить на месте', fontsize=5.6, color=MUT, va='center')
S = 150.0; X0, Y0 = 16, 271; XMIN = 10.4; AX6 = 33.72
def P(x, y): return X0 + (y + 0.6) * 1000 / S, Y0 - (x - XMIN) * 1000 / S
def R(x0, y0, x1, y1, **kw):
    a = P(x0, y0); b = P(x1, y1); p = Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(b[0] - a[0]), abs(b[1] - a[1]), **kw); ax.add_patch(p); return p
def C(x, y, r, **kw): ax.add_patch(Circle(P(x, y), r * 1000 / S, **kw))
def PL(pts, **kw): ax.add_patch(Polygon([P(*p) for p in pts], **kw))
def T(x, y, s, **kw): kw.setdefault('fontsize', 4.6); kw.setdefault('ha', 'center'); kw.setdefault('va', 'center'); ax.text(*P(x, y), s, **kw)
def num(x, y, n, col=BLUE): a = P(x, y); ax.add_patch(Circle(a, 2.3, fc='white', ec=col, lw=0.8, zorder=9)); ax.text(a[0], a[1], str(n), fontsize=5.6, fontweight='bold', color=col, ha='center', va='center', zorder=10)
WALL = dict(fc='#3a3a3a', ec='none'); EX = '#e9e9e9'
SEATS = {}
def seat(zone, n): SEATS[zone] = SEATS.get(zone, 0) + n
def t4(x, y, zone, rot=0):           # 1.4 x 0.8 table, chairs on the long sides
    w, d = (0.8, 1.4) if rot == 0 else (1.4, 0.8)
    R(x - w / 2, y - d / 2, x + w / 2, y + d / 2, fc='#d9b382', ec=INK, lw=0.4, zorder=5)
    for sx in (-1, 1):
        for k in (-0.35, 0.35):
            cx, cy = (x + sx * (w / 2 + 0.3), y + k) if rot == 0 else (x + k, y + sx * (d / 2 + 0.3)); R(cx - 0.22, cy - 0.22, cx + 0.22, cy + 0.22, fc='white', ec=INK, lw=0.3, zorder=5)
    seat(zone, 4)
def t6(x, y, zone):                  # 1.8 x 0.9 along y, chairs both sides
    R(x - 0.45, y - 0.9, x + 0.45, y + 0.9, fc='#d9b382', ec=INK, lw=0.4, zorder=5)
    for sx in (-1, 1):
        for k in (-0.6, 0, 0.6): cx, cy = x + sx * 0.77, y + k; R(cx - 0.22, cy - 0.22, cx + 0.22, cy + 0.22, fc='white', ec=INK, lw=0.3, zorder=5)
    seat(zone, 6)
def tr(x, y, zone, r=0.65, n=6):
    C(x, y, r, fc='#d9b382', ec=INK, lw=0.4, zorder=5)
    for k in range(n):
        a = 2 * np.pi * k / n + 0.3; cx, cy = x + (r + 0.32) * np.cos(a), y + (r + 0.32) * np.sin(a); C(cx, cy, 0.21, fc='white', ec=INK, lw=0.3, zorder=5)
    seat(zone, n)
# ---------------- existing building (grey = kept as is)
R(XMIN, 0, AX6, 37.1, fc='#f7f7f7', ec='none')
R(XMIN, 0, 13.23, 37.1, fc=EX, ec='none'); T(11.8, 24, 'КУХНЯ — существующая, без изменений', rotation=0, fontsize=5.4, color=MUT); T(11.8, 14.5, 'мойка · склады', fontsize=4.6, color=MUT); T(11.8, 31.5, 'заготовка · приёмка', fontsize=4.6, color=MUT)
R(XMIN, 0, 13.23, 9.85, fc='#efe6d6', ec='none'); T(11.8, 5.0, 'СКЛАД 49 м² (сейчас скрыт)\nвариант: детская / чайная комната', fontsize=4.6, color='#7a5a1e')
R(13.23, 4.1, 20.96, 9.95, fc=EX, ec='none'); T(16.6, 7.0, 'ТУАЛЕТЫ\nсуществующие', fontsize=5, color=MUT)
R(13.23, 0, 19.5, 4.1, fc=EX, ec='none'); T(16.4, 2.0, 'WC', fontsize=4.6, color=MUT); R(19.5, 0, 24.6, 4.1, fc=EX, ec='none'); T(22.0, 2.0, 'лестница', fontsize=4.6, color=MUT)
R(29.74, 34.67, AX6, 37.1, fc=EX, ec='none'); T(31.7, 35.9, 'лестница', fontsize=4.2, color=MUT); R(31.42, 32.15, AX6, 34.6, fc=EX, ec='none'); T(32.55, 33.4, 'лифт', fontsize=4.2, color=MUT)
R(26.48, 33.9, 29.74, 37.1, fc='#f2f2f2', ec='none'); T(28.1, 35.5, 'эвак.\nвыход', fontsize=4.2, color=MUT)
# walls
for seg in [(13.13, 9.85, 13.43, 37.1), (13.13, 36.9, AX6, 37.1), (13.13, 9.85, 19.4, 10.05), (20.9, 9.85, 32.6, 10.05), (20.86, 4.1, 21.06, 9.95), (20.96, 4.0, AX6, 4.2), (27.2, 4.2, 27.36, 9.9),
            (33.6, 4.1, AX6, 15.6), (33.6, 16.7, AX6, 17.9), (33.6, 19.6, AX6, 20.6), (33.6, 22.1, AX6, 22.9), (33.6, 24.6, AX6, 29.0), (33.6, 30.1, AX6, 37.1), (26.4, 33.9, 26.56, 37.0), (26.48, 33.82, 28.7, 33.98),
            (31.34, 32.15, 31.5, 34.6), (31.42, 32.07, AX6, 32.23), (29.66, 34.6, 29.82, 37.0), (29.74, 34.52, AX6, 34.68), (13.13, 0, 13.33, 9.85), (XMIN, -0.1, 24.6, 0.1), (24.5, 0, 24.7, 4.1)]: R(*seg, **WALL)
for cx in (19.23, 26.48):
    for cy in (15.6, 21.35, 27.1, 32.1): R(cx - 0.25, cy - 0.25, cx + 0.25, cy + 0.25, fc='#111', ec='none', zorder=6)
# ---------------- NEW: hall
R(13.43, 10.05, 33.6, 36.9, fc='#fffdf8', ec='none', zorder=0.5)
# 2 central court
R(19.5, 17.4, 26.2, 25.3, fc='#e8f1f8', ec='#1f3f8a', lw=0.5, ls='--', zorder=1); C(22.85, 21.35, 3.1, fc='none', ec='#1f3f8a', lw=0.9, ls=(0, (5, 3)), zorder=2)
C(22.85, 21.35, 1.0, fc='#bfe0ea', ec=INK, lw=0.5, zorder=4); C(22.85, 21.35, 0.45, fc='#3d8a5a', ec=INK, lw=0.3, zorder=4)
for x, y in ((20.9, 18.9), (24.8, 18.9), (20.9, 23.8), (24.8, 23.8)): tr(x, y, 'court')
num(22.85, 20.0, 2)
# 1 entrance + host
PL([(33.6, 20.3), (26.9, 20.3), (26.9, 22.4), (33.6, 22.4)], fc='#f3dcc0', ec='none', zorder=1); R(31.3, 22.75, 32.2, 23.35, fc='#8a5a2b', ec=INK, lw=0.4, zorder=5); num(30.2, 21.35, 1)
R(33.45, 20.5, 33.95, 22.2, fc='#1f3f8a', ec=INK, lw=0.5, zorder=7)
# 3 bar (existing position)
R(15.3, 12.9, 16.15, 19.45, fc='#c98f5a', ec=INK, lw=0.6, zorder=5); R(13.43, 18.7, 16.15, 19.45, fc='#c98f5a', ec=INK, lw=0.6, zorder=5); R(13.43, 12.9, 14.0, 18.7, fc='#b9b9b9', ec=INK, lw=0.4, zorder=5)
for k in range(9): C(16.55, 13.35 + k * 0.68, 0.2, fc='white', ec=INK, lw=0.3, zorder=5)
seat('bar', 9); num(14.65, 16.0, 3)
# 9 service screen hiding the kitchen pass
R(15.2, 20.3, 15.32, 27.3, fc='#8a5a2b', ec=INK, lw=0.4, zorder=5, hatch='xxxx'); R(13.43, 21.6, 14.0, 26.9, fc='#b9b9b9', ec=INK, lw=0.3, zorder=5); T(14.55, 24.2, 'проход\nофициантов', fontsize=3.8, rotation=0, color=MUT); num(14.6, 22.0, 9)
for y in (22.3, 25.2): t4(17.3, y, 'hall')
# 4 aivan (NW corner, L-shape) + stage
PL([(13.43, 27.9), (16.8, 27.9), (16.8, 33.5), (20.1, 33.5), (20.1, 36.9), (13.43, 36.9)], fc='#f6e3c8', ec='#8a5a2b', lw=0.8, zorder=1)
for (x, y, rot) in ((15.1, 29.3, 0), (15.1, 32.0, 0), (15.1, 35.2, 1), (18.4, 35.2, 1)):
    w, d = (1.1, 1.7) if rot == 0 else (1.7, 1.1)
    R(x - w / 2, y - d / 2, x + w / 2, y + d / 2, fc='#d9b382', ec=INK, lw=0.4, zorder=5)
    if rot == 0: R(x - 1.45, y - 1.0, x - 0.75, y + 1.0, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5); R(x + 0.75, y - 1.0, x + 1.45, y + 1.0, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5)
    else: R(x - 1.0, y + 0.75, x + 1.0, y + 1.45, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5); R(x - 1.0, y - 1.45, x + 1.0, y - 0.75, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5)
    seat('aivan', 6)
num(16.2, 34.0, 4)
R(20.4, 33.4, 25.6, 36.3, fc='#e6d3f0', ec=INK, lw=0.5, zorder=1); T(23.0, 34.85, 'СЦЕНА\n(есть)', fontsize=4.6, color='#5b3a78')
# 7 hall tables
for x in (21.0, 24.7):
    for y in (27.6, 30.2): t4(x, y, 'hall')
for x in (28.5, 31.6):
    for y in (24.2, 26.6): t4(x, y, 'hall')
    for y in (14.3, 16.6, 18.9): t4(x, y, 'hall')
for x in (21.2, 24.6): t6(x, 15.2, 'hall')
t4(17.4, 30.5, 'hall'); num(26.6, 29.0, 7)
# 5 booths along the south wall
for k in range(4):
    x0 = 21.4 + k * 2.6; R(x0, 10.05, x0 + 2.6, 12.15, fc='#efe2f3', ec='#8a5a2b', lw=0.6, zorder=1)
    R(x0 + 0.1, 10.15, x0 + 0.7, 12.05, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5); R(x0 + 1.9, 10.15, x0 + 2.5, 12.05, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5); R(x0 + 0.9, 10.4, x0 + 1.7, 11.9, fc='#d9b382', ec=INK, lw=0.4, zorder=5); seat('booth', 6)
num(26.6, 12.7, 5)
# 6 window lounge by the secondary entrance
R(31.9, 30.6, 33.5, 31.9, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5); T(30.4, 29.55, 'вход с пандусом (есть)', fontsize=3.8, color=MUT); num(32.7, 28.3, 6)
# 8 VIP rooms
R(21.06, 4.2, 27.2, 9.85, fc='#eef3e6', ec='none', zorder=0.6); R(27.36, 4.2, 33.6, 9.85, fc='#eef3e6', ec='none', zorder=0.6)
for xc in (24.1, 30.5):
    R(xc - 0.55, 5.1, xc + 0.55, 8.9, fc='#d9b382', ec=INK, lw=0.4, zorder=5)
    for k in range(6):
        for sx in (-1, 1): cx, cy = xc + sx * 0.88, 5.4 + k * 0.64; R(cx - 0.22, cy - 0.22, cx + 0.22, cy + 0.22, fc='white', ec=INK, lw=0.3, zorder=5)
    seat('vip', 12)
T(22.0, 7.0, 'VIP «Бухара»', fontsize=4.6, color='#3d6b2a'); T(28.3, 7.0, 'VIP «Хива»', fontsize=4.6, color='#3d6b2a'); num(27.3, 3.3, 8)
T(20.15, 11.0, 'к WC', fontsize=3.8, color=MUT, rotation=90)
# ---------------- terrace (terrace coords -> building x)
def tx(x): return AX6 + x
def bnd(y): return 13.46 - (y - 3.39) * 0.0985
zone = [(0, 42.34), (9.66, 41.97), (13.46, 3.39), (-0.17, 0), (-7.25, 0), (-7.25, 4.1), (0, 4.1)]
PL([(tx(x), y) for x, y in zone], fc='#f1f6ee', ec='#2e7d32', lw=0.9, zorder=0.4)
PL([(tx(0), 37.1), (tx(10.1), 37.1), (tx(9.66), 41.97), (tx(0), 42.34)], fc='#e3e3e3', ec='none', zorder=0.5); T(tx(5), 39.6, 'существующий\nпандус для машин', fontsize=4.4, color=MUT)
R(tx(0), 15.6, tx(1.5), 27.1, fc='#dcdcdc', ec=INK, lw=0.3, zorder=1); T(tx(0.75), 24.6, 'ступени (есть)', fontsize=3.8, color=MUT)
R(tx(0), 29.46, tx(4.4), 37.1, fc='none', ec=BLUE, lw=0.6, ls='--', zorder=2); T(tx(2.2), 34.6, 'козырёк\n(есть)', fontsize=4.0, color=BLUE)
for (x, y) in ((6.0, 27.1), (6.0, 12.7)): C(tx(x), y, 1.0, fc='#cfe6c8', ec='#2e7d32', lw=0.5, zorder=3); C(tx(x), y, 0.45, fc='#3d8a5a', ec='none', zorder=3)
PL([(tx(bnd(y) - 0.9), y) for y in (10.5, 36.8)] + [(tx(bnd(y) - 0.1), y) for y in (36.8, 10.5)], fc='#cfe6c8', ec='#2e7d32', lw=0.4, zorder=2)
R(tx(11.1), 13.2, tx(12.6), 15.8, fc='#dcdcdc', ec=INK, lw=0.3, zorder=3); T(tx(11.85), 14.5, 'ступени\nс улицы', fontsize=3.6, color=MUT)
# path + portal
PL([(tx(11.1), 13.9), (tx(8.9), 13.9), (tx(7.6), 16.5), (tx(7.6), 20.6), (tx(1.5), 20.6), (tx(1.5), 22.1), (tx(9.0), 22.1), (tx(9.0), 16.9), (tx(9.7), 15.1), (tx(11.1), 15.1)], fc='#f3dcc0', ec='none', zorder=1.5)
# A pergola band with tables
R(tx(2.2), 10.6, tx(6.9), 19.9, fc='none', ec='#8a5a2b', lw=0.9, ls=(0, (6, 3)), zorder=4); R(tx(2.2), 22.8, tx(6.9), 28.9, fc='none', ec='#8a5a2b', lw=0.9, ls=(0, (6, 3)), zorder=4)
for y in (11.9, 14.6, 17.2, 18.9 + 5.3, 26.9): t4(tx(3.6), y, 'terrace')
for y in (16.0, 18.6, 24.2): t4(tx(5.9), y, 'terrace', rot=1) if False else None
num(tx(4.9), 15.9, 'A', col='#8a5a2b')
# B open tables with umbrellas
for (x, y) in ((10.2, 18.6), (10.0, 23.6), (9.7, 26.6), (9.4, 29.6)):
    C(tx(x), y, 1.25, fc='#fff3d6', ec='#c9972c', lw=0.4, ls='--', zorder=2); tr(tx(x), y, 'terrace', r=0.45, n=4)
num(tx(10.4), 21.1, 'B', col='#8a5a2b')
# C mangal + outdoor bar pavilion
R(tx(7.0), 4.6, tx(12.4), 9.8, fc='#f4e0cf', ec='#8a5a2b', lw=0.9, zorder=2); R(tx(11.3), 4.9, tx(12.3), 9.5, fc='#b9b9b9', ec=INK, lw=0.4, zorder=5); T(tx(11.8), 7.2, 'мангал · тандыр · казан · донер', fontsize=3.6, rotation=0)
R(tx(7.0), 9.1, tx(10.6), 9.8, fc='#c98f5a', ec=INK, lw=0.5, zorder=5); R(tx(7.0), 5.2, tx(7.7), 9.1, fc='#c98f5a', ec=INK, lw=0.5, zorder=5)
for k in range(5): C(tx(7.5 + k * 0.65), 10.2, 0.2, fc='white', ec=INK, lw=0.3, zorder=5)
seat('terrace', 5); num(tx(9.3), 7.2, 'C', col='#8a5a2b')
# D photo zone
R(tx(5.6), 30.9, tx(9.0), 34.6, fc='#fbe7ef', ec='#b03a6a', lw=0.7, zorder=2); R(tx(8.5), 31.2, tx(8.9), 34.3, fc='#b03a6a', ec=INK, lw=0.3, zorder=5); R(tx(7.3), 31.9, tx(8.0), 33.6, fc='#9c2f2f', ec=INK, lw=0.3, zorder=5); num(tx(6.5), 32.7, 'D', col='#b03a6a')
# E pocket
T(29.2, 2.0, 'E  дворик: детская зона\nили чайный сад (вариант)', fontsize=4.4, color='#2e7d32')
T(tx(14.6), 22, 'УЛИЦА  VÕ NGUYÊN GIÁP', fontsize=5.4, color=MUT); T(tx(3.4), 7.2, 'ТЕРРАСА\nоткрытая; навес только\nнад столами А и мангалом', fontsize=4.8, color='#2e7d32')
# north arrow + scale
a = P(tx(13.6), 39.5); ax.annotate('', xy=(a[0] + 9, a[1]), xytext=(a[0] - 2, a[1]), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.0)); ax.text(a[0] + 10.5, a[1], 'С', fontsize=7, fontweight='bold', va='center')
a = P(tx(14.9), 27.5); 
for i in range(5): ax.add_patch(Rectangle((a[0] + i * 2000 / S / 1, a[1] - 0.8), 2000 / S, 1.4, fc=INK if i % 2 == 0 else 'white', ec=INK, lw=0.3))
ax.text(a[0], a[1] + 2.2, '0', fontsize=4.6); ax.text(a[0] + 10000 / S, a[1] + 2.2, '10 м', fontsize=4.6, ha='center')
# ---------------- legend
LX = 312; y = 270
def H(t):
    global y; ax.text(LX, y, t, fontsize=6.6, fontweight='bold'); y -= 5.2
def L(n, t, s='', col=BLUE):
    global y
    ax.add_patch(Circle((LX + 2.3, y), 2.3, fc='white', ec=col, lw=0.8)); ax.text(LX + 2.3, y, str(n), fontsize=5.4, fontweight='bold', color=col, ha='center', va='center')
    ax.text(LX + 6.5, y + (1.3 if s else 0), t, fontsize=5.3, va='center', fontweight='bold'); 
    if s: ax.text(LX + 6.5, y - 2.4, s, fontsize=4.5, va='center', color=MUT)
    y -= 7.4 if s else 5.6
H('ВНУТРИ — ЗАЛ 20 × 27 м')
L(1, 'Парадный вход по центру фасада', 'портал-рама на двери, ковровая дорожка, хост')
L(2, 'Центральный двор', 'фонтан-чаша, 4 круглых стола, «купол»-люстра Ø6 под потолком')
L(3, 'Бар — на существующем месте', 'вода и канализация уже там; новая отделка, 9 стульев')
L(4, 'Айван-чайхана + сцена', 'подиум +0.30 в углу, 4 стола по 6, у существующей сцены')
L(5, 'Кабинки у южной стены', '4 кабинки по 6 человек, шторы')
L(6, 'Второй вход с пандусом', 'остаётся; у него диван ожидания')
L(7, 'Общий зал', 'столы на 4 и 6; проходы 1,2 м и шире')
L(8, 'Две VIP-комнаты (есть)', 'по 12 мест за одним столом')
L(9, 'Резная ширма у кухни', 'прячет окно выдачи и путь официантов')
y -= 2; H('СНАРУЖИ — ТЕРРАСА (ЛЕГКО)')
L('A', 'Столы под лёгким навесом', 'перголa с тканью вдоль фасада, без сплошной крыши', col='#8a5a2b')
L('B', 'Столы под зонтами', 'открытое небо, зелень вдоль улицы', col='#8a5a2b')
L('C', 'Мангал + уличный бар', 'один павильон 5,4 × 5,2: общие вода, свет и персонал', col='#8a5a2b')
L('D', 'Фотозона', 'арка, сюзане, скамья — видна с улицы', col='#b03a6a')
y -= 2; H('МЕСТА (ПРЕДВАРИТЕЛЬНО)')
rows = [('Центральный двор', SEATS['court']), ('Общий зал', SEATS['hall']), ('Кабинки', SEATS['booth']), ('Айван', SEATS['aivan']), ('Бар', SEATS['bar']), ('VIP-комнаты', SEATS['vip'])]
inside = sum(v for _, v in rows)
for t, v in rows + [('ВНУТРИ ВСЕГО', inside), ('Терраса', SEATS['terrace']), ('ИТОГО', inside + SEATS['terrace'])]:
    b = t.isupper(); ax.text(LX, y, t, fontsize=5.3, fontweight='bold' if b else 'normal'); ax.text(LX + 92, y, str(v), fontsize=5.6, fontweight='bold', ha='right'); y -= 4.4
y -= 2
for c, t in (('#f7f7f7', 'серое = существующее, не трогаем'), ('#fffdf8', 'цвет = новое')):
    ax.add_patch(Rectangle((LX, y - 1.5), 5, 3, fc=EX if 'сер' in t else '#f6e3c8', ec=INK, lw=0.3)); ax.text(LX + 7, y, t, fontsize=4.8, va='center'); y -= 4.6
fig.savefig('Samarkand_R13-v0.1_sketch.pdf'); fig.savefig('Samarkand_R13-v0.1_sketch.png', dpi=200); print(SEATS, inside)
