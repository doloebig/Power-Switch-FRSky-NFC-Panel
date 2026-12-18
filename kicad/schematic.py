import schemdraw
import schemdraw.elements as elm

BLUE = '#0645ad'
d = schemdraw.Drawing(show=False)
d.config(fontsize=12, unit=2.5)

def net(at, txt, loc='right'):
    d.add(elm.Label().at(at).label(txt, loc=loc, color=BLUE))

def vpart(cls, at, length, text, side='right'):
    e = d.add(cls().at(at).down(length))
    mx, my = at[0], at[1] - length / 2
    dx = 0.9 if side == 'right' else -0.9
    d.add(elm.Label().at((mx + dx, my)).label(text, loc=side, fontsize=11))
    return e

def gnd(at):
    d.add(elm.Ground().at(at))

# ===================== 1) Leistungspfad =====================
d.add(elm.Label().at((-1.0, 3.2)).label('1) Leistungspfad mit Verpolschutz', loc='right', fontsize=14))
d.add(elm.Dot(open=True).at((0, 0)))
d.add(elm.Label().at((0, 0)).label('J1 +\nEingang', loc='left'))
q1 = d.add(elm.NFet().at((7, 0)).anchor('drain').label('Q1\nAON7400A', loc='left', ofst=(-0.2, 0)))
q2 = d.add(elm.NFet().at((11, 0)).anchor('drain').reverse().label('Q2\nAON7400A', loc='right', ofst=(0.2, 0)))
d.add(elm.Line().at((0, 0)).to(q1.drain))
net((1.4, 0.15), 'VIN', 'top')
for x, lab in ((2.5, 'C1\n10µ'), (4.5, 'C2\n100n')):
    d.add(elm.Dot().at((x, 0)))
    vpart(elm.Capacitor, (x, 0), 2.5, lab.replace('\n', ' '), 'right')
    gnd(d.here)
d.add(elm.Line().at(q1.source).to(q2.source))
mid_s = ((q1.source[0] + q2.source[0]) / 2, q1.source[1])
d.add(elm.Dot().at(mid_s)); net(mid_s, 'SRC', 'bottom')
d.add(elm.Line().at(q1.gate).to(q2.gate))
mid_g = ((q1.gate[0] + q2.gate[0]) / 2, q1.gate[1])
d.add(elm.Dot().at(mid_g)); net((mid_g[0], mid_g[1] + 0.1), 'GATE', 'top')
d.add(elm.Line().at(q2.drain).right(13.0))
d.add(elm.Dot(open=True))
d.add(elm.Label().label('J2 +\nAusgang', loc='right'))
net((12.5, 0.15), 'VOUT', 'top')
d.add(elm.Dot().at((15, 0)))
vpart(elm.Capacitor, (15, 0), 2.5, 'C4 10µ'); gnd(d.here)
d.add(elm.Dot().at((18.5, 0)))
vpart(elm.Resistor, (18.5, 0), 2.2, 'R5 3,3k')
vpart(elm.LED, (18.5, -2.2), 2.0, 'LED1 grün'); gnd(d.here)

# Signal & Masse
d.add(elm.Dot(open=True).at((0, -6.5))); d.add(elm.Label().at((0, -6.5)).label('J1 S', loc='left'))
d.add(elm.Line().at((0, -6.5)).right(24.0)); d.add(elm.Dot(open=True))
d.add(elm.Label().label('J2 S', loc='right'))
d.add(elm.Label().at((6, -6.2)).label('Impuls wird direkt durchverbunden', loc='top'))
d.add(elm.Dot(open=True).at((0, -8.2))); d.add(elm.Label().at((0, -8.2)).label('J1 –', loc='left'))
d.add(elm.Line().at((0, -8.2)).right(24.0)); d.add(elm.Dot(open=True))
d.add(elm.Label().label('J2 –', loc='right'))
gnd((12, -8.2))
d.add(elm.Label().at((6, -7.9)).label('Masse durchgehend', loc='top'))

# ===================== 2) Controller =====================
Y = -14
d.add(elm.Label().at((-1.0, Y + 3.5)).label('2) Schalter-Controller', loc='right', fontsize=14))
u1 = d.add(elm.Ic(pins=[
    elm.IcPin(name='VS', pin='5', side='left', slot='1/4'),
    elm.IcPin(name='VCAP', pin='4', side='left', slot='2/4'),
    elm.IcPin(name='OV', pin='7', side='left', slot='3/4'),
    elm.IcPin(name='EN', pin='1', side='left', slot='4/4'),
    elm.IcPin(name='GATE', pin='6', side='right', slot='1/2'),
    elm.IcPin(name='SRC', pin='8', side='right', slot='2/2'),
    elm.IcPin(name='GND', pin='2', side='bottom'),
], size=(3.5, 5), pinspacing=1.2, edgepadW=0.7, label='U1\nLM74502').at((10, Y)).anchor('center'))
d.add(elm.Line().at(u1.GATE).right(1.5)); net(d.here, 'GATE')
d.add(elm.Line().at(u1.SRC).right(1.5)); net(d.here, 'SRC')
d.add(elm.Line().at(u1.GND).down(0.8)); gnd(d.here)
# VS / VCAP with C3
d.add(elm.Line().at(u1.VS).left(3.2)); net(d.here, 'VIN', 'left')
cx = u1.VCAP[0] - 1.8
d.add(elm.Line().at(u1.VCAP).to((cx, u1.VCAP[1])))
d.add(elm.Capacitor().at((cx, u1.VCAP[1])).to((cx, u1.VS[1])).label('C3\n220n', 'left'))
d.add(elm.Dot().at((cx, u1.VS[1])))
# OV divider
ox = u1.OV[0] - 4.5
d.add(elm.Line().at(u1.OV).to((ox, u1.OV[1])))
d.add(elm.Dot().at((ox, u1.OV[1])))
vpart(elm.Resistor, (ox, u1.OV[1] + 2.6), 2.6, 'R3 330k', 'left'); net((ox, u1.OV[1] + 2.6), 'VIN', 'top')
vpart(elm.Resistor, (ox, u1.OV[1]), 2.6, 'R4 47k', 'left'); gnd(d.here)
d.add(elm.Label().at((ox - 0.5, u1.OV[1] - 4.3)).label('Abschaltung bei ca. 10 V', loc='right', fontsize=10))
d.add(elm.Line().at(u1.EN).left(1.5)); net(d.here, 'EN', 'left')

# ===================== 3) Panel-Versorgung + Pull-up =====================
X = 21
d.add(elm.Label().at((X - 2, Y + 3.5)).label('3) Panel-Versorgung und Pull-up an SW', loc='right', fontsize=14))
net((X, Y + 1.5), 'VIN', 'left')
d.add(elm.Diode().at((X, Y + 1.5)).right(2.5).label('D1\nB5819W', 'top'))
vp = d.here
d.add(elm.Dot()); net((vp[0], vp[1] - 0.1), 'VPROT', 'bottom')
d.add(elm.Line().at(vp).up(1.5)); d.add(elm.Line().right(11.5)); d.add(elm.Dot(open=True))
d.add(elm.Label().label('J3 VCC (rot)', loc='right'))
d.add(elm.Line().at(vp).right(1.6)); c5 = d.here
d.add(elm.Dot())
vpart(elm.Capacitor, c5, 2.4, 'C5 1µ', 'left'); gnd(d.here)
u2 = d.add(elm.Ic(pins=[elm.IcPin(name='IN', pin='2', side='left'),
                        elm.IcPin(name='OUT', pin='3', side='right'),
                        elm.IcPin(name='GND', pin='1', side='bottom')],
                  size=(2.6, 1.8), label='').right().at((c5[0] + 1.8, c5[1])).anchor('IN'))
d.add(elm.Line().at(c5).to(u2.IN))
d.add(elm.Label().at((u2.IN[0] + 1.3, u2.IN[1] + 1.6)).label('U2  HT7533-1 (3,3 V)', loc='top'))
d.add(elm.Line().at(u2.GND).down(0.8)); gnd(d.here)
d.add(elm.Line().at(u2.OUT).right(1.0)); v3 = d.here
d.add(elm.Dot()); net((v3[0], v3[1] + 0.1), '3,3 V', 'top')
vpart(elm.Capacitor, v3, 2.4, 'C6 1µ', 'left'); gnd(d.here)
d.add(elm.Line().at(v3).right(2.5)); r1t = d.here
vpart(elm.Resistor, r1t, 2.4, 'R1 100k'); en = d.here
d.add(elm.Dot()); net(en, 'EN', 'left')
vpart(elm.Capacitor, en, 2.0, 'C7 1n'); gnd(d.here)
d.add(elm.Line().at(en).right(3.0)); d.add(elm.Dot(open=True))
d.add(elm.Label().label('J3 SW (gelb)', loc='right'))
d.add(elm.Dot(open=True).at((r1t[0] + 3.0, en[1] - 3.0)))
d.add(elm.Label().at((r1t[0] + 3.0, en[1] - 3.0)).label('J3 GND (schwarz)', loc='right'))
gnd((r1t[0] + 3.0, en[1] - 3.0))
d.add(elm.Label().at((X - 2, Y - 7.5)).label(
    'J3 = JST-SH 1,0 mm zum FrSky Remote NFC Panel (S.Port und AGN nicht belegt)\n'
    'SW = 3,3 V: Ausgang EIN  |  SW = 0 V: Ausgang AUS  |  SW-Kabel ab: Ausgang bleibt EIN',
    loc='right', fontsize=10))

d.save('/home/claude/pcb/NFC-SW_Schaltplan.svg')
print('ok')
