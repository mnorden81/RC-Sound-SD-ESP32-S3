# RC-Sound-SD-ESP32-S3 Hardware (v0.3)

KiCad-Projekt: `RC-Sound-SD-ESP32-S3.kicad_pro` öffnen. Erstellt im KiCad-7-Format, KiCad 9 öffnet und aktualisiert es beim Speichern.
Schaltplan als PDF: `RC-Sound-SD-ESP32-S3.pdf`.

![Platzierung und Bestückungsdruck](../docs/bilder/platzierung-v0.3.png)

## Teile
| Ref | Teil | Footprint | Hinweis |
|---|---|---|---|
| U1 | Waveshare ESP32-S3-Zero | RC-Sound-SD:ESP32-S3-Zero_THT | 2x9 Header, Reihenabstand 15,24 mm, USB oben. Auf Buchsenleisten stecken |
| J2 | PCM5102A-Modul (GY) | RC-Sound-SD:Mod_PCM5102A_GY_THT | flach eingelötet. Lötbrücken 1=L 2=L 3=H 4=L, SCK fest auf GND, nur L benutzt |
| J11 | TPA3118 HW-327 (mono) | RC-Sound-SD:Mod_TPA3118_HW327_THT | aus VLOAD, MUTE-Pads offen |
| J9 | microSD-Modul 6-polig | RC-Sound-SD:Mod_microSD_SPI_THT | 3,3-V-Typ ohne 5-V-Regler, Pinfolge VCC CS MOSI SCK MISO GND am Modul prüfen |
| CN1 | JST PH 4 horizontal | Connector_JST:JST_PH_S4B-PH-K_1x04_P2.00mm_Horizontal | Port A: 1 GND, 2 +5V, 3 RX, 4 TX (wie Multiswitch-Sound) |
| J5, J6 | JST PH 4 horizontal | dto. | Port B/C: 1 GND, 2 +5V, 3 TX, 4 RX |
| CN2 | XT30PW-M (Stecker, liegend) | Connector_AMASS:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal | VLOAD 12 V (3S): 1 GND (-), 2 V+ (+). Steckseite ragt ca. 2 mm über den unteren Rand (wie Multiswitch-Sound v0.11) |
| CN4 | JST PH 2 horizontal | Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal | Lautsprecher 1 SPK+, 2 SPK- |
| R1-R6 | 100 Ohm, 1/4 W | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal | R1/R2 Port A RX/TX, R3/R4 Port B, R5/R6 Port C |
| D1 | P6KE15A | Diode_THT:D_DO-15_P12.70mm_Horizontal | TVS an VLOAD, Kathode an VLOAD |
| C1 | 470 µF / 35 V | Capacitor_THT:CP_Radial_D10.0mm_P5.00mm | an VLOAD |
| C2 | 100 µF / 10 V | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | an +5V nahe U1 |

Symbole: Projekt-Bibliothek `RC-Sound-SD.kicad_sym` (über `sym-lib-table`), Footprints: `footprints.pretty` (über `fp-lib-table`, Name `RC-Sound-SD`). Die Modul-Footprints stammen aus RC-Multiswitch-ESP32-S3 und RC-Multiswitch-Sound-ESP32-S3.

## Netze
- I2S: `I2S_DOUT` IO2, `I2S_BCLK` IO3, `I2S_LRCK` IO4 an J2.
- Audio: J2 L (Pin 10) -> `AUDIO_MONO` -> J11 IN. J2 G (7, 9) an GND, R (8) offen.
- SD: `SD_CS` IO10, `SD_MOSI` IO11, `SD_SCK` IO12, `SD_MISO` IO13, VCC an +3V3 des ESP.
- Ports: ESP-Seite `UA_*`, `UB_*`, `UC_*`, über R1-R6 an die Stecker (`PA_*`, `PB_*`, `PC_*`).
- Versorgung: ESP und PCM5102A aus +5V von Port A (CN1). +5V liegt an allen drei Port-Steckern. Verstärker aus `VLOAD` (CN2, XT30). Die 5 V kommen nur über die UART-Stecker, es gibt keinen eigenen 5-V-Anschluss.
- IO1 und IO9 sind frei (Reserve, z. B. Leckagesensor).

## Netzklassen (Projekteinstellungen)
| Klasse | Breite | Netze |
|---|---|---|
| Power | 1,5 mm (Via 1,0/0,5) | GND, /VLOAD, /SPK+, /SPK- |
| Audio | 0,5 mm | /AUDIO_MONO |
| 5V | 0,3 mm | +5V |
| Default | 0,2 mm | alle anderen |

Regeldatei `RC-Sound-SD-ESP32-S3.kicad_dru`: DRC meldet VLOAD/Lautsprecher unter 1,0 mm und Audio unter 0,4 mm.

## Platine (v0.2)
- 73,9 x 76 mm (vom Anwender enger gestellt), vom Anwender geroutet (DRC ohne Fehler), keine eigenen Befestigungslöcher.
- Ports A/B/C mit Öffnung zum rechten Rand, CN4 und CN2 am unteren Rand, SD-Slot ragt rechts etwas über den Rand (Karte von außen erreichbar), USB des ESP oben am Rand.
- GND-Sternpunkt an CN2: der Strom des Verstärkers soll nicht über die Masse von ESP und PCM5102A fließen.
- Unter dem flach liegenden PCM5102A-Modul und unter den M3-Löchern des HW-327 keine Leiterbahnen führen.

## Bestückungsdruck (ab v0.2)
- Oberseite: an jedem Port-Pin "-", "+", "RX", "TX", darüber PORT A (CRSF), PORT B, PORT C. RX/TX gelten aus Sicht der Platine: an RX kommt das TX-Signal des Gegenübers an.
- Port A von unten (Pin 1, eckiges Pad) nach oben: - + RX TX. Port B/C: - + TX RX.
- CN2 (XT30): "-" und "+" am Footprint, daneben "CN2 12V". CN4: "+ -" und "LS 4-8 Ohm".
- Jedes Bauteil mit Nummer und Wert (R1-R6 100R, C1 470u/35V, C2 100u/10V, D1 P6KE15A mit K an der Kathode), Module mit Namen, neben jedem ESP-Pin seine Funktion.
- Unterseite: kleine Tabelle mit der Steckerbelegung.
- Die Pin-Texte in den Footprints von J9 (0,6 mm) und J2 (0,7 mm) sind kleiner als 0,8 mm (DRC-Warnung text_height).

## Hinweise
- TPA3118 braucht mindestens 8 V. Mit 3S (9-12,6 V) betreiben, Sicherung im Kabel.
- S.Port an einem Port: 1N4148 (TX -> S.Port-Signal) und 10 kOhm vom S.Port-Signal nach GND im Kabel.
- USB und BEC nicht gleichzeitig anschließen, ohne zu prüfen, ob das ESP32-S3-Zero eine Schutzdiode hat.
- ERC und DRC in KiCad ohne Fehler (10.12.2026), Gerber vom Anwender exportiert. Noch nicht gebaut.
