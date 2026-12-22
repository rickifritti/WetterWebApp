<img src="icon-180.png" width="90" alt="App-Icon">

# WetterWebApp

Eine Wetter-App für Deutschland, die im Browser läuft und sich auf dem iPhone wie eine App auf den Home-Bildschirm legen lässt. Sie besteht aus reinem HTML, CSS und JavaScript und braucht weder Installation noch API-Schlüssel.

## Funktionen

- **Ortssuche** nach Name oder Postleitzahl, per Standort und mit gemerkten Orten
- **Auf einen Blick**: Regen, passende Kleidung, beste Zeit draußen und Hinweise auf Wind, Frost oder Hitze
- **Aktuelles Wetter** mit animiertem Himmel und den Messwerten der nächsten Stationen
- **Vorhersage** für die nächsten 24 Stunden und die nächsten Tage
- **Temperaturfarben** von Blau und Türkis bei Kälte bis Orange und Rot bei Hitze
- **Regenradar** im Umkreis von 100 km
- **Wetterwarnungen** des Deutschen Wetterdienstes
- **Rückblick** auf die letzten 30 Tage und Ausblick auf die nächsten 7 Tage
- **Luftqualität** nach dem europäischen Index, mit Karte und Verlauf über 24 Stunden
- **UV-Index und Pollenflug** für Erle, Birke, Gräser, Beifuß und Ambrosia
- **Balkonkraftwerk**: geschätzter Ertrag, passend zu Leistung, Ausrichtung, Neigung und Schatten
- **Teilen-Link** zu jedem Ort, helles und dunkles Design
- **Rohdaten** der Stationen als Tabelle, JSON oder CSV

## Auf den eigenen Webserver bringen

Es gibt zwei Versionen mit denselben Wetterfunktionen:

| Version | Dateien | Wofür |
| --- | --- | --- |
| Eine Datei | `wetter-eine-datei.html` | Server, die nur eine HTML-Datei ausliefern. Die Datei darf umbenannt werden. |
| Ordner | `index.html`, `manifest.webmanifest`, `sw.js`, die drei `icon-*.png` und der Ordner `fonts` | Normale Webserver. Die App-Oberfläche startet auch ohne Netz, Wetterdaten brauchen immer eine Verbindung. |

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
python3 build.py
```

## Datenquellen

| Daten | Quelle |
| --- | --- |
| Wetter, Radar, Warnungen | [Deutscher Wetterdienst](https://www.dwd.de) über [Bright Sky](https://brightsky.dev) |
| Luftqualität, UV-Index, Pollen | Copernicus CAMS über [Open-Meteo](https://open-meteo.com/en/docs/air-quality-api) |
| Ortsnamen | [Open-Meteo](https://open-meteo.com) |
| Postleitzahlen | [Nominatim](https://nominatim.org), © OpenStreetMap-Mitwirkende |
| Karten | [OpenFreeMap](https://openfreemap.org), © OpenStreetMap-Mitwirkende, dargestellt mit [MapLibre](https://maplibre.org) |

Die Schrift [Figtree](https://github.com/erikdkennedy/figtree) liegt im Ordner `fonts` (SIL Open Font License) und wird nicht von Google geladen. MapLibre kommt von jsDelivr. Die Pollenstufen folgen den [Belastungsklassen von MeteoSchweiz](https://www.meteoschweiz.admin.ch/dam/jcr:5a46f08a-68a1-413c-9718-821e27540b27/Belastungsklassen-allergener-Pollenarten_D.pdf).

## Datenschutz

Gemerkte Orte und die Angaben zum Balkonkraftwerk bleiben im Browser gespeichert. Suchbegriffe und Koordinaten gehen an die oben genannten Dienste, damit sie die passenden Daten liefern können.

## Bekannte Grenzen

- UV-Index und Pollen sind berechnet, nicht vor Ort gemessen. Hasel und einige andere Pollenarten fehlen.
- Nicht jede Station misst alles. An manchen Orten, zum Beispiel in Münster, fehlen Sonnenstunden und Einstrahlung. Das Balkonkraftwerk beginnt dort erst mit dem nächsten Tag.
- Die Luftqualität ist in einem Raster von rund 10 km berechnet. Direkt an großen Straßen kann die Luft schlechter sein.
- Der Ertrag des Balkonkraftwerks ist eine Schätzung.
- Bei Unwetter gelten die amtlichen Warnungen auf [dwd.de](https://www.dwd.de/warnungen).
