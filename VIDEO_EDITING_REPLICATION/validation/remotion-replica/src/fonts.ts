import {continueRender, delayRender, staticFile} from 'remotion';
// Inter (SIL OFL 1.1, see public/fonts/LICENSE-Inter-OFL.txt) is bundled so renders are identical offline and on
// any OS. Windows has no Inter system font; Google Fonts loading also fails behind TLS-intercepting proxies.
export const FONT_FAMILY = 'InterBundled';
const weights: Array<[string, string]> = [['500', 'Inter-Medium.otf'], ['700', 'Inter-Bold.otf'], ['800', 'Inter-ExtraBold.otf']];
if (typeof document !== 'undefined') {
  const handle = delayRender('Loading bundled Inter');
  Promise.all(weights.map(([w, f]) => new FontFace(FONT_FAMILY, `url(${staticFile(`fonts/${f}`)}) format('opentype')`, {weight: w}).load()))
    .then((faces) => { faces.forEach((ff) => document.fonts.add(ff)); continueRender(handle); })
    .catch((err) => { console.error(err); continueRender(handle); });
}
