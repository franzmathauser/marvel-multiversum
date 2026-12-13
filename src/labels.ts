import type { Title } from './types';

export const TYPE_DE: Record<Title['type'], string> = {
  film: 'Film', series: 'Serie', short: 'Kurzfilm', animated_series: 'Animationsserie', special: 'Special',
};
export const PLAT_DE: Record<Title['platform'], string> = {
  cinema: 'Kino', disney_plus: 'Disney+', netflix_original: 'Netflix', bonus_material: 'Bonusmaterial',
};
export const ROLE_DE = { primary: 'Hauptspur', secondary: 'Nebenspur', cameo: 'Cameo', reference: 'Verweis' } as const;
export const RTYPE_DE = { continuation: 'Fortsetzung', crossover: 'Crossover', reference: 'Verweis' } as const;
export const MECH_DE: Record<string, string> = {
  plot: 'Handlung', post_credit: 'Abspann', cameo: 'Cameo', dialogue: 'Dialog',
  archive_footage: 'Archivmaterial', re_release_scene: 'Zusatzszene', indirect: 'indirekt',
};

const deDate = (iso: string | null) => iso ? iso.split('-').reverse().join('.') : 'angekündigt';
export const upcoming = (t: Title) => t.status === 'upcoming';
/** HTML: plain meta text, plus a "Kinostart" badge for titles not yet released. */
export const metaLine = (t: Title) => `${TYPE_DE[t.type]} · ${t.release_year ?? 'o. J.'} · ${PLAT_DE[t.platform]}` +
  (upcoming(t) ? ` <span class="badge">Kinostart ${deDate(t.release_date)}</span>` : '');

export function primaryUniverse(t: Title): string {
  return (t.appearances.find((a) => a.role === 'primary') ?? t.appearances[0]).universe;
}

const ESC: Record<string, string> = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const esc = (s: unknown) => String(s ?? '').replace(/[&<>"']/g, (c) => ESC[c]);
