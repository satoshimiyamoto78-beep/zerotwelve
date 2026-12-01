src = open('mangal.py').read(); exec(src[:src.index('# ---------------- geometry')].replace('fs * 0.185', 'fs * 0.205'))
BX0, BX1 = 75, 625; FX0, FX1 = 1545, 2345
BACK = [('B1', 8340, 8940, 'Máy làm đá\nIce maker'), ('B2', 8940, 9540, 'Tủ mát\nFridge'), ('B3', 9540, 10140, 'Tủ mát\nFridge'), ('B4', 10140, 11940, 'Tủ gỗ 3 cánh / 3-door cabinet'), ('B5', 11940, 12540, 'Tủ mát\nFridge'), ('B6', 12540, 13140, 'Tủ mát\nFridge'), ('B7', 13140, 14000, 'Tủ mát đứng\nTall cooler')]
FRONT = [('F1', 8200, 8700, 'POS'), ('F2', 8800, 9300, 'Thùng rác\nBins'), ('F3', 9400, 10100, 'Khay đá\nIce well'), ('F4', 10200, 10800, 'Máy rửa ly\nGlass washer'), ('F5', 10900, 12000, 'Chậu rửa đôi / double sink'), ('F6', 12100, 12500, 'Rửa tay\nHand sink'), ('F7', 12600, 13200, 'Tủ mát\nFridge'), ('F8', 13200, 13800, 'Tủ mát\nFridge')]
with PdfPages('Samarkand_Bar_Spec_R12-v12.1.pdf') as pdf:
    fig, ax = page('Quầy bar — mặt bằng thi công, mặt cắt, cấu tạo quầy', 'Bar — construction plan, section, counter build-up', 'BAR-01', 1, 2)
    S = 25.0; PX, PY = 22, 250
    def P(x, y): return PX + (y - 7900) / S, PY - x / S
    def R(x0, y0, x1, y1, **kw):
        a = P(x0, y0); b = P(x1, y1); ax.add_patch(Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(b[0] - a[0]), abs(b[1] - a[1]), **kw))
    R(-200, 7900, 0, 14500, fc='#cfcfcf', ec=INK, lw=0.8); ax.text(*P(-100, 11200), 'TƯỜNG TOÀ NHÀ HIỆN TRẠNG / EXISTING BUILDING WALL', fontsize=4.6, ha='center', va='center')
    R(0, 8300, 75, 14000, fc='#e9c9a8', ec=INK, lw=0.5)
    for c, y0, y1, t in BACK:
        R(BX0, y0, BX1, y1, fc='#f4f4f4' if c != 'B4' else '#f1e4d6', ec=INK, lw=0.8); a = P((BX0 + BX1) / 2, (y0 + y1) / 2); bub(ax, a[0] - 0, a[1] + 4.5, c, r=2.3, fs=5); ax.text(a[0], a[1] - 4, t, fontsize=3.6, ha='center', va='center', linespacing=1.1)
    R(FX0, 8080, FX1, 14280, fc='white', ec=INK, lw=1.0); R(1885, 8080, FX1, 14280, fc='#f1e4d6', ec=INK, lw=0.6); R(2265, 8080, FX1, 14280, fc='#e9c9a8', ec=INK, lw=0.4)
    for c, y0, y1, t in FRONT:
        R(FX0, y0, 1885, y1, fc='#f4f4f4', ec=INK, lw=0.6); a = P(1715, (y0 + y1) / 2); bub(ax, a[0], a[1], c, r=2.3, fs=5); ax.text(a[0], P(2075, 0)[1], t, fontsize=3.6, ha='center', va='center', linespacing=1.1)
    for i in range(10): R(2470, 8160 + i * 620, 2900, 8160 + i * 620 + 440, fc='white', ec=INK, lw=0.5)
    a = P(2400, 8080); b = P(2400, 14280); ax.plot([a[0], b[0]], [a[1], a[1]], color='#b08d2e', lw=1.4)
    for yy in (8900, 10430, 11960, 13490): a = P(1950, yy); ax.add_patch(Circle(a, 225 / S, fc='none', ec=RED, lw=0.6, ls='--'))
    ax.text(*P(3050, 11200), 'ghế bar ×10, bước 620 / stools at 620 centres  ·  ○ đỏ = đèn trống Ø450 ×4 / red = pendants  ·  vàng = thanh gác chân đồng Ø48 / brass footrail', fontsize=4.4, color=MUT, ha='center', va='center')
    ax.text(*P(1085, 14330), 'bậc lên aivan →\nsteps to the aivan', fontsize=3.8, color=BLUE, ha='right', va='center')
    a = P(1085, 7950); ax.annotate('', xy=P(1085, 8400), xytext=a, arrowprops=dict(arrowstyle='->', color=BLUE, lw=0.8)); ax.text(a[0] + 1, a[1] - 5, 'lối NV\nstaff entry\n740', fontsize=3.8, color=BLUE, ha='center')
    for (x, y, t) in [(350, 8640, 'N1'), (350, 11000, 'N2'), (1700, 9750, 'N3'), (1700, 10500, 'N4'), (1700, 11450, 'N5'), (1700, 12300, 'N6')]: a = P(x, y); bub(ax, a[0] + 4.5, a[1] - 0.5 if x > 1000 else a[1] + 4.5, t, col=GRN, r=1.9, fs=4.2)
    bub(ax, *P(1085, 11200), 'FD', col=GRN, r=2.4, fs=5)
    yb = P(3250, 0)[1]
    dim(ax, (P(0, 8080)[0], yb), (P(0, 14280)[0], yb), -3, '6.200 quầy trước / front counter')
    yt = P(-200, 0)[1]; pts = [8340, 8940, 9540, 10140, 11940, 12540, 13140, 14000]
    for p, q in zip(pts[:-1], pts[1:]): dim(ax, (P(0, p)[0], yt), (P(0, q)[0], yt), 4, f'{q - p}', fs=4.6)
    dim(ax, (P(0, 8340)[0], yt), (P(0, 14000)[0], yt), 10, '5.660 = quầy sau 4.800 + tủ đứng 860 / back counter + tall cooler')
    xr = P(0, 14400)[0] + 3
    for p, q, t in [(0, 75, '75'), (75, 625, '550'), (625, 1545, '920'), (1545, 2345, '800')]: dim(ax, (xr, P(p, 0)[1]), (xr, P(q, 0)[1]), -3, t, fs=4.6)
    dim(ax, (xr, P(0, 0)[1]), (xr, P(2345, 0)[1]), -11, '2.345')
    title(ax, 14, 110, 1, 'Mặt bằng thi công quầy bar', 'Bar construction plan  ·  TL / Scale 1:25  ·  B = quầy sau / back counter, F = quầy trước / front counter, N = cấp thoát nước / water + drain', w=215)
    # ---------- section 1:30
    S2 = 40.0; SX, SY = 316, 158
    def Q(x, z): return SX + x / S2, SY + z / S2
    def RQ(x0, z0, x1, z1, **kw):
        a = Q(x0, z0); b = Q(x1, z1); ax.add_patch(Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(b[0] - a[0]), abs(b[1] - a[1]), **kw))
    RQ(-200, 0, 0, 3600, fc='#cfcfcf', ec=INK, lw=0.7); RQ(0, 0, 75, 3550, fc='#e9c9a8', ec=INK, lw=0.5)
    RQ(75, 100, 625, 860, fc='#f4f4f4', ec=INK, lw=0.7); RQ(75, 860, 645, 900, fc='#999', ec=INK, lw=0.5); RQ(95, 0, 605, 100, fc='#333', ec=INK, lw=0.4)
    for z in (1500, 1900, 2300): RQ(75, z, 360, z + 40, fc='#b98a5a', ec=INK, lw=0.5)
    RQ(75, 3350, 200, 3450, fc='#b98a5a', ec=INK, lw=0.5)
    RQ(1565, 100, 2245, 860, fc='#f4f4f4', ec=INK, lw=0.7); RQ(1545, 860, 1905, 900, fc='#999', ec=INK, lw=0.5); RQ(1885, 900, 1925, 1010, fc='#f4f4f4', ec=INK, lw=0.5)
    RQ(1885, 1010, 2345, 1050, fc='#b98a5a', ec=INK, lw=0.6); RQ(2225, 100, 2245, 1010, fc='#e9c9a8', ec=INK, lw=0.5); RQ(1645, 0, 2145, 100, fc='#333', ec=INK, lw=0.4)
    ax.add_patch(Circle(Q(2400, 220), 24 / S2 * 1.6, fc='#b08d2e', ec=INK, lw=0.4)); a = Q(2245, 220); b = Q(2400, 220); ax.plot([a[0], b[0]], [a[1], b[1]], color='#b08d2e', lw=1.0)
    RQ(2470, 720, 2900, 760, fc='white', ec=INK, lw=0.5); 
    for x in (2490, 2880): a = Q(x, 0); b = Q(x, 720); ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=0.5)
    RQ(1725, 1900, 2175, 2250, fc='#fff3e0', ec=RED, lw=0.6); a = Q(1950, 2250); b = Q(1950, 3300); ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=0.3)
    a = Q(-200, 3300); b = Q(3000, 3300); ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=0.9); a = Q(-200, 0); b = Q(3000, 0); ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.0)
    for z, t in [(0, '±0.000'), (900, '+0.900'), (1050, '+1.050'), (1500, '+1.500'), (1900, '+1.900'), (2300, '+2.300'), (3300, '+3.300')]:
        a = Q(3020, z); ax.plot([a[0] - 3, a[0]], [a[1], a[1]], color=BLUE, lw=0.3); ax.text(a[0] + 0.5, a[1], t, fontsize=4.3, color=BLUE, va='center')
    zb = Q(0, 0)[1]
    for p, q, t in [(0, 75, ''), (75, 625, '550'), (625, 1545, '920'), (1545, 2345, '800')]:
        if t: dim(ax, (Q(p, 0)[0], zb), (Q(q, 0)[0], zb), -4, t, fs=4.6)
    dim(ax, (Q(1545, 0)[0], Q(0, 1150)[1]), (Q(1905, 0)[0], Q(0, 1150)[1]), 0, '360', fs=4.2); dim(ax, (Q(1885, 0)[0], Q(0, 1250)[1]), (Q(2345, 0)[0], Q(0, 1250)[1]), 0, '460', fs=4.2)
    for n_, x, z in [(1, 40, 2700), (2, 350, 500), (3, 220, 1920), (4, 1900, 500), (5, 1725, 880), (6, 2115, 1030), (7, 2235, 600), (8, 2400, 220), (9, 1950, 2075), (10, 1085, 15)]:
        a = Q(x, z); bub(ax, a[0], a[1], str(n_), col=INK, r=1.7, fs=4.0)
    title(ax, 304, 148, 2, 'Mặt cắt ngang quầy bar', 'Cross section · TL 1:40 · số = BAR-02 mục 1', w=100)
    # ---------- counter build-up notes
    ax.text(14, 100, 'CẤU TẠO QUẦY TRƯỚC (từ phía khách vào) / FRONT COUNTER BUILD-UP (from the guest side)', fontsize=6, fontweight='bold')
    L = [('Gạch thẻ vàng 230×65×20, mạch 10 + gạch men đầu lam / ngọc — dán keo C2TE', 'Buff brick slips 230×65×20, 10 mm joints + glazed headers — C2TE adhesive'),
         ('Tấm Cemboard 12 chống ẩm, bắt vít inox vào khung', '12 mm cement board, st. steel screws to the frame'),
         ('Khung thép hộp mạ kẽm 40×40×1,8 @400, chân bắt bu lông nở M8 xuống sàn; sơn chống gỉ mối hàn', 'Galvanised steel frame 40×40×1.8 @400, M8 anchors to the slab; welds primed'),
         ('Thùng tủ dưới quầy: plywood chống nước 18 phủ laminate; chừa khoang máy rửa ly 600, 2 tủ mát 600', 'Under-counter carcass: 18 waterproof plywood, laminate; open bays for the 600 glass washer and two 600 fridges'),
         ('Mặt làm việc +0.900: inox 304 dày 1,0 trên plywood 18, rộng 360, gờ chắn nước 50, lót giảm ồn', 'Work shelf +0.900: st. steel 304, 1.0 mm on 18 plywood, 360 wide, 50 upstand, sound-deadening pad'),
         ('Mặt khách +1.050: gỗ sồi ghép dày 40 nhuộm màu óc chó, PU mờ chịu nước, rộng 460, đua ra 100 phía khách', 'Guest top +1.050: laminated oak 40 stained walnut, water-resistant matt PU, 460 wide, 100 overhang to the guest side'),
         ('Chân đế lùi 100 cao 100: plywood phủ laminate đen chống nước; thanh gác chân ống đồng Ø48 cao +220, bát đỡ @900', 'Recessed plinth 100 × 100: black waterproof laminate; brass footrail Ø48 at +220 on brackets @900')]
    for i, (vi, en) in enumerate(L):
        y = 93.5 - i * 7.4; bub(ax, 17, y - 1.6, chr(97 + i), col=INK, r=2.0, fs=4.6); ax.text(22, y, vi, fontsize=5.0, va='center'); ax.text(22, y - 3.3, en, fontsize=4.4, va='center', color=MUT)
    ax.text(14, 41, 'QUẦY SAU: thùng plywood chống nước phủ laminate vân sồi; mặt đá thạch anh / inox +0.900 sâu 550, len chắn nước 100; khoang hở cho tủ mát & máy làm đá (thông gió sau 50).\nBACK COUNTER: waterproof plywood carcass, oak-look laminate; quartz or st. steel top +0.900, 550 deep, 100 upstand; open bays for the fridges and ice maker (50 mm rear ventilation gap).', fontsize=4.8, va='top', linespacing=1.5)
    ax.text(14, 27, 'Kích thước khoang thiết bị (600 / 860) là theo thiết bị phổ thông — chốt lại theo model thiết bị được chọn trước khi đóng tủ.  /  Appliance bay sizes (600 / 860) are generic — confirm against the selected appliance models before making the carcasses.', fontsize=4.8, va='top', color=RED)
    pdf.savefig(fig); plt.close(fig)
    # ================= page 2
    fig, ax = page('Quầy bar — hạng mục thi công, thiết bị, cấp thoát nước, điện', 'Bar — building works, equipment, water, power', 'BAR-02', 2, 2)
    ax.text(13, 272, '1. HẠNG MỤC THI CÔNG (NHÀ THẦU) / BUILDING WORKS (CONTRACTOR)', fontsize=6.4, fontweight='bold')
    rows = [['1', 'Tường bar ốp gạch\nBar wall cladding', '5.700 × 3.550\n20,2 m²', 'Khung thép hộp 50×50 @400 bắt vào tường hiện trạng + Cemboard 12 + gạch thẻ vàng 230×65×20 mạch 10, gạch men đầu lam / ngọc xếp lưới thoi. Đặt sẵn ke đỡ kệ và ống điện trong khung trước khi ốp.\nSteel studs 50×50 @400 fixed to the existing wall + 12 cement board + buff brick slips, glazed headers in a diamond grid. Fix shelf brackets and conduits inside the frame before cladding.'],
            ['2', 'Quầy sau\nBack counter', '4.800 × 550 × 900', 'Xem BAR-01. Tủ gỗ 3 cánh 1.800 ở giữa; 4 khoang tủ mát 600 + 1 khoang máy làm đá 600.\nSee BAR-01. 1,800 three-door cabinet in the middle; four 600 fridge bays + one 600 ice-maker bay.'],
            ['3', 'Kệ tường\nWall shelves', '3 tầng × 3 đoạn 1.520\n13,7 m', 'Gỗ sồi dày 40 sâu 285 nhuộm óc chó; ke đồng bắt vào khung thép; lan can đồng mảnh; LED dây 2700K IP44 dưới mỗi kệ. Cao độ +1.50 / +1.90 / +2.30. Tải 25 kg/m.\nOak 40 × 285 stained walnut; brass brackets fixed to the steel studs; brass gallery rail; LED strip 2700K IP44 under each shelf. Load 25 kg/m.'],
            ['4', 'Quầy trước — khung & thùng\nFront counter — frame & carcass', '6.200 × 800 × 1.050', 'Xem cấu tạo a–g trên BAR-01.\nSee build-up a–g on BAR-01.'],
            ['5', 'Mặt làm việc inox\nSt. steel work shelf', '6.200 × 360, +0.900', 'Inox 304 dày 1,0; khoét chậu rửa đôi 2 × 450×450, chậu rửa tay 300×300, khay đá 700×450 có lỗ thoát.\nSt. steel 304, 1.0 mm; cut-outs for the double sink, hand sink and a 700×450 ice well with drain.'],
            ['6', 'Mặt khách gỗ sồi\nOak guest top', '6.200 × 460 × 40, +1.050', 'Sồi ghép nhuộm óc chó, PU mờ chịu nước, bo cạnh R5; nối ghép bằng bu lông mặt bàn, tối đa 2 mối nối.\nLaminated oak stained walnut, water-resistant matt PU, R5 edges; worktop bolts, max. 2 joints.'],
            ['7', 'Mặt trước ốp gạch\nBrick front', '6.200 × 905 + 2 hồi\n5,9 m²', 'Cùng loại gạch và kiểu xếp với tường bar.\nSame brick and bond as the bar wall.'],
            ['8', 'Chân đế + thanh gác chân\nPlinth + footrail', '6.200', 'Chân đế đen lùi 100; ống đồng thau Ø48 cao +220.\nBlack recessed plinth; brass tube Ø48 at +220.'],
            ['9', 'Đèn trống kết hạt ×4\nBeaded drum pendants ×4', 'Ø450, đáy +1.90', 'Đi dây + móc treo từ trần ô hộp; tim đèn trên mặt quầy khách. (Đèn: chưa quyết định ai cấp.)\nWiring + hooks from the coffered ceiling, centred over the guest top. (Fittings: supply not decided.)'],
            ['10', 'Sàn trong quầy\nFloor behind the bar', '≈ 5,7 m²', 'Gạch porcelain chống trơn R11 (không lát gạch bóng), dốc 1 % về phễu thu FD; chống thấm PU lên chân quầy 150.\nAnti-slip porcelain R11 (no polished tile), 1 % fall to the floor drain; PU membrane turned up 150.'],
            ['11', 'Phào + trần trên bar\nCornice + ceiling', '5.700', 'Phào gỗ sồi nhuộm óc chó + nẹp đồng ở +3.35; trần ô hộp như sảnh.\nOak cornice stained walnut + brass strip at +3.35; coffered ceiling as in the hall.']]
    y = table(ax, 13, 268, ['#', 'Hạng mục / Item', 'Kích thước / Size', 'Yêu cầu thi công / How to build'], rows, [7, 36, 30, 168], fs=4.6, rh=6.0)
    ax.text(262, 272, '2. THIẾT BỊ (BÊN CẤP: CHƯA QUYẾT ĐỊNH) & ĐẦU CHỜ / EQUIPMENT (SUPPLY: TO BE CONFIRMED) & ROUGH-INS', fontsize=6.4, fontweight='bold')
    rows = [['B1', 'Máy làm đá / ice maker', '600', '0,6 kW', 'N1: cấp Ø21 + thoát Ø42'], ['B2 B3 B5 B6', 'Tủ mát dưới quầy ×4 / fridges', '600', '4 × 0,35', '—'],
            ['B4', 'Trên mặt: máy pha cà phê 2 group', '750', '3,5 kW · mạch riêng', 'N2: cấp Ø21 (lọc) + thoát Ø42'], ['B4', 'Máy xay cà phê ×2, máy xay sinh tố ×2', '—', '2,0 kW', '—'],
            ['B7', 'Tủ mát đứng / tall cooler', '860 × 2.050', '0,5 kW', '—'], ['F1', 'POS + ngăn kéo / POS + drawer', '500', '2 ổ + mạng LAN', '—'],
            ['F3', 'Khay đá + thanh siro / ice well', '700', '—', 'N3: thoát Ø42'], ['F4', 'Máy rửa ly / glass washer', '600', '3,0 kW', 'N4: cấp Ø21 + thoát Ø42'],
            ['F5', 'Chậu rửa đôi / double sink', '1.100', '—', 'N5: nóng + lạnh Ø21, thoát Ø60'], ['F6', 'Chậu rửa tay / hand sink', '400', '—', 'N6: lạnh Ø21, thoát Ø42'],
            ['F7 F8', 'Tủ mát dưới quầy ×2 / fridges', '600', '2 × 0,35', '—'], ['', 'Bình nước nóng 15 L dưới chậu / water heater', '—', '2,5 kW', '—'], ['', 'TỔNG SƠ BỘ / PRELIMINARY TOTAL', '', '≈ 14 kW', '']]
    y3 = table(ax, 262, 268, ['#', 'Thiết bị / Appliance', 'Rộng', 'Điện / Power', 'Nước / Water'], rows, [15, 55, 17, 26, 34], fs=4.3, rh=5.0)
    L = ['• Mỗi thiết bị 1 ổ cắm IP44 riêng: quầy sau cao +1.050 trên mặt quầy, thiết bị dưới quầy cao +0.300 trong khoang. RCBO 30 mA.', '  One IP44 socket per appliance: +1.050 above the back counter, +0.300 inside the bays for under-counter units. RCBO 30 mA.',
         '• Ống cấp thoát đi trong sàn / chân tường trước khi lát; van khoá riêng từng điểm; thoát nước dốc ≥ 2 %.', '  Pipes run in the screed / wall base before tiling; isolating valve at each point; drains at ≥ 2 % fall.',
         '• Phễu thu sàn FD Ø90 inox giữa lối nhân viên.', '  Floor drain FD Ø90 st. steel in the middle of the staff aisle.',
         '• Bar không cồn, không bếp nấu: không cần chụp hút.', '  Non-alcoholic bar, no cooking: no extraction hood needed.']
    for i, t in enumerate(L): ax.text(262, y3 - 5 - i * 4.0, t, fontsize=4.7, va='top', color=INK if i % 2 == 0 else MUT)
    yq = y3 - 5 - len(L) * 4.0 - 6
    ax.text(262, yq, '3. CẦN XÁC NHẬN / TO BE CONFIRMED', fontsize=6.4, fontweight='bold', color=RED)
    Qs = ['• Công suất và vị trí đầu chờ là SƠ BỘ theo thiết bị phổ thông — chốt theo model thiết bị được chọn.', '  Loads and rough-in positions are PRELIMINARY for generic appliances — fix against the selected models.',
          '• Điểm đấu nối cấp thoát nước và tường hiện trạng sau bar: kiểm tra khi khảo sát.', '  Water / drain connection points and the existing wall behind the bar: check at the site survey.',
          '• Thiết bị bar, ghế bar, đèn trống: chưa quyết định ai cấp — báo giá tách riêng.', '  Bar equipment, stools and pendants: supply not decided — price separately.',
          '• Lối vào nhân viên phía nam rộng 740 (hẹp) — CĐT đã chấp nhận.', '  South staff entry is 740 clear (narrow) — accepted by the owner.']
    for i, t in enumerate(Qs): ax.text(262, yq - 5 - i * 4.0, t, fontsize=4.7, va='top', color=INK if i % 2 == 0 else MUT)
    pdf.savefig(fig); plt.close(fig)
print('ok')
