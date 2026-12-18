#!/usr/bin/python3
# NFC-Panel Power Switch - KiCad 7 board generator (placement + manual routing + zones)
import pcbnew, sys, json

FP = "/usr/share/kicad/footprints/"
OX, OY = 100.0, 100.0
W, H = 38.0, 17.0
F, B = pcbnew.F_Cu, pcbnew.B_Cu

def P(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(OX + x), pcbnew.FromMM(OY + y))

board = pcbnew.BOARD()
ds = board.GetDesignSettings()
ds.SetCopperLayerCount(2)
ds.m_TrackMinWidth = pcbnew.FromMM(0.2)
ds.m_MinClearance = pcbnew.FromMM(0.15)
ds.m_ViasMinSize = pcbnew.FromMM(0.6)
ds.m_MinThroughDrill = pcbnew.FromMM(0.3)
ds.m_CopperEdgeClearance = pcbnew.FromMM(0.3)
nc = ds.m_NetSettings.m_DefaultNetClass
nc.SetTrackWidth(pcbnew.FromMM(0.25)); nc.SetClearance(pcbnew.FromMM(0.15))
nc.SetViaDiameter(pcbnew.FromMM(0.6)); nc.SetViaDrill(pcbnew.FromMM(0.3))

nets = {}
def net(name):
    if name not in nets:
        n = pcbnew.NETINFO_ITEM(board, name); board.Add(n); nets[name] = n
    return nets[name]

parts = {}
def place(ref, lib, name, x, y, rot, value, lcsc, pads, desc=""):
    fp = pcbnew.FootprintLoad(FP + lib + ".pretty", name)
    fp.SetReference(ref); fp.SetValue(value)
    fp.SetPosition(P(x, y)); fp.SetOrientationDegrees(rot)
    fp.Reference().SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.6), pcbnew.FromMM(0.6)))
    fp.Reference().SetTextThickness(pcbnew.FromMM(0.1))
    fp.Reference().SetVisible(False)
    fp.Value().SetVisible(False)
    board.Add(fp)
    for p in fp.Pads():
        if p.GetNumber() in pads:
            p.SetNet(net(pads[p.GetNumber()]))
    parts[ref] = dict(value=value, lcsc=lcsc, footprint=name, desc=desc)
    return fp

# ---------------- connectors ----------------
place("J1", "Connector_PinHeader_2.54mm", "PinHeader_1x03_P2.54mm_Horizontal",
      3.0, 10.08, 180, "Stiftleiste 1x3 abgew.", "C492411", {"1": "SIG", "2": "VIN", "3": "GND"}, "Eingang S/+/-")
place("J2", "Connector_PinHeader_2.54mm", "PinHeader_1x03_P2.54mm_Horizontal",
      35.0, 5.0, 0, "Stiftleiste 1x3 abgew.", "C492411", {"1": "GND", "2": "VOUT", "3": "SIG"}, "Ausgang -/+/S")
place("J3", "Connector_JST", "JST_SH_SM03B-SRSS-TB_1x03-1MP_P1.00mm_Horizontal",
      20.0, 13.7, 0, "SM03B-SRSS-TB", "C160403", {"1": "EN", "2": "GND", "3": "VPROT", "MP": "GND"}, "Panel ge/sw/rt")

# ---------------- power path ----------------
place("Q1", "Package_SO", "Vishay_PowerPAK_1212-8_Single", 11.0, 7.54, 180,
      "AON7400A", "C85734", {"1": "SRC", "2": "SRC", "3": "SRC", "4": "GATE", "5": "VIN"}, "N-MOSFET 30V")
place("Q2", "Package_SO", "Vishay_PowerPAK_1212-8_Single", 17.6, 7.54, 0,
      "AON7400A", "C85734", {"1": "SRC", "2": "SRC", "3": "SRC", "4": "GATE", "5": "VOUT"}, "N-MOSFET 30V")
place("U1", "Package_TO_SOT_SMD", "TSOT-23-8", 14.3, 2.9, 180, "LM74502DDFR", "C3236215",
      {"1": "EN", "2": "GND", "4": "VCAP", "5": "VIN", "6": "GATE", "7": "OV", "8": "SRC"}, "Schalter-Controller")
place("C3", "Capacitor_SMD", "C_0603_1608Metric", 14.3, 0.85, 0, "220nF", "C21120", {"1": "VIN", "2": "VCAP"}, "VCAP")
place("C2", "Capacitor_SMD", "C_0603_1608Metric", 7.4, 2.0, 180, "100nF", "C14663", {"1": "VIN", "2": "GND"})
place("C1", "Capacitor_SMD", "C_0805_2012Metric", 7.4, 4.6, 180, "10uF 25V", "C15850", {"1": "VIN", "2": "GND"})
place("R3", "Resistor_SMD", "R_0603_1608Metric", 10.8, 1.95, 0, "330k", "C23137", {"1": "VIN", "2": "OV"}, "OV-Teiler oben")
place("R4", "Resistor_SMD", "R_0603_1608Metric", 10.8, 3.6, 180, "47k", "C25819", {"1": "OV", "2": "GND"}, "OV-Teiler unten")

# ---------------- output side ----------------
place("C4", "Capacitor_SMD", "C_0805_2012Metric", 25.0, 4.4, 90, "10uF 25V", "C15850", {"1": "VOUT", "2": "GND"})
place("R5", "Resistor_SMD", "R_0603_1608Metric", 28.6, 4.95, 90, "3.3k", "C22978", {"1": "VOUT", "2": "LEDA"}, "LED-Vorwiderstand")
place("LED1", "LED_SMD", "LED_0603_1608Metric", 28.6, 1.85, 270, "KT-0603G gruen", "C12624", {"1": "GND", "2": "LEDA"})

# ---------------- panel supply / pull-up ----------------
place("D1", "Diode_SMD", "D_SOD-123", 7.0, 13.0, 180, "B5819W", "C8598", {"1": "VPROT", "2": "VIN"}, "Verpolschutz Panel")
place("U2", "Package_TO_SOT_SMD", "SOT-89-3", 13.8, 13.8, 0, "HT7533-1", "C14289", {"1": "GND", "2": "VPROT", "3": "3V3"}, "3,3V LDO")
place("C5", "Capacitor_SMD", "C_0603_1608Metric", 16.6, 12.1, 90, "1uF", "C15849", {"1": "VPROT", "2": "GND"})
place("C6", "Capacitor_SMD", "C_0603_1608Metric", 9.0, 15.6, 0, "1uF", "C15849", {"1": "GND", "2": "3V3"})
place("R1", "Resistor_SMD", "R_0603_1608Metric", 24.0, 12.6, 90, "100k", "C25803", {"1": "3V3", "2": "EN"}, "Pull-up SW")
place("C7", "Capacitor_SMD", "C_0603_1608Metric", 25.6, 12.6, 90, "1nF", "C21122", {"1": "GND", "2": "EN"}, "Entstoerung SW")

# ---------------- outline ----------------
r = pcbnew.PCB_SHAPE(board); r.SetShape(pcbnew.SHAPE_T_RECT)
r.SetStart(P(0, 0)); r.SetEnd(P(W, H)); r.SetLayer(pcbnew.Edge_Cuts); r.SetWidth(pcbnew.FromMM(0.1))
board.Add(r)

# ---------------- routing helpers ----------------
def T(pts, w, n, layer=F):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        t = pcbnew.PCB_TRACK(board)
        t.SetStart(P(x1, y1)); t.SetEnd(P(x2, y2))
        t.SetWidth(pcbnew.FromMM(w)); t.SetLayer(layer); t.SetNet(net(n))
        board.Add(t)

def V(x, y, n):
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(P(x, y)); v.SetWidth(pcbnew.FromMM(0.6)); v.SetDrill(pcbnew.FromMM(0.3))
    v.SetLayerPair(F, B); v.SetNet(net(n)); board.Add(v)

# --- power strip (top) ---
T([(3.0, 7.54), (10.0, 7.54)], 2.0, "VIN")
T([(18.6, 7.54), (35.0, 7.54)], 2.0, "VOUT")
T([(12.435, 7.54), (16.165, 7.54)], 0.9, "SRC")
T([(12.435, 8.53), (12.435, 7.6)], 0.4, "SRC")
T([(16.165, 6.55), (16.165, 7.5)], 0.4, "SRC")
T([(3.0, 10.08), (35.0, 10.08)], 0.4, "SIG")

# --- VIN distribution (top) ---
T([(13.4, 1.925), (13.4, 0.85)], 0.3, "VIN")              # U1.VS -> C3
T([(13.525, 0.85), (8.6, 0.85), (8.6, 7.0)], 0.4, "VIN")  # -> C2/C1/R3 -> strip
T([(10.025, 1.95), (10.025, 0.85)], 0.3, "VIN")           # R3
T([(8.175, 2.0), (8.6, 2.0)], 0.3, "VIN")                 # C2
# --- VCAP ---
T([(15.2, 1.925), (15.2, 0.85)], 0.3, "VCAP")
# --- OV ---
T([(13.162, 3.225), (11.575, 3.225)], 0.25, "OV")
T([(11.575, 1.95), (11.575, 3.6)], 0.25, "OV")
# --- GND near input ---
T([(6.625, 2.0), (6.45, 4.6)], 0.4, "GND")
T([(6.45, 4.6), (3.0, 5.0)], 0.5, "GND")
T([(10.025, 3.6), (10.025, 4.6)], 0.3, "GND"); V(10.025, 4.6, "GND")
T([(15.438, 3.225), (16.6, 3.225)], 0.3, "GND"); V(16.6, 3.225, "GND")
# --- SRC from controller ---
T([(13.162, 3.875), (13.4, 4.25), (13.4, 7.2)], 0.3, "SRC")
# --- GATE ---
T([(13.162, 2.575), (14.3, 2.575), (14.3, 4.7)], 0.25, "GATE"); V(14.3, 4.7, "GATE")
T([(14.3, 4.7), (11.8, 5.75)], 0.25, "GATE", B); V(11.8, 5.75, "GATE")
T([(11.8, 5.75), (12.435, 6.55)], 0.25, "GATE")
T([(14.3, 4.7), (15.2, 9.2)], 0.25, "GATE", B); V(15.2, 9.2, "GATE")
T([(15.2, 9.2), (16.165, 8.53)], 0.25, "GATE")
# --- EN (top -> bottom -> J3) ---
T([(15.438, 3.875), (16.8, 4.5)], 0.25, "EN"); V(16.8, 4.5, "EN")
T([(16.8, 4.5), (22.6, 10.5), (24.8, 12.5), (24.8, 14.3)], 0.25, "EN", B); V(24.8, 14.3, "EN")
T([(19.0, 11.7), (19.0, 10.6), (23.4, 10.6), (24.0, 11.2), (24.0, 11.825)], 0.2, "EN")
T([(24.0, 11.825), (25.6, 11.825)], 0.25, "EN")
T([(24.8, 11.825), (24.8, 14.3)], 0.2, "EN")
# --- output side ---
T([(25.0, 5.35), (25.0, 6.8)], 0.5, "VOUT")
T([(28.6, 5.725), (28.6, 6.8)], 0.3, "VOUT")
T([(28.6, 4.175), (28.6, 2.637)], 0.25, "LEDA")
T([(25.0, 3.45), (25.0, 2.3)], 0.4, "GND"); V(25.0, 2.3, "GND")
T([(28.6, 1.063), (29.9, 1.05)], 0.3, "GND"); V(29.9, 1.05, "GND")
# --- panel supply ---
V(5.35, 7.9, "VIN"); T([(5.35, 7.9), (5.35, 11.6)], 0.4, "VIN", B); V(5.35, 11.6, "VIN")
T([(5.35, 11.6), (5.35, 13.0)], 0.4, "VIN")
T([(8.65, 13.0), (10.0, 13.8), (11.937, 13.8)], 0.4, "VPROT")
T([(15.4, 13.8), (16.6, 13.8), (17.8, 13.3)], 0.3, "VPROT"); V(17.8, 13.3, "VPROT")
T([(17.8, 13.3), (18.5, 14.0), (21.6, 14.0), (21.9, 13.4)], 0.3, "VPROT", B); V(21.9, 13.4, "VPROT")
T([(21.9, 13.4), (21.0, 12.6), (21.0, 11.7)], 0.3, "VPROT")
T([(16.6, 13.8), (16.6, 12.875)], 0.3, "VPROT")
T([(16.6, 11.325), (15.5, 11.6)], 0.3, "GND"); V(15.5, 11.6, "GND")
T([(11.85, 12.3), (10.6, 11.6)], 0.3, "GND"); V(10.6, 11.6, "GND")
T([(20.0, 11.7), (20.0, 13.1)], 0.3, "GND"); V(20.0, 13.1, "GND")
T([(8.225, 15.6), (7.3, 15.6)], 0.3, "GND"); V(7.3, 15.6, "GND")
T([(11.85, 15.3), (12.8, 15.8), (13.4, 15.8)], 0.3, "3V3"); V(13.4, 15.8, "3V3")
T([(9.775, 15.6), (11.0, 15.6), (11.85, 15.3)], 0.3, "3V3")
T([(13.4, 15.8), (14.6, 14.6), (24.0, 14.6)], 0.3, "3V3", B); V(24.0, 14.6, "3V3")
T([(24.0, 14.6), (24.0, 13.375)], 0.3, "3V3")
T([(25.6, 13.375), (25.6, 14.4)], 0.3, "GND"); V(25.6, 14.4, "GND")

# ---------------- zones ----------------
def zone(n, layer, pts, prio, solid=True):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer); z.SetNet(net(n)); z.SetAssignedPriority(prio)
    ol = z.Outline(); ol.NewOutline()
    for x, y in pts: ol.Append(pcbnew.FromMM(OX + x), pcbnew.FromMM(OY + y))
    z.SetLocalClearance(pcbnew.FromMM(0.25))
    z.SetMinThickness(pcbnew.FromMM(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if solid else pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(pcbnew.FromMM(0.3)); z.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.5))
    board.Add(z); return z

e = 0.35
full = [(e, e), (W - e, e), (W - e, H - e), (e, H - e)]
zone("GND", B, full, 0, solid=False)
zone("GND", F, full, 0, solid=False)
zone("VIN", F, [(1.6, 6.35), (11.35, 6.35), (11.35, 8.75), (1.6, 8.75)], 2)
zone("SRC", F, [(11.9, 6.3), (16.7, 6.3), (16.7, 8.8), (11.9, 8.8)], 3)
zone("VOUT", F, [(17.25, 6.35), (36.4, 6.35), (36.4, 8.75), (17.25, 8.75)], 2)

# ---------------- silkscreen ----------------
def txt(s, x, y, size=0.8, rot=0, layer=pcbnew.F_SilkS):
    t = pcbnew.PCB_TEXT(board); t.SetText(s); t.SetPosition(P(x, y))
    t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(size), pcbnew.FromMM(size)))
    t.SetTextThickness(pcbnew.FromMM(size * 0.15)); t.SetLayer(layer)
    t.SetTextAngleDegrees(rot); board.Add(t)

for xx in (5.3, 32.7):
    txt("-", xx, 5.0, 1.0); txt("+", xx, 7.54, 1.0); txt("S", xx, 10.08, 1.0)
txt("IN", 2.4, 15.6, 1.0); txt("OUT", 34.4, 15.6, 1.0)
mb = pcbnew.B_SilkS
txt("NFC-SW v1.1  5-8.4V", 19.0, 2.2, 1.0, layer=mb)
txt("Panel: +=rot  GND=schwarz  SW=gelb", 19.0, 4.2, 0.8, layer=mb)
txt("IN", 3.6, 15.6, 1.0, layer=mb); txt("OUT", 34.4, 15.6, 1.0, layer=mb)
for t in board.GetDrawings():
    if isinstance(t, pcbnew.PCB_TEXT) and t.GetLayer() == mb:
        t.SetMirrored(True)
#filler = pcbnew.ZONE_FILLER(board)
#filler.Fill(board.Zones())
pcbnew.SaveBoard(sys.argv[1], board)
json.dump(parts, open(sys.argv[1] + ".parts.json", "w"), indent=1)
print("ok")
