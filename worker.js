// Ikona Pieniążka zmienia się co miesiąc (czas polski). Adresy zostają te same, zmienia się tylko zawartość.
// Reszta strony to zwykłe pliki z site/ – ten skrypt działa wyłącznie dla ścieżek z "run_worker_first" w wrangler.jsonc.
const month = () => new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Warsaw', month: '2-digit' }).format(new Date());
const FILES = { '/icons/icon-192.png': '192', '/icons/icon-512.png': '512', '/icons/maskable-512.png': 'mask', '/icons/apple-touch-icon.png': '180', '/favicon.ico': '192' };

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    try {
      const m = month();
      if (url.pathname === '/manifest.webmanifest') {
        const res = await env.ASSETS.fetch(request);
        if (!res.ok) return res;
        const man = await res.json();
        const png = (n, size, extra) => ({ src: `/icons/p/${m}-${n}.png`, sizes: `${size}x${size}`, type: 'image/png', ...extra });
        man.icons = [png('192', 192), png('512', 512), png('mask', 512, { purpose: 'maskable' })];
        return new Response(JSON.stringify(man), { headers: { 'content-type': 'application/manifest+json; charset=utf-8', 'cache-control': 'public, max-age=3600' } });
      }
      const n = FILES[url.pathname];
      if (n) {
        const res = await env.ASSETS.fetch(new URL(`/icons/p/${m}-${n}.png`, url));
        if (res.ok) return new Response(res.body, { headers: { 'content-type': 'image/png', 'cache-control': 'public, max-age=3600' } });
      }
    } catch (e) { /* w razie kłopotu zwykły plik */ }
    return env.ASSETS.fetch(request);
  }
};
