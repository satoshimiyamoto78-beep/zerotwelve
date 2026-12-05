from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
N='NT'; O='CĐT'; Q='?'
# (item VI / EN, spec VI, spec EN, L, D, H, unit, qty, supply, sheet)
Z = [
('I', 'KHU BAR & TRẠM PHỤC VỤ / BAR & WAITER STATION', [
 ('Quầy bar trước\nFront bar counter', 'Khung thép hộp 40×40 + tấm Cemboard 12; thùng dưới quầy ván plywood chống nước (không dùng MDF cạnh chậu rửa) phủ laminate. Mặt khách +1.050 rộng 460: gỗ sồi dày 40 nhuộm màu óc chó, PU mờ. Mặt làm việc +0.900 rộng 360: inox 304 dày 1,0. Mặt trước ốp gạch thẻ vàng 230×65 mạch 10 + gạch men đầu lam / ngọc (đồng bộ tường bar). Chân đế đen lùi 100. Thanh gác chân ống đồng Ø48 cao +220.', 'Steel frame 40×40 + 12 cement board; under-counter carcass in waterproof plywood (no MDF next to sinks), laminate. Guest top +1.050, 460 wide: oak 40 stained walnut, matt PU. Work shelf +0.900, 360 wide: st. steel 304, 1.0 mm. Front: buff brick slips 230×65, 10 mm joints + glazed headers (same as the bar wall). Black recessed plinth 100. Brass footrail Ø48 at +220.', 6200, 800, 1050, 'md', 6.2, N, 'DV-03, CT-06'),
 ('Quầy sau\nBack counter', 'Thùng tủ plywood chống nước phủ laminate vân sồi nhuộm óc chó; mặt đá thạch anh / inox +0.900 sâu 550; chừa khoang cho 4 tủ mát 600 + máy làm đá 600; 1 tủ gỗ 3 cánh.', 'Waterproof plywood carcass, oak-look laminate; quartz or st. steel top +0.900, 550 deep; bays for 4 under-counter fridges 600 + ice maker 600; one 3-door cabinet.', 4800, 550, 900, 'md', 4.8, N, 'DV-02, CT-06'),
 ('Tường bar ốp gạch\nBar back wall cladding', 'Khung thép hộp 50×50 @400 + Cemboard 12 + gạch thẻ vàng 230×65×20 mạch 10, điểm gạch men đầu lam / ngọc xếp lưới thoi. Phào gỗ sồi + nẹp đồng ở +3.35.', 'Steel studs 50×50 @400 + 12 cement board + buff brick slips 230×65×20, 10 mm joints, glazed headers in a diamond grid. Oak cornice + brass strip at +3.35.', 5700, None, 3550, 'm²', 20.2, N, 'DV-02, GC-01 (T1)'),
 ('Kệ gỗ tường bar\nWall shelves', 'Gỗ sồi dày 40 sâu 285 nhuộm óc chó, ke đồng, lan can đồng mảnh, LED dây 2700K dưới kệ. 3 tầng (+1.50 / +1.90 / +2.30) × 3 đoạn 1.520. Tải 25 kg/m.', 'Oak 40 thick, 285 deep, stained walnut, brass brackets and gallery rail, LED strip 2700K under each shelf. 3 tiers × 3 bays of 1.52 m. Load 25 kg/m.', 1520, 285, 40, 'md', 13.7, N, 'DV-02'),
 ('Ghế bar\nBar stool', 'Gỗ sồi / tần bì nhuộm màu óc chó, mặt ngồi +750, gác chân bọc đồng +300.', 'Oak or ash stained walnut, seat +750, brass-capped footrest +300.', 428, 448, 1021, 'cái', 10, Q, 'NT-02'),
 ('Đèn trống kết hạt bar\nBeaded drum pendant', 'Ø450, E27 LED 12 W 2700K, đáy đèn +1.90, treo từ trần ô hộp.', 'Ø450, E27 LED 12 W 2700K, underside at +1.90, hung from the coffered ceiling.', None, None, None, 'bộ', 4, Q, 'ME-01'),
 ('Đầu chờ cấp thoát nước & điện cho thiết bị bar\nWater / drain / power rough-ins', 'Cấp nước lạnh Ø21 + thoát Ø60: máy làm đá, máy pha cà phê, chậu rửa đôi + chậu rửa tay quầy trước. Ổ cắm IP44 cao +1.050 cho từng thiết bị; mạch riêng cho máy pha cà phê 3,5 kW. RCBO 30 mA.', 'Cold water Ø21 + drain Ø60 to: ice maker, espresso machine, double sink + hand sink in the front counter. IP44 socket at +1.050 for every appliance; dedicated circuit for the 3.5 kW espresso machine. RCBO 30 mA.', None, None, None, 'điểm', 16, N, 'ME-02'),
 ('Thiết bị bar\nBar equipment', 'Máy pha cà phê 2 group, 2 máy xay cà phê, 2 máy xay sinh tố, máy làm đá, 6 tủ mát dưới quầy, tủ mát đứng 860×2.050, máy rửa ly, chậu rửa inox. Bên cấp CHƯA QUYẾT ĐỊNH — báo giá tách riêng (tuỳ chọn).', 'Espresso machine 2-group, 2 grinders, 2 blenders, ice maker, 6 under-counter fridges, tall cooler 860×2,050, glass washer, st. steel sinks. Supply NOT DECIDED — price as a separate optional line.', None, None, None, 'bộ', 1, Q, 'DV-02, DV-03'),
 ('Quầy trạm phục vụ\nWaiter-station counter', 'Thùng & khung gỗ sồi nhuộm óc chó, phía nhân viên 4 cánh tủ bản lề giảm chấn. Mặt trước nan gỗ sồi / terracotta rãnh. Mặt đá thạch anh trắng dày 40, khoét lỗ luồn dây POS.', 'Oak carcass stained walnut, 4 soft-close doors on the staff side. Front: oak slats / fluted terracotta. White quartz top 40 mm with cable grommets for POS.', 2800, 600, 940, 'md', 2.8, N, 'DV-03'),
 ('Tủ cao sát tường sau trạm\nTall wall cabinets', '3 TỦ RỜI, mỗi tủ 1.330 × 520 × 2.150 (tổng dài 3.990). Hai tầng, cánh lưới gỗ chạm, kệ hở giữa. Cánh gỗ sồi nhuộm óc chó, thùng plywood / MDF chống ẩm phủ veneer sồi.', '3 SEPARATE cabinets, each 1,330 × 520 × 2,150 (3,990 total). Two tiers, carved lattice doors, open shelf between. Oak doors stained walnut, veneered carcass.', 1330, 520, 2150, 'cái', 3, N, 'NT-03'),
 ('Vách lưới che trạm phía sảnh\nScreen in front of the station', 'Dài 2.460 × cao 1.680. Khung gỗ sồi nhuộm óc chó + lưới hoa văn sao cắt CNC (ván sồi / MDF chống ẩm 18 phủ veneer). Không dùng lưới kim loại.', '2,460 long × 1,680 high. Oak frame stained walnut + CNC-cut star lattice (oak or veneered moisture-resistant MDF 18). No metal mesh.', 2460, 60, 1680, 'md', 2.46, N, 'DV-03'),
 ('Phụ kiện mặt quầy\nCounter accessories', 'Ống đựng dao nĩa đồng thau Ø110 × C160.', 'Brass cutlery holders Ø110 × 160.', None, None, None, 'bộ', 3, Q, 'DV-03'),
]),
('II', 'SẢNH CHÍNH / MAIN HALL', [
 ('Sàn sảnh F1\nHall floor F1', 'THAY ĐỔI VẬT LIỆU: gạch porcelain vân đá marble trắng 600×600 mặt mờ chống trơn R10 (thay đá marble), lát chéo 45°, viền gạch men xanh cobalt rộng 90. Keo C2TE, vữa lót 40, chống thấm PU, ron epoxy 2 mm.', 'MATERIAL CHANGE: white marble-look porcelain 600×600, matt, slip rating R10 (instead of natural marble), laid at 45°, with a 90 mm cobalt-blue glazed border. C2TE adhesive, 40 screed, PU membrane, 2 mm epoxy grout.', None, None, None, 'm²', 267.5, N, 'KT-04, GC-01 (F1)'),
 ('Trần ô hộp gỗ\nCoffered ceiling', 'Lưới dầm gỗ 70×140 mô-đun ≈1.200 — gỗ sồi nhuộm óc chó (hoặc thông ghép nhuộm cùng màu cho phần dầm trần); đáy ô: MDF chống cháy 9 + thảm / nan gỗ; LED dây 2700K 9,6 W/m hắt trong ô. Treo ty M8 dưới xà gồ.', 'Timber grid 70×140 at ≈1,200 module — oak stained walnut (laminated pine stained the same colour is acceptable for ceiling beams only); panel: FR MDF 9 + carpet / slats; LED strip 2700K 9.6 W/m in each coffer. Hung on M8 rods.', None, None, None, 'm²', 276.1, N, 'KT-05, CT-04, GC-01 (M1)'),
 ('LED dây trần\nCeiling LED strip', '2700K, 9,6 W/m, 24 V, IP20, nguồn + dimmer.', '2700K, 9.6 W/m, 24 V, IP20, drivers + dimming.', None, None, None, 'm', 767, N, 'KT-05'),
 ('Ghế gỗ chạm\nCarved armchair', 'Gỗ sồi nhuộm óc chó, lưng lưới sao CNC, đệm bọc vải thảm có viền, chân bọc đồng.', 'Oak stained walnut, CNC star-lattice back, carpet-fabric cushion with piping, brass feet.', 584, 555, 991, 'cái', 62, Q, 'NT-01'),
 ('Bàn 4 chỗ\nTable, 4-top', 'Mặt gỗ sồi dày 40 nhuộm óc chó, khung chân có diềm chạm, cao 760.', 'Oak top 40 stained walnut, carved apron, h 760.', 1400, 800, 760, 'cái', 11, Q, 'NT-02'),
 ('Bàn 2 chỗ\nTable, 2-top', 'Cùng mẫu bàn 4 chỗ.', 'Same design as the 4-top.', 700, 800, 760, 'cái', 9, Q, 'NT-02'),
 ('Quầy lễ tân\nHost stand', 'Tủ gỗ sồi nhuộm óc chó, cánh lưới chạm, mặt đá.', 'Oak cabinet stained walnut, lattice doors, stone top.', 610, 550, 1050, 'cái', 1, N, 'NT-02'),
 ('Bồn cây dưới giếng trời\nTree planter under the skylight', 'Bồn tròn Ø1.860 xây gạch ốp men, cao 350, chống thấm + thoát nước đáy; 3 đèn âm đất IP67.', 'Round planter Ø1,860, brick + glazed tile, h 350, waterproofed with a drain; 3 in-ground uplights IP67.', 1860, 1860, 350, 'cái', 1, N, 'KT-03A'),
 ('Hộp ổ cắm sàn\nPop-up floor box', '180×180, 2 ổ 16 A + 2 USB, IP44, đặt đầu bàn; ống luồn âm sàn.', '180×180, 2 × 16 A + 2 USB, IP44, at table ends; conduit in the screed.', None, None, None, 'cái', 24, N, 'ME-02'),
 ('Đèn chùm nhỏ sảnh\nSmall chandelier (hall)', '7 cầu đồng đục lỗ, ~60 W LED 2700K, đáy đèn +2.20.', '7 pierced brass globes, ~60 W LED 2700K, underside +2.20.', None, None, None, 'bộ', 9, Q, 'ME-01'),
]),
('III', 'AIVAN (SÀN NÂNG +0.450) / AIVAN RAISED DECK', [
 ('Kết cấu sàn nâng\nRaised deck structure', 'Khung thép hộp mạ 100×50×2 @400 trên chân 50×50 @800 bắt bu lông nở; 2 lớp Cemboard 20 so le. Cao hoàn thiện +0.450.', 'Galvanised steel frame 100×50×2 @400 on 50×50 legs @800, anchor-bolted; 2 staggered layers of 20 cement board. Finished level +0.450.', 15600, 3300, 450, 'm²', 49.3, N, 'CT-02, GC-01 (F3)'),
 ('Sàn aivan F3\nAivan floor F3', 'Gạch nung 300×150 xếp chong chóng + gạch men 150×150 (có thể dùng gạch bông xi măng có sẵn, phủ chống thấm bề mặt).', 'Terracotta 300×150 pinwheel + 150 glazed inserts (locally stocked cement tiles are acceptable if sealed).', None, None, None, 'm²', 49.3, N, 'KT-04'),
 ('Mặt dựng sàn + bậc cấp\nDeck face + steps', 'Mặt dựng ốp gỗ sồi nhuộm óc chó cao 450; 3 vị trí bậc × 3 bậc, mặt bậc đá / gạch.', 'Deck face clad in oak stained walnut, h 450; 3 flights × 3 risers, stone or tile treads.', None, None, 450, 'md', 16.5, N, 'CT-02'),
 ('Cột Khiva gỗ + đầu vòm\nKhiva timber columns + arches', 'Cột 180×180 gỗ sồi nhuộm óc chó, chân đồng, đầu vòm chạm giữa các cột.', 'Columns 180×180 oak stained walnut, brass base, carved arch heads between columns.', 180, 180, 2780, 'cái', 10, N, 'CT-02, DV-01'),
 ('Lan can gỗ aivan\nAivan balustrade', 'Cao 1.050, gỗ sồi nhuộm óc chó, song tiện.', 'h 1,050, oak stained walnut, turned balusters.', None, None, 1050, 'md', 6.1, N, 'CT-02'),
 ('Vách lưới sao tường aivan\nStar-lattice wall panels', 'Lưới sao CNC dày 30 trên nền MDF chống ẩm sơn than 18, khe LED phía sau; 4 tấm.', 'CNC star lattice 30 on charcoal-painted MR MDF 18 with an LED gap behind; 4 panels.', None, None, 2720, 'm²', 13.3, N, 'DV-01, GC-01 (T2)'),
 ('Thanh treo thảm tường\nWall carpet rails', 'Thanh đồng Ø24 + móc treo cho 4 tấm thảm 1.760 × 2.720. Thảm do CĐT cấp.', 'Brass rail Ø24 + hooks for 4 carpets 1,760 × 2,720. Carpets by the owner.', 1760, None, 2720, 'bộ', 4, N, 'DV-01'),
 ('Trần ô hộp aivan\nAivan coffered ceiling', 'Cao độ đáy +3.240, cùng cấu tạo trần sảnh, sườn chéo.', 'Soffit +3.240, same build-up as the hall ceiling, diagonal ribs.', 13190, 2890, None, 'm²', 38.1, N, 'CT-02'),
 ('Sofa aivan 3 chỗ\nAivan settee, 3-seat', 'Khung gỗ sồi nhuộm óc chó, vòm chạm, đệm mút bọc vải thảm.', 'Oak frame stained walnut, carved arches, upholstered cushions.', 1684, 555, 991, 'cái', 8, Q, 'NT-01'),
 ('Bàn aivan\nAivan table', 'Bàn chân chữ T, mặt gỗ dày 50.', 'Trestle table, 50 top.', 1200, 560, 758, 'cái', 4, Q, 'NT-01'),
 ('Ổ cắm tường + đèn âm sàn + đèn chùm\nSockets, uplights, chandeliers', 'Ổ cắm đôi +0.300 ×4; đèn âm sàn IP67 ×5; đèn chùm nhỏ ×7.', 'Twin sockets at +0.300 ×4; in-ground uplights IP67 ×5; small chandeliers ×7.', None, None, None, 'bộ', 1, N, 'ME-01, ME-02'),
]),
('IV', 'DÃY CABIN VIP (7 CABIN) / VIP BOOTHS', [
 ('Bục cabin +0.150\nBooth podium', 'Khung gỗ 50×100 @400 xử lý mối + plywood chống ẩm 18 + thảm; mặt dựng gỗ sồi nhuộm óc chó + nẹp đồng.', 'Treated timber frame 50×100 @400 + MR plywood 18 + carpet; oak riser stained walnut + brass strip.', 2400, 1950, 150, 'm²', 31.7, N, 'CT-03, GC-01 (F4)'),
 ('Vách ngăn cabin\nBooth partitions', 'Tấm đúc sẵn 1.950 × 2.450: khung 45×70, lõi MDF than 18, lưới sao CNC 40 hai mặt (sồi / MDF phủ veneer nhuộm óc chó).', 'Prefabricated panel 1,950 × 2,450: 45×70 frame, charcoal MDF core 18, CNC star lattice 40 on both faces (oak or veneered MDF, walnut stain).', 1950, 100, 2450, 'tấm', 8, N, 'CT-03, GC-01 (T3)'),
 ('Trần lưới cabin\nBooth lattice ceiling', 'Cao độ +2.400, cùng mẫu lưới.', 'At +2.400, same lattice pattern.', 2400, 1950, None, 'm²', 31.7, N, 'CT-03'),
 ('Rèm nhung + thanh đồng\nVelvet curtains + rail', '2 tấm / cabin, vải chống cháy, thanh đồng Ø24, cao 1.900.', '2 per booth, flame-retardant fabric, brass rail Ø24, h 1,900.', None, None, 1900, 'bộ', 7, Q, 'DV-04'),
 ('Sofa cabin 2 chỗ\nBooth settee, 2-seat', 'Cùng mẫu sofa aivan.', 'Same design as the aivan settee.', 1424, 555, 991, 'cái', 14, Q, 'NT-01'),
 ('Bàn cabin\nBooth table', 'Bàn chân chữ T.', 'Trestle table.', 1200, 850, 758, 'cái', 7, Q, 'NT-01'),
 ('Ổ cắm + đèn chùm cabin\nSockets + chandelier per booth', '2 ổ cắm đôi +0.600 và 1 đèn chùm nhỏ mỗi cabin.', '2 twin sockets at +0.600 and 1 small chandelier per booth.', None, None, None, 'cabin', 7, N, 'ME-01, ME-02'),
]),
('V', 'HÀNH LANG VÒM & CỔNG VÀO / ARCADE CORRIDOR & ENTRANCE PORTAL', [
 ('Sàn hành lang F2\nCorridor floor F2', 'Gạch bông xi măng hoa văn sao 8 cánh 200×200 có sẵn tại địa phương (thay zellige), phủ chống thấm bề mặt. Gửi mẫu duyệt trước khi đặt.', 'Locally stocked cement tiles 200×200 with an 8-point star pattern (instead of zellige), surface-sealed. Sample to be approved before ordering.', None, None, None, 'm²', 15.8, N, 'KT-04, CT-07'),
 ('Vòm gỗ hành lang\nCorridor timber arches', '4 vòm nhọn tiết diện 160×140, thông thuỷ 2.000, đỉnh +2.95; gỗ sồi nhuộm óc chó ghép, liên kết ke inox ẩn.', '4 pointed arches 160×140, clear width 2,000, apex +2.95; glued oak stained walnut, concealed st. steel brackets.', 2320, 160, 2950, 'cái', 4, N, 'CT-07'),
 ('Vách lưới sao hành lang\nCorridor lattice screens', '2 bên × 3 ô, cùng mẫu lưới CNC; LED chân vách IP65.', '2 sides × 3 bays, same CNC lattice; IP65 LED at the base.', None, None, None, 'm²', 10.1, N, 'CT-07'),
 ('Cổng vào — 2 trụ\nEntrance portal — 2 pylons', 'Trụ 700×1.200: khung phụ thép 50×50 quanh cột thép + Cemboard / gạch block; ốp gạch men 150×150 ba màu, viền cobalt; chân đá cao 550.', 'Pylons 700×1,200: 50×50 steel sub-frame around the steel column + cement board or block; 150×150 glazed tiles in three colours with a cobalt border; stone plinth h 550.', 700, 1200, 3540, 'm²', 19.2, N, 'CT-12'),
 ('Cổng vào — lanh-tô, vòm, mũ đá\nPortal — lintel, arch panel, coping', 'Lanh-tô ốp gạch thẻ 2 mặt 3.900×840; tấm vòm phẳng dày 60 thông thuỷ 2.500; mũ đá 80; chữ đồng «Samarkand».', 'Lintel with brick slips on both faces 3,900×840; flat pointed-arch panel 60 thick, 2,500 clear; stone coping 80; brass «Samarkand» letters.', 3900, 1280, 840, 'bộ', 1, N, 'CT-12'),
 ('Bậc cấp cổng vào\nEntrance steps', '4 bậc × 2.500, đá chống trơn.', '4 risers × 2,500, anti-slip stone.', 2500, None, None, 'md', 10, N, 'CT-12'),
]),
('VI', 'MÁI VÒM / DOME', [
 ('Dầm vòng + 4 cột đỡ\nRing girder + 4 columns', 'Thép hộp 200×100 uốn vòng, 4 cột SHS 150 bọc gỗ. SƠ BỘ — kỹ sư kết cấu tính.', 'Rolled steel box 200×100, 4 SHS 150 columns clad in timber. PRELIMINARY — structural engineer to design.', None, None, None, 'md', 20.3, N, 'KT-06, CT-05'),
 ('Vỏ mái vòm\nDome shell', 'Ø≈5.070, đỉnh +5.94. Vỏ GRC / composite trên sườn thép, mặt ngoài ốp gạch men lam ngọc hoặc sơn men, chống thấm; mặt trong thạch cao vẽ hoa văn.', 'Ø≈5,070, apex +5.94. GRC or composite shell on steel ribs, outside turquoise glazed tile or glaze-effect coating, waterproofed; inside plaster with painted pattern.', 5070, 5070, None, 'cái', 1, N, 'CT-05'),
 ('Đèn chùm thác mái vòm\nDome cascade chandelier', '61 cầu đồng đục lỗ, ~600 W LED, ≈180 kg — cần móc treo chịu lực tại đỉnh vòm.', '61 pierced brass globes, ~600 W LED, ≈180 kg — needs a rated hanging point at the apex.', None, None, None, 'bộ', 1, Q, 'CT-05, ME-01'),
]),
('VII', 'KHU MANGAL (BẾP NƯỚNG THAN) / MANGAL — CHARCOAL GRILL', [
 ('Xem bản đặc tả riêng\nSee the separate specification', 'Toàn bộ hạng mục khu mangal: xem file «Samarkand_Mangal_Spec_R12-v12.1.pdf» (mặt bằng thiết bị, lò, chụp hút, cấp thoát nước, điện, an toàn cháy).', 'All mangal items: see «Samarkand_Mangal_Spec_R12-v12.1.pdf» (equipment plan, hearths, hood, water, power, fire safety).', None, None, None, 'bộ', 1, N, 'MG-01, MG-02'),
]),
('VIII', 'KHU CHỤP ẢNH (MAJLIS) & TƯỜNG RANH NAM / PHOTO ZONE & SOUTH WALL', [
 ('Tường ranh nam\nSouth boundary wall', 'Trát vữa giả đất sét màu be trên tường xây / Cemboard, có hốc vòm nổi.', 'Clay-look beige render on masonry or cement board, with raised arch niches.', 12400, None, 2700, 'm²', 48.3, N, 'DV-05'),
 ('Vòm gỗ khu chụp ảnh\nPhoto arch', 'Thông thuỷ 2.300, cao 2.790, gỗ sồi nhuộm óc chó + góc lưới CNC; chân đế đồng bắt 2 × M10.', 'Clear 2,300, h 2,790, oak stained walnut + CNC lattice spandrels; brass shoes, 2 × M10 each.', None, None, 2790, 'cái', 1, N, 'DV-05'),
 ('Rèm, thảm, sofa, đôn, bàn thấp\nDrape, rug, settee, poufs, low table', 'Rèm nhung sau vòm; thảm 4,3 × 3,8; 1 sofa 3 chỗ; 4 đôn; 4 đệm sàn 800×800; bàn thấp 870×870.', 'Velvet drape behind the arch; rug 4.3 × 3.8; one 3-seat settee; 4 poufs; 4 floor cushions; low table.', None, None, None, 'bộ', 1, Q, 'DV-05'),
]),
('IX', 'KHU TRẺ EM / KIDS ZONE', [
 ('Sàn EPDM F5\nEPDM floor F5', 'Gạch cao su EPDM 500×500×25, 4 màu, dán keo PU.', 'EPDM rubber tiles 500×500×25, 4 colours, PU adhesive.', None, None, None, 'm²', 17.0, N, 'KT-04, GC-01 (F5)'),
 ('Hàng rào gỗ + cửa\nTimber fence + gate', 'Cao 980, gỗ sồi nhuộm óc chó, tấm lưới CNC, cửa tự đóng, bo cạnh R ≥ 10.', 'h 980, oak stained walnut, CNC lattice panels, self-closing gate, edges rounded R ≥ 10.', 7140, 2520, 980, 'bộ', 1, N, 'DV-07'),
 ('Bảng phấn\nChalkboard', '1.880 × 2.300 gắn tường.', '1,880 × 2,300, wall-mounted.', 1880, None, 2300, 'cái', 1, N, 'DV-07'),
 ('Đồ chơi & nội thất trẻ em\nToys & kids furniture', 'Bàn ghế trẻ em, thang Pikler, lạc đà bập bênh, kệ, khối mút.', 'Kids table and chairs, Pikler climber, rocking camels, shelf, foam blocks.', None, None, None, 'bộ', 1, Q, 'DV-07'),
]),
('X', 'KHU BẮC: LỀU, TAPCHAN, HỒ SAO / NORTH ZONE: TENTS, TAPCHAN, STAR POOL', [
 ('Lều majlis\nMajlis tent', '4 trụ gỗ 60×60 cao 2.250, vì kèo 60×40, đỉnh +2.740; mái + 3 vách bạt canvas kem; nệm majlis chữ U; 2 đèn chùm nhỏ / lều.', '4 timber posts 60×60, h 2,250, rafters 60×40, apex +2.740; cream canvas roof + 3 walls; U-shaped majlis seating; 2 small chandeliers per tent.', 2720, 2820, 2740, 'bộ', 2, Q, 'NT-03, DV-06'),
 ('Tapchan\nTapchan daybed', 'Sàn gỗ trên khung 100×50, lan can 3 phía, gỗ sồi nhuộm óc chó; nệm + gối + bàn thấp 1.000×660.', 'Timber platform on a 100×50 frame, rails on 3 sides, oak stained walnut; mats, bolsters, low table.', 2000, 2200, 1090, 'bộ', 1, Q, 'NT-03'),
 ('Hồ sao 8 cánh\n8-point star pool', 'Lọt lòng ≈1.400, thành xây ốp gạch men lam cao 430, đáy chống thấm, bơm tuần hoàn 60 W IP68, cấp bù + xả đáy.', '≈1,400 across, brick wall with blue glazed tile h 430, waterproofed basin, 60 W IP68 pump, top-up and drain.', 1440, 1440, 430, 'cái', 1, N, 'DV-06'),
 ('Đèn trống đồng Ø900\nPierced brass drum Ø900', 'Treo trần khu bắc.', 'Ceiling-hung, north zone.', None, None, None, 'bộ', 1, Q, 'ME-01'),
]),
('XI', 'MẶT TIỀN PHỐ / STREET FRONT', [
 ('Cột phố Samarkand\nSamarkand street column', 'Lõi thép SHS 150 (kết cấu mái) bọc gạch cong + gạch men, Ø330, chân đá bát giác, đầu cột; cao ≈3,27 m.', 'SHS 150 steel core (roof structure) clad in curved brick + glazed tile, Ø330, octagonal stone base, capital; h ≈3.27 m.', 330, 330, 3270, 'cái', 7, N, 'CT-01'),
 ('Diềm mái phố\nStreet eave', 'Gỗ 40×300 nhuộm óc chó (gỗ ngoài trời: sồi / dầu, sơn PU ngoài trời) + 2 hàng gạch men 100 + diềm chạm CNC.', 'Timber 40×300 stained walnut (exterior grade, exterior PU) + 2 rows of 100 glazed tiles + CNC fringe.', None, None, 300, 'md', 33.2, N, 'CT-08'),
 ('Hộp gỗ bọc đầu dầm\nBeam-end casings', 'Hộp gỗ + nắp đồng.', 'Timber box + brass cap.', None, None, None, 'cái', 9, N, 'CT-08'),
 ('Ghế xây + bồn cây dọc phố\nMasonry benches + planters', 'Xây gạch trát vôi trắng; ghế 15,4 m có đệm; bồn cây cao 720, chống thấm + thoát nước.', 'Brick with white lime render; 15.4 m of benches with cushions; planters h 720, waterproofed and drained.', None, None, 720, 'm²', 43.9, N, 'KT-07'),
 ('Bảng tên «Samarkand»\nName boards', 'Bảng gỗ + chữ đồng.', 'Timber board + brass letters.', None, None, None, 'bộ', 2, N, 'KT-07'),
 ('Đèn bra cột phố\nColumn sconces', 'Đồng đục lỗ, IP65, tâm +1.95.', 'Pierced brass, IP65, centre +1.95.', None, None, None, 'bộ', 6, Q, 'ME-01'),
 ('Cây trồng\nPlants', 'Ficus 8, cây cắt tỉa 7, cọ 3, ô liu 2, lưỡi hổ 2, chinar 1, chậu hoa 2.', 'Ficus 8, topiary 7, palms 3, olive 2, sansevieria 2, plane tree 1, flower pots 2.', None, None, None, 'cây', 25, Q, 'KT-03'),
]),
('XII', 'KẾT CẤU MÁI & MÁI TÔN / ROOF STRUCTURE & SHEETING', [
 ('Cột thép\nSteel columns', 'SHS 150×150×6, đế 300×300×16, 4 bu lông M16; cao ≈3,24 m. SƠ BỘ.', 'SHS 150×150×6, base plate 300×300×16, 4 M16 anchors; h ≈3.24 m. PRELIMINARY.', None, None, None, 'cái', 9, N, 'KT-06'),
 ('Dầm chính\nMain beams', 'HEB 300 nhịp 10–12,6 m (≈7,8 tấn). SƠ BỘ — kỹ sư kết cấu tính tiết diện, độ võng, liên kết.', 'HEB 300, spans 10–12.6 m (≈7.8 t). PRELIMINARY — engineer to size sections, deflection and connections.', None, None, None, 'md', 67.1, N, 'KT-06'),
 ('Dầm ngắn + xà gồ\nShort beams + purlins', 'I 300×150: 21,2 m; xà gồ C200×80×2,5 @1000: 345,5 m.', 'I 300×150: 21.2 m; purlins C200×80×2.5 @1000: 345.5 m.', None, None, None, 'md', 366.7, N, 'KT-06'),
 ('Liên kết vào toà nhà\nFixings to the building', 'Bản mã / móc treo, khoan cấy hoá chất M12.', 'Plates / hangers, M12 chemical anchors.', None, None, None, 'cái', 28, N, 'KT-06'),
 ('Mái tôn + máng xối\nRoof sheeting + gutter', 'Tôn Klip-Lok 0,48 dốc 3,5 % ra phố, bông khoáng 50; máng xối + ống thoát dọc mép phố 33,2 m; giếng trời kính 3,0 × 3,0.', 'Klip-Lok 0.48 at 3.5 % to the street, 50 mineral wool; gutter + downpipes along the street edge 33.2 m; glazed skylight 3.0 × 3.0.', None, None, None, 'm²', 379.4, N, 'KT-06, GC-01 (M2)'),
]),
('XIII', 'ĐIỆN CHUNG / ELECTRICAL — GENERAL', [
 ('Tủ điện phụ + điều khiển\nSub-panel + scene control', 'RCBO 30 mA từng mạch; 4 kịch bản chiếu sáng (DALI / 0–10 V). Nhà thầu M&E tính tiết diện dây và tuyến.', 'RCBO 30 mA per circuit; 4 lighting scenes (DALI / 0–10 V). Cable sizing and routes by the M&E contractor.', None, None, None, 'bộ', 1, N, 'ME-01, ME-02, BV-02'),
 ('Đi dây + lắp đặt toàn bộ đèn\nWiring + installation of all luminaires', 'Lắp đặt 34 đèn chùm nhỏ, 1 đèn chùm vòm, 5 đèn trống, 11 đèn bra, 8 đèn âm sàn (kể cả đèn do CĐT cấp).', 'Install 34 small chandeliers, 1 dome chandelier, 5 drums, 11 sconces, 8 uplights (including owner-supplied fittings).', None, None, None, 'bộ', 1, N, 'ME-01'),
]),
]
wb = Workbook(); ws = wb.active; ws.title = 'Phạm vi - Scope'
A = 'Arial'; thin = Side(style='thin', color='999999'); B = Border(left=thin, right=thin, top=thin, bottom=thin)
ws['A1'] = 'SAMARKAND — PHẠM VI CÔNG VIỆC & QUY CÁCH THEO KHU VỰC / SCOPE OF WORKS & SPECIFICATION BY ZONE'; ws['A1'].font = Font(name=A, size=14, bold=True)
notes = ['Theo bộ bản vẽ Samarkand_KT_R12-v12.1.pdf (42 tờ). Cột «Bản vẽ» chỉ tờ tham chiếu. / Based on the 42-sheet drawing set; the «Sheet» column gives the reference sheet.',
 'VẬT LIỆU ĐÃ THỐNG NHẤT: toàn bộ gỗ nhìn thấy = gỗ SỒI nhuộm màu óc chó, PU mờ (không dùng thông khò lửa cho nội thất). Sàn sảnh = gạch porcelain vân marble. Gạch hoa văn = gạch bông xi măng có sẵn tại địa phương. Gửi mẫu duyệt trước khi đặt hàng.',
 'AGREED MATERIALS: all visible timber = OAK stained walnut colour, matt PU (no burnt pine for furniture). Hall floor = marble-look porcelain. Patterned tiles = locally stocked cement tiles. Samples to be approved before ordering.',
 'Cột «Bên cấp»: NT = nhà thầu cấp & lắp; CĐT = chủ đầu tư cấp; ? = CHƯA QUYẾT ĐỊNH (thiết bị bar / mangal, đồ rời, đèn trang trí, cây) — xin báo giá thành mục tách riêng. / «Supply»: NT = contractor supplies & installs; CĐT = owner supplies; ? = NOT DECIDED YET (bar / mangal equipment, loose furniture, decorative lights, plants) — please price as separate optional lines.',
 'Kích thước mm (D × S × C = dài × sâu × cao). Kết cấu thép là SƠ BỘ. Kích thước phải kiểm tra tại hiện trường sau khảo sát. / Dimensions in mm (L × D × H). Steel is PRELIMINARY. All sizes to be verified on site after the survey.',
 'Ô VÀNG = đơn giá nhà thầu điền; Thành tiền tự tính. / YELLOW = unit price to be filled in by the contractor; amounts calculate.']
for i, t in enumerate(notes): ws.cell(2 + i, 1, t).font = Font(name=A, size=9, italic=(i >= 3), bold=(i in (1, 2)))
H0 = 9
hdr = ['TT\nNo.', 'TÊN HẠNG MỤC\nITEM', 'QUY CÁCH (Tiếng Việt)', 'SPECIFICATION (English)', 'DÀI\nL', 'SÂU\nD', 'CAO\nH', 'ĐVT\nUnit', 'KL\nQty', 'BÊN CẤP\nSupply', 'BẢN VẼ\nSheet', 'ĐƠN GIÁ (VND)\nUnit price', 'THÀNH TIỀN (VND)\nAmount']
for c, t in enumerate(hdr, 1):
    x = ws.cell(H0, c, t); x.font = Font(name=A, size=9, bold=True, color='FFFFFF'); x.fill = PatternFill('solid', fgColor='1F3F8A'); x.alignment = Alignment(wrap_text=True, horizontal='center', vertical='center'); x.border = B
ws.row_dimensions[H0].height = 32
r = H0 + 1; sub = []
for code, name, items in Z:
    ws.cell(r, 1, code); ws.cell(r, 2, name)
    for c in range(1, 14):
        x = ws.cell(r, c); x.font = Font(name=A, size=10, bold=True); x.fill = PatternFill('solid', fgColor='F4B942'); x.border = B
    zr = r; r += 1; first = r
    for i, (it, vi, en, L, D_, Hh, u, q, sup, sh) in enumerate(items, 1):
        vals = [i, it, vi, en, L, D_, Hh, u, q, sup, sh, None, f'=IF(L{r}="","",I{r}*L{r})']
        for c, v in enumerate(vals, 1):
            x = ws.cell(r, c, v); x.font = Font(name=A, size=9, bold=(c == 2), color=('0000FF' if c == 9 else '000000')); x.border = B
            x.alignment = Alignment(wrap_text=True, vertical='top', horizontal=('left' if c in (2, 3, 4, 11) else 'center'))
        ws.cell(r, 12).fill = PatternFill('solid', fgColor='FFFF00'); ws.cell(r, 12).number_format = '#,##0'; ws.cell(r, 13).number_format = '#,##0'
        if sup == Q: ws.cell(r, 10).fill = PatternFill('solid', fgColor='FAD7D7')
        n = max(len(vi) / 62, len(en) / 62, it.count('\n') + 1); ws.row_dimensions[r].height = max(26, 12.5 * (int(n) + 1))
        r += 1
    ws.cell(zr, 13, f'=SUM(M{first}:M{r - 1})').number_format = '#,##0'; sub.append(f'M{zr}')
ws.cell(r + 1, 2, 'TỔNG CỘNG / TOTAL').font = Font(name=A, size=11, bold=True)
x = ws.cell(r + 1, 13, '=' + '+'.join(sub)); x.font = Font(name=A, size=11, bold=True); x.number_format = '#,##0'
for c, w in zip('ABCDEFGHIJKLM', [5, 26, 62, 62, 8, 8, 8, 7, 8, 9, 16, 16, 18]): ws.column_dimensions[c].width = w
ws.freeze_panes = ws.cell(H0 + 1, 3); ws.sheet_view.zoomScale = 90
ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 8; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
wb.save('Samarkand_Scope_by_zone_R12-v12.1.xlsx'); print('rows', sum(len(z[2]) for z in Z))
