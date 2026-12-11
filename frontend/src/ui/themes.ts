import { emit } from '../events';

export interface ThemeProfile { label: string; vars: Record<string, string>; light?: boolean; oled?: boolean }

export const THEMES: Record<string, ThemeProfile> = {
  'form-dark': { label: 'FORM-DARK', oled: true, vars: { '--bg-primary': '#000000', '--bg-secondary': '#000000', '--bg-tertiary': '#141414', '--bg-node': '#000000', '--border-color': '#262626', '--border-light': '#3a3a3a', '--text-primary': '#ededed', '--text-secondary': '#a6a6a6', '--text-muted': '#858585', '--canvas-bg': '#000000', '--grid-color': '#262626' } },
  'studio': { label: 'Studio Dark', vars: { '--bg-primary': '#111111', '--bg-secondary': '#17151b', '--bg-tertiary': '#222127', '--border-color': '#2a2a2a', '--border-light': '#34333a', '--text-primary': '#f7f7f7', '--text-secondary': '#a4a4a4', '--text-muted': '#8a8a8b', '--canvas-bg': '#1c1b1d', '--grid-color': '#5e5e60', '--bg-node': '#191919' } },
  'nodemode-dark': { label: 'NodeMode Dark', vars: { '--bg-primary': '#0a0a0a', '--bg-secondary': '#121218', '--bg-tertiary': '#1a1a24', '--border-color': '#2a2a35', '--border-light': '#3a3a48', '--text-primary': '#e8e8ee', '--text-secondary': '#a8a8b8', '--text-muted': '#838393', '--canvas-bg': '#0a0a0a', '--grid-color': 'rgba(255,255,255,0.04)', '--node-shadow': '0 6px 18px rgba(0,0,0,0.45)' } },
  'light': { label: 'Light', light: true, vars: { '--bg-primary': '#ecebe6', '--bg-secondary': '#f7f6f1', '--bg-tertiary': '#e2e0d8', '--bg-node': '#f4f3ed', '--border-color': '#d1cdc1', '--border-light': '#beb9aa', '--text-primary': '#26241d', '--text-secondary': '#4c4a40', '--text-muted': '#646256', '--canvas-bg': '#e7e5dd', '--grid-color': 'rgba(70,60,30,0.10)', '--node-shadow': '0 5px 14px rgba(96,90,70,0.15)' } },
  'github-dark': { label: 'GitHub Dark', vars: { '--bg-primary': '#0d1117', '--bg-secondary': '#161b22', '--bg-tertiary': '#21262d', '--border-color': '#30363d', '--border-light': '#3d444d', '--text-primary': '#e6edf3', '--text-secondary': '#9198a1', '--text-muted': '#878e98', '--canvas-bg': '#0d1117', '--grid-color': 'rgba(230,237,243,0.05)', '--node-shadow': '0 6px 18px rgba(0,0,0,0.5)' } },
  'midnight': { label: 'Midnight Blue', vars: { '--bg-primary': '#0b1020', '--bg-secondary': '#101830', '--bg-tertiary': '#182242', '--border-color': '#25325c', '--border-light': '#324274', '--text-primary': '#e4e9f7', '--text-secondary': '#9fabd0', '--text-muted': '#7f8bb3', '--canvas-bg': '#0b1020', '--grid-color': 'rgba(160,180,255,0.06)', '--node-shadow': '0 8px 22px rgba(0,0,20,0.55)' } },
  'forest': { label: 'Forest', vars: { '--bg-primary': '#0c130e', '--bg-secondary': '#121c15', '--bg-tertiary': '#1a281e', '--border-color': '#2a4030', '--border-light': '#375441', '--text-primary': '#e4efe7', '--text-secondary': '#a4bdac', '--text-muted': '#789381', '--canvas-bg': '#0c130e', '--grid-color': 'rgba(180,230,190,0.05)', '--node-shadow': '0 6px 18px rgba(0,10,0,0.5)' } },
  'ember': { label: 'Ember', vars: { '--bg-primary': '#140d0a', '--bg-secondary': '#1d1310', '--bg-tertiary': '#2a1c16', '--border-color': '#452e22', '--border-light': '#5a3d2e', '--text-primary': '#f2e8e2', '--text-secondary': '#c7ab9c', '--text-muted': '#9f8273', '--canvas-bg': '#140d0a', '--grid-color': 'rgba(255,200,160,0.05)', '--node-shadow': '0 6px 18px rgba(20,5,0,0.55)' } },
  'violet': { label: 'Violet Haze', vars: { '--bg-primary': '#100b1c', '--bg-secondary': '#171129', '--bg-tertiary': '#221a3c', '--border-color': '#382c5e', '--border-light': '#493b78', '--text-primary': '#ece6f9', '--text-secondary': '#b3a6d8', '--text-muted': '#8f82b6', '--canvas-bg': '#100b1c', '--grid-color': 'rgba(210,190,255,0.06)', '--node-shadow': '0 8px 22px rgba(10,0,30,0.55)' } },
  'slate': { label: 'Slate', vars: { '--bg-primary': '#101418', '--bg-secondary': '#171d23', '--bg-tertiary': '#212a32', '--border-color': '#32404c', '--border-light': '#415260', '--text-primary': '#e7edf2', '--text-secondary': '#a3b2bf', '--text-muted': '#8493a0', '--canvas-bg': '#101418', '--grid-color': 'rgba(200,220,240,0.05)', '--node-shadow': '0 6px 18px rgba(0,5,10,0.5)' } },
  'mono': { label: 'Mono Ink', vars: { '--bg-primary': '#0e0e0e', '--bg-secondary': '#161616', '--bg-tertiary': '#202020', '--border-color': '#333333', '--border-light': '#454545', '--text-primary': '#f0f0f0', '--text-secondary': '#ababab', '--text-muted': '#898989', '--canvas-bg': '#0e0e0e', '--grid-color': 'rgba(255,255,255,0.05)', '--node-shadow': '0 6px 18px rgba(0,0,0,0.5)' } },
  'sand': { label: 'Sand (light)', light: true, vars: { '--bg-primary': '#efe8da', '--bg-secondary': '#f8f3e9', '--bg-tertiary': '#e6dcc8', '--bg-node': '#f5efe2', '--border-color': '#d4c7ab', '--border-light': '#c2b28e', '--text-primary': '#2a2418', '--text-secondary': '#59503c', '--text-muted': '#695f49', '--canvas-bg': '#eae2d1', '--grid-color': 'rgba(80,60,10,0.10)', '--node-shadow': '0 5px 14px rgba(100,80,30,0.16)' } },
  'ocean': { label: 'Deep Ocean', vars: { '--bg-primary': '#06131c', '--bg-secondary': '#0a1c29', '--bg-tertiary': '#10293c', '--border-color': '#1d425e', '--border-light': '#285578', '--text-primary': '#e2eef7', '--text-secondary': '#96b6cc', '--text-muted': '#7394aa', '--canvas-bg': '#06131c', '--grid-color': 'rgba(150,210,255,0.06)', '--node-shadow': '0 8px 22px rgba(0,10,20,0.6)' } },
  'rose': { label: 'Rose Noir', vars: { '--bg-primary': '#170b10', '--bg-secondary': '#211117', '--bg-tertiary': '#301a22', '--border-color': '#4d2b38', '--border-light': '#653a49', '--text-primary': '#f5e7ec', '--text-secondary': '#cfa5b3', '--text-muted': '#a87e8d', '--canvas-bg': '#170b10', '--grid-color': 'rgba(255,190,215,0.05)', '--node-shadow': '0 6px 18px rgba(25,0,10,0.55)' } },
  'terminal': { label: 'Terminal Green', vars: { '--bg-primary': '#050d05', '--bg-secondary': '#0a140a', '--bg-tertiary': '#102010', '--border-color': '#1f3d1f', '--border-light': '#2b522b', '--text-primary': '#d8f5d8', '--text-secondary': '#8fce8f', '--text-muted': '#5d925d', '--canvas-bg': '#050d05', '--grid-color': 'rgba(120,255,120,0.06)', '--node-shadow': '0 6px 18px rgba(0,10,0,0.6)' } },
  'contrast': { label: 'High Contrast', vars: { '--bg-primary': '#000000', '--bg-secondary': '#0a0a0a', '--bg-tertiary': '#161616', '--border-color': '#555555', '--border-light': '#777777', '--text-primary': '#ffffff', '--text-secondary': '#d8d8d8', '--text-muted': '#9a9a9a', '--canvas-bg': '#000000', '--grid-color': 'rgba(255,255,255,0.10)', '--node-shadow': '0 0 0 1px #666' } },
  'amoled': { label: 'AMOLED Black', oled: true, vars: { '--bg-primary': '#000000', '--bg-secondary': '#000000', '--bg-tertiary': '#000000', '--bg-node': '#000000', '--border-color': '#1f1f1f', '--border-light': '#333333', '--text-primary': '#f2f2f2', '--text-secondary': '#a6a6a6', '--text-muted': '#7a7a7a', '--canvas-bg': '#000000', '--grid-color': '#1f1f1f' } },
  'paper': { label: 'Paper (light)', light: true, vars: { '--bg-primary': '#f4f4f2', '--bg-secondary': '#ffffff', '--bg-tertiary': '#ebebe8', '--bg-node': '#fbfbfa', '--border-color': '#dadad6', '--border-light': '#c6c6c1', '--text-primary': '#1d1d1b', '--text-secondary': '#46463f', '--text-muted': '#707067', '--canvas-bg': '#efefec', '--grid-color': 'rgba(40,40,30,0.10)', '--node-shadow': '0 5px 14px rgba(60,60,50,0.14)' } },
  'mist': { label: 'Mist (light)', light: true, vars: { '--bg-primary': '#e6eaef', '--bg-secondary': '#f3f6f9', '--bg-tertiary': '#dbe1e8', '--bg-node': '#eef2f6', '--border-color': '#c7d0da', '--border-light': '#b2bcc8', '--text-primary': '#1c232b', '--text-secondary': '#3f4955', '--text-muted': '#5f6976', '--canvas-bg': '#e1e6ec', '--grid-color': 'rgba(30,45,60,0.10)', '--node-shadow': '0 5px 14px rgba(50,65,85,0.15)' } },
  'sage': { label: 'Sage (light)', light: true, vars: { '--bg-primary': '#e5ebe2', '--bg-secondary': '#f3f7f1', '--bg-tertiary': '#d9e1d5', '--bg-node': '#edf2ea', '--border-color': '#c4cfbf', '--border-light': '#afbca9', '--text-primary': '#1d261b', '--text-secondary': '#3f4b3c', '--text-muted': '#606c5c', '--canvas-bg': '#e0e7dc', '--grid-color': 'rgba(35,55,30,0.10)', '--node-shadow': '0 5px 14px rgba(55,75,50,0.15)' } },
  'blossom': { label: 'Blossom (light)', light: true, vars: { '--bg-primary': '#f1e6e8', '--bg-secondary': '#fbf4f5', '--bg-tertiary': '#e8dadd', '--bg-node': '#f7eef0', '--border-color': '#dbc6cb', '--border-light': '#c9b0b6', '--text-primary': '#2a1d21', '--text-secondary': '#523f44', '--text-muted': '#786469', '--canvas-bg': '#ede1e4', '--grid-color': 'rgba(70,35,45,0.10)', '--node-shadow': '0 5px 14px rgba(95,60,70,0.15)' } },
  'graphite': { label: 'Graphite', vars: { '--bg-primary': '#16171a', '--bg-secondary': '#1c1d21', '--bg-tertiary': '#26282d', '--bg-node': '#202226', '--border-color': '#30333a', '--border-light': '#3d4048', '--text-primary': '#eceef1', '--text-secondary': '#a3a7af', '--text-muted': '#81858d', '--canvas-bg': '#1a1b1f', '--grid-color': '#3a3d44' } },
  'dusk': { label: 'Dusk', vars: { '--bg-primary': '#15121c', '--bg-secondary': '#1c1826', '--bg-tertiary': '#272236', '--bg-node': '#211c2e', '--border-color': '#352e4a', '--border-light': '#443b5c', '--text-primary': '#f0ecf7', '--text-secondary': '#aaa2bd', '--text-muted': '#867e9b', '--canvas-bg': '#19151f', '--grid-color': '#3d3552' } },
  'fjord': { label: 'Fjord', vars: { '--bg-primary': '#1b212b', '--bg-secondary': '#222936', '--bg-tertiary': '#2c3544', '--bg-node': '#27303e', '--border-color': '#384356', '--border-light': '#465268', '--text-primary': '#e9eef5', '--text-secondary': '#a7b2c2', '--text-muted': '#8490a5', '--canvas-bg': '#1f2531', '--grid-color': '#414c60' } },
  'aurora': { label: 'Aurora', vars: { '--bg-primary': '#0a1716', '--bg-secondary': '#0f1f1e', '--bg-tertiary': '#172d2b', '--bg-node': '#132625', '--border-color': '#21403d', '--border-light': '#2c524e', '--text-primary': '#e7f5f3', '--text-secondary': '#9dbdb8', '--text-muted': '#6a8c87', '--canvas-bg': '#0d1b1a', '--grid-color': '#284a46' } },
  'cocoa': { label: 'Cocoa', vars: { '--bg-primary': '#1a1411', '--bg-secondary': '#221a16', '--bg-tertiary': '#2e241f', '--bg-node': '#281f1b', '--border-color': '#3d3029', '--border-light': '#4d3d34', '--text-primary': '#f4ece7', '--text-secondary': '#b9a89e', '--text-muted': '#918076', '--canvas-bg': '#1e1714', '--grid-color': '#46382f' } },
};

export const DEFAULT_THEME = 'form-dark';
export const DEFAULT_ACCENT = '#5fe07a';
export const OLD_DEFAULT_ACCENT = '#aba0d3';
export const PREVIOUS_DEFAULT_ACCENT = '#f97316';
export const DEFAULT_INTENSITY = 1;
export const STORAGE_KEY = 'nodemode_ui_settings';
export const ACCENT_MOVED_KEY = 'formpublisher.accentMoved';
export const APPEARANCE = 3;
export const LIGHT_INK_DEFAULT = '#2e6c3b';
const LIGHT_INK_TARGET = 4.5;
const SOFT_MAX = 0.3;

export interface ThemeChoice { theme: string; accentColor: string; intensity?: number }
export type Density = 'compact' | 'standard' | 'comfortable';

const clampIntensity = (v: unknown): number => (typeof v === 'number' && Number.isFinite(v) ? Math.min(1.5, Math.max(0, v)) : DEFAULT_INTENSITY);

function moveAccentOnce(): void {
  try {
    if (localStorage.getItem(ACCENT_MOVED_KEY)) return;
    const raw = localStorage.getItem(STORAGE_KEY);
    const saved = raw ? JSON.parse(raw) as { accentColor?: unknown } : null;
    if (saved && typeof saved.accentColor === 'string' && saved.accentColor.toLowerCase() === PREVIOUS_DEFAULT_ACCENT) {
      saved.accentColor = DEFAULT_ACCENT;
      localStorage.setItem(STORAGE_KEY, JSON.stringify(saved));
    }
    localStorage.setItem(ACCENT_MOVED_KEY, '1');
  } catch (e) {
    console.error('[theme] accent move failed:', e);
  }
}

export function readChoice(): ThemeChoice {
  moveAccentOnce();
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) {
      const saved = JSON.parse(raw) as Partial<ThemeChoice> & { appearance?: number };
      if (saved.appearance === APPEARANCE) return { theme: saved.theme && THEMES[saved.theme] ? saved.theme : DEFAULT_THEME, accentColor: saved.accentColor || DEFAULT_ACCENT, intensity: clampIntensity(saved.intensity) };
      if (saved.appearance === 2) return { theme: saved.theme && THEMES[saved.theme] ? saved.theme : DEFAULT_THEME, accentColor: !saved.accentColor || saved.accentColor === OLD_DEFAULT_ACCENT ? DEFAULT_ACCENT : saved.accentColor, intensity: DEFAULT_INTENSITY };
    }
  } catch (e) {
    console.error('[theme] read failed:', e);
  }
  return { theme: DEFAULT_THEME, accentColor: DEFAULT_ACCENT, intensity: DEFAULT_INTENSITY };
}

export function saveChoice(choice: ThemeChoice): void {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ ...(raw ? JSON.parse(raw) : {}), ...choice, appearance: APPEARANCE }));
  } catch (e) {
    console.error('[theme] save failed:', e);
  }
}

export function readDensity(): Density {
  try {
    const d = (JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}') as { density?: unknown }).density;
    return d === 'compact' || d === 'comfortable' ? d : 'standard';
  } catch {
    return 'standard';
  }
}

export function applyDensity(d: Density): void {
  const root = document.documentElement;
  root.classList.toggle('fp-density-compact', d === 'compact');
  root.classList.toggle('fp-density-comfortable', d === 'comfortable');
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ ...(raw ? JSON.parse(raw) : {}), density: d }));
  } catch (e) {
    console.error('[theme] save failed:', e);
  }
}

function hexToRgba(hex: string, alpha: number): string {
  const h = hex.replace('#', '');
  const full = h.length === 3 ? h.split('').map((c) => c + c).join('') : h;
  const n = parseInt(full.slice(0, 6), 16);
  if (Number.isNaN(n)) return hexToRgba(DEFAULT_ACCENT, alpha);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${alpha})`;
}

export function accentInk(hex: string): '#000000' | '#ffffff' {
  const h = hex.replace('#', '');
  const full = h.length === 3 ? h.split('').map((c) => c + c).join('') : h.slice(0, 6);
  const n = parseInt(full, 16);
  if (Number.isNaN(n)) return '#ffffff';
  const lin = (c: number): number => { const s = c / 255; return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4; };
  const l = 0.2126 * lin((n >> 16) & 255) + 0.7152 * lin((n >> 8) & 255) + 0.0722 * lin(n & 255);
  return (l + 0.05) / 0.05 >= 1.05 / (l + 0.05) ? '#000000' : '#ffffff';
}

const rgbOf = (hex: string): number[] | null => {
  const h = hex.replace('#', '');
  const full = h.length === 3 ? h.split('').map((c) => c + c).join('') : h;
  if (!/^[0-9a-f]{6}/i.test(full)) return null;
  const n = parseInt(full.slice(0, 6), 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
};

const lum = (c: number[]): number => {
  const lin = (v: number): number => { const s = v / 255; return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4); };
  return 0.2126 * lin(c[0]) + 0.7152 * lin(c[1]) + 0.0722 * lin(c[2]);
};

const contrast = (a: number[], b: number[]): number => { const x = lum(a); const y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };

const mixRgb = (a: number[], b: number[], t: number): number[] => a.map((v, i) => Math.round(v * (1 - t) + b[i] * t));

export function lightInk(accent: string): string {
  const a = rgbOf(accent);
  if (!a) return LIGHT_INK_DEFAULT;
  const surfaces: number[][] = [];
  for (const p of Object.values(THEMES)) {
    if (!p.light) continue;
    for (const k of ['--bg-primary', '--bg-secondary', '--bg-tertiary']) { const c = rgbOf(p.vars[k]); if (c) surfaces.push(c); }
    const node = rgbOf(p.vars['--bg-node'] || p.vars['--bg-secondary']);
    if (node) surfaces.push(mixRgb(node, a, SOFT_MAX));
  }
  for (let t = 0; t <= 1; t = Math.round((t + 0.02) * 100) / 100) {
    const c = mixRgb(a, [0, 0, 0], t);
    if (surfaces.every((s) => contrast(c, s) >= LIGHT_INK_TARGET)) return `#${c.map((v) => v.toString(16).padStart(2, '0')).join('')}`;
  }
  return '#000000';
}

export function applyTheme(choice: ThemeChoice = readChoice()): void {
  const root = document.documentElement;
  const theme = THEMES[choice.theme] || THEMES[DEFAULT_THEME];
  for (const [k, v] of Object.entries(theme.vars)) root.style.setProperty(k, v);
  document.body.classList.toggle('theme-light', !!theme.light);
  if (theme.oled) { if (!root.hasAttribute('data-oled')) root.setAttribute('data-oled', ''); } else if (root.hasAttribute('data-oled')) root.removeAttribute('data-oled');
  root.classList.remove('theme-light-pending');
  root.style.setProperty('--bg-node', theme.vars['--bg-node'] || theme.vars['--bg-secondary']);
  root.style.setProperty('--shadow-lg', theme.light ? '0 4px 14px rgba(96, 90, 70, 0.16)' : '0 8px 32px rgba(0, 0, 0, 0.5)');
  root.style.setProperty('--accent-color', choice.accentColor);
  root.style.setProperty('--accent-color-dim', choice.accentColor + '33');
  root.style.setProperty('--accent-color-hover', `color-mix(in srgb, ${choice.accentColor} 82%, #ffffff)`);
  root.style.setProperty('--accent-contrast', accentInk(choice.accentColor));
  root.style.setProperty('--accent-ink-light', lightInk(choice.accentColor));
  root.style.setProperty('--accent-intensity', String(clampIntensity(choice.intensity)));
  root.style.setProperty('--accent-tint',hexToRgba(choice.accentColor, 0.06));
  root.style.setProperty('--accent-tint-strong', hexToRgba(choice.accentColor, 0.10));
  root.style.background = theme.vars['--bg-primary'];
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', theme.vars['--bg-primary']);
}

export function setTheme(theme: string): void {
  const choice = { ...readChoice(), theme };
  saveChoice(choice);
  applyTheme(choice);
  emit('fp:ui-settings-changed', { key: 'theme' });
}

export function setAccent(accentColor: string): void {
  const choice = { ...readChoice(), accentColor };
  saveChoice(choice);
  applyTheme(choice);
  emit('fp:ui-settings-changed', { key: 'accentColor' });
}

export function isLightTheme(theme: string = readChoice().theme): boolean {
  return !!THEMES[theme]?.light;
}

export function nextToggleTheme(theme: string = readChoice().theme): string {
  return isLightTheme(theme) ? DEFAULT_THEME : 'light';
}
