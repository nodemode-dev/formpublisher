import { inTauri } from './dom';
import { toast } from './toast';

export interface EntryStatus { outcome: string; appimage: boolean; enabled: boolean; path: string }

const ADDED = 'FormPublisher was added to your applications menu. You can remove it now or turn this off at any time in Preferences.';
const FAILED = 'The applications menu entry could not be changed.';

let known: EntryStatus | null = null;
const listeners = new Set<(status: EntryStatus) => void>();

const tell = (status: EntryStatus): EntryStatus => {
  known = status;
  for (const fn of listeners) fn(status);
  return status;
};

async function call(command: string, args?: Record<string, unknown>): Promise<EntryStatus> {
  const { invoke } = await import('@tauri-apps/api/core');
  return invoke<EntryStatus>(command, args);
}

export function desktopEntry(): EntryStatus | null { return known; }

export function onDesktopEntry(fn: (status: EntryStatus) => void): void { listeners.add(fn); }

export async function setDesktopEntry(on: boolean): Promise<EntryStatus | null> {
  try {
    return tell(await call('desktop_entry_set', { on }));
  } catch (err) {
    toast(typeof err === 'string' && err ? err : FAILED, 'error');
    if (known) tell(known);
    return null;
  }
}

export function startDesktopEntry(): void {
  if (!inTauri()) return;
  void call('desktop_entry_status').then((status) => {
    tell(status);
    if (status.outcome === 'added') toast(ADDED, 'info', { label: 'Remove', run: () => { void setDesktopEntry(false); } });
  }).catch(() => undefined);
}
