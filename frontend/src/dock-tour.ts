import { api } from './api';

export const DOCK_KEY = 'formpublisher.agentDock';
const SETTING = 'dock.tourSeen';

function layout(): Record<string, unknown> {
  try {
    const v: unknown = JSON.parse(localStorage.getItem(DOCK_KEY) ?? 'null');
    return v && typeof v === 'object' ? v as Record<string, unknown> : {};
  } catch {
    return {};
  }
}

let kept = false;

function mark(on: boolean): void {
  kept = on;
  const { seen: _old, ...rest } = layout();
  try { localStorage.setItem(DOCK_KEY, JSON.stringify(on ? { ...rest, seen: true } : rest)); } catch { return; }
}

export const dockTourSeen = (): boolean => kept || layout().seen === true;

export function setDockTourSeen(on: boolean): void {
  mark(on);
  void api.putSettings({ [SETTING]: on }).catch(() => undefined);
}

export async function readDockTour(): Promise<void> {
  const settings = await api.settings().catch(() => null);
  if (!settings) return;
  if (settings[SETTING] === true) { if (!dockTourSeen()) mark(true); kept = true; } else if (dockTourSeen()) setDockTourSeen(true);
}
