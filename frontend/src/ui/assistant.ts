import '../styles/assistant.css';
import { activeProvider, answerAssistant, askAssistant, watchProviders, type AssistantCommand, type AssistantTurn, type ProvidersView } from '../api-providers';
import type { Commands } from './commands';
import { el, escapeHtml, q, setAttr, setDisabled, setHidden, setText } from './dom';
import { icon } from './icons';

export const ASSISTANT_LABEL = 'Assistant';
const OWN = new Set(['app.preferences', 'view.agent-dock', 'file.new-window', 'site.remove']);
const KEEP = 60;

function commandList(commands: Commands): AssistantCommand[] {
  return commands.all()
    .filter((c) => !OWN.has(c.id) && !c.risky && !c.native && !c.id.startsWith('view.install-') && !c.id.startsWith('window.'))
    .map((c) => ({ id: c.id, label: commands.label(c), group: c.group ?? '', enabled: commands.enabled(c) }));
}

function runOne(commands: Commands, id: string): string {
  const cmd = commands.get(id);
  if (!cmd || OWN.has(id) || cmd.risky || cmd.native) return `There is no command ${id}.`;
  const label = commands.label(cmd);
  if (!commands.enabled(cmd)) return `${label} is not possible now.`;
  return commands.run(id) ? `Ran ${label}.` : `${label} did not run.`;
}

export function mountAssistant(host: HTMLElement, commands: Commands, openProviders: () => void): () => void {
  const root = el(
    `<div class="fp-assist">` +
      `<div class="fp-assist-head">${icon('spark', 16)}<span class="fp-assist-using" translate="no"></span></div>` +
      `<div class="fp-assist-off" hidden><p class="fp-note">The Assistant is off. Turn it on in Preferences, Providers, then ask it here in words: it runs FormPublisher's own commands for you.</p><button class="fp-btn" type="button">Open Preferences, Providers</button></div>` +
      `<ol class="fp-assist-log" aria-live="polite"></ol>` +
      `<form class="fp-assist-ask"><input class="fp-input" type="text" autocomplete="off" spellcheck="true" placeholder="Ask the Assistant to do something in FormPublisher" aria-label="Ask the Assistant to do something in FormPublisher">` +
      `<button class="fp-btn fp-btn-primary" type="submit">${icon('send', 14)}<span>Send</span></button></form>` +
      `<p class="fp-note fp-assist-state" role="status">&nbsp;</p>` +
      `</div>`,
  );
  host.append(root);
  const using = q(root, '.fp-assist-using');
  const off = q(root, '.fp-assist-off');
  const log = q(root, '.fp-assist-log');
  const form = q<HTMLFormElement>(root, '.fp-assist-ask');
  const input = q<HTMLInputElement>(form, 'input');
  const send = q<HTMLButtonElement>(form, 'button');
  const state = q(root, '.fp-assist-state');
  q<HTMLButtonElement>(off, 'button').addEventListener('click', openProviders);
  let ready = false;
  let busy = false;

  const add = (who: 'you' | 'it' | 'step', text: string, bad = false): void => {
    if (!text) return;
    const said = who === 'you' ? 'You' : who === 'it' ? 'Assistant' : 'Command';
    const li = el(`<li class="fp-assist-${who}"><span class="fp-assist-who">${escapeHtml(said)}</span><span class="fp-assist-text"></span></li>`);
    if (bad) li.classList.add('is-bad');
    setText(q(li, '.fp-assist-text'), text);
    log.append(li);
    while (log.children.length > KEEP) log.firstElementChild?.remove();
    log.scrollTop = log.scrollHeight;
  };

  const paintReady = (): void => {
    setDisabled(input, !ready);
    setDisabled(send, !ready || busy);
    setAttr(form, 'aria-busy', busy ? 'true' : 'false');
    setText(state, busy ? 'Working' : ' ');
  };

  const paint = (view: ProvidersView): void => {
    const p = activeProvider(view);
    const on = view.assistant.enabled;
    setHidden(off, on);
    setText(using, !p ? '' : p.model ? `${p.name} · ${p.model}` : `${p.name} has no model chosen yet. Choose one in Preferences, Providers.`);
    ready = on && !!p?.model;
    paintReady();
  };

  const run = async (question: string): Promise<void> => {
    busy = true;
    paintReady();
    add('you', question);
    try {
      let turn: AssistantTurn = await askAssistant(question, commandList(commands));
      for (;;) {
        add('it', turn.text);
        if (!turn.conversation || !turn.calls.length) break;
        const results = turn.calls.map((c) => {
          const text = runOne(commands, c.command);
          add('step', text);
          return { id: c.id, text };
        });
        turn = await answerAssistant(turn.conversation, results);
      }
    } catch (err) {
      add('it', err instanceof Error && err.message ? err.message : 'Request failed', true);
    } finally {
      busy = false;
      paintReady();
    }
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const question = input.value.trim();
    if (!question || busy || !ready) return;
    input.value = '';
    void run(question);
  });
  paintReady();
  return watchProviders(paint);
}
