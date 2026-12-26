<div align="center">

<img src="icon-180.png" width="96" alt="App-Icon">

# WetterWebApp

**Das Wetter für Deutschland als Landschaft, durch die du reisen kannst.**<br>Vorhersage, Regenradar, Warnungen und Luftqualität direkt im Browser. Ohne Konto, ohne Werbung.

### [▶ App öffnen](https://rickifritti.github.io/WetterWebApp/)

[iPhone](#auf-dem-iphone) · [Selbst hosten](#auf-den-eigenen-webserver-bringen) · [Datenquellen](#datenquellen) · [Versionen](https://github.com/rickifritti/WetterWebApp/releases)

<a href="https://rickifritti.github.io/WetterWebApp/"><img src="docs/bilder/zeitreise.webp" alt="Der Regler wandert über den Hügel: Die Sonne geht unter, der Mond zieht vorbei, nach einem sonnigen Morgen kommt ein Gewitter"></a>

</div>

## Die Landschaft ist die Vorhersage

Die leuchtende Kante des Hügels ist die Temperatur der nächsten 24 Stunden. Zieh darüber und reise durch den Tag, oder lass ihn mit **24 Stunden abspielen** von allein ablaufen.

Was du siehst, passt zum Wetter: Die Windräder drehen sich so schnell, wie der Wind weht, der Mond hat seine echte Phase, und nachts geht im Haus das Licht an.

<img src="docs/bilder/wetterlagen.webp" alt="Dieselbe Landschaft bei Gewitter, Schnee, in der Weihnachtsnacht mit Vollmond und bei Sonnenuntergang">

Alle Wetterlagen kannst du unter **Himmel testen** am Seitenende durchschalten.

## Was drinsteckt

<p align="center">
  <img src="docs/bilder/tage.webp" width="404" alt="Tag für Tag: Tagesliste mit aufgeklappten Stunden">
  <img src="docs/bilder/radar.webp" width="404" alt="Regenradar: Schauer auf der Karte rund um Berlin">
  <img src="docs/bilder/instrumente.webp" width="404" alt="Lebendige Messwerte: Windkompass, Mondphase und Sonnenbogen">
  <img src="docs/bilder/luft.webp" width="404" alt="Luftqualität: Index 48, mäßig, mit Schadstoffen und Karte">
  <img src="docs/bilder/gesundheit.webp" width="404" alt="UV und Pollen: UV-Index 7, dazu starker Gräserpollenflug">
  <img src="docs/bilder/balkon.webp" width="404" alt="Balkonkraftwerk: aktuelle Leistung und Ertrag des Tages">
</p>

**Und außerdem:**

- **Wetterwarnungen** des Deutschen Wetterdienstes
- **Tipps für den Tag:** Regen, passende Kleidung und die beste Zeit draußen
- **Rückblick** auf die letzten 30 Tage, Ausblick auf die nächsten 7
- **Orte** suchen, merken und als Link teilen
- **Helles und dunkles Design**
- **Rohdaten** der Messstation als Tabelle, JSON oder CSV

## Auf dem iPhone

<img src="docs/bilder/iphone.webp" alt="Auf dem iPhone wie eine echte App: Startseite und Tagesliste auf zwei iPhones">

1. [Die App](https://rickifritti.github.io/WetterWebApp/) in Safari öffnen.
2. Auf **Teilen** tippen und **Zum Home-Bildschirm** wählen.
3. Mit **Hinzufügen** bestätigen.

Danach startet sie im Vollbild mit eigenem Icon. Tippe auf **Neigen**, dann bewegt sich die Landschaft mit dem iPhone.

## Auf den eigenen Webserver bringen

Du kannst die App auch selbst hosten. Beide Versionen haben dieselben Wetterfunktionen und liegen bei jedem [Release](https://github.com/rickifritti/WetterWebApp/releases/latest) dabei:

| Version | Dateien | Wofür |
| --- | --- | --- |
| Eine Datei | `wetter-eine-datei.html` | Server, die nur eine HTML-Datei ausliefern. Die Datei darf umbenannt werden. |
| Ordner (ZIP) | `index.html`, `manifest.webmanifest`, `sw.js`, die drei `icon-*.png` und der Ordner `fonts` | Normale Webserver. Die App-Oberfläche startet auch ohne Netz, Wetterdaten brauchen immer eine Verbindung. |

Die Seite sollte über **HTTPS** laufen. Sonst funktionieren die Standortabfrage und der Offline-Start nicht.

## Lokal starten

```bash
python3 -m http.server 8000
```

Dann <http://localhost:8000> öffnen.

Die App besteht aus reinem HTML, CSS und JavaScript. API-Schlüssel brauchst du nicht.

## Weiterentwickeln

Änderungen gehören in `index.html`. Die Ein-Datei-Version wird daraus erzeugt und muss danach neu gebaut werden:

```bash
python3 build.py
```

Jeder Push auf `main`, der die App ändert, aktualisiert auch die Seite auf GitHub Pages.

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

Gemerkte Orte und die Angaben zum Balkonkraftwerk bleiben im Browser gespeichert. Die Neigung des Handys wird nur für die Bewegung der Landschaft genutzt und nirgendwohin gesendet. Suchbegriffe und Koordinaten gehen an die oben genannten Dienste, damit sie die passenden Daten liefern können. Es gibt kein Tracking und keine Cookies. Die App unter `github.io` liegt bei GitHub, Karten und MapLibre kommen von OpenFreeMap und jsDelivr. Diese Anbieter sehen wie bei jeder Website deine IP-Adresse.

<details>
<summary><b>Bekannte Grenzen</b></summary>

- UV-Index und Pollen sind berechnet, nicht vor Ort gemessen. Hasel und einige andere Pollenarten fehlen.
- Nicht jede Station misst alles. An manchen Orten, zum Beispiel in Münster, fehlen Sonnenstunden und Einstrahlung. Das Balkonkraftwerk beginnt dort erst mit dem nächsten Tag.
- Die Luftqualität ist in einem Raster von rund 10 km berechnet. Direkt an großen Straßen kann die Luft schlechter sein.
- Der Ertrag des Balkonkraftwerks ist eine Schätzung.
- Bei Unwetter gelten die amtlichen Warnungen auf [dwd.de](https://www.dwd.de/warnungen).

</details>

Die Bilder zeigen Ausschnitte der echten App mit erfundenen Wetterdaten. Karten: OpenFreeMap, © OpenMapTiles, Daten von OpenStreetMap.

## Lizenz

[MIT](LICENSE). Die Schrift Figtree steht unter der [SIL Open Font License](fonts/OFL.txt).
