import { applyFilters, filtersHtml } from '../filters';
import { laneGraphHtml, laneHeaderHtml } from '../graph';
import { esc, primaryUniverse } from '../labels';
import { prerequisites } from '../paths';
import type { AppState } from '../state';
import type { AppData } from '../types';
import { detailHtml, seenToggleHtml } from './detail';

const LEGEND = `<div class="legend" aria-label="Legende">
  <span><svg width="16" height="16" aria-hidden="true"><circle cx="8" cy="8" r="6" fill="#b8b3aa"/></svg>Hauptspur</span>
  <span><svg width="16" height="16" aria-hidden="true"><circle cx="8" cy="8" r="5" fill="none" stroke="#b8b3aa" stroke-width="2.5"/></svg>Nebenspur</span>
  <span><svg width="16" height="16" aria-hidden="true"><circle cx="8" cy="8" r="6" fill="none" stroke="#b8b3aa" stroke-width="1.75" stroke-dasharray="2.5 2.5"/></svg>Cameo</span>
  <span><svg width="26" height="16" aria-hidden="true"><path d="M2 8H24" stroke="#b8b3aa" stroke-width="2" stroke-dasharray="6 5"/></svg>überbrückt</span>
  <span><svg width="26" height="16" aria-hidden="true"><path d="M2 8H24" stroke="#b8b3aa" stroke-width="2" stroke-dasharray="2 4" stroke-linecap="round"/></svg>Verweis</span>
</div>`;

export function timelineHtml(data: AppData, s: AppState, selected: string | undefined, mobile: boolean): string {
  const { titles, relations } = applyFilters(data, s.filters, s.query);
  const summary = `<strong>${titles.length} Titel</strong> · ${relations.length} Verbindungen · ${relations.filter((r) => r.derived).length} überbrückt`;
  const empty = titles.length ? '' : '<p class="empty">Keine Titel passen zu diesen Filtern.</p>';
  const ctx = { spoilers: s.filters.spoilers, revealed: s.revealed, scope: s.scope };

  if (!mobile) {
    const lanes = data.universes.filter((u) => s.filters.universes.has(u.id)).map((u) => u.id);
    const sel = selected ? data.byId.get(selected) : undefined;
    return `<div class="timeline">
      <aside class="filters" aria-label="Filter">${filtersHtml(data, s.filters, summary)}</aside>
      <section class="graph-col" aria-label="Zeitleiste">${LEGEND}${laneHeaderHtml(data, lanes, 28)}
        ${empty}${laneGraphHtml(data, titles, relations, { lanes, laneWidth: 28, rowHeight: 58, selected })}</section>
      <aside class="detail" aria-label="Details">${sel ? detailHtml(data, sel, ctx, false)
        : '<div class="overline">Details</div><p class="muted">Wähle links einen Titel, um zu sehen, was du vorher schauen solltest und wie es weitergeht.</p>'}</aside>
    </div>`;
  }

  const used = new Set(titles.flatMap((t) => t.appearances.map((a) => a.universe)));
  const lanes = data.universes.filter((u) => used.has(u.id) && s.filters.universes.has(u.id)).map((u) => u.id);
  const f = s.filters;
  const quick = [
    `<button class="chip${f.seen === 'unseen' ? ' on' : ''}" aria-pressed="${f.seen === 'unseen'}" data-action="seen-filter" data-arg="${f.seen === 'unseen' ? 'all' : 'unseen'}">Noch nicht gesehen</button>`,
    `<button class="chip${f.multiverseOnly ? ' on' : ''}" aria-pressed="${f.multiverseOnly}" data-action="multiverse">Nur Multiversum</button>`,
    `<button class="chip${f.spoilers ? ' on' : ''}" aria-pressed="${f.spoilers}" data-action="spoilers">Spoiler zeigen</button>`,
    `<button class="chip${f.types.size === 1 && f.types.has('film') ? ' on' : ''}" aria-pressed="${f.types.size === 1 && f.types.has('film')}" data-action="only-films">Nur Filme</button>`,
  ].join('');
  const dots = lanes.map((u) => `<span class="lane-dot" style="width:15px" title="${esc(data.universeById.get(u)!.label)}"><span class="dot" style="background:${data.universeById.get(u)!.color}"></span></span>`).join('');
  return `<div class="m-timeline">
    <div class="m-chips" role="group" aria-label="Schnellfilter">${quick}</div>
    <div class="m-summary small muted">${summary}</div>
    <div class="m-lanes">${dots}<span class="small faint">${lanes.length} von ${data.universes.length} Welten sichtbar</span></div>
    ${empty}${laneGraphHtml(data, titles, relations, { lanes, laneWidth: 15, rowHeight: 54, selected: s.sheet ?? undefined, compact: true })}
    ${s.sheet ? sheetHtml(data, s.sheet) : ''}
    ${s.filterSheet ? `<div class="scrim" data-action="close-filters"></div>
      <section class="sheet filter-sheet" role="dialog" aria-modal="true" aria-label="Filter">
        ${filtersHtml(data, s.filters, summary)}<button class="btn primary full" data-action="close-filters">Fertig</button></section>` : ''}
  </div>`;
}

function sheetHtml(data: AppData, id: string): string {
  const t = data.byId.get(id)!;
  const must = prerequisites(data.relations, data.byId, id).must.length;
  const cameos = t.appearances.filter((a) => a.role !== 'primary').map((a) => data.universeById.get(a.universe)!.label);
  return `<div class="scrim" data-action="close-sheet"></div>
  <section class="sheet" role="dialog" aria-modal="true" aria-labelledby="sheet-title">
    <div class="grip" aria-hidden="true"></div>
    <div class="row-between"><div class="overline">Nr. ${t.order}${t.multiverse_relevant ? ' · Multiversum-Knoten' : ''}</div>
      <button class="icon-btn" data-action="close-sheet" aria-label="Schließen">✕</button></div>
    <div id="sheet-title" class="sheet-title">${esc(t.title_de)}</div>
    <div class="small muted">${esc(data.universeById.get(primaryUniverse(t))!.label)}${cameos.length ? ` · auch: ${esc(cameos.join(', '))}` : ''}</div>
    ${seenToggleHtml(id)}
    <div class="sheet-actions"><a class="btn" href="#/pfad/${esc(id)}">${must} Pflicht-Vorgänger</a><a class="btn primary" href="#/titel/${esc(id)}">Details</a></div>
  </section>`;
}

