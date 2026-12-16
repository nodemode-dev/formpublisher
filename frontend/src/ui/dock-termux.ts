import { ask, bridge } from './android';
import { el, escapeHtml, patchList, q, setHidden, setText } from './dom';

export const TERMUX_LABEL = 'Termux agents';

interface Agent { id: string; program: string; label: string }
interface State { installed: boolean; permitted: boolean; answered: boolean; agents: Agent[]; steps: string[]; note: string }

export function mountTermux(host: HTMLElement): void {
  const root = el(
    `<div class="fp-assist">` +
      `<p class="fp-note">Claude Code, Codex, OpenCode and Grok Build run on this device inside Termux. Each one Termux has gets a Start button here and opens in a Termux session.</p>` +
      `<p class="fp-note fp-assist-state" role="status">&nbsp;</p>` +
      `<ol class="fp-assist-steps" hidden></ol>` +
      `<div class="fp-assist-act"><button class="fp-btn" type="button" data-act="allow" hidden>Allow running commands in Termux</button><button class="fp-btn" type="button" data-act="again">Check again</button></div>` +
      `<ul class="fp-assist-list"></ul>` +
      `</div>`,
  );
  host.append(root);
  const said = q(root, '.fp-assist-state');
  const steps = q(root, '.fp-assist-steps');
  const allow = q<HTMLButtonElement>(root, '[data-act="allow"]');
  const list = q(root, '.fp-assist-list');
  const b = bridge();

  const paint = (st: State | null): void => {
    if (!st) {
      setText(said, b ? 'Asking Termux which agents it has.' : 'This window is not inside the FormPublisher app for Android.');
      return;
    }
    const text = !st.installed
      ? 'Termux is not installed. Install it from F-Droid or GitHub, then come back.'
      : st.note || (st.answered && !st.agents.length ? 'Termux answered, and none of Claude Code, Codex, OpenCode or Grok Build is installed in it. Install one inside Termux, then Check again.' : '');
    setText(said, text || ' ');
    setHidden(steps, !st.installed || !st.steps.length);
    patchList(steps, st.steps, { key: (line) => line, create: (line) => el(`<li>${escapeHtml(line)}</li>`), update: () => undefined });
    setHidden(allow, !st.installed || st.permitted);
    patchList(list, st.agents, {
      key: (a) => a.id,
      create: (a) => {
        const li = el(`<li><button class="fp-btn" type="button">Start ${escapeHtml(a.label)} in Termux</button></li>`);
        q(li, 'button').addEventListener('click', () => {
          if (!b) return;
          void ask((token) => b.termuxStart(token, a.id)).then((ok) => setText(said, ok ? `${a.label} opened in Termux.` : `Termux did not start ${a.label}.`));
        });
        return li;
      },
      update: () => undefined,
    });
  };

  const probe = (): void => {
    paint(null);
    if (!b) return;
    void ask((token) => b.termuxProbe(token)).then((text) => {
      try {
        paint(JSON.parse(text) as State);
      } catch {
        paint({ installed: true, permitted: true, answered: false, agents: [], steps: [], note: 'Termux did not answer.' });
      }
    });
  };
  allow.addEventListener('click', () => { if (b) void ask((token) => b.termuxAllow(token)).then(probe); });
  q(root, '[data-act="again"]').addEventListener('click', probe);
  probe();
}
