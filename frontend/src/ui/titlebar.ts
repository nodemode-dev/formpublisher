import { inTauri, q, setAttr, setClass } from './dom';

export interface TitlebarState { own: boolean; desktop: boolean; setting: boolean }

type Grow = 'North' | 'South' | 'West' | 'East' | 'NorthWest' | 'NorthEast' | 'SouthWest' | 'SouthEast';

const root = document.documentElement;
const listeners = new Set<(s: TitlebarState) => void>();
let known: TitlebarState | null = null;

const win = async () => (await import('@tauri-apps/api/window')).getCurrentWindow();

async function ask<T>(cmd: string, args?: Record<string, unknown>): Promise<T> {
  const { invoke } = await import('@tauri-apps/api/core');
  return invoke<T>(cmd, args);
}

function learn(s: TitlebarState): TitlebarState {
  known = s;
  setClass(root, 'has-own-titlebar', s.own);
  for (const fn of listeners) fn(s);
  return s;
}

export const titlebarState = (): TitlebarState | null => known;

export function onTitlebar(fn: (s: TitlebarState) => void): () => void {
  listeners.add(fn);
  if (known) fn(known);
  return () => { listeners.delete(fn); };
}

export async function useDesktopTitlebar(on: boolean): Promise<TitlebarState> {
  return learn(await ask<TitlebarState>('titlebar_set', { desktop: on }));
}

export function installTitlebar(app: HTMLElement): void {
  if (!inTauri() || root.classList.contains('has-overlay-titlebar')) return;
  const caption = q(app, '.fp-caption');
  const max = q<HTMLButtonElement>(caption, '[data-cap="maximize"]');
  const paintMax = async (): Promise<void> => {
    const on = await (await win()).isMaximized().catch(() => false);
    setClass(root, 'is-window-max', on);
    const label = on ? 'Restore' : 'Maximize';
    setAttr(max, 'title', label);
    setAttr(max, 'aria-label', label);
  };
  caption.addEventListener('click', (e) => {
    const cap = (e.target as HTMLElement).closest<HTMLElement>('[data-cap]')?.dataset.cap;
    void (async () => {
      const w = await win();
      if (cap === 'minimize') await w.minimize();
      else if (cap === 'maximize') { await w.toggleMaximize(); await paintMax(); }
      else if (cap === 'close') await w.close();
    })();
  });
  q(document, '.fp-edges').addEventListener('mousedown', (e) => {
    const grow = (e.target as HTMLElement).dataset.grow as Grow | undefined;
    if (!grow || e.button !== 0 || root.classList.contains('is-window-max')) return;
    e.preventDefault();
    void win().then((w) => w.startResizeDragging(grow));
  });
  void win().then((w) => w.onResized(() => { void paintMax(); }));
  void paintMax();
  void ask<TitlebarState>('titlebar_get').then(learn, () => undefined);
}
