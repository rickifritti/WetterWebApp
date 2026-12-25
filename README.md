<img src="icon-180.png" width="90" alt="App-Icon">

# WetterWebApp

Wetter für Deutschland im Browser: Vorhersage, Regenradar, Warnungen, Luftqualität und mehr. Ohne Installation, ohne Konto, ohne Werbung. Auf dem iPhone liegt sie wie eine App auf dem Home-Bildschirm.

**[App öffnen](https://rickifritti.github.io/WetterWebApp/)** · [Auf dem iPhone installieren](#auf-dem-iphone-installieren) · [Auf den eigenen Webserver bringen](#auf-den-eigenen-webserver-bringen) · [Versionen](https://github.com/rickifritti/WetterWebApp/releases)

<img src="docs/bilder/zeitreise.webp" alt="Der Regler wandert über den Hügel: Die Sonne geht unter, der Mond zieht vorbei, nach einem sonnigen Morgen kommt ein Gewitter">

## Die Landschaft ist die Vorhersage

Die Kante des vorderen Hügels zeigt die Temperatur der nächsten 24 Stunden. Zieh darüber, und du reist durch den Tag: Sonne und Mond wandern, Wolken ziehen auf, es regnet oder schneit, und nachts geht im Haus das Licht an. Der Knopf **24 Stunden abspielen** macht das von allein.

Hügel, Wolken und Sterne liegen in Ebenen, die sich mit der Maus oder beim Neigen des Handys gegeneinander verschieben. Das Licht des Himmels scheint durch die Glaskarten der ganzen Seite.

Der Himmel richtet sich nach Messwerten und Vorhersage. Der Mond hat die richtige Phase, und die Windräder drehen sich so schnell, wie der Wind weht. Unter **Himmel testen** am Seitenende lassen sich alle Wetterlagen durchschalten.

| Sonnenuntergang | Gewitter |
|---|---|
| <img src="docs/bilder/himmel-sonnenuntergang.webp" alt="Abendhimmel mit rosa Wolken über den Hügeln"> | <img src="docs/bilder/himmel-gewitter.webp" alt="Dunkle Wolken mit Regen, Wind und Blitz"> |

| Schnee | Weihnachtszeit |
|---|---|
| <img src="docs/bilder/himmel-schnee.webp" alt="Verschneite Hügel, Schneeflocken und ein Haus mit rauchendem Schornstein"> | <img src="docs/bilder/himmel-weihnachten.webp" alt="Klare Nacht mit Vollmond, ein Tannenbaum trägt eine Lichterkette"> |

## Funktionen

- **Ortssuche** nach Name oder Postleitzahl, per Standort und mit gemerkten Orten
- **Auf einen Blick:** Regen, passende Kleidung, beste Zeit draußen und Hinweise auf Wind, Frost oder Hitze
- **Vorhersage** für die nächsten Tage. Ein Klick auf einen Tag klappt seine Stunden auf.
- **Regenradar** im Umkreis von 100 km und **Wetterwarnungen** des Deutschen Wetterdienstes
- **Messwerte** der nächsten Station mit strömendem Windkompass, Sonnenbogen und Mond in seiner echten Phase, auch als Tabelle, JSON oder CSV
- **Luftqualität** mit Karte und Verlauf über 24 Stunden, dazu **UV-Index und Pollenflug**
- **Balkonkraftwerk:** geschätzter Ertrag, passend zu Leistung, Ausrichtung, Neigung und Schatten
- **Rückblick** auf die letzten 30 Tage und Ausblick auf die nächsten 7 Tage
- **Teilen-Link** zu jedem Ort, helles und dunkles Design

## Ein Blick in die App

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/bilder/uebersicht-dunkel.webp">
  <img src="docs/bilder/uebersicht.webp" alt="Startseite mit Landschaft, Temperaturkurve und Tipps für den Tag">
</picture>

| Tage und Regenradar | Messwerte |
|---|---|
| <img src="docs/bilder/tage.webp" alt="Tagesliste mit aufgeklappten Stunden, daneben das Regenradar um Berlin"> | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/bilder/messwerte-dunkel.webp"><img src="docs/bilder/messwerte.webp" alt="Kacheln für Wind, Sonne, Mond, Luftfeuchte, Luftdruck, Niederschlag und Sichtweite"></picture> |

| Luftqualität | Rückblick |
|---|---|
| <img src="docs/bilder/luft.webp" alt="Luftqualitätsindex mit Schadstoffen und Karte"> | <img src="docs/bilder/verlauf.webp" alt="Temperaturverlauf mit Reitern für Niederschlag, Sonne, Luftdruck und Wind"> |

| UV-Index und Pollen | Balkonkraftwerk |
|---|---|
| <img src="docs/bilder/gesundheit.webp" alt="UV-Index mit Empfehlung und Pollenflug nach Arten"> | <img src="docs/bilder/balkon.webp" alt="Aktuelle Leistung, Tagesertrag und beste Zeit für die Waschmaschine"> |

## Auf dem iPhone installieren

1. [Die App](https://rickifritti.github.io/WetterWebApp/) in Safari öffnen.
2. Auf **Teilen** tippen und **Zum Home-Bildschirm** wählen.
3. Mit **Hinzufügen** bestätigen.

Danach startet sie im Vollbild mit eigenem Icon. Mit dem Knopf **Neigen** erlaubst du, dass die Landschaft auf Bewegungen des iPhones reagiert.

<p>
  <img src="docs/bilder/iphone-start.webp" width="30%" alt="Startseite auf dem iPhone">
  <img src="docs/bilder/iphone-tage.webp" width="30%" alt="Die nächsten Tage auf dem iPhone">
  <img src="docs/bilder/iphone-messwerte.webp" width="30%" alt="Messwerte auf dem iPhone">
</p>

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

## Bekannte Grenzen

- UV-Index und Pollen sind berechnet, nicht vor Ort gemessen. Hasel und einige andere Pollenarten fehlen.
- Nicht jede Station misst alles. An manchen Orten, zum Beispiel in Münster, fehlen Sonnenstunden und Einstrahlung. Das Balkonkraftwerk beginnt dort erst mit dem nächsten Tag.
- Die Luftqualität ist in einem Raster von rund 10 km berechnet. Direkt an großen Straßen kann die Luft schlechter sein.
- Der Ertrag des Balkonkraftwerks ist eine Schätzung.
- Bei Unwetter gelten die amtlichen Warnungen auf [dwd.de](https://www.dwd.de/warnungen).

Die Bilder zeigen die echte App mit erfundenen Wetterdaten. Karten: OpenFreeMap, © OpenMapTiles, Daten von OpenStreetMap.

## Lizenz

[MIT](LICENSE). Die Schrift Figtree steht unter der [SIL Open Font License](fonts/OFL.txt).
