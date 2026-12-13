# Marvel Multiversum

Interaktive Watch-Zeitleiste für das Marvel-Multiversum: 110 Titel, 10 Universen als Spuren, Crossover und Pflicht-Vorgänger („Was muss ich vorher sehen?“). Statische Website (Vite + TypeScript, ohne Framework, ohne Backend), live unter <https://franzmathauser.github.io/marvel-multiversum/>.

Der „Gesehen“-Status bleibt nur in deinem Browser (localStorage).

## Lokal entwickeln

```sh
npm install
npm run dev      # Entwicklungsserver
npm test         # Tests (vitest)
npm run build    # Typprüfung + Build nach dist/
npm run preview  # Build lokal ansehen
```

Jeder Push auf `main` baut die Seite und veröffentlicht sie über GitHub Pages (`.github/workflows/deploy.yml`).

## Daten

| Datei | Inhalt |
|---|---|
| `data/marvel-multiverse.json` | Titel, Universen, Abschnitte, Verbindungen (siehe `data/DATENMODELL.md`) |
| `data/multiverse-filter.js` | Filter mit Überbrückung ausgeblendeter Titel |
| `data/characters.json` | Figuren und ihre Auftritte (optional) |
| `data/links-*.json` | IMDb- und Trailer-Links je Titel-ID (optional, werden zusammengeführt) |

Fehlen optionale Dateien, läuft die Seite trotzdem: Trailer- und IMDb-Knöpfe fallen dann auf eine Suche zurück.

### Herkunft und Genauigkeit

- `data/characters.json` wird von `research/build_chars.py` erzeugt (`python3 research/build_chars.py`). Änderungen an Figuren dort vornehmen, nicht im JSON. Titel von 2026 (u. a. Doomsday, Encore, VisionQuest, Brand New Day) beruhen auf wenigen Quellen; Doomsday-Auftritte sind als `announced` markiert.
- `data/links-*.json`: IMDb-IDs über die IMDb-Suche, Trailer über YouTube-Suche und oEmbed geprüft. „Deutsch“ ist aus Kanal und Videotitel abgeleitet, nicht angehört. Inoffizielle Uploads (meist KinoCheck) sind im Feld `note` markiert; ohne deutschen Trailer steht `trailer_lang: "en"`, die One-Shots haben keinen Trailer.

## Hinweis

Inoffizielles Fanprojekt. Nicht mit Marvel oder Disney verbunden. Daten: eigene Recherche.
