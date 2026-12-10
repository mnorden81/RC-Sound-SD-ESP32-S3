# Firmware

Das RC-Sound-SD benutzt die Firmware des **RC-Multiswitch-Sound-ESP32-S3** ab v1.22. Es gibt nur eine Firmware für beide Platinen, Fehlerbehebungen gelten damit immer für beide.

- Quelle: [RC-Multiswitch-Sound-ESP32-S3 / firmware/RC_Multiswitch_Sound](https://github.com/mnorden81/RC-Multiswitch-Sound-ESP32-S3/tree/main/firmware/RC_Multiswitch_Sound)
- Fertige Firmware: [PiperPilot Web-Flasher](https://mnorden81.github.io/PiperPilot-Web-Flasher/), Modul „Multiswitch-Sound“, oder die Releases im Multiswitch-Sound-Repo.
- Prüfstand (Web-UI und Lua im Browser): [Prüfstand öffnen](https://raw.githack.com/mnorden81/RC-Multiswitch-Sound-ESP32-S3/main/pruefstand/pruefstand.html), Reiter „RC-Sound-SD (S3-Zero)“.

## Platine einstellen
Auf dem ESP32-S3-Zero (4 MB Flash) wählt die Firmware beim ersten Start von selbst die Platine **RC-Sound-SD**. Umstellen geht im Web-UI (Reiter RC-System, Karte „Platine“) oder am Sender im Lua-Menü unter Global > „Platine (Neustart)“. Die Wahl wirkt nach einem Neustart und bleibt bei der Werkseinstellung erhalten.

Mit der Platine RC-Sound-SD:
- keine Schaltausgänge (Reiter „Ausgänge“ und Lua-Ordner „Ausgaenge“ ausgeblendet),
- Schalt-Adresse, Kanäle und MKan-Gruppen bleiben, sie lösen die Sounds aus,
- Status-LED WS2812 an IO21 (Farbfolge RGB), BOOT-Taste des S3-Zero für WLAN und Werkseinstellung,
- Gerätename „Sound-SD S3“, Version „v1.22 Sound-SD“.

## Arduino IDE
Wie beim Multiswitch-Sound: Board „ESP32S3 Dev Module“, USB CDC On Boot „Enabled“, USB Mode „USB-OTG (TinyUSB)“, Partition Scheme „Minimal SPIFFS (1.9MB APP with OTA/128KB SPIFFS)“, PSRAM „Disabled“, Flash Size 4 MB.
