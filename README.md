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

## Hinweis

Inoffizielles Fanprojekt. Nicht mit Marvel oder Disney verbunden. Daten: eigene Recherche.
