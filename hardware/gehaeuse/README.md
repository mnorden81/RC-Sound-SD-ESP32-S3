# Gehäuse für RC-Sound-SD-ESP32-S3 (Platine v0.3)

3D-druckbares Gehäuse aus Unterteil und Deckel. Die Maße stammen aus `hardware/RC-Sound-SD-ESP32-S3.kicad_pcb` (Platine 73,9 × 76 mm), die Bauteilhöhen sind Annahmen (siehe unten). Aufbau wie beim Gehäuse des RC-Multiswitch-Sound-ESP32-S3.

![Gehäuse offen](gehaeuse_offen.png)

## Dateien
| Datei | Inhalt |
|---|---|
| `Gehaeuse_Unterteil.stl` | Unterteil, druckfertig (Boden aufs Bett) |
| `Gehaeuse_Deckel.stl` | Deckel, druckfertig (schon gedreht, Oberseite aufs Bett) |
| `Gehaeuse_Unterteil.step`, `Gehaeuse_Deckel.step` | zum Weiterbearbeiten in Fusion 360, FreeCAD oder KiCad |
| `gehaeuse.py` | Quelle (CadQuery), alle Maße als Parameter oben in der Datei. `python gehaeuse.py` erzeugt STL und STEP neu |
| `Gehaeuse3D_Vorschau.html` | drehbare 3D-Vorschau mit Platine (im Browser öffnen) |

## Maße
- Außen 82,9 × 86,0 × 34,6 mm (mit Deckel), Wand 2,2 mm, Boden und Deckel 2,0 mm.
- 5 mm Platz unter der Platine (Lötstellen, Schraubenspitzen), 24 mm über der Platine.

## Annahmen (am echten Aufbau prüfen)
- ESP32-S3-Zero direkt auf Stiftleiste gelötet (Unterkante 2,5 mm über der Platine). Mit Buchsenleiste säße er ca. 11 mm hoch, dann muss das USB-Loch höher (`ESP_Z`).
- PCM5102A- und microSD-Modul auf Stiftleiste, Unterkante 2,5 mm über der Platine (`MOD_Z`).
- Elko C1 (470 µF/35 V, 10 × 20 mm) steht und ist das höchste Teil.
- Lage der Kopfhörer-Buchse am PCM5102A-Modul aus dem Footprint geschätzt.

## Öffnungen
- Oben (USB-Seite): USB-C des S3-Zero mit Tasche für dicke Stecker, Kopfhörer-Buchse des PCM5102A zum Testen (`KLINKE = False` = Wand geschlossen).
- Rechts: CN1 Port A (CRSF), J5 Port B, J6 Port C, microSD-Karte mit Griffmulde.
- Unten: CN4 Lautsprecher, CN2 Versorgung 12 V (XT30PW). STL/STEP noch vom Stand v0.2, mit `python gehaeuse.py` neu erzeugen.
- Links: 5 Lüftungsschlitze neben dem Verstärker.
- Deckel: Fenster über dem S3-Zero (BOOT, RESET, Status-LED), 8 Lüftungsschlitze über dem TPA3118, vertiefte Beschriftung.

## Drucken und Montieren
- PETG oder ASA (der TPA3118 wird warm), 0,2 mm Schicht, 3 Wandlinien, 20 % Füllung, keine Stützen nötig.
- Platine: Sie hat keine eigenen Montagelöcher. 4 × M3-Schraube von oben durch die Befestigungslöcher des TPA3118-Moduls und die Platine in die Säulen (Kernloch 2,5 mm, selbstschneidend, Länge je nach Modulabstand ca. 12-16 mm). 6 Stützen tragen die Platine zusätzlich.
- Deckel: 4 × Blechschraube 2,5 × 8 (Senkkopf) in die Eckdome.
- Einbau ins Modell: 4 Laschen am Boden mit 3,4-mm-Loch für Schrauben oder Kabelbinder.

Noch nicht gedruckt.
