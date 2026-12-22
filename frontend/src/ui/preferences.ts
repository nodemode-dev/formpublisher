import { api } from '../api';
import type { App } from '../app-api';
import { emit, on } from '../events';
import { LANGUAGES, language, setLanguage, storedLanguage } from '../i18n';
import { VERSION } from '../version';
import { desktopEntry, onDesktopEntry, setDesktopEntry } from './desktop-entry';
import { Dialog } from './dialogs';
import { movableDialog } from './dialog-move';
import { el, escapeHtml, isMac, q, setAttr, setClass, setDisabled, setText, setValue } from './dom';
import { Dropdown, dropdownHtml, type DropdownOption } from './dropdown';
import { raiseDialog } from './key-transfer';
import { ChecksPanel, checksPanelHtml } from './prefs-checks';
import { KeysPanel, keysPanelHtml } from './prefs-keys';
import { bindNotices, noticesHtml } from './prefs-notices';
import { ProvidersPanel, providersPanelHtml } from './prefs-providers';
import { PrefsShell } from './prefs-shell';
import { reservePrefs } from './reserve';
import { onTitlebar, useDesktopTitlebar } from './titlebar';
import { readScale, setScale, syncScale, UI_SCALE_EVENT, UI_SCALE_MAX, UI_SCALE_MIN, UI_SCALE_PRESETS } from './ui-scale';
import { DEFAULT_ACCENT, PREVIOUS_DEFAULT_ACCENT, applyDensity, applyTheme, readChoice, readDensity, saveChoice, setAccent, setTheme, THEMES, type Density } from './themes';

export type PrefsSection = 'general' | 'interface' | 'formweb' | 'checks' | 'keys' | 'agents' | 'providers' | 'about';

const SECTIONS: Array<[PrefsSection, string, string]> = [
  ['general', 'General', 'settings'],
  ['interface', 'Interface', 'sun'],
  ['formweb', 'FormWeb', 'link'],
  ['checks', 'Checks', 'shield'],
  ['keys', 'Signing keys', 'key'],
  ['agents', 'Agents', 'terminal'],
  ['providers', 'Providers', 'spark'],
  ['about', 'About', 'info'],
];

let shared: Preferences | null = null;
let boundApp: App | null = null;

const isSection = (s: string | undefined): s is PrefsSection => SECTIONS.some(([id]) => id === s);

let tourAgain: ((before: () => void) => boolean) | null = null;

export function bindDockTour(run: (before: () => void) => boolean): void {
  tourAgain = run;
}

export function bindPreferences(app: App): void {
  boundApp ??= app;
}

export function openPreferences(section?: string): void {
  const app = boundApp;
  if (!shared && !app) return;
  shared ??= new Preferences(app as App);
  shared.show(isSection(section) ? section : undefined);
}

const ACCENTS = [DEFAULT_ACCENT, PREVIOUS_DEFAULT_ACCENT, '#ef4444', '#eab308', '#22c55e', '#14b8a6', '#3b82f6', '#8b5cf6', '#ec4899'];
const TOUR_ONCE = 'Shown once, the first time you open the agent dock.';
const TOUR_NEXT = 'It starts the next time you open the agent dock.';
const LANGUAGE_LABEL = 'Language';
const LANGUAGE_OPTIONS: DropdownOption[] = LANGUAGES.map(([value, label]) => ({ value, label, literal: true }));
const DENSITIES: Array<[Density, string]> = [['compact', 'Compact'], ['standard', 'Regular'], ['comfortable', 'Comfortable']];

const swatch = (id: string): string => {
  const p = THEMES[id];
  const v = p.vars;
  return `<button class="fp-swatch" type="button" data-theme="${id}" aria-pressed="false"><span class="fp-swatch-chip" style="--sw-a:${v['--bg-primary']};--sw-b:${v['--bg-tertiary']};--sw-c:${v['--text-primary']};--sw-d:${v['--border-light']}"><i></i><i></i><i></i></span><span class="fp-swatch-name">${escapeHtml(p.label)}</span></button>`;
};

function pressOpeners(on: boolean): void {
  for (const b of document.querySelectorAll('[data-prefs-open]')) setAttr(b, 'aria-expanded', String(on));
}

export class Preferences extends Dialog {
  private readonly spot: { place(): void };
  private readonly shell: PrefsShell;
  private readonly themeBtns: HTMLButtonElement[];
  private readonly accentBtns: HTMLButtonElement[];
  private readonly densityBtns: HTMLButtonElement[];
  private readonly scaleBtns: HTMLButtonElement[];
  private readonly scaleInput: HTMLInputElement;
  private readonly accentInput: HTMLInputElement;
  private readonly intensity: HTMLInputElement;
  private readonly intensityOut: HTMLElement;
  private readonly fwInput: HTMLInputElement;
  private readonly fwSave: HTMLButtonElement;
  private readonly fwTest: HTMLButtonElement;
  private readonly fwResult: HTMLElement;
  private readonly engineValue: HTMLElement;
  private readonly autoCheck: HTMLInputElement;
  private readonly autoBuild: HTMLInputElement;
  private readonly checks: ChecksPanel;
  private readonly keys: KeysPanel;
  private readonly providers: ProvidersPanel;
  private saved = '';

  constructor(private readonly app: App) {
    super('Preferences', 760, 'fp-prefs-dlg');
    shared ??= this;
    boundApp ??= app;
    const langs = dropdownHtml({ cls: 'fp-select', label: LANGUAGE_LABEL, data: { ctl: 'language' }, options: LANGUAGE_OPTIONS, value: storedLanguage() });
    const root = el(`<div class="fp-prefs">
<div class="fp-prefs-pages">
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="general"><div class="fp-prefs-secbody">
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Language</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><div class="fp-pref-name">Language</div><div class="fp-pref-hint">The window changes to the language you choose.</div></div>${langs}</div>
</section>
<section class="fp-prefs-group" data-group="titlebar" hidden><h3 class="fp-prefs-label">Titlebar</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><label class="fp-pref-name" for="fp-desktop-titlebar">Use the desktop's titlebar</label><div class="fp-pref-hint">Your Linux desktop draws the titlebar and its buttons, and the menus sit in a row of their own under it. Off, FormPublisher draws its own titlebar with the menus inside it.</div></div><input id="fp-desktop-titlebar" class="fp-pref-check" type="checkbox" data-ctl="desktop-titlebar"></div>
</section>
<section class="fp-prefs-group" data-group="desktop-entry"${desktopEntry()?.appimage ? '' : ' hidden'}><h3 class="fp-prefs-label">Applications menu</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><label class="fp-pref-name" for="fp-desktop-entry">Add to the applications menu (AppImage)</label><div class="fp-pref-hint">Keeps FormPublisher in your desktop's applications menu, pointing at this AppImage wherever you move it.</div></div><input id="fp-desktop-entry" class="fp-pref-check" type="checkbox" data-ctl="desktop-entry"${desktopEntry()?.enabled ? ' checked' : ''}></div>
</section>
</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="interface"><div class="fp-prefs-secbody">
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Theme</h3>
<div class="fp-pref-block"><div class="fp-swatches" role="group" aria-label="Theme">${Object.keys(THEMES).map(swatch).join('')}</div></div>
</section>
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Accent</h3>
<div class="fp-prefs-cols">
<div class="fp-pref-row"><div class="fp-pref-text"><div class="fp-pref-name">Accent colour</div></div><div class="fp-accents">${ACCENTS.map((c) => `<button class="fp-accent" type="button" data-accent="${c}" style="--ac:${c}" aria-label="${c}" aria-pressed="false" translate="no"></button>`).join('')}<input class="fp-accent-input" type="color" data-ctl="accent" aria-label="Custom accent colour"></div></div>
<div class="fp-pref-row"><div class="fp-pref-text"><div class="fp-pref-name">Accent intensity</div></div><div class="fp-range"><input type="range" min="0" max="1.5" step="0.05" data-ctl="intensity" aria-label="Accent intensity"><span class="fp-range-out" translate="no"></span></div></div>
</div>
</section>
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Density</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><div class="fp-pref-name">Density</div><div class="fp-pref-hint">How tall the bars and controls are.</div></div><div class="fp-seg fp-seg-wide" role="group" aria-label="Density">${DENSITIES.map(([id, label]) => `<button type="button" data-density="${id}" aria-pressed="false">${label}</button>`).join('')}</div></div>
</section>
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Interface size</h3>
<div class="fp-pref-block"><div class="fp-pref-text"><div class="fp-pref-name">Interface size</div><div class="fp-pref-hint">Makes the whole window larger or smaller. Ctrl or Cmd with + and - changes it, and 0 goes back to 100%.</div></div>
<div class="fp-scale-row"><div class="fp-seg" role="group" aria-label="Interface size">${UI_SCALE_PRESETS.map((s) => `<button type="button" data-scale="${s}" aria-pressed="false" translate="no">${Math.round(s * 100)}%</button>`).join('')}</div><label class="fp-scale-custom"><span>Custom</span><input class="fp-input fp-scale-input" type="number" min="${UI_SCALE_MIN * 100}" max="${UI_SCALE_MAX * 100}" step="5" data-ctl="scale" aria-label="Custom interface size in percent"><span translate="no">%</span></label></div></div>
</section>
</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="formweb"><div class="fp-prefs-secbody">
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Connection</h3>
<div class="fp-pref-block"><label class="fp-pref-name" for="fp-fw-url">FormWeb address</label><div class="fp-pref-hint">FormWeb runs on this computer, for example http://127.0.0.1:8240. Test saves a changed address first.</div>
<div class="fp-fw-url-row"><input id="fp-fw-url" class="fp-input is-mono" type="text" spellcheck="false" autocomplete="off" translate="no" placeholder="http://127.0.0.1:8240"><button class="fp-btn" type="button" data-act="fw-save">Save</button><button class="fp-btn" type="button" data-act="fw-test">Test</button></div>
<div class="fp-fw-result" role="status" aria-live="polite"></div></div>
</section>
<section class="fp-prefs-group"><h3 class="fp-prefs-label">When a site arrives</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><label class="fp-pref-name" for="fp-auto-check">Check a site when it arrives</label><div class="fp-pref-hint">Runs the static checks on each site FormWeb sends, so the problems are ready when you open it. Off by default.</div></div><input id="fp-auto-check" class="fp-pref-check" type="checkbox" data-ctl="auto-check"></div>
<div class="fp-pref-row"><div class="fp-pref-text"><label class="fp-pref-name" for="fp-auto-build">Build a site when it arrives</label><div class="fp-pref-hint">Builds the package as soon as a site arrives, after the checks when both are on. Off by default.</div></div><input id="fp-auto-build" class="fp-pref-check" type="checkbox" data-ctl="auto-build"></div>
</section>
</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="checks"><div class="fp-prefs-secbody">${checksPanelHtml()}</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="keys"><div class="fp-prefs-secbody">${keysPanelHtml()}</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="agents"><div class="fp-prefs-secbody">
<section class="fp-prefs-group"><h3 class="fp-prefs-label">Agent Dock</h3>
<div class="fp-pref-row"><div class="fp-pref-text"><div class="fp-pref-name">Agent dock tour</div><div class="fp-pref-hint" data-field="tour">${TOUR_ONCE}</div></div><button class="fp-btn" type="button" data-act="tour">Show agent dock tour again</button></div>
</section>
</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="providers"><div class="fp-prefs-secbody">${providersPanelHtml()}</div></section>
<section class="fp-prefs-page fp-prefs-sec" role="tabpanel" data-section="about"><div class="fp-prefs-secbody">
<section class="fp-prefs-group">
<div class="fp-about-name" translate="no">formpublisher</div>
<div class="fp-about-by" translate="no">by nodemode.ai</div>
<div class="fp-about-rows">
<div class="fp-about-row"><span>Version</span><span translate="no">${VERSION}</span></div>
<div class="fp-about-row"><span>Engine</span><span translate="no" data-field="engine">-</span></div>
<div class="fp-about-row"><span>License</span><span translate="no">GPL-3.0-only</span></div>
<div class="fp-about-row"><span>Copyright</span><span translate="no">Copyright 2026 NodeAgentc, Inc.</span></div>
</div>
${noticesHtml()}
</section>
</div></section>
</div>
</div>`);
    this.body.appendChild(root);
    this.shell = new PrefsShell(this.panel, q(root, '.fp-prefs-pages'), SECTIONS);
    this.spot = movableDialog(this.panel, q(this.panel, '.fp-dialog-head'), 'formpublisher.dialogSpots', 'preferences');
    this.onClose = () => pressOpeners(false);
    this.scrim.addEventListener('keydown', (e) => {
      if (e.key !== ',' || e.altKey || e.shiftKey || !(isMac ? e.metaKey : e.ctrlKey)) return;
      e.preventDefault();
      this.close();
    });
    q(root, '[data-act="tour"]').addEventListener('click', () => {
      if (!tourAgain?.(() => this.close())) setText(q(root, '[data-field="tour"]'), TOUR_NEXT);
    });
    this.button('Done', 'primary', () => this.close());
    this.themeBtns = Array.from(root.querySelectorAll<HTMLButtonElement>('.fp-swatch'));
    this.accentBtns = Array.from(root.querySelectorAll<HTMLButtonElement>('.fp-accent'));
    this.densityBtns = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-density]'));
    this.accentInput = q<HTMLInputElement>(root, '[data-ctl="accent"]');
    this.intensity = q<HTMLInputElement>(root, '[data-ctl="intensity"]');
    this.intensityOut = q(root, '.fp-range-out');
    this.fwInput = q<HTMLInputElement>(root, '#fp-fw-url');
    this.fwSave = q<HTMLButtonElement>(root, '[data-act="fw-save"]');
    this.fwTest = q<HTMLButtonElement>(root, '[data-act="fw-test"]');
    this.fwResult = q(root, '.fp-fw-result');
    this.engineValue = q(root, '[data-field="engine"]');
    bindNotices(root);
    this.autoCheck = q<HTMLInputElement>(root, '[data-ctl="auto-check"]');
    this.autoBuild = q<HTMLInputElement>(root, '[data-ctl="auto-build"]');
    this.checks = new ChecksPanel(q(root, '.fp-prefs-sec[data-section="checks"]'));
    this.keys = new KeysPanel(q(root, '.fp-prefs-sec[data-section="keys"]'), () => this.isOpen);
    this.providers = new ProvidersPanel(q(root, '.fp-prefs-sec[data-section="providers"]'), () => this.isOpen);
    this.autoCheck.addEventListener('change', () => { void this.saveFlag('receive.autoCheck', this.autoCheck); });
    this.autoBuild.addEventListener('change', () => { void this.saveFlag('receive.autoBuild', this.autoBuild); });
    const entryGroup = q(root, '[data-group="desktop-entry"]');
    const entryBox = q<HTMLInputElement>(root, '[data-ctl="desktop-entry"]');
    onDesktopEntry((s) => {
      if (entryGroup.hidden === s.appimage) entryGroup.hidden = !s.appimage;
      if (entryBox.checked !== s.enabled) entryBox.checked = s.enabled;
    });
    entryBox.addEventListener('change', () => { void setDesktopEntry(entryBox.checked); });
    const barGroup = q(root, '[data-group="titlebar"]');
    const barBox = q<HTMLInputElement>(root, '[data-ctl="desktop-titlebar"]');
    onTitlebar((s) => {
      if (barGroup.hidden === s.setting) barGroup.hidden = !s.setting;
      if (barBox.checked !== s.desktop) barBox.checked = s.desktop;
    });
    barBox.addEventListener('change', () => {
      const wanted = barBox.checked;
      void useDesktopTitlebar(wanted).catch((e: unknown) => {
        barBox.checked = !wanted;
        emit('fp:notice', { kind: 'error', text: e instanceof Error ? e.message : String(e) });
      });
    });
    const lang: Dropdown = new Dropdown(q<HTMLButtonElement>(root, '[data-ctl="language"]'), {
      label: LANGUAGE_LABEL,
      options: LANGUAGE_OPTIONS,
      value: storedLanguage(),
      change: (want) => { void setLanguage(want).then(() => { if (lang.value === want) lang.set(language()); }); },
    });

    root.addEventListener('click', (e) => {
      const target = e.target as HTMLElement;
      const theme = target.closest<HTMLElement>('.fp-swatch')?.dataset.theme;
      if (theme) { setTheme(theme); return; }
      const accent = target.closest<HTMLElement>('.fp-accent')?.dataset.accent;
      if (accent) { setAccent(accent); return; }
      const density = target.closest<HTMLElement>('[data-density]')?.dataset.density as Density | undefined;
      if (density) { applyDensity(density); emit('fp:ui-settings-changed', { key: 'density' }); return; }
      const scale = target.closest<HTMLElement>('[data-scale]')?.dataset.scale;
      if (scale) { void setScale(Number(scale)); return; }
      const act = target.closest<HTMLElement>('[data-act]')?.dataset.act;
      if (act === 'fw-save') void this.saveFormWeb();
      else if (act === 'fw-test') void this.testFormWeb();
    });
    this.accentInput.addEventListener('input', () => setAccent(this.accentInput.value));
    this.scaleBtns = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-scale]'));
    this.scaleInput = q<HTMLInputElement>(root, '[data-ctl="scale"]');
    this.scaleInput.addEventListener('change', () => {
      const pct = Number(this.scaleInput.value);
      if (Number.isFinite(pct) && this.scaleInput.value !== '') void setScale(pct / 100);
      else this.syncScale(readScale());
    });
    document.addEventListener(UI_SCALE_EVENT, (e) => this.syncScale((e as CustomEvent<{ scale: number }>).detail.scale));
    this.intensity.addEventListener('input', () => {
      const value = Number(this.intensity.value);
      saveChoice({ ...readChoice(), intensity: value });
      applyTheme();
      emit('fp:ui-settings-changed', { key: 'intensity' });
    });
    this.fwInput.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); void this.saveFormWeb(); } });
    on('fp:ui-settings-changed', () => { if (this.isOpen) this.sync(); });
  }

  show(section?: PrefsSection): void {
    if (shared && shared !== this) { shared.show(section); return; }
    if (this.isOpen) {
      if (section) this.shell.show(section, 'smooth');
      return;
    }
    raiseDialog(this);
    if (section) this.shell.mark(section);
    this.sync();
    void syncScale().then((s) => this.syncScale(s));
    setText(this.engineValue, this.app.state().engineVersion || '-');
    this.open(this.shell.tab());
    this.spot.place();
    pressOpeners(true);
    reservePrefs(q(this.panel, '.fp-prefs-pages'), this.foot.querySelector<HTMLElement>('.fp-btn-primary'));
    if (section) this.shell.scrollTo(section, 'auto');
    this.shell.draw();
    void this.loadFormWeb();
    this.keys.shown();
    this.providers.shown();
  }

  private sync(): void {
    const choice = readChoice();
    const density = readDensity();
    for (const b of this.themeBtns) {
      const on = b.dataset.theme === choice.theme;
      setClass(b, 'is-on', on);
      setAttr(b, 'aria-pressed', String(on));
    }
    for (const b of this.accentBtns) {
      const on = b.dataset.accent?.toLowerCase() === choice.accentColor.toLowerCase();
      setClass(b, 'is-on', on);
      setAttr(b, 'aria-pressed', String(on));
    }
    if (/^#[0-9a-f]{6}$/i.test(choice.accentColor)) setValue(this.accentInput, choice.accentColor.toLowerCase());
    const intensity = choice.intensity ?? 1;
    setValue(this.intensity, String(intensity));
    setText(this.intensityOut, `${Math.round(intensity * 100)}%`);
    for (const b of this.densityBtns) {
      const on = b.dataset.density === density;
      setClass(b, 'is-on', on);
      setAttr(b, 'aria-pressed', String(on));
    }
    this.syncScale(readScale());
  }

  private syncScale(scale: number): void {
    for (const b of this.scaleBtns) {
      const on = Math.abs(Number(b.dataset.scale) - scale) < 0.001;
      setClass(b, 'is-on', on);
      setAttr(b, 'aria-pressed', String(on));
    }
    if (document.activeElement !== this.scaleInput) setValue(this.scaleInput, String(Math.round(scale * 100)));
  }

  private result(text: string, error = false): void {
    setText(this.fwResult, text);
    setClass(this.fwResult, 'is-error', error);
  }

  private async loadFormWeb(): Promise<void> {
    try {
      const s = await api.settings();
      const url = typeof s.formwebUrl === 'string' ? s.formwebUrl : '';
      this.saved = url;
      setValue(this.fwInput, url);
      this.autoCheck.checked = s['receive.autoCheck'] === true;
      this.autoBuild.checked = s['receive.autoBuild'] === true;
      this.checks.fill(s);
    } catch {
      this.result('The engine is not reachable', true);
    }
  }

  private async saveFlag(key: 'receive.autoCheck' | 'receive.autoBuild', box: HTMLInputElement): Promise<void> {
    const wanted = box.checked;
    try {
      const s = await api.putSettings({ [key]: wanted });
      box.checked = s[key] === true;
      emit('fp:settings-changed', {});
    } catch (e) {
      box.checked = !wanted;
      emit('fp:notice', { kind: 'error', text: e instanceof Error ? e.message : 'Request failed' });
    }
  }

  private async saveFormWeb(): Promise<boolean> {
    const url = this.fwInput.value.trim();
    if (!url) { this.result('Enter the FormWeb address.', true); return false; }
    if (url === this.saved) { this.result('Saved.'); return true; }
    setDisabled(this.fwSave, true);
    setDisabled(this.fwTest, true);
    try {
      const s = await api.putSettings({ formwebUrl: url });
      this.saved = typeof s.formwebUrl === 'string' ? s.formwebUrl : url;
      setValue(this.fwInput, this.saved);
      this.result('Saved.');
      emit('fp:settings-changed', {});
      return true;
    } catch (e) {
      this.result(e instanceof Error ? e.message : 'Request failed', true);
      return false;
    } finally {
      setDisabled(this.fwSave, false);
      setDisabled(this.fwTest, false);
    }
  }

  private async testFormWeb(): Promise<void> {
    if (!(await this.saveFormWeb())) return;
    setDisabled(this.fwTest, true);
    this.result('Testing');
    try {
      const s = await api.formwebStatus();
      const url = typeof s.url === 'string' ? s.url : this.saved;
      if (s.reachable === true) {
        const ms = typeof s.latencyMs === 'number' ? s.latencyMs : 0;
        this.result(`FormWeb answered at ${url} in ${ms} ms`);
      } else {
        this.result(`FormWeb is not reachable at ${url}`, true);
      }
    } catch (e) {
      this.result(e instanceof Error ? e.message : 'Request failed', true);
    } finally {
      setDisabled(this.fwTest, false);
    }
  }
}
