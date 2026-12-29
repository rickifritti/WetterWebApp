<div align="center">

<img src="icon-180.png" width="96" alt="App-Icon: Kuh mit gelbem Regenhut">

# Moodicator

**Die Wetter-App mit Kühen.**<br>Berta, Hilde und Kalb Flecki stehen auf der Wiese und ziehen an, was das Wetter verlangt.

### [▶ App öffnen](https://rickifritti.github.io/WetterWebApp/)

[iPhone](#auf-dem-iphone) · [Selbst hosten](#auf-den-eigenen-webserver-bringen) · [Datenquellen](#datenquellen) · [Versionen](https://github.com/rickifritti/WetterWebApp/releases)

<img src="docs/bilder/outfits.jpg" alt="Dieselbe Wiese bei Sonne, Regen, Schnee und Sturm, die Kühe tragen jeweils das passende Outfit">

</div>

## Was die Kühe tragen

| Wetter | Outfit |
| --- | --- |
| Sonne | Sonnenbrille, ab 27° mit Strohhut |
| Regen und Gewitter | Gelber Regenhut und Gummistiefel |
| Schnee und Kälte | Pudelmütze und Schal |
| Hagel | Kochtopf |
| Sturm | Fliegerbrille |
| Nebel | Stirnlampe |
| Nacht | Schlafmütze |

Zieh Flecki über die Wiese und reise durch die nächsten 24 Stunden, die Herde zieht sich dabei um. Tippst du eine Kuh an, muht sie. Unter **Outfits** kannst du alles anprobieren.

Die **Kuh-Laune** zeigt als Milchflasche, wie gut die Herde drauf ist: 100 % bei trockenem, mildem Wetter, Abzug gibt es für alles, was eine Kuh stört.

## Was sonst drinsteckt

- **Vorhersage** für die nächsten Tage mit Stundenwerten, **Regenradar** und aktuelle **Messwerte**
- **Luftqualität, UV-Index und Pollenflug**
- **Wetterwarnungen** des Deutschen Wetterdienstes
- **Tipps für den Tag:** Regen, passende Kleidung und die beste Zeit draußen
- **Rückblick** auf die letzten 30 Tage, Ausblick auf die nächsten 7
- **Orte** suchen, merken und als Link teilen
- **Helles und dunkles Design**
- **Rohdaten** der Messstation als Tabelle, JSON oder CSV

## Auf dem iPhone

1. [Die App](https://rickifritti.github.io/WetterWebApp/) in Safari öffnen.
2. Auf **Teilen** tippen und **Zum Home-Bildschirm** wählen.
3. Mit **Hinzufügen** bestätigen.

Danach startet sie im Vollbild mit eigenem Icon. Tippe auf **Neigen**, dann bewegt sich die Landschaft mit dem iPhone und die Kühe schauen mit.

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

Die Schriften [Figtree](https://github.com/erikdkennedy/figtree) und [Bagel Fat One](https://github.com/JAMO-TYPEFACE/BagelFat) liegen im Ordner `fonts` (SIL Open Font License) und werden nicht von Google geladen. MapLibre kommt von jsDelivr. Die Pollenstufen folgen den [Belastungsklassen von MeteoSchweiz](https://www.meteoschweiz.admin.ch/dam/jcr:5a46f08a-68a1-413c-9718-821e27540b27/Belastungsklassen-allergener-Pollenarten_D.pdf).

## Datenschutz

Gemerkte Orte bleiben im Browser gespeichert. Die Neigung des Handys wird nur für die Bewegung der Landschaft genutzt und nirgendwohin gesendet. Suchbegriffe und Koordinaten gehen an die oben genannten Dienste, damit sie die passenden Daten liefern können. Es gibt kein Tracking und keine Cookies. Die App unter `github.io` liegt bei GitHub, Karten und MapLibre kommen von OpenFreeMap und jsDelivr. Diese Anbieter sehen wie bei jeder Website deine IP-Adresse.

<details>
<summary><b>Bekannte Grenzen</b></summary>

- UV-Index und Pollen sind berechnet, nicht vor Ort gemessen. Hasel und einige andere Pollenarten fehlen.
- Nicht jede Station misst alles. An manchen Orten, zum Beispiel in Münster, fehlen Sonnenstunden und Einstrahlung.
- Die Luftqualität ist in einem Raster von rund 10 km berechnet. Direkt an großen Straßen kann die Luft schlechter sein.
- Bei Unwetter gelten die amtlichen Warnungen auf [dwd.de](https://www.dwd.de/warnungen).

</details>

## Lizenz

[MIT](LICENSE). Die Schriften stehen unter der SIL Open Font License ([Figtree](fonts/OFL.txt), [Bagel Fat One](fonts/OFL-BagelFatOne.txt)).
