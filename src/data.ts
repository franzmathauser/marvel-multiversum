import type { AppData, Character, CharacterAppearance, Relation, Section, Title, TitleLinks, Universe } from './types';

interface MainFile { sections: Section[]; universes: Universe[]; titles: Title[]; relations: Relation[] }
interface CharactersFile { characters?: Character[]; appearances?: CharacterAppearance[] }

/** files: JSON contents keyed by file name (e.g. "links-a.json"). Optional files may be missing or empty. */
export function buildAppData(files: Record<string, unknown>): AppData {
  const main = files['marvel-multiverse.json'] as MainFile | undefined;
  if (!main?.titles) throw new Error('data/marvel-multiverse.json fehlt');
  const chars = (files['characters.json'] ?? {}) as CharactersFile;
  const links: Record<string, TitleLinks> = {};
  for (const name of Object.keys(files).filter((n) => /^links-.*\.json$/.test(n)).sort()) {
    Object.assign(links, files[name] ?? {});
  }
  const titles = [...main.titles].sort((a, b) => a.order - b.order);
  const characters = chars.characters ?? [];
  return {
    sections: main.sections,
    universes: main.universes,
    titles,
    relations: main.relations,
    characters,
    charApps: chars.appearances ?? [],
    links,
    byId: new Map(titles.map((t) => [t.id, t])),
    universeById: new Map(main.universes.map((u) => [u.id, u])),
    characterById: new Map(characters.map((c) => [c.id, c])),
  };
}

export function loadAppData(): AppData {
  // eager glob: files that do not exist yet simply are not in the map, so the build never breaks on them
  const mods = import.meta.glob<{ default: unknown }>('../data/*.json', { eager: true });
  const files: Record<string, unknown> = {};
  for (const [path, mod] of Object.entries(mods)) files[path.split('/').pop()!] = mod.default;
  return buildAppData(files);
}
