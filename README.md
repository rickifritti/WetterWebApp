<img src="icon-180.png" width="90" alt="App-Icon">

# WetterWebApp

Eine Wetter-App für Deutschland, die im Browser läuft und sich auf dem iPhone wie eine App auf den Home-Bildschirm legen lässt. Sie besteht aus reinem HTML, CSS und JavaScript und braucht weder Installation noch API-Schlüssel.

## Funktionen

- **Ortssuche** nach Name oder Postleitzahl, per Standort und mit gemerkten Orten
- **Aktuelles Wetter** mit animiertem Himmel und den Messwerten der nächsten Stationen
- **Vorhersage** für die nächsten 24 Stunden und die nächsten Tage
- **Temperaturfarben** von Blau und Türkis bei Kälte bis Orange und Rot bei Hitze
- **Regenradar** im Umkreis von 100 km
- **Wetterwarnungen** des Deutschen Wetterdienstes
- **Rückblick** auf die letzten 30 Tage und Ausblick auf die nächsten 7 Tage
- **Luftqualität** nach dem europäischen Index, mit Karte und Verlauf über 24 Stunden
- **Balkonkraftwerk**: geschätzter Ertrag, passend zu Leistung, Ausrichtung, Neigung und Schatten
- **Rohdaten** der Stationen als Tabelle, JSON oder CSV

## Auf den eigenen Webserver bringen

Es gibt zwei Versionen mit denselben Wetterfunktionen:

| Version | Dateien | Wofür |
| --- | --- | --- |
| Eine Datei | `wetter-eine-datei.html` | Server, die nur eine HTML-Datei ausliefern. Die Datei darf umbenannt werden. |
| Ordner | `index.html`, `manifest.webmanifest`, `sw.js` und die drei `icon-*.png` | Normale Webserver. Die App-Oberfläche startet auch ohne Netz, Wetterdaten brauchen immer eine Verbindung. |

Die Seite sollte über **HTTPS** laufen. Sonst funktionieren die Standortabfrage und der Offline-Start nicht.

## Auf dem iPhone installieren

1. Die Adresse der App in Safari öffnen.
2. Auf **Teilen** tippen und **Zum Home-Bildschirm** wählen.
3. Mit **Hinzufügen** bestätigen.

Danach startet die App im Vollbild mit eigenem Icon.

## Lokal starten

```bash
python3 -m http.server 8000
```

Dann <http://localhost:8000> öffnen.

## Weiterentwickeln

Änderungen gehören in `index.html`. Die Ein-Datei-Version wird daraus erzeugt und muss danach neu gebaut werden:

```bash
python3 - <<'PY'
import base64, re
html = open('index.html', encoding='utf-8').read()
icon = base64.b64encode(open('icon-180.png', 'rb').read()).decode()
html = html.replace('<link rel="manifest" href="manifest.webmanifest">\n', '')
html = html.replace('href="icon-180.png"', f'href="data:image/png;base64,{icon}"')
html = re.sub(r"if\('serviceWorker'in navigator.*\n", '', html)
open('wetter-eine-datei.html', 'w', encoding='utf-8').write(html)
PY
```

## Datenquellen

| Daten | Quelle |
| --- | --- |
| Wetter, Radar, Warnungen | [Deutscher Wetterdienst](https://www.dwd.de) über [Bright Sky](https://brightsky.dev) |
| Luftqualität | Copernicus CAMS über [Open-Meteo](https://open-meteo.com/en/docs/air-quality-api) |
| Ortsnamen | [Open-Meteo](https://open-meteo.com) |
| Postleitzahlen | [Nominatim](https://nominatim.org), © OpenStreetMap-Mitwirkende |
| Karten | [OpenFreeMap](https://openfreemap.org), © OpenStreetMap-Mitwirkende, dargestellt mit [MapLibre](https://maplibre.org) |

Die Schrift kommt von Google Fonts, MapLibre von jsDelivr.

## Datenschutz

Gemerkte Orte und die Angaben zum Balkonkraftwerk bleiben im Browser gespeichert. Suchbegriffe und Koordinaten gehen an die oben genannten Dienste, damit sie die passenden Daten liefern können.

## Bekannte Grenzen

- Nicht jede Station misst alles. An manchen Orten, zum Beispiel in Münster, fehlen Sonnenstunden und Einstrahlung. Das Balkonkraftwerk beginnt dort erst mit dem nächsten Tag.
- Die Luftqualität ist in einem Raster von rund 10 km berechnet. Direkt an großen Straßen kann die Luft schlechter sein.
- Der Ertrag des Balkonkraftwerks ist eine Schätzung.
- Bei Unwetter gelten die amtlichen Warnungen auf [dwd.de](https://www.dwd.de/warnungen).
