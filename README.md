# RC-Sound-SD-ESP32-S3

Eigenständiges RC-Soundmodul mit **Waveshare ESP32-S3-Zero**, **microSD-Karte**, **PCM5102A** (I2S-DAC) und **TPA3118-Verstärker (HW-327)**.
Elektrisch ist es das Multiswitch-Sound-Modul ohne die acht Schaltausgänge.

Autor: PiperPilot

> **Stand Hardware v0.2 (2026-12-10):** Schaltplan, Bestückungsdruck und geroutete Platine. ERC ohne Fehler, DRC ohne Fehler, Gerber exportiert. Noch nicht gebaut, nicht getestet. Vor der Bestellung alle Modul-Footprints am echten Teil nachmessen.
>
> **Firmware:** die des RC-Multiswitch-Sound-ESP32-S3 ab v1.22, fertig im [PiperPilot Web-Flasher](https://mnorden81.github.io/PiperPilot-Web-Flasher/) (Modul „RC-Multiswitch-Sound“, die Platine wird automatisch erkannt). Details: [firmware/README.md](firmware/README.md).

![Schaltplan](docs/bilder/schaltplan-v0.1.png)

*Bild: Schaltplan v0.1. Den Schaltplan gibt es auch als PDF: [`hardware/RC-Sound-SD-ESP32-S3.pdf`](hardware/RC-Sound-SD-ESP32-S3.pdf).*

## Firmware-Video

[![Firmware-Video Teil 3: Multiswitch-Sound (zum Abspielen anklicken)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/raw/main/docs/video/firmware/vorschau-teil3.jpg)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/blob/main/docs/video/firmware/PiperPilot_Firmware_Teil3_Multiswitch-Sound.mp4)

Teil 3 zeigt den Multiswitch-Sound und das RC-Sound-SD mit Sprecher (ca. 2 Minuten): Ausgänge, Sounds von SD-Karte, MKan-Gruppen, Platine und Lua. Alle sechs Teile der Reihe „PiperPilot Firmware im Überblick“ liegen im Repo [RC-CRSF-Router-ESP32-S3](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/tree/main/docs/video/firmware).

## Sound-Aufbereitung (im Browser)

[Sound-Aufbereitung öffnen](https://raw.githack.com/mnorden81/RC-Multiswitch-Sound-ESP32-S3/main/werkzeuge/sound-aufbereitung.html#pcm) – prüft Audiodateien (WAV, MP3, M4A …) und wandelt sie passend für dieses Modul um (gleiche Einstellung wie beim Multiswitch-Sound: SD-Karte, PCM5102A). Ohne Installation, auch am Handy; nichts wird hochgeladen, alles läuft im Browser. Mit „SD-Karte öffnen“ (Chrome oder Edge) prüft und korrigiert die Seite alle Sounds im Hauptordner der Karte auf einmal; die Originale landen vorher im Ordner `Original-Sicherung` auf der Karte. Rechtefreie Testsounds gibt es per Knopf „Testsounds einfügen“. Mehr dazu im [README des Multiswitch-Sound](https://github.com/mnorden81/RC-Multiswitch-Sound-ESP32-S3#sound-aufbereitung-im-browser).

## Funkspruch-Studio (eigene Sprüche erzeugen)

[Anleitung Funkspruch-Studio](https://github.com/mnorden81/ESP32-Sound-Basis_Ziege-One/tree/main/werkzeuge/funkspruch-studio) (liegt im Repo ESP32-Sound-Basis_Ziege-One) – eigene Funksprüche und Durchsagen für Schiffsmodelle per Texteingabe erzeugen (lokal mit Piper und FFmpeg, Windows) und als passende WAV-Dateien für dieses Modul oder den EdgeTX-Sender exportieren.

## Aufbau
| Teil | Aufgabe |
|---|---|
| ESP32-S3-Zero (U1) | Steuerung, WLAN, Status-LED (WS2812 an IO21), BOOT-Taste |
| PCM5102A-Modul (J2) | I2S-DAC, nur Ausgang L (mono) wird benutzt |
| TPA3118 HW-327 (J11) | Mono-Verstärker, 8-24 V, versorgt aus VLOAD |
| microSD-Modul (J9) | Sounds auf SD-Karte, 3,3-V-Modul |
| CN1 / J5 / J6 | Port A (Eingang, Empfänger), Port B, Port C: JST PH 4-polig, je als CRSF, S.Port oder GPS wählbar |
| CN2 | XT30 (Stecker auf der Platine), VLOAD 12 V (3S) für den Verstärker, Sicherung im Kabel |
| CN4 | Lautsprecher 4-8 Ohm |
| R1-R6 | 100 Ohm THT, Schutz der Port-Leitungen |

**Anleitung S.Port-Kabel (LiPo-Sensor FLVSS):** Pinbild, Kabel mit Diode 1N4148 und 10 kΩ nach GND, Einstellung in Lua und WebUI: [Anleitung öffnen](https://raw.githack.com/mnorden81/RC-Sound-SD-ESP32-S3/main/docs/sport-kabel.html) (Datei [`docs/sport-kabel.html`](docs/sport-kabel.html)).

## Pinbelegung ESP32-S3-Zero
| Funktion | GPIO |
|---|---|
| I2S DOUT / BCLK / LRCK | IO2 / IO3 / IO4 |
| microSD CS / MOSI / SCK / MISO | IO10 / IO11 / IO12 / IO13 |
| Port A (CRSF-Eingang) RX / TX | IO44 / IO43 |
| Port B RX / TX | IO7 / IO8 |
| Port C RX / TX | IO5 / IO6 |
| Status-LED (auf dem Board) | IO21 |
| frei (Reserve) | IO1, IO9 |

I2S und Ports sind gleich belegt wie beim ESP32-Sound-Mini-S3, neu ist nur die SD-Karte an IO10-IO13.

## Ordner
- `hardware/` KiCad-Projekt (Schaltplan, Platine mit grober Platzierung, Projekt-Footprints, Schaltplan als PDF), siehe [hardware/README-hardware.md](hardware/README-hardware.md)
- `firmware/` Hinweise zur Firmware: das Modul benutzt die Firmware des RC-Multiswitch-Sound-ESP32-S3 ab v1.22 (Einstellung „Platine“), siehe [firmware/README.md](firmware/README.md)
- `hardware/gehaeuse/` 3D-druckbares Gehäuse (STL, STEP, CadQuery-Quelle, 3D-Vorschau), siehe [hardware/gehaeuse/README.md](hardware/gehaeuse/README.md)
- `docs/` Bilder und Dokumentation

## Lizenz
GPL-3.0, siehe [LICENSE](LICENSE).
