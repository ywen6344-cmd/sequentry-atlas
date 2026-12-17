// 格式转换（Twinlit 免费工具）：JPG / PNG / WebP / AVIF 互转，能读 iPhone 的 HEIC；批量、调质量、改尺寸、打包下载。图片不上传。
// JPG / PNG / WebP 用浏览器自带的编码；AVIF 用 jSquash（Apache-2.0，Google Squoosh 的编码器）；HEIC 用 libheif（LGPL-3.0，单独加载）；
// 打包用 fflate（MIT）。依赖 assets/tools/kit.js。
(() => {
  const K = window.TLKit;
  const $ = (id) => document.getElementById(id);
  const root = $('cv');
  if (!root || !K) return;
  const els = { drop: $('cv-drop'), file: $('cv-file'), res: $('cv-res'), list: $('cv-list'), fmt: $('cv-fmt'), q: $('cv-q'), qv: $('cv-qv'),
    resize: $('cv-resize'), long: $('cv-long'), go: $('cv-go'), zip: $('cv-zip'), clear: $('cv-clear'), status: $('cv-status'), qrow: $('cv-qrow') };
  const FMT = { jpg: ['image/jpeg', 'jpg', 88], png: ['image/png', 'png', 0], webp: ['image/webp', 'webp', 85], avif: ['image/avif', 'avif', 60] };
  let items = [], busy = false;

  const label = (f) => {
    const n = f.name.toLowerCase();
    if (/\.(heic|heif)$/.test(n)) return 'HEIC';
    const t = (f.type.split('/')[1] || n.split('.').pop() || '').toUpperCase();
    return t === 'JPEG' ? 'JPG' : t;
  };
  function syncOpts() {
    const [, , q] = FMT[els.fmt.value];
    els.qrow.hidden = !q;
    if (q && !els.q.dataset.touched) els.q.value = q;
    els.qv.textContent = els.q.value;
    els.long.disabled = !els.resize.checked;
  }
  function row(it) {
    const out = it.out ? `<span class="cv-new">${FMT[it.fmt][1].toUpperCase()} · ${it.ow} × ${it.oh} · ${K.fmtBytes(it.out.size)}<em class="${it.out.size <= it.file.size ? 'down' : 'up'}">${it.out.size <= it.file.size ? '小了' : '大了'} ${Math.abs(Math.round((1 - it.out.size / it.file.size) * 100))}%</em></span>`
      : it.err ? `<span class="cv-err">${it.err}</span>` : it.doing ? '<span class="cv-doing">转换中…</span>' : '';
    return `<div class="cv-row" data-i="${it.id}"><span class="cv-thumb">${it.thumb ? `<img src="${it.thumb}" alt="">` : ''}</span>
      <span class="cv-name"><b>${it.file.name}</b><small>${label(it.file)}${it.w ? ` · ${it.w} × ${it.h}` : ''} · ${K.fmtBytes(it.file.size)}</small></span>
      ${out}<span class="cv-btns">${it.out ? '<button class="btn secondary sm" data-act="dl">下载</button>' : ''}<button class="btn secondary sm" data-act="rm" aria-label="移除">×</button></span></div>`;
  }
  const paint = () => {
    els.list.innerHTML = items.map(row).join('');
    els.res.hidden = !items.length; root.classList.toggle('has', items.length > 0);
    els.zip.disabled = !items.some((i) => i.out);
    els.go.disabled = busy || !items.length;
  };

  let nextId = 1;
  async function add(files) {
    for (const file of files) {
      const it = { id: nextId++, file };
      items.push(it); paint();
      try {
        it.src = await K.open(file);
        it.w = it.src.width; it.h = it.src.height;
        const k = 80 / Math.max(it.w, it.h);
        it.thumb = K.toCanvas(it.src, Math.max(1, Math.round(it.w * k)), Math.max(1, Math.round(it.h * k))).toDataURL('image/png');   // PNG：透明图的缩略图不会变黑
      } catch (e) { it.err = e.message || '打不开'; }
      paint();
    }
    els.status.textContent = `${items.length} 张。选好格式，点“开始转换”。`;
  }

  let avifP = null;
  const avif = () => avifP || (avifP = (async () => {
    // 直接加载单线程编码器（jSquash 的入口会去找 wasm-feature-detect，浏览器里找不到）
    const [{ initEmscriptenModule }, codec] = await Promise.all([import(K.VENDOR + 'jsquash-avif/utils.js'), import(K.VENDOR + 'jsquash-avif/codec/enc/avif_enc.js')]);
    const { defaultOptions } = await import(K.VENDOR + 'jsquash-avif/meta.js');
    const mod = await initEmscriptenModule(codec.default);
    return (img, quality) => {
      const out = mod.encode(new Uint8Array(img.data.buffer), img.width, img.height, { ...defaultOptions, quality, speed: 6 });
      if (!out) throw new Error('AVIF 编码失败');
      return new Blob([out.buffer || out], { type: 'image/avif' });
    };
  })());

  async function convert(it) {
    const [mime, , qDef] = FMT[els.fmt.value];
    const q = qDef ? +els.q.value : 0;
    let w = it.w, h = it.h;
    if (els.resize.checked) {
      const L = Math.max(100, Math.min(10000, +els.long.value || 2000)), k = L / Math.max(w, h);
      if (k < 1) { w = Math.round(w * k); h = Math.round(h * k); }   // 只缩小不放大（放大用“图片放大”）
    }
    const c = K.toCanvas(it.src, w, h);
    if (mime === 'image/jpeg') {   // JPG 没有透明，透明的地方铺白
      const b = document.createElement('canvas'); b.width = w; b.height = h;
      const x = b.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.drawImage(c, 0, 0);
      return { blob: await K.toBlob(b, mime, q / 100), w, h };
    }
    if (mime === 'image/avif') {
      const enc = await avif();
      return { blob: enc(c.getContext('2d').getImageData(0, 0, w, h), q), w, h };
    }
    const blob = await K.toBlob(c, mime, q ? q / 100 : undefined);
    if (!blob || blob.type !== mime) throw new Error('这个浏览器不支持导出 ' + mime.split('/')[1].toUpperCase() + '，换 Chrome 或 Edge');
    return { blob, w, h };
  }

  async function runAll() {
    busy = true; paint();
    els.status.textContent = '正在转换…';
    const fmt = els.fmt.value;
    let ok = 0;
    for (const it of items) {
      if (!it.src) continue;
      it.doing = true; it.out = null; it.err = null; paint();
      await K.nextFrame();
      try { const r = await convert(it); it.out = r.blob; it.ow = r.w; it.oh = r.h; it.fmt = fmt; ok++; }
      catch (e) { console.error(e); it.err = K.explain(e); }
      it.doing = false; paint();
    }
    busy = false; paint();
    const before = items.reduce((s, i) => s + (i.out ? i.file.size : 0), 0), after = items.reduce((s, i) => s + (i.out ? i.out.size : 0), 0);
    els.status.textContent = ok ? `转好了 ${ok} 张：${K.fmtBytes(before)} → ${K.fmtBytes(after)}。可以一张张下载，或者“全部打包下载”。` : '没有转换成功的图片。';
  }
  const outName = (it) => `${it.file.name.replace(/\.[^.]+$/, '')}.${FMT[it.fmt][1]}`;

  let fflateP = null;
  const loadZip = () => fflateP || (fflateP = new Promise((ok, bad) => {
    const s = document.createElement('script'); s.src = K.VENDOR + 'fflate/fflate.umd.js';
    s.onload = () => ok(window.fflate); s.onerror = () => bad(new Error('打包工具没加载上'));
    document.head.appendChild(s);
  }));
  async function zipAll() {
    const z = await loadZip(), files = {}, used = new Set();
    for (const it of items) {
      if (!it.out) continue;
      let n = outName(it), k = 2;
      while (used.has(n)) n = outName(it).replace(/(\.\w+)$/, `_${k++}$1`);
      used.add(n);
      files[n] = [new Uint8Array(await it.out.arrayBuffer()), { level: 0 }];   // 图片本身已经压缩过，打包不再压
    }
    K.download(new Blob([z.zipSync(files)], { type: 'application/zip' }), `序引海图_格式转换_${items.filter((i) => i.out).length}张.zip`);
  }

  K.pick(els.drop, els.file, add);
  els.fmt.addEventListener('change', () => { els.q.dataset.touched = ''; syncOpts(); });
  els.q.addEventListener('input', () => { els.q.dataset.touched = '1'; els.qv.textContent = els.q.value; });
  els.resize.addEventListener('change', syncOpts);
  els.go.addEventListener('click', () => !busy && runAll());
  els.zip.addEventListener('click', zipAll);
  els.clear.addEventListener('click', () => { items = []; paint(); els.status.textContent = ''; });
  els.list.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    const id = +b.closest('.cv-row').dataset.i, it = items.find((x) => x.id === id);
    if (b.dataset.act === 'rm') { items = items.filter((x) => x !== it); paint(); }
    if (b.dataset.act === 'dl' && it.out) K.download(it.out, outName(it));
  });
  syncOpts(); paint();
})();
