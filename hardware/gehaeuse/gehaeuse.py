# Gehaeuse fuer RC-Sound-SD-ESP32-S3 (Platine Hardware v0.2, 73,94 x 76 mm)
# Parametrisch mit CadQuery. Aufruf: python gehaeuse.py  -> STL/STEP in diesem Ordner
#
# Koordinaten: X = KiCad-x - 108.06, Y = 166 - KiCad-y (Platinen-Ecke links unten = 0/0),
# Z nach oben, Z = 0 = Unterseite Gehaeuseboden.
# Waende (Sicht von oben, KiCad-Ansicht): oben = USB-C + Kopfhoerer, rechts = Port A/B/C + microSD,
# unten = Lautsprecher (CN4) + Versorgung 12 V (CN2, XT30PW), links = geschlossen.
import os
import cadquery as cq

# ---------------- Parameter (alles in mm) ----------------
PCB_W, PCB_H, PCB_T = 73.94, 76.0, 1.6       # Platine aus Edge.Cuts
WAND      = 2.2      # Wandstaerke
BODEN     = 2.0      # Bodenstaerke
DECKEL    = 2.0      # Deckelstaerke
SPALT     = 0.6      # Luft Platine <-> Innenwand (links/oben/unten)
SPALT_R   = 2.0      # rechts mehr Luft: microSD-Modul ragt 1,4 mm ueber die Kante
UNTEN     = 5.0      # Platz unter der Platine (Loetstellen, Schraubenspitzen)
INNEN_H   = 24.0     # Platz ueber der Platine (Elko C1 470 uF 10 x 20 stehend + Luft)
ESP_Z     = 2.5      # Unterkante S3-Zero ueber Platine (direkt auf Stiftleiste geloetet)
ESP_T     = 1.2      # Dicke S3-Zero-Platine
MOD_Z     = 2.5      # Unterkante PCM5102A- und microSD-Modul (Stiftleiste)
TPA_Z     = 3.0      # Unterkante TPA3118-Modul (HW-327)
SCHRAUBE_D = 2.5     # Kernloch fuer M3-Schraube (Platine, 4x durch die TPA-Modul-Loecher)
DECKEL_SCHR_D = 2.2  # Kernloch Deckelschrauben (2,5 x 8 selbstschneidend)
DECKEL_SCHR_K = 2.8  # Durchgangsloch im Deckel
LIPPE     = 3.0      # Hoehe der Zentrierlippe am Deckel
TOL       = 0.25     # Spiel Lippe <-> Innenwand
KLINKE    = True     # Oeffnung fuer die Kopfhoerer-Buchse des PCM5102A-Moduls (zum Testen)

Z_PCB = BODEN + UNTEN            # Unterkante Platine
Z_TOP = Z_PCB + PCB_T            # Oberkante Platine
H_BASE = Z_TOP + INNEN_H         # Hoehe Unterteil (Deckel liegt oben drauf)

def kx(x): return x - 108.06
def ky(y): return 166.0 - y

IX0, IY0 = -SPALT, -SPALT
IX1, IY1 = PCB_W + SPALT_R, PCB_H + SPALT
# Deckelschrauben: diagonal ausserhalb der Platinenecken
SCHR = [(IX0 - 0.2, -2.0), (IX1 + 0.2, -2.0), (IX0 - 0.2, PCB_H + 2.0), (IX1 + 0.2, PCB_H + 2.0)]
BOSS_R = 3.0
OX0, OY0 = min(IX0 - WAND, SCHR[0][0] - BOSS_R), min(IY0 - WAND, SCHR[0][1] - BOSS_R)
OX1, OY1 = max(IX1 + WAND, SCHR[3][0] + BOSS_R), max(IY1 + WAND, SCHR[3][1] + BOSS_R)
ECKE_R = 4.0

def box(x0, y0, z0, x1, y1, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))

def rbox(x0, y0, z0, x1, y1, z1, r):
    return (cq.Workplane("XY").workplane(offset=z0).center((x0 + x1) / 2, (y0 + y1) / 2)
            .rect(x1 - x0, y1 - y0).extrude(z1 - z0).edges("|Z").fillet(r))

def cyl(x, y, z0, z1, r):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0)

# ---------------- Bauteile (KiCad-Koordinaten, aus den Fab-Umrissen) ----------------
ESP = (141.0, 90.0, 159.0, 113.5)     # U1 S3-Zero, USB-C am oberen Ende (y 90)
USB_X = 150.0
USB_Z = ESP_Z + ESP_T + 1.6           # Mitte USB-C ueber Platinen-Oberkante
PCM = (119.08, 90.9, 137.08, 122.0)   # J2 PCM5102A (90 Grad), Buchse oben
KLINKE_X = 130.15                     # Mitte Kopfhoerer-Buchse
KLINKE_Z = MOD_Z + 1.6 + 2.6          # Mitte Buchse ueber Platinen-Oberkante (Annahme)
SD = (163.1, 93.2, 183.4, 110.8)      # J9 microSD-Modul, Karte von rechts
SD_Y = 102.0
TPA_LOECHER = [(113.56, 129.06), (113.56, 158.16), (153.26, 129.06), (153.26, 158.16)]

# ---------------- Oeffnungen in den Waenden ----------------
# (Name, Wand, von, bis (entlang der Wand), z_unten, z_oben ueber Platinen-Oberkante)
def kicad_span_y(a, b): return (ky(b), ky(a))
L = 0.45   # Luft je Seite an den JST-Buchsen (dazwischen bleiben 1,2 mm Steg)
OEFFNUNGEN = [
    ("USB-C ESP",       "O", kx(USB_X - 6.0), kx(USB_X + 6.0), USB_Z - 3.8, USB_Z + 3.8),
    ("CN1 Port A",      "R", *kicad_span_y(114.05 - L, 123.95 + L), -0.2, 6.8),
    ("J5 Port B",       "R", *kicad_span_y(126.05 - L, 135.95 + L), -0.2, 6.8),
    ("J6 Port C",       "R", *kicad_span_y(138.05 - L, 147.95 + L), -0.2, 6.8),
    ("microSD",         "R", *kicad_span_y(SD_Y - 8.0, SD_Y + 8.0), 1.8, 8.6),
    ("CN4 Lautsprecher", "U", kx(158.55 - 0.8), kx(164.45 + 0.8), -0.2, 6.8),
    ("CN2 XT30 12 V",   "U", kx(169.4 - 0.6), kx(179.6 + 0.6), -0.2, 6.2),   # v0.3: XT30PW-M, Steckseite ca. 2 mm ueber dem Platinenrand
]
if KLINKE:
    OEFFNUNGEN.append(("Kopfhoerer", "O", kx(KLINKE_X - 4.0), kx(KLINKE_X + 4.0), KLINKE_Z - 3.5, KLINKE_Z + 3.5))

def wand_schnitt(w, a, b, z0, z1, tiefe=1.0):
    za, zb = Z_TOP + z0, Z_TOP + z1
    if w == "L": return box(OX0 - 1, a, za, IX0 + tiefe, b, zb)
    if w == "R": return box(IX1 - tiefe, a, za, OX1 + 1, b, zb)
    if w == "U": return box(a, OY0 - 1, za, b, IY0 + tiefe, zb)
    if w == "O": return box(a, IY1 - tiefe, za, b, OY1 + 1, zb)

# Platinen-Auflage: 4 Saeulen an den Loechern des TPA3118-Moduls (3 mm, gehen durch Modul + Platine)
SAEULEN = [(kx(x), ky(y)) for x, y in TPA_LOECHER]
# zusaetzliche Stuetzen (nur aufliegen), Stellen ohne Loetpads
STUETZEN = [(kx(110.0), ky(92.0)), (kx(180.4), ky(112.3)), (kx(110.0), ky(164.0)),
            (kx(181.0), ky(159.5)), (kx(162.3), ky(91.8)), (kx(138.0), ky(108.0))]

def unterteil():
    b = rbox(OX0, OY0, 0, OX1, OY1, H_BASE, ECKE_R)
    b = b.cut(box(IX0, IY0, BODEN, IX1, IY1, H_BASE + 1))
    for x, y in SCHR:   # Schraubendome fuer den Deckel (an der Platine freigeschnitten)
        d = cyl(x, y, BODEN, H_BASE, BOSS_R).cut(box(-0.4, -0.4, 0, PCB_W + 0.4, PCB_H + 0.4, H_BASE + 1))
        b = b.union(d).cut(cyl(x, y, BODEN + 2, H_BASE + 1, DECKEL_SCHR_D / 2))
    for x, y in SAEULEN:
        b = b.union(cyl(x, y, 0.5, Z_PCB, 3.2)).cut(cyl(x, y, 1.0, Z_PCB + 1, SCHRAUBE_D / 2))
    for x, y in STUETZEN:
        b = b.union(box(x - 1.4, y - 1.4, 0.5, x + 1.4, y + 1.4, Z_PCB))
    for name, w, a, c, z0, z1 in OEFFNUNGEN:
        b = b.cut(wand_schnitt(w, a, c, z0, z1))
    # USB: aussen eine Tasche, damit auch dicke Stecker weit genug hineinkommen (Restwand 1,2 mm)
    b = b.cut(box(kx(USB_X - 7.0), IY1 + 1.2, Z_TOP + USB_Z - 5.0, kx(USB_X + 7.0), OY1 + 1, Z_TOP + USB_Z + 5.0))
    # Griffmulde fuer die microSD-Karte (aussen)
    b = b.cut(box(IX1 - 0.5, ky(SD_Y + 5), Z_TOP + 1.8, OX1 + 1, ky(SD_Y - 5), Z_TOP + 12.0))
    # Lueftungsschlitze linke Wand (neben dem Verstaerker)
    for i in range(5):
        y = ky(156.0) + i * 5.5
        b = b.cut(box(OX0 - 1, y, Z_TOP + 7, IX0 + 1, y + 2.0, Z_TOP + 19))
    # Befestigungslaschen am Boden (4x, fuer Schraube oder Kabelbinder ins Modell)
    for x in (OX0 + 11, OX1 - 11):
        for y, s in ((OY0, -1), (OY1, 1)):
            t = rbox(x - 6, y - 7 if s < 0 else y - 1, 0, x + 6, y + 1 if s < 0 else y + 7, 3.0, 2.0)
            b = b.union(t).cut(cyl(x, y + s * 3.8, -1, 5, 1.7))
    return b

# ---------------- Deckel ----------------
def deckel():
    d = rbox(OX0, OY0, 0, OX1, OY1, DECKEL, ECKE_R)
    lip = box(IX0 + TOL, IY0 + TOL, -LIPPE, IX1 - TOL, IY1 - TOL, 0.01)
    lip = lip.cut(box(IX0 + TOL + 1.2, IY0 + TOL + 1.2, -LIPPE - 1, IX1 - TOL - 1.2, IY1 - TOL - 1.2, 1))
    for x, y in SCHR:
        lip = lip.cut(cyl(x, y, -LIPPE - 1, 1, BOSS_R + 0.4))
    d = d.union(lip)
    for x, y in SCHR:   # Schraubenloecher mit Senkung
        d = d.cut(cyl(x, y, -LIPPE - 1, DECKEL + 1, DECKEL_SCHR_K / 2))
        d = d.cut(cq.Workplane("XY").workplane(offset=DECKEL - 1.4).center(x, y)
                  .circle(DECKEL_SCHR_K / 2).workplane(offset=1.41).circle(2.6).loft())
    # Fenster ueber dem S3-Zero: BOOT/RESET mit Stift druecken, RGB-LED (Status) sichtbar
    d = d.cut(rbox(kx(ESP[0] - 0.5), ky(ESP[3] + 0.5), -1, kx(ESP[2] + 0.5), ky(ESP[1] - 0.3), DECKEL + 1, 1.5))
    # Lueftungsschlitze ueber dem TPA3118
    for i in range(8):
        x = kx(117.0) + i * 4.2
        d = d.cut(rbox(x, ky(157.0), -1, x + 2.0, ky(131.0), DECKEL + 1, 0.9))
    def txt(s, x, y, size=3.2, rot=0):   # Beschriftung 0,6 mm vertieft
        return (cq.Workplane("XY").workplane(offset=DECKEL - 0.6).center(x, y)
                .transformed(rotate=(0, 0, rot)).text(s, size, 1.0, halign="center", valign="center"))
    for s, x, y, sz, r in [("RC Sound SD S3", kx(128.0), ky(126.5), 3.6, 0),
                           ("USB", kx(150.0), ky(116.5), 2.8, 0),
                           ("A", kx(178.0), ky(119.0), 3.0, 0), ("B", kx(178.0), ky(131.0), 3.0, 0),
                           ("C", kx(178.0), ky(143.0), 3.0, 0), ("SD", kx(176.0), ky(102.0), 3.0, 0),
                           ("LS", kx(161.5), ky(160.0), 3.0, 0), ("12V", kx(174.5), ky(160.0), 3.0, 0)]:
        d = d.cut(txt(s, x, y, sz, r))
    return d

def platine_dummy():
    """Platine mit vereinfachten Bauteilen (nur fuer Vorschau / Kollisionskontrolle)."""
    T = Z_TOP
    def fab(x0, y0, x1, y1, z0, z1):
        return box(kx(x0), ky(y1), T + z0, kx(x1), ky(y0), T + z1)
    t = {
        "pcb": box(0, 0, Z_PCB, PCB_W, PCB_H, T),
        "esp": fab(*ESP, ESP_Z, ESP_Z + ESP_T),
        "usb": fab(USB_X - 4.5, 90.0, USB_X + 4.5, 97.5, ESP_Z + ESP_T, ESP_Z + ESP_T + 3.2),
        "leisten": fab(141.2, 92.0, 143.6, 113.3, 0, ESP_Z).union(fab(156.4, 92.0, 158.8, 113.3, 0, ESP_Z)),
        "pcm": fab(*PCM, MOD_Z, MOD_Z + 1.6),
        "klinke": fab(KLINKE_X - 3.0, 90.9, KLINKE_X + 3.0, 100.9, MOD_Z + 1.6, MOD_Z + 1.6 + 5.2),
        "sd": fab(*SD, MOD_Z, MOD_Z + 1.6),
        "sdslot": fab(171.1, 95.0, 183.9, 109.0, MOD_Z + 1.6, MOD_Z + 3.4),
        "tpa": fab(110.9, 125.98, 156.24, 160.95, TPA_Z, TPA_Z + 1.6),
        "tpaklemmen": fab(137.07, 129.86, 147.95, 139.71, TPA_Z + 1.6, TPA_Z + 11.6)
                      .union(fab(137.07, 142.81, 147.95, 152.66, TPA_Z + 1.6, TPA_Z + 11.6)),
        "c1": cyl(kx(164.27), ky(141.3), T, T + 22, 5.0),
        "c2": cyl(kx(145.86), ky(121.19), T, T + 12, 3.15),
        "d1": fab(158.5, 147.7, 171.2, 151.3, 0, 3.6),
    }
    for i, (x, y) in enumerate([(121.78, 130.9), (131.63, 130.9), (121.27, 155.25), (131.11, 155.25)]):
        t["tpaelko%d" % i] = cyl(kx(x), ky(y), T + TPA_Z + 1.6, T + TPA_Z + 13.6, 4.15)
    for i in range(6):
        t["r%d" % (i + 1)] = fab(161.0, 112.75 + 4 * i, 168.62, 115.25 + 4 * i, 0, 2.5)
    for ref, bb in {"cn1": (173.9, 114.05, 181.5, 123.95), "j5": (173.9, 126.05, 181.5, 135.95),
                    "j6": (173.9, 138.05, 181.5, 147.95), "cn4": (158.55, 157.9, 164.45, 165.5)}.items():
        t[ref] = fab(*bb, 0, 6.0)
    t["cn2"] = fab(169.4, 152.3, 179.6, 168.1, 0, 5.5)   # v0.3: XT30PW-M liegend
    return t

if __name__ == "__main__":
    out = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out, exist_ok=True)
    u, d = unterteil(), deckel()
    dk = d.rotate((0, 0, 0), (1, 0, 0), 180)   # Deckel mit der Oberseite aufs Druckbett
    for name, s in (("Gehaeuse_Unterteil", u), ("Gehaeuse_Deckel", dk)):
        cq.exporters.export(s, os.path.join(out, name + ".stl"), tolerance=0.03, angularTolerance=0.15)
        cq.exporters.export(s, os.path.join(out, name + ".step"))
    print("Aussen %.1f x %.1f x %.1f mm" % (OX1 - OX0, OY1 - OY0, H_BASE + DECKEL))
