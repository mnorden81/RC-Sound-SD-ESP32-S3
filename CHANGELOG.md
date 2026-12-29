# Changelog

## Hardware v0.3 (2026-12-29)
- CN2 Versorgung 12 V (3S) jetzt XT30PW-M statt JST PH 2 (liegend, Steckseite ragt ca. 2 mm über den unteren Rand). 5 V weiter nur über die UART-Stecker.
- CN4 4 mm nach links, D1 und C1 verschoben, VLOAD/Lautsprecher/Masse am Verstärker neu geroutet. DRC: 0 offene Verbindungen, keine Abstandsfehler; ERC: 0 Fehler.
- Gehäuse-Skript angepasst (XT30-Öffnung, CN4, Stütze, Beschriftung "12V"). STL/STEP sind noch vom alten Stand und müssen mit `python gehaeuse.py` neu erzeugt werden.

## Gehäuse v1 (2026-12-10)
- 3D-Druck-Gehäuse in hardware/gehaeuse/ (CadQuery-Skript, STL und STEP, Vorschau-Bilder): Außenmaß 82,9 x 86 x 34,6 mm, 4 M3-Dome durch die Löcher des TPA3118-Moduls, Öffnungen für USB, Kopfhörer, Port A/B/C, microSD, Lautsprecher und 8-12 V, Deckel mit Fenster über dem S3-Zero.

## Hardware v0.2 (2026-12-10)
- Bestückungsdruck: Port-Pins mit -, +, RX, TX und Portnamen, CN2/CN4 mit + und -, Werte aller Bauteile, Funktion neben jedem ESP-Pin, Belegungstabelle auf der Unterseite.
- Platine vom Anwender enger gestellt: 73,9 x 76 mm, Umriss geschlossen. Beschriftung an die neue Platzierung angepasst.

## Hardware v0.1 (2026-12-10)
- Erster Entwurf: Schaltplan (KiCad) mit ESP32-S3-Zero, PCM5102A, TPA3118 HW-327, microSD-Modul, drei UART-Ports (JST PH) mit 100-Ohm-Schutzwiderständen, VLOAD mit TVS P6KE15A und 470 µF.
- Platine mit grober Bauteilplatzierung (82 x 76 mm), noch nicht geroutet.
- Noch keine Firmware.
