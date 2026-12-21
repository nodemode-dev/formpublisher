import { activeProvider, isLocalProvider, listProviderModels, loadProviders, saveProviders, setProviderKey, type ProviderEntry, type ProvidersView } from '../api-providers';
import { q, setClass, setDisabled, setHidden, setText, setValue } from './dom';
import { Dropdown, dropdownHtml } from './dropdown';
import { icon } from './icons';

const PICK = 'Provider';
const KEPT = {
  system: 'A key is saved for this provider in the system password store.',
  file: 'A key is saved for this provider in an encrypted file only you can read.',
};
const NO_KEY = 'No key is saved for this provider. Local providers such as Ollama and LM Studio usually need none.';

const message = (e: unknown): string => (e instanceof Error && e.message ? e.message : 'Request failed');

export const providersPanelHtml = (): string => `<section class="fp-prefs-group"><h3 class="fp-prefs-label">Assistant</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><label class="fp-pref-name" for="fp-assistant-on">Turn on the Assistant</label><div class="fp-pref-hint">The Assistant tab in the agent dock runs FormPublisher's own commands for you, through the provider below. Off by default.</div></div><input id="fp-assistant-on" class="fp-pref-check" type="checkbox" data-pv="assistant"></div>
</section>
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Provider</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><div class="fp-pref-name">Provider</div><div class="fp-pref-hint">The language model service the Assistant writes with.</div></div>${dropdownHtml({ cls: 'fp-select', label: PICK, data: { pv: 'pick' }, options: [{ value: 'opencode-zen', label: 'OpenCode', literal: true }] })}</div>
<div class="fp-pref-block" data-pv-row="name"><label class="fp-pref-name" for="fp-pv-name">Name</label><input id="fp-pv-name" class="fp-input" type="text" maxlength="80" autocomplete="off" data-pv="name"></div>
<div class="fp-pref-block"><label class="fp-pref-name" for="fp-pv-address">Address</label><div class="fp-pref-hint" data-pv="address-hint"></div><input id="fp-pv-address" class="fp-input is-mono" type="text" maxlength="400" spellcheck="false" autocomplete="off" translate="no" data-pv="address"></div>
<div class="fp-pref-block"><label class="fp-pref-name" for="fp-pv-model">Model</label><div class="fp-path-row"><input id="fp-pv-model" class="fp-input is-mono" type="text" maxlength="200" spellcheck="false" autocomplete="off" translate="no" list="fp-pv-models" placeholder="Type a model id, or List Models" data-pv="model"><button class="fp-btn" type="button" data-pvact="models">${icon('reload', 14)}<span>List Models</span></button></div><datalist id="fp-pv-models"></datalist></div>
<div class="fp-pref-block"><label class="fp-pref-name" for="fp-pv-key">Key</label><div class="fp-path-row"><input id="fp-pv-key" class="fp-input" type="password" maxlength="4096" autocomplete="new-password" placeholder="Paste the key here" data-pv="key"><button class="fp-btn" type="button" data-pvact="key-save">Save Key</button><button class="fp-btn" type="button" data-pvact="key-remove">Remove Key</button></div><div class="fp-path-result" data-pv="kept" role="status"></div></div>
<div class="fp-keys-foot"><span class="fp-keys-status" data-pv="status" role="status" aria-live="polite"></span><button class="fp-btn fp-btn-sm" type="button" data-pvact="add">${icon('plus', 14)}<span>Add Your Own...</span></button><button class="fp-btn fp-btn-sm" type="button" data-pvact="remove">${icon('trash', 14)}<span>Remove This Provider</span></button></div>
</section>`;

export class ProvidersPanel {
  private view: ProvidersView | null = null;
  private readonly pick: Dropdown;
  private readonly assistant: HTMLInputElement;
  private readonly nameRow: HTMLElement;
  private readonly name: HTMLInputElement;
  private readonly address: HTMLInputElement;
  private readonly addressHint: HTMLElement;
  private readonly model: HTMLInputElement;
  private readonly models: HTMLElement;
  private readonly key: HTMLInputElement;
  private readonly kept: HTMLElement;
  private readonly status: HTMLElement;
  private readonly dropKey: HTMLButtonElement;
  private readonly removeBtn: HTMLButtonElement;

  constructor(root: HTMLElement, private readonly visible: () => boolean) {
    this.assistant = q<HTMLInputElement>(root, '[data-pv="assistant"]');
    this.nameRow = q(root, '[data-pv-row="name"]');
    this.name = q<HTMLInputElement>(root, '[data-pv="name"]');
    this.address = q<HTMLInputElement>(root, '[data-pv="address"]');
    this.addressHint = q(root, '[data-pv="address-hint"]');
    this.model = q<HTMLInputElement>(root, '[data-pv="model"]');
    this.models = q(root, '#fp-pv-models');
    this.key = q<HTMLInputElement>(root, '[data-pv="key"]');
    this.kept = q(root, '[data-pv="kept"]');
    this.status = q(root, '[data-pv="status"]');
    this.dropKey = q<HTMLButtonElement>(root, '[data-pvact="key-remove"]');
    this.removeBtn = q<HTMLButtonElement>(root, '[data-pvact="remove"]');
    this.pick = new Dropdown(q<HTMLButtonElement>(root, '[data-pv="pick"]'), {
      label: PICK,
      options: [{ value: 'opencode-zen', label: 'OpenCode', literal: true }],
      value: 'opencode-zen',
      change: (id) => { if (this.view) void this.save({ providers: { ...this.view.providers, active: id } }); },
    });
    this.assistant.addEventListener('change', () => { void this.save({ assistant: { enabled: this.assistant.checked } }); });
    const edits: Array<[HTMLInputElement, keyof ProviderEntry]> = [[this.name, 'name'], [this.address, 'base_url'], [this.model, 'model']];
    for (const [input, field] of edits) {
      input.addEventListener('change', () => { void this.edit({ [field]: input.value.trim() }); });
      input.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); input.blur(); } });
    }
    this.key.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); void this.saveKey(this.key.value); } });
    root.addEventListener('click', (e) => {
      const act = (e.target as HTMLElement).closest<HTMLElement>('[data-pvact]')?.dataset.pvact;
      if (act === 'models') void this.list();
      else if (act === 'key-save') void this.saveKey(this.key.value);
      else if (act === 'key-remove') void this.saveKey('');
      else if (act === 'add') void this.addCustom();
      else if (act === 'remove') void this.removeCustom();
    });
  }

  shown(): void {
    void loadProviders().then((v) => this.paint(v), (e) => this.say(message(e), true));
  }

  private say(text: string, error = false): void {
    setText(this.status, text);
    setClass(this.status, 'is-error', error);
  }

  private paint(view: ProvidersView): void {
    this.view = view;
    if (this.assistant.checked !== view.assistant.enabled) this.assistant.checked = view.assistant.enabled;
    this.pick.setOptions(view.providers.list.map((p) => ({ value: p.id, label: p.name || p.id, detail: p.kind === 'custom' ? 'Your own' : '', literal: true })), view.providers.active);
    const p = activeProvider(view);
    if (!p) return;
    const custom = p.kind === 'custom';
    const local = isLocalProvider(view, p);
    setHidden(this.nameRow, !custom);
    setHidden(this.removeBtn, !custom);
    if (document.activeElement !== this.name) setValue(this.name, p.name);
    if (document.activeElement !== this.address) setValue(this.address, p.base_url);
    if (document.activeElement !== this.model) setValue(this.model, p.model);
    this.address.readOnly = !local;
    setText(this.addressHint, local ? 'An address on this computer or your own network. Any OpenAI-compatible service works.' : 'This provider\'s own address.');
    const set = view.keys.set[p.id] === true;
    setDisabled(this.dropKey, !set);
    setText(this.kept, view.keys.error || (set && view.keys.where ? [KEPT[view.keys.where], view.keys.last4?.[p.id]].filter(Boolean).join(' · ') : NO_KEY));
    setClass(this.kept, 'is-error', !!view.keys.error);
  }

  private async save(body: Parameters<typeof saveProviders>[0]): Promise<void> {
    try {
      this.paint(await saveProviders(body));
      this.say('');
    } catch (e) {
      this.say(message(e), true);
      if (this.view) this.paint(this.view);
    }
  }

  private async edit(change: Partial<ProviderEntry>): Promise<void> {
    const view = this.view;
    if (!view) return;
    const list = view.providers.list.map((p) => (p.id === view.providers.active ? { ...p, ...change } : p));
    await this.save({ providers: { active: view.providers.active, list } });
  }

  private async saveKey(value: string): Promise<void> {
    const p = this.view && activeProvider(this.view);
    if (!p) return;
    try {
      this.paint(await setProviderKey(p.id, value.trim()));
      setValue(this.key, '');
      this.say(value.trim() ? 'The key is saved.' : 'The key is removed.');
    } catch (e) {
      this.say(message(e), true);
    }
  }

  private async list(): Promise<void> {
    const p = this.view && activeProvider(this.view);
    if (!p) return;
    this.say(`Asking ${p.name} for its models.`);
    try {
      const found = await listProviderModels(p.id);
      if (!this.visible()) return;
      this.models.replaceChildren(...found.map((m) => {
        const o = document.createElement('option');
        o.value = m.id;
        return o;
      }));
      this.say(found.length === 1 ? '1 model. Pick it in the Model field.' : `${found.length} models. Pick one in the Model field.`);
    } catch (e) {
      this.say(message(e), true);
    }
  }

  private async addCustom(): Promise<void> {
    const view = this.view;
    if (!view) return;
    let n = 1;
    while (view.providers.list.some((p) => p.id === `custom-${n}`)) n++;
    const id = `custom-${n}`;
    const row: ProviderEntry = { id, kind: 'custom', name: 'My provider', base_url: '', model: '', key_ref: `provider:${id}` };
    await this.save({ providers: { active: id, list: [...view.providers.list, row] } });
    this.name.focus();
  }

  private async removeCustom(): Promise<void> {
    const view = this.view;
    const p = view && activeProvider(view);
    if (!view || !p || p.kind !== 'custom') return;
    try {
      if (view.keys.set[p.id]) await setProviderKey(p.id, '');
    } catch (e) {
      this.say(message(e), true);
      return;
    }
    await this.save({ providers: { active: 'opencode-zen', list: view.providers.list.filter((x) => x.id !== p.id) } });
  }
}
