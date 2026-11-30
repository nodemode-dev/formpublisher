import { api } from '../api';
import { q, setText } from './dom';

const LOADING = 'Loading the notices...';
const FAILED = 'The notices could not be loaded. THIRD-PARTY-NOTICES.txt beside the app holds the same text.';

export function noticesHtml(): string {
  return `<details class="fp-notices"><summary>Third-party notices</summary><pre class="fp-notices-text" tabindex="0">${LOADING}</pre><p class="fp-notices-error" role="status" hidden>${FAILED}</p></details>`;
}

export function bindNotices(root: HTMLElement): void {
  const section = q<HTMLDetailsElement>(root, '.fp-notices');
  const text = q(section, '.fp-notices-text');
  const error = q(section, '.fp-notices-error');
  let asked = false;
  section.addEventListener('toggle', () => {
    if (!section.open || asked) return;
    asked = true;
    error.hidden = true;
    api.notices()
      .then((body) => { setText(text, body); })
      .catch(() => {
        asked = false;
        error.hidden = false;
      });
  });
}
