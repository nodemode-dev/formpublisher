import { initLanguage } from './i18n';
import { installChrome } from './ui/chrome';
import { startDesktopEntry } from './ui/desktop-entry';
import { revealApp } from './ui/dom';
import { bootScale } from './ui/ui-scale';
import { loadWindowKey } from './window-key';

const READY_CAP_MS = 900;

bootScale();

void loadWindowKey()
  .catch(() => undefined)
  .then(() => initLanguage())
  .catch(() => undefined)
  .then(() => import('./app'))
  .then(async (m) => {
    const app = await m.startApp();
    installChrome(app);
    await Promise.race([app.ready, new Promise<void>((r) => window.setTimeout(r, READY_CAP_MS))]);
    revealApp();
    startDesktopEntry();
  });
