// testler.json + girdi.json → run/<tur>/<id>.txt (asistanın ilk mesajı birebir) + manifest
// Kullanım: node vakalar.js <girdi.json> <testler.json> <run klasörü>
const fs = require('fs'), path = require('path');
const [g, t, outDir] = process.argv.slice(2);
const G = JSON.parse(fs.readFileSync(g, 'utf8')), T = JSON.parse(fs.readFileSync(t, 'utf8'));
const rows = JSON.parse(fs.readFileSync(path.join(path.dirname(g), 'satirlar.json'), 'utf8'));
fs.mkdirSync(outDir, {recursive: true});
const man = [];
for (const v of T) {
  let ctx = '';
  if (v.reklam) {
    const n = (s) => (s || '').normalize('NFC');  // Meta adlarında NFD (Ü = U + ¨) var
    const r = rows.find((x) => n(x.ad) === n(v.reklam) && (!v.set || n(x.set) === n(v.set)));
    if (!r) throw new Error('reklam yok: ' + v.reklam);
    ctx = G.ctx[r.id];
  }
  const ilk = `${G.kurallar}\n\nVERİ (Meta reklam yöneticisinden; tek doğru kaynak bu):\n${G.veri}\n\n${ctx}KULLANICININ SORUSU: ${v.sorular[0]}`;
  fs.writeFileSync(path.join(outDir, v.id + '.txt'), ilk);
  man.push({id: v.id, takip: v.sorular.slice(1).map((q, i) => ({tur: i + 2, mesaj: q}))});
}
fs.writeFileSync(path.join(outDir, 'manifest.json'), JSON.stringify(man, null, 1));
console.log(man.length, 'vaka');
