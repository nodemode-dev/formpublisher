import { loadProviders, ollamaState, saveProviders } from '../api-providers';
import { el, q, setDisabled, setText } from './dom';

export const OLLAMA_LABEL = 'Ollama';

export function mountOllama(host: HTMLElement, openProviders: () => void): void {
  const root = el(
    `<div class="fp-assist">` +
      `<p class="fp-note">An Ollama server on another computer, or in Termux on this device, is reached by its address. Its models then answer in the Assistant tab.</p>` +
      `<p class="fp-note fp-assist-state" role="status">&nbsp;</p>` +
      `<div class="fp-assist-act"><button class="fp-btn" type="button" data-act="use">Use Ollama in the Assistant</button>` +
      `<button class="fp-btn" type="button" data-act="address">Change the Address</button>` +
      `<button class="fp-btn" type="button" data-act="again">Check again</button></div>` +
      `</div>`,
  );
  host.append(root);
  const said = q(root, '.fp-assist-state');
  const use = q<HTMLButtonElement>(root, '[data-act="use"]');

  const check = async (): Promise<void> => {
    setText(said, 'Asking the Ollama server.');
    try {
      const o = await ollamaState();
      setText(said, o.answers ? `Ollama answers at ${o.address}.` : `Nothing answers at ${o.address}. Start Ollama there, or change the address.`);
      setDisabled(use, !o.answers || o.active);
    } catch (err) {
      setText(said, err instanceof Error && err.message ? err.message : 'Request failed');
    }
  };
  use.addEventListener('click', () => {
    void loadProviders()
      .then((view) => saveProviders({ providers: { ...view.providers, active: 'ollama' } }))
      .then(check, (err: unknown) => setText(said, err instanceof Error ? err.message : String(err)));
  });
  q(root, '[data-act="address"]').addEventListener('click', openProviders);
  q(root, '[data-act="again"]').addEventListener('click', () => { void check(); });
  void check();
}
