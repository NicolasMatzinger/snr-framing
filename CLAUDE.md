# DSO Framing – Übergabe

Web-App (eine HTML-Datei) zum Framen von Supernova-Überresten (SNR) am Android-Handy, nur für den Eigentümer. Sprache der Oberfläche und der Antworten: Deutsch, Schweizer Schreibweise (ss statt ß).

**Zweck:** Auch schwache Objekte als Ganzes sichtbar machen, damit nicht blind geframt wird. Keine KI-generierten Bilder: Sie würden Strukturen erfinden.

## Aufbau
- `src/app.html`: gesamter Quelltext (HTML, CSS, JS) mit Platzhaltern `/*LIB*/`, `/*CAT*/`, `/*ONGC*/`. **Nur hier ändern.**
- `build.py`: setzt aladin-lite 3.9.5, SNR-Katalog und OpenNGC ein und schreibt `index.html`. **index.html nie von Hand ändern**, aber mit einchecken (GitHub Pages liefert sie aus).
- `data/cat.txt` → `make_snr.py` → `cat.json`: Zeilen `[G-Name, Name, RA°, Dez°, gross′, klein′, Klassiker]`. `data/ongc.txt`: OpenNGC, aus `make_ongc.py`. Beide Skripte im Projektordner starten.
- `tests/`: Bedientests mit simulierten Kartenservern (`mock.py`).

## Arbeitsablauf
1. `npm install` (einmalig), `src/app.html` ändern, `python3 build.py`
2. `python3 tests/test_app.py` muss ohne FEHL durchlaufen
3. committen und auf `main` pushen, Pages aktualisiert sich nach 1–2 Minuten

Auf einem Rechner mit Internet zusätzlich gegen die echten Karten prüfen. Neue Bedienfunktionen mit simulierten Berührungen testen, bevor sie als funktionierend gemeldet werden.

## Datenquellen
- Ha/OIII: NSNS DR0.2 (S. Ziegenbalg), HiPS als FITS, in Rayleigh, ca. 10″, nur nördlich von −16°. Mehrere Server in `L.*.u`, der erste erreichbare gewinnt. Lizenz CC BY-NC-SA 4.0
- RGB: DSS2 (CDS). Staubansicht: NSNS-Falschfarbenbild `hbr8`, vor allem nützlich für Dunkelwolken
- SNR: D. A. Green, Version Oktober 2024, 101 Objekte (südlich nur Auswahl ab 20′ und nördlich −20°). Weitere Objekte: OpenNGC (CC BY-SA 4.0)
- Sh2: Sharpless 1959, VizieR VII/20: `data/sh2.tsv` → `make_sh2.py` → `data/sh2.txt`, wird in `build.py` an OpenNGC angehängt
- Aladin Lite (LGPL 3): Logo unten rechts muss sichtbar bleiben

## Voreinstellungen
647 mm (840 × 0.77, rechnerisch, nicht gemessen), 6252 × 4176 Pixel zu 3.76 µm → 2.08° × 1.39°. Standort Trevinca 42.22° N, 7.01° W (Schätzung), La Palma als zweiter. Höhenlimite 25°.

## Stolperfallen
- `lockNorthUp` schaltet das Zwei-Finger-Zoomen von Aladin ab, darum eigene Behandlung (`pz`, `zoomTo`).
- Aladin greift auf `localStorage` zu. `build.py` leitet das um, weil gesperrter Speicher sonst den Start abbricht. Dort wird auch das WASM ohne fetch geladen.
- `maxOrder` muss nach `await h.query` gesetzt werden, die HiPS-Eigenschaften überschreiben es sonst.
- `add(k)` und `photo()` haben Schutz gegen überholte asynchrone Aufrufe (`d.tk`, `busy`). Beibehalten.
- Glätten = gröbere Kartenstufe (`maxO`) plus CSS-Unschärfe (`soft`).
- Gespeicherte Einstellungen laufen durch `clean()`. Neue Felder in `DEF` und `LIM` eintragen, sonst gehen sie beim Laden verloren.
- «Eigener Standort» rechnet ab Sonnenmittag, zeigt aber Handyzeit.
- OpenNGC-Positionen sind bei grossen Nebeln teils versetzt. Korrekturen stehen in `dir()`.

## Geprüft
Zeiten und Höhen gegen Astropy, Dämmerung gegen Telescopius (±1 min). Auf dem Handy bestätigt: Karten, Glätten, Zoomen, Suche.

## Offene Ideen
- «Ha scharf»: IPHAS DR2, `https://alasky.cds.unistra.fr/IPHAS/DR2/halpha`, ca. 1″, nur |b| < 5° (71 der 101 Objekte), Sterne enthalten, nur für helle Strukturen beim Hineinzoomen
- Popularität ist eine Schätzung (`POP`), keine Statistik
