interface Spot { x: number; y: number }

const SIDE_KEEP = 48, FOOT_KEEP = 44;

function readSpots(key: string): Record<string, Spot> {
  try {
    const v: unknown = JSON.parse(localStorage.getItem(key) ?? 'null');
    return v && typeof v === 'object' && !Array.isArray(v) ? v as Record<string, Spot> : {};
  } catch {
    return {};
  }
}

export function movableDialog(frame: HTMLElement, head: HTMLElement, key: string, name: string): { place(): void } {
  let offset: Spot = { x: 0, y: 0 };
  const moveTo = (x: number, y: number): void => {
    const r = frame.getBoundingClientRect();
    if (!r.width) return;
    const left = r.left - offset.x, top = r.top - offset.y;
    const nx = Math.min(Math.max(x, SIDE_KEEP - r.width - left), window.innerWidth - SIDE_KEEP - left);
    const ny = Math.min(Math.max(y, -top), window.innerHeight - FOOT_KEEP - top);
    offset = { x: nx, y: ny };
    frame.style.translate = nx || ny ? `${nx}px ${ny}px` : '';
  };
  const save = (): void => {
    try { localStorage.setItem(key, JSON.stringify({ ...readSpots(key), [name]: offset })); } catch (e) { console.error('[dialog] place not saved:', e); }
  };
  head.addEventListener('pointerdown', (e) => {
    if (e.button !== 0 || (e.target instanceof Element && e.target.closest('button, input, label, select, a'))) return;
    const from = offset, sx = e.clientX, sy = e.clientY;
    head.setPointerCapture(e.pointerId);
    const move = (ev: PointerEvent): void => moveTo(from.x + ev.clientX - sx, from.y + ev.clientY - sy);
    const up = (): void => {
      head.removeEventListener('pointermove', move);
      head.removeEventListener('pointerup', up);
      head.removeEventListener('pointercancel', up);
      save();
    };
    head.addEventListener('pointermove', move);
    head.addEventListener('pointerup', up);
    head.addEventListener('pointercancel', up);
  });
  return {
    place: () => {
      const kept = readSpots(key)[name];
      offset = { x: 0, y: 0 };
      frame.style.translate = '';
      if (kept && Number.isFinite(kept.x) && Number.isFinite(kept.y)) moveTo(kept.x, kept.y);
    },
  };
}
