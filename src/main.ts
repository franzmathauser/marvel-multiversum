import '@fontsource/bebas-neue';
import '@fontsource/inter/400.css';
import '@fontsource/inter/600.css';
import '@fontsource/inter/700.css';
import './styles.css';
import { loadAppData } from './data';
import { defaultFilters, toggleIn } from './filters';
import { initialState } from './state';
import { onSeenChange, toggleSeen } from './store';
import type { RelationType, Title } from './types';
import { renderCharacters } from './views/characters';
import { detailHtml } from './views/detail';
import { pathOverlayHtml } from './views/path';
import { timelineHtml } from './views/timeline';

const data = loadAppData();
const state = initialState(data);
const view = document.getElementById('view')!;
const overlay = document.getElementById('overlay')!;
const search = document.getElementById('search') as HTMLInputElement;
const mq = matchMedia('(max-width: 899px)');

type Route = { name: 'timeline' | 'titel' | 'pfad' | 'figuren'; id?: string };
function route(): Route {
  const [, name, id] = location.hash.split('?')[0].split('/');
  if (name === 'figuren') return { name };
  if ((name === 'titel' || name === 'pfad') && id && data.byId.has(decodeURIComponent(id))) return { name, id: decodeURIComponent(id) };
  return { name: 'timeline' };
}

function render() {
  const r = route();
  const mobile = mq.matches;
  // re-rendering replaces the DOM; remember which control had focus so keyboard users keep their place
  const a = document.activeElement as HTMLElement | null;
  const focusKey = a?.dataset.action ? [a.dataset.action, a.dataset.arg ?? ''] : null;

  document.querySelectorAll<HTMLElement>('[data-nav]').forEach((el) => {
    const on = el.dataset.nav === (r.name === 'figuren' ? 'figuren' : 'timeline');
    el.classList.toggle('active', on);
    on ? el.setAttribute('aria-current', 'page') : el.removeAttribute('aria-current');
  });
  document.body.dataset.route = r.name;

  if (r.name === 'figuren') {
    overlay.innerHTML = '';
    renderCharacters(view, data);
    return;
  }
  const ctx = { spoilers: state.filters.spoilers, revealed: state.revealed, scope: state.scope };
  view.innerHTML = mobile && r.name === 'titel'
    ? `<article class="mobile-detail">${detailHtml(data, data.byId.get(r.id!)!, ctx, true)}</article>`
    : timelineHtml(data, state, r.id, mobile);
  overlay.innerHTML = r.name === 'pfad'
    ? pathOverlayHtml(data, data.byId.get(r.id!)!, { scope: state.pathScope, depth: state.pathDepth })
    : '';

  if (focusKey) {
    const sel = `[data-action="${CSS.escape(focusKey[0])}"]` + (focusKey[1] ? `[data-arg="${CSS.escape(focusKey[1])}"]` : '');
    (overlay.querySelector<HTMLElement>(sel) ?? view.querySelector<HTMLElement>(sel))?.focus();
  }
}

const f = () => state.filters;
const actions: Record<string, (arg: string) => void> = {
  'toggle-seen': (id) => toggleSeen(id), // re-render via onSeenChange
  'seen-filter': (v) => { f().seen = v as typeof state.filters.seen; },
  type: (v) => toggleIn(f().types, v as Title['type']),
  platform: (v) => toggleIn(f().platforms, v as Title['platform']),
  universe: (v) => toggleIn(f().universes, v),
  reltype: (v) => toggleIn(f().relTypes, v as RelationType),
  contract: () => { f().contract = !f().contract; },
  spoilers: () => { f().spoilers = !f().spoilers; },
  multiverse: () => { f().multiverseOnly = !f().multiverseOnly; },
  'only-films': () => {
    const only = f().types.size === 1 && f().types.has('film');
    f().types = only ? defaultFilters(data).types : new Set(['film']);
  },
  reset: () => { state.filters = defaultFilters(data); state.query = search.value = ''; },
  reveal: (id) => state.revealed.add(id),
  scope: (v) => { state.scope = v as typeof state.scope; },
  'path-scope': (v) => { state.pathScope = v as typeof state.pathScope; },
  'path-depth': (v) => { state.pathDepth = v === 'all' ? Infinity : Number(v); },
  'close-path': () => closePath(),
  'close-sheet': () => { state.sheet = null; },
  'open-filters': () => {
    state.filterSheet = true; // the sheet lives on the timeline, so jump there first
    if (route().name !== 'timeline') location.hash = '#/';
  },
  'close-filters': () => { state.filterSheet = false; },
};

function closePath() {
  location.hash = `#/titel/${route().id}`;
}

document.addEventListener('click', (e) => {
  const target = e.target as HTMLElement;
  const row = target.closest<HTMLElement>('[data-row]');
  if (row && mq.matches) {
    e.preventDefault(); // mobile: a tap opens the bottom sheet, "Details" leads to the full page
    state.sheet = row.dataset.row!;
    render();
    return;
  }
  const el = target.closest<HTMLElement>('[data-action]');
  const fn = el && actions[el.dataset.action!];
  if (!fn) return;
  e.preventDefault();
  fn(el.dataset.arg ?? '');
  if (el.dataset.action !== 'toggle-seen' && el.dataset.action !== 'close-path') render();
});

document.addEventListener('change', (e) => {
  const el = e.target as HTMLSelectElement;
  if (el.dataset.change === 'character') { f().character = el.value; render(); }
});

document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  if (route().name === 'pfad') closePath();
  else if (state.sheet || state.filterSheet) { state.sheet = null; state.filterSheet = false; render(); }
});

search.addEventListener('input', () => {
  state.query = search.value;
  if (route().name === 'figuren') location.hash = '#/';
  else render();
});

window.addEventListener('hashchange', () => {
  state.sheet = null;
  render();
  const r = route();
  if (r.name === 'figuren' || (mq.matches && r.name === 'titel')) window.scrollTo(0, 0);
});
mq.addEventListener('change', () => route().name !== 'figuren' && render());
onSeenChange(() => route().name !== 'figuren' && render());
render();
