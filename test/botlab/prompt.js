// Panonun gerçek kodunu (index.html + data.js + kasim.js + bot.js) DOM'suz çalıştırıp
// asistanın modele gönderdiği ilk mesajı üretir. Kullanım: node prompt.js <panel klasörü> <çıktı.json>
// Çıktı: {kurallar, veri, ctx: {<reklam id>: ctxNot}, reklamlar: [{id, ad, t}]}
const fs = require('fs'), vm = require('vm'), path = require('path');
const dir = process.argv[2], out = process.argv[3];
const html = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');

// Her özelliği/çağrıyı kendine döndüren sahte DOM
const stub = new Proxy(function () {}, {
  get: (t, k) => k === Symbol.toPrimitive ? () => '' : k === 'length' ? 0 : k === Symbol.iterator ? function* () {} : stub,
  apply: () => stub, construct: () => stub, set: () => true,
});
const ctx = {console, setTimeout: () => 0, clearTimeout() {}, requestAnimationFrame: () => 0, Intl, Math, JSON, Date,
  document: stub, location: {search: '', hash: ''}, localStorage: {getItem: () => null, setItem() {}}, navigator: {},
  matchMedia: () => ({matches: false, addEventListener() {}}), getComputedStyle: () => stub, ResizeObserver: function () { return stub; },
  IntersectionObserver: function () { return stub; }, fetch: async () => ({blob: async () => null}), AbortController: function () { return {abort() {}, signal: {}}; }};
ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx;
vm.createContext(ctx);
for (const f of ['data.js', 'kasim.js', 'bot.js']) vm.runInContext(fs.readFileSync(path.join(dir, f), 'utf8'), ctx, {filename: f});
const ana = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]).join('\n');
// Testte erişmek için sayfa kapsamındaki yardımcıları dışarı aç
// Sayfa kodu tek bir { ... } bloğunda: kancayı son kapanış parantezinden önce koy
const son = ana.lastIndexOf('}');
vm.runInContext(ana.slice(0, son) + `\n;window.__lab = {veri: veriMetni, rows: ROWS, sayi};\n` + ana.slice(son), ctx, {filename: 'index.html'});

const L = ctx.__lab;
const ctxNot = (r) => `[Kullanıcı tabloda şunu seçti: ${r.t === 's' ? 'reklam seti' : r.t === 'a' ? 'KASIM ARŞİVİ kreatifi (geçmiş kampanya; Facebook payı %' + L.sayi(r.fb_pay) + ')' : 'reklam'} "${r.ad}"${r.t === 'r' ? ` (set: ${r.set})` : ''}. Soru bununla ilgili.]\n`;
const reklamlar = L.rows.filter((r) => r.t === 'r' || r.t === 'a').map((r) => ({id: r.id, ad: r.ad, t: r.t}));
const res = {kurallar: ctx.BOT_KURALLAR, veri: L.veri(), ctx: Object.fromEntries(L.rows.filter((r) => r.t !== 'k').map((r) => [r.id, ctxNot(r)])), reklamlar};
fs.writeFileSync(out, JSON.stringify(res, null, 1));
fs.writeFileSync(path.join(path.dirname(out), 'satirlar.json'), JSON.stringify(L.rows.filter((r) => r.t !== 'k').map((r) => ({id: r.id, ad: r.ad, set: r.set, t: r.t})), null, 1));
console.log(`kurallar ${res.kurallar.length} kr, veri ${res.veri.length} kr, ${reklamlar.length} reklam`);
