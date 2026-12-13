# Marvel Multiversum

Interaktive Watch-Zeitleiste für das Marvel-Multiversum: 110 Titel, 10 Universen als Spuren, Crossover und Pflicht-Vorgänger („Was muss ich vorher sehen?“). Statische Website (Vite + TypeScript, ohne Framework, ohne Backend), live unter <https://franzmathauser.github.io/marvel-multiversum/>.

Der „Gesehen“-Status bleibt nur in deinem Browser (localStorage).

## Tastenkürzel (Desktop)

| Taste | Wirkung |
|---|---|
| `/` | Suche öffnen, vorhandener Text ist markiert (auf „Figuren“ deren Suche) |
| `↑` `↓` | vorheriger / nächster sichtbarer Titel in der Zeitleiste |
| `Esc` | Pfad-Dialog oder Sheet schließen |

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
| `data/media-*.json` | TMDB-ID, Filmplakat-URL und FSK-Freigabe je Titel-ID (optional, werden zusammengeführt) |
| `data/character-images-*.json` | Figurbild und Fandom-Wikiseite je Figuren-ID (optional, werden zusammengeführt) |
| `data/character-profiles-*.json` | Fähigkeiten und Schwächen je Figuren-ID (deutsch, max. ~3 Sätze, Film-/Serienfassung, ohne Spoiler) |

Fehlen optionale Dateien, läuft die Seite trotzdem: Trailer- und IMDb-Knöpfe fallen dann auf eine Suche zurück, Plakate und FSK-Angaben entfallen, Figuren zeigen ihre Initialen. Bild-URLs werden nur übernommen, wenn sie `https` sind und vom erwarteten Host kommen (Plakate: `image.tmdb.org`, Figurbilder: `static.wikia.nocookie.net`, Wikiseiten: `*.fandom.com`); alles andere wird ignoriert.

### Herkunft und Genauigkeit

- `data/characters.json` wird von `research/build_chars.py` erzeugt (`python3 research/build_chars.py`). Änderungen an Figuren dort vornehmen, nicht im JSON. Titel von 2026 (u. a. Doomsday, Encore, VisionQuest, Brand New Day) beruhen auf wenigen Quellen; Doomsday-Auftritte sind als `announced` markiert.
- `data/links-*.json`: IMDb-IDs über die IMDb-Suche, Trailer über YouTube-Suche und oEmbed geprüft. „Deutsch“ ist aus Kanal und Videotitel abgeleitet, nicht angehört. Inoffizielle Uploads (meist KinoCheck) sind im Feld `note` markiert; ohne deutschen Trailer steht `trailer_lang: "en"`, die One-Shots haben keinen Trailer.
- `data/media-*.json`: Plakate von TMDB (`poster_lang` sagt, ob das Plakat deutsch oder englisch ist). Die FSK-Freigabe stammt aus der in `fsk_source` genannten Quelle; Titel ohne bekannte Freigabe haben `fsk: null` und bleiben beim Filter „Bis FSK“ immer sichtbar.
- `research/char-review/part-*.json`: Prüfung aller Figurenzuordnungen durch fünf Agenten (je 22 Titel); die übernommenen Korrekturen stehen in `research/build_chars.py`.
- `data/character-profiles-*.json`: aus Wissen der Recherche-Agenten, unsichere und neuere Figuren per Websuche geprüft (`confidence`, `source`). Nicht von Hand gegengelesen.
- `data/character-images-*.json`: Bilder aus Fandom-Fanwikis, direkt vom Fandom-CDN geladen. Der Browser schickt dabei nur die Herkunft der Seite als Referrer mit (`referrerpolicy="origin"`); ohne Referrer lehnt Fandom die Bilder ab.

## Hinweis

Inoffizielles Fanprojekt. Nicht mit Marvel oder Disney verbunden. Daten: eigene Recherche.

Filmplakate: TMDB. Dieses Produkt nutzt TMDB-Daten, ist aber nicht von TMDB unterstützt oder zertifiziert.

Figurbilder: Fandom-Fanwikis, © der jeweiligen Rechteinhaber.
