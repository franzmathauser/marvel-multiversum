import { describe, expect, it } from 'vitest';
import { buildAppData } from '../src/data';
import { pathDag, prerequisites } from '../src/paths';
import main from '../data/marvel-multiverse.json';
import type { Relation, Title } from '../src/types';

const rel = (id: string, from: string, to: string, strength: Relation['strength'] = 'essential'): Relation =>
  ({ id, type: 'continuation', from, to, mechanism: 'plot', strength, spoiler: false, certainty: 'confirmed' });
const title = (id: string, order: number) => ({ id, order }) as Title;
const byId = new Map(['a', 'b', 'c', 'd', 't'].map((id, i) => [id, title(id, i + 1)]));

describe('buildAppData', () => {
  it('works without characters and link files', () => {
    const d = buildAppData({ 'marvel-multiverse.json': main });
    expect(d.titles).toHaveLength(110);
    expect(d.characters).toEqual([]);
    expect(d.links).toEqual({});
    expect(d.byId.get(d.titles[0].id)).toBe(d.titles[0]);
  });
  it('merges links-a and links-b, tolerating an empty file', () => {
    const l = (url: string) => ({ imdb_id: null, imdb_url: url, trailer_url: null, trailer_lang: null });
    const d = buildAppData({ 'marvel-multiverse.json': main, 'links-a.json': { x: l('a') }, 'links-b.json': { y: l('b') } });
    expect(Object.keys(d.links).sort()).toEqual(['x', 'y']);
    expect(buildAppData({ 'marvel-multiverse.json': main, 'links-b.json': {} }).links).toEqual({});
  });
});

describe('media and character images (B4)', () => {
  it('yields empty records without the files and drops URLs outside the allowed https hosts', () => {
    const none = buildAppData({ 'marvel-multiverse.json': main });
    expect(none.media).toEqual({});
    expect(none.charImages).toEqual({});
    const d = buildAppData({
      'marvel-multiverse.json': main,
      'media-a.json': { x: { tmdb_id: 1, poster_url: 'https://image.tmdb.org/t/p/w500/a.jpg', fsk: 12 } },
      'media-b.json': { y: { tmdb_id: 2, poster_url: 'https://evil.example/t/p/w500/a.jpg', fsk: 7 } },
      'character-images-a.json': { c: { image_url: 'http://static.wikia.nocookie.net/a.png', page_url: 'https://marvel.fandom.com/wiki/C' } },
    });
    expect(d.media.x).toMatchObject({ poster_url: 'https://image.tmdb.org/t/p/w500/a.jpg', fsk: 12 });
    expect(d.media.y).toMatchObject({ poster_url: null, fsk: null });
    expect(d.charImages.c).toMatchObject({ image_url: null, page_url: 'https://marvel.fandom.com/wiki/C' });
  });
});

describe('character profiles', () => {
  it('yields {} without the files and ignores entries without string abilities', () => {
    expect(buildAppData({ 'marvel-multiverse.json': main }).profiles).toEqual({});
    const d = buildAppData({
      'marvel-multiverse.json': main,
      'character-profiles-a.json': { x: { abilities: 42, weaknesses: 'w' }, y: { abilities: ` ${'a'.repeat(500)} `, weaknesses: null } },
    });
    expect(Object.keys(d.profiles)).toEqual(['y']);
    expect(d.profiles.y).toEqual({ abilities: 'a'.repeat(400), weaknesses: null });
  });
});

describe('prerequisites', () => {
  it('dedupes per predecessor (essential wins) and sorts by order', () => {
    const p = prerequisites([rel('1', 'c', 't', 'helpful'), rel('2', 'a', 't', 'helpful'), rel('3', 'c', 't')], byId, 't');
    expect(p.all.map((r) => r.id)).toEqual(['2', '3']);
    expect(p.must.map((r) => r.from)).toEqual(['c']);
  });
});

describe('pathDag', () => {
  // a -> b -> t, a -> t (shortcut), d -> b helpful, c unrelated
  const rels = [rel('ab', 'a', 'b'), rel('bt', 'b', 't'), rel('at', 'a', 't'), rel('db', 'd', 'b', 'helpful'), rel('cx', 'c', 'a', 'helpful')];
  it('layers by longest path so every edge points right', () => {
    const { column, edges } = pathDag(rels, 't', 'must');
    expect(Object.fromEntries(column)).toEqual({ t: 0, b: 1, a: 2 });
    for (const e of edges) expect(column.get(e.from)!).toBeGreaterThan(column.get(e.to)!);
  });
  it('respects scope and depth', () => {
    expect([...pathDag(rels, 't', 'all').column.keys()].sort()).toEqual(['a', 'b', 'c', 'd', 't']);
    expect([...pathDag(rels, 't', 'all', 1).column.keys()].sort()).toEqual(['a', 'b', 't']);
  });
  it('runs on the real data without cycles', () => {
    const d = buildAppData({ 'marvel-multiverse.json': main });
    const { column } = pathDag(d.relations, 'nwh', 'all');
    expect(column.get('nwh')).toBe(0);
    expect(column.size).toBeGreaterThan(3);
  });
});

describe('spoiler-safe path (A4)', () => {
  it('drops spoiler relations from the DAG unless spoilers are shown', async () => {
    const { spoilerSafe } = await import('../src/paths');
    const rels = [rel('bt', 'b', 't'), { ...rel('at', 'a', 't'), spoiler: true }];
    expect([...pathDag(spoilerSafe(rels, false), 't', 'must').column.keys()].sort()).toEqual(['b', 't']);
    expect([...pathDag(spoilerSafe(rels, true), 't', 'must').column.keys()].sort()).toEqual(['a', 'b', 't']);
  });
});

describe('lane graph (S2)', () => {
  it('draws every bridged connection the summary counts, including same-lane ones', async () => {
    (globalThis as { window?: unknown }).window ??= { addEventListener() {} }; // store.ts listens for storage events
    const { applyFilters, defaultFilters } = await import('../src/filters');
    const { laneGraphHtml } = await import('../src/graph');
    const d = buildAppData({ 'marvel-multiverse.json': main });
    const f = { ...defaultFilters(d), types: new Set(['film'] as const) };
    const { titles, relations } = applyFilters(d, f, '');
    const derived = relations.filter((r) => r.derived).length;
    expect(derived).toBeGreaterThan(0);
    const html = laneGraphHtml(d, titles, relations, { lanes: d.universes.map((u) => u.id), laneWidth: 28, rowHeight: 58 });
    expect(html.match(/class="derived"/g)?.length).toBe(derived);
  });
});
