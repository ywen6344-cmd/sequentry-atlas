// 亚马逊主图体检（Twinlit 免费工具）。图片只在浏览器里处理，不上传。不用 AI：按像素逐条算，结果每次一样。
// 做法见 官网宣发\03_免费工具方案_v0.1.md；规则来源和核对日期在下面 RULES，页面上也列出来。以后 Studio 的“平台要求”检查共用这套规则。
(() => {
  const RULES = {
    checked: '2026-11-02',
    minSide: 1000,      // 亚马逊员工在官方卖家论坛：主图最长边至少 1000 像素
    hardMin: 500,       // 技术要求：最长边 500–10000 像素
    maxSide: 10000,
    fill: 0.85,         // 产品占画面 85% 以上
    formats: { JPEG: 'ok', PNG: 'ok', TIFF: 'ok', GIF: 'ok' },   // 亚马逊更推荐 JPEG
  };
  const WORK = 4000;    // 分析和修图时最长边最多按 4000 像素算（再大浏览器吃不消）
  const $ = (id) => document.getElementById(id);
  const root = $('mc');
  if (!root) return;
  const els = { drop: $('mc-drop'), file: $('mc-file'), res: $('mc-res'), img: $('mc-img'), ov: $('mc-ov'), show: $('mc-show'), meta: $('mc-meta'),
    sum: $('mc-sum'), list: $('mc-list'), fix: $('mc-fix'), dl: $('mc-dl'), again: $('mc-again'), note: $('mc-note'), busy: $('mc-busy') };

  // ---------- 读文件头：格式、色彩、透明、动图 ----------
  const str = (b, o, n) => String.fromCharCode(...b.subarray(o, o + n));
  const u32 = (b, o) => ((b[o] << 24) | (b[o + 1] << 16) | (b[o + 2] << 8) | b[o + 3]) >>> 0;
  function sniff(b) {
    if (b[0] === 0xff && b[1] === 0xd8) return 'JPEG';
    if (b[0] === 0x89 && str(b, 1, 3) === 'PNG') return 'PNG';
    if (str(b, 0, 4) === 'GIF8') return 'GIF';
    if (str(b, 0, 4) === 'II*\0' || str(b, 0, 4) === 'MM\0*') return 'TIFF';
    if (str(b, 0, 4) === 'RIFF' && str(b, 8, 4) === 'WEBP') return 'WebP';
    if (str(b, 4, 4) === 'ftyp') { const br = str(b, 8, 4); return br.startsWith('avi') ? 'AVIF' : 'HEIC'; }
    if (str(b, 0, 2) === 'BM') return 'BMP';
    return '未知';
  }
  function iccInfo(p) {
    try {
      const space = str(p, 16, 4).trim();
      const n = u32(p, 128);
      for (let t = 0; t < n; t++) {
        const o = 132 + t * 12;
        if (str(p, o, 4) !== 'desc') continue;
        const off = u32(p, o + 4), type = str(p, off, 4);
        if (type === 'desc') return { space, name: str(p, off + 12, Math.max(0, u32(p, off + 8) - 1)) };
        if (type === 'mluc') {
          const len = u32(p, off + 20), so = off + u32(p, off + 24);
          let s = ''; for (let i = 0; i < len; i += 2) s += String.fromCharCode((p[so + i] << 8) | p[so + i + 1]);
          return { space, name: s };
        }
      }
      return { space, name: '' };
    } catch (e) { return null; }
  }
  function jpegInfo(b) {
    const info = { comps: 3, icc: null };
    const icc = [];
    let i = 2;
    while (i + 4 < b.length && b[i] === 0xff) {
      const m = b[i + 1];
      if (m === 0xd8 || (m >= 0xd0 && m <= 0xd7) || m === 0x01) { i += 2; continue; }
      const len = (b[i + 2] << 8) | b[i + 3];
      const seg = b.subarray(i + 4, i + 2 + len);
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) info.comps = seg[5];
      if (m === 0xe2 && str(seg, 0, 11) === 'ICC_PROFILE') icc.push([seg[12], seg.subarray(14)]);
      if (m === 0xda) break;
      i += 2 + len;
    }
    if (icc.length) {
      icc.sort((a, c) => a[0] - c[0]);
      const total = icc.reduce((s, x) => s + x[1].length, 0), p = new Uint8Array(total);
      let o = 0; for (const [, d] of icc) { p.set(d, o); o += d.length; }
      info.icc = iccInfo(p);
    }
    return info;
  }
  function pngInfo(b) {
    const info = { alpha: b[25] === 4 || b[25] === 6, icc: null, srgb: false, animated: false };
    let i = 8;
    while (i + 8 < b.length) {
      const len = u32(b, i), type = str(b, i + 4, 4);
      if (type === 'tRNS') info.alpha = true;
      if (type === 'sRGB') info.srgb = true;
      if (type === 'acTL') info.animated = true;
      if (type === 'iCCP') { let e = i + 8; while (b[e] && e < i + 88) e++; info.icc = { space: 'RGB', name: str(b, i + 8, e - i - 8) }; }
      if (type === 'IDAT' || type === 'IEND') break;
      i += 12 + len;
    }
    return info;
  }
  function gifAnimated(b) {
    let n = 0;
    for (let i = 0; i < b.length - 2 && n < 2; i++) if (b[i] === 0x21 && b[i + 1] === 0xf9 && b[i + 2] === 0x04) n++;
    return n > 1;
  }

  // ---------- 像素分析 ----------
  // 背景 = 从四条边往里连通的浅色中性像素（r、g、b 都 ≥ 228，且彼此相差 ≤ 14）。产品 = 其余部分。
  // 边框宽度：从最外圈往里，和最外圈同一种颜色、颜色均匀、不是白色、不透明的圈数（最多到短边的 1/8）
  function borderWidth(d, w, h) {
    const px = (x, y) => (y * w + x) * 4;
    const i0 = px(0, 0), c0 = [d[i0], d[i0 + 1], d[i0 + 2]];
    if (d[i0 + 3] < 250 || Math.min(...c0) >= 228) return 0;
    const same = (i) => d[i + 3] >= 250 && Math.abs(d[i] - c0[0]) + Math.abs(d[i + 1] - c0[1]) + Math.abs(d[i + 2] - c0[2]) < 30;
    let k = 0;
    for (; k < Math.min(w, h) / 8; k++) {
      let ok = true;
      for (let x = k; x < w - k && ok; x += 3) ok = same(px(x, k)) && same(px(x, h - 1 - k));
      for (let y = k; y < h - k && ok; y += 3) ok = same(px(k, y)) && same(px(w - 1 - k, y));
      if (!ok) break;
    }
    // 边框里面一圈要是浅色（白底）才算“边框”；整张都是同一种颜色说明是彩色背景，不是边框
    if (k === 0 || k >= Math.min(w, h) / 8) return 0;
    const j = px(Math.floor(w / 2), k);
    return d[j] >= 228 && d[j + 1] >= 228 && d[j + 2] >= 228 ? k : 0;
  }

  function analyze(d, w, h) {
    const N = w * h, bg = new Uint8Array(N), st = new Int32Array(N);
    const bw = borderWidth(d, w, h);   // 有边框时从边框里面开始找背景，边框本身不算背景也不算产品
    const inB = (p) => { const x = p % w, y = (p / w) | 0; return x < bw || y < bw || x >= w - bw || y >= h - bw; };
    const light = (p) => { const i = p * 4, r = d[i], g = d[i + 1], b = d[i + 2]; return d[i + 3] >= 250 && r >= 228 && g >= 228 && b >= 228 && Math.max(r, g, b) - Math.min(r, g, b) <= 14; };
    let sp = 0, edge = 0, edgeLight = 0, edgeClear = 0;
    const seed = (p) => { edge++; if (d[p * 4 + 3] < 128) edgeClear++; if (light(p)) { edgeLight++; if (!bg[p]) { bg[p] = 1; st[sp++] = p; } } };
    for (let x = bw; x < w - bw; x++) { seed(bw * w + x); seed((h - 1 - bw) * w + x); }
    for (let y = bw + 1; y < h - 1 - bw; y++) { seed(y * w + bw); seed(y * w + w - 1 - bw); }
    while (sp) {
      const p = st[--sp], x = p % w;
      if (x > bw && !bg[p - 1] && light(p - 1)) { bg[p - 1] = 1; st[sp++] = p - 1; }
      if (x < w - 1 - bw && !bg[p + 1] && light(p + 1)) { bg[p + 1] = 1; st[sp++] = p + 1; }
      if (p >= w * (bw + 1) && !bg[p - w] && light(p - w)) { bg[p - w] = 1; st[sp++] = p - w; }
      if (p < N - w * (bw + 1) && !bg[p + w] && light(p + w)) { bg[p + w] = 1; st[sp++] = p + w; }
    }
    // 产品边缘一圈（halo）：JPEG 压缩会在产品边上留下 253、254 这样的杂色，这是正常现象，不算背景不纯白。
    // 宽度 = 最长边的 0.5%，至少 12 像素（JPEG 按 8 × 8 的小块压缩，杂色会落在产品边外一两个小块里）；只排除紧贴产品的这一圈，其余背景必须是 255。
    const prodM = new Uint8Array(N);
    for (let p = 0; p < N; p++) if (!bg[p] && !inB(p) && d[p * 4 + 3] >= 128) prodM[p] = 1;
    const r = Math.max(12, Math.round(Math.max(w, h) * 0.005));
    const tmp = new Uint8Array(N), halo = new Uint8Array(N);
    for (let y = 0; y < h; y++) { let c = 0; const o = y * w; for (let x = -r; x < w; x++) { if (x + r < w) c += prodM[o + x + r]; if (x - r - 1 >= 0) c -= prodM[o + x - r - 1]; if (x >= 0) tmp[o + x] = c > 0 ? 1 : 0; } }
    for (let x = 0; x < w; x++) { let c = 0; for (let y = -r; y < h; y++) { if (y + r < h) c += tmp[(y + r) * w + x]; if (y - r - 1 >= 0) c -= tmp[(y - r - 1) * w + x]; if (y >= 0) halo[y * w + x] = c > 0 ? 1 : 0; } }
    let bgN = 0, pure = 0, worst = 255, haloN = 0, haloImpure = 0;
    const rows = new Int32Array(h), cols = new Int32Array(w);
    for (let p = 0; p < N; p++) {
      const i = p * 4;
      if (bg[p]) {
        const m = Math.min(d[i], d[i + 1], d[i + 2]);
        if (halo[p]) { haloN++; if (m < 255) haloImpure++; continue; }
        bgN++;
        if (m === 255) pure++; else if (m < worst) worst = m;
      } else if (prodM[p]) { rows[(p / w) | 0]++; cols[p % w]++; }
    }
    for (let p = 0; p < N; p++) if (halo[p] && bg[p]) bg[p] = 3;   // 3 = 产品边缘那一圈背景（页面上不标红）
    if (bw) for (let p = 0; p < N; p++) if (inB(p)) bg[p] = 2;      // 2 = 边框
    // 产品外框：忽略零星的小点（一行 / 一列里产品像素太少的不算）
    const tr = Math.max(2, Math.round(w * 0.002)), tc = Math.max(2, Math.round(h * 0.002));
    let y0 = 0, y1 = h - 1, x0 = 0, x1 = w - 1;
    while (y0 < h && rows[y0] < tr) y0++;
    while (y1 > y0 && rows[y1] < tr) y1--;
    while (x0 < w && cols[x0] < tc) x0++;
    while (x1 > x0 && cols[x1] < tc) x1--;
    const found = y0 < h && x0 < w;
    const box = found ? { x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1 } : null;
    const touch = found ? [y0 <= bw && '上', y1 >= h - 1 - bw && '下', x0 <= bw && '左', x1 >= w - 1 - bw && '右'].filter(Boolean) : [];
    return { bg, bgN, pure, worst, box, touch, border: bw > 0, bw, haloN, haloImpure,
      edgeLightFrac: edge ? edgeLight / edge : 0, edgeClearFrac: edge ? edgeClear / edge : 0, fill: box ? Math.max(box.w / w, box.h / h) : 0 };
  }

  // ---------- 出结果 ----------
  const S = { ok: '合格', warn: '建议改', fail: '不合格', look: '请你看一眼' };
  function checks(f, a, w0, h0) {
    const out = [];
    const long = Math.max(w0, h0);
    // 格式
    if (f.fmt === 'JPEG') out.push(['ok', '文件格式', 'JPEG', '亚马逊推荐 JPEG。']);
    else if (RULES.formats[f.fmt] && !f.animated) out.push(['ok', '文件格式', f.fmt, '可以用；亚马逊更推荐 JPEG，一键修好会转成 JPEG。']);
    else if (f.animated) out.push(['fail', '文件格式', `动图 ${f.fmt}`, '亚马逊只收不动的 GIF。']);
    else out.push(['fail', '文件格式', f.fmt, '亚马逊只收 JPEG、TIFF、PNG、不动的 GIF。一键修好会转成 JPEG。', true]);
    // 尺寸
    if (long < RULES.hardMin) out.push(['fail', '尺寸', `${w0} × ${h0}`, `最长边不到 ${RULES.hardMin} 像素，上传不了。需要更大的原图。`]);
    else if (long < RULES.minSide) out.push(['fail', '尺寸', `${w0} × ${h0}`, `主图最长边至少 ${RULES.minSide} 像素，买家才能放大看细节。`, true]);
    else if (long > RULES.maxSide) out.push(['fail', '尺寸', `${w0} × ${h0}`, `最长边超过 ${RULES.maxSide} 像素。`, true]);
    else out.push(['ok', '尺寸', `${w0} × ${h0}`, long < 1600 ? '够用；1600 像素以上放大看更清楚。' : '够大，放大看也清楚。']);
    // 色彩（官方页面没写色彩模式，这里只是建议）
    const icc = f.icc && f.icc.name;
    if (f.fmt === 'JPEG' && f.comps === 4) out.push(['warn', '色彩模式', 'CMYK', 'CMYK 是印刷用的，网页上颜色可能偏。建议转成 sRGB（一键修好会转）。', true]);
    else if (icc && !/srgb/i.test(icc)) out.push(['warn', '色彩配置', icc, '不是 sRGB，在买家屏幕上颜色可能和你看到的不一样。建议转成 sRGB（一键修好会转）。', true]);
    else out.push(['ok', '色彩', icc || 'sRGB / 未注明', '']);
    // 背景
    const clear = a.edgeClearFrac > 0.3;
    const notWhite = !clear && a.edgeLightFrac < 0.6;
    if (clear) out.push(['fail', '背景', '透明', '背景是透明的，不是纯白。亚马逊要求主图纯白底（RGB 255, 255, 255）。一键修好会铺成纯白。', true]);
    else if (notWhite) {
      out.push(['fail', '背景', '不是白底', '四边大多不是白色。主图要纯白底（RGB 255, 255, 255）。彩色、灰色或场景背景要先把产品抠出来，“一键白底”上线后可以直接做。']);
      out.push(['look', '其它几项', '', '背景不是白色时，产品占比、裁边、边框没法准确算，抠成白底后再查。']);
      return out.concat(manual);
    } else {
      const frac = a.bgN ? a.pure / a.bgN : 0;
      const halo = a.haloN && a.haloImpure / a.haloN > 0.02 ? '产品边上一圈有轻微的压缩杂色，这是 JPEG 的正常现象，不算。' : '';
      if (frac >= 0.995) out.push(['ok', '背景纯白', `${(frac * 100).toFixed(1)}% 是 255, 255, 255`, halo]);
      else out.push(['fail', '背景纯白', `${(frac * 100).toFixed(1)}% 是纯白`, `看起来白，其实有 ${((1 - frac) * 100).toFixed(1)}% 不是 255, 255, 255，最灰的地方是 ${a.worst}。图上红色的地方就是。一键修好会改成纯白，产品不动。`, true]);
    }
    // 产品占比
    if (!a.box) out.push(['fail', '产品占画面', '找不到产品', '整张图几乎都是背景色。']);
    else if (a.fill >= RULES.fill) out.push(['ok', '产品占画面', `${Math.round(a.fill * 100)}%`, `要求 ${RULES.fill * 100}% 以上。`]);
    else out.push(['fail', '产品占画面', `${Math.round(a.fill * 100)}%`, `产品太小，要占画面 ${RULES.fill * 100}% 以上（按产品最长的一边算）。一键修好会裁掉多余的白边，让产品占 88% 并居中。`, true]);
    // 裁边
    if (a.touch.length) out.push(['warn', '产品完整', `碰到${a.touch.join('、')}边`, '产品碰到了图片边缘，看看是不是被裁掉了一部分。主图要拍到完整的产品。']);
    // 边框
    if (a.border) out.push(['fail', '边框', `${a.bw} 像素宽`, '四周有一圈边框，主图不能加边框。一键修好会去掉。', true]);
    return out.concat(manual);
  }
  // 机器查不准的，请人看一眼
  const manual = [
    ['look', '文字、标志、水印', '', '主图上不能有额外的文字、图形、水印、促销角标。'],
    ['look', '多余物品', '', '不能有不随产品附带的道具、配件。'],
    ['look', '真实照片、清楚', '', '要是实拍照片，不能是画的；光线够、对焦清楚、没有锯齿和马赛克。'],
  ];

  let cur = null;   // 当前文件
  const fmtBytes = (n) => n > 1048576 ? `${(n / 1048576).toFixed(1)} MB` : `${Math.round(n / 1024)} KB`;
  function render(f, a, list, w, h, bmp, label) {
    const W = els.img.parentElement.clientWidth || 520, k = Math.min(1, W / w), cw = Math.round(w * k), ch = Math.round(h * k);
    for (const c of [els.img, els.ov]) { c.width = cw; c.height = ch; }
    els.img.getContext('2d').drawImage(bmp, 0, 0, cw, ch);
    const o = els.ov.getContext('2d'), od = o.createImageData(cw, ch);
    // 不纯白的背景标红（按显示尺寸取样）
    const sx = w / cw, sy = h / ch;
    for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
      const p = ((y * sy) | 0) * w + ((x * sx) | 0);
      // 不纯白的背景、边框标红；产品边上那一圈压缩杂色不标
      if ((a.bg[p] === 1 && a.notPure[p]) || a.bg[p] === 2) { const i = (y * cw + x) * 4; od.data[i] = 255; od.data[i + 1] = 40; od.data[i + 2] = 90; od.data[i + 3] = 170; }
    }
    o.putImageData(od, 0, 0);
    if (a.box) {
      o.strokeStyle = 'rgba(56,182,255,.95)'; o.lineWidth = 1.5; o.setLineDash([6, 4]);
      o.strokeRect(a.box.x * k + .5, a.box.y * k + .5, a.box.w * k, a.box.h * k);
    }
    const bad = list.filter((x) => x[0] === 'fail').length, warn = list.filter((x) => x[0] === 'warn').length;
    els.sum.className = 'mc-sum ' + (bad ? 'fail' : warn ? 'warn' : 'ok');
    els.sum.innerHTML = `<b>${label ? label + '：' : ''}${bad ? `${bad} 项不合格` : warn ? '基本合格' : '能查的都合格'}</b><span>${warn ? `${warn} 项建议改 · ` : ''}最后 3 项请你自己看一眼</span>`;
    els.list.innerHTML = list.map(([s, t, v, n]) => `<div class="mc-row ${s}"><i></i><div><b>${t}</b><span class="mc-v">${v || ''}</span><small>${S[s]}${n ? ' · ' + n : ''}</small></div></div>`).join('');
    els.meta.textContent = `${f.fmt} · ${w0h(f)} · ${fmtBytes(f.size)}`;
    els.fix.hidden = !list.some((x) => x[4]);
  }
  const w0h = (f) => `${f.w} × ${f.h}`;

  async function decode(blob, raw) {
    try { return await createImageBitmap(blob, raw ? { colorSpaceConversion: 'none', premultiplyAlpha: 'none' } : {}); }
    catch (e) { try { return await createImageBitmap(blob); } catch (e2) { return null; } }
  }
  function pixels(bmp, long, smooth) {
    const k = Math.min(1, long / Math.max(bmp.width, bmp.height));
    const w = Math.max(1, Math.round(bmp.width * k)), h = Math.max(1, Math.round(bmp.height * k));
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d', { willReadFrequently: true });
    x.imageSmoothingEnabled = smooth;
    x.drawImage(bmp, 0, 0, w, h);
    return { c, x, w, h, d: x.getImageData(0, 0, w, h).data };
  }
  async function inspect(blob, name, label) {
    const b = new Uint8Array(await blob.slice(0, 2 * 1024 * 1024).arrayBuffer());
    const fmt = sniff(b);
    const f = { name, size: blob.size, fmt, comps: 3, icc: null, animated: false };
    if (fmt === 'JPEG') Object.assign(f, jpegInfo(b));
    if (fmt === 'PNG') { const p = pngInfo(b); f.icc = p.icc; f.animated = p.animated; }
    if (fmt === 'GIF') f.animated = gifAnimated(b);
    const bmp = await decode(blob, true);
    if (!bmp) return { f, err: `浏览器打不开这张图（${fmt}）。先在电脑上把它另存为 JPG 或 PNG 再来。` };
    f.w = bmp.width; f.h = bmp.height;
    // 按原始像素值查（不做色彩转换），最近邻取样：纯白不会被缩放“抹”掉
    const px = pixels(bmp, WORK, false);
    const a = analyze(px.d, px.w, px.h);
    a.notPure = new Uint8Array(px.w * px.h);
    for (let p = 0; p < px.w * px.h; p++) { const i = p * 4; if (Math.min(px.d[i], px.d[i + 1], px.d[i + 2]) < 255) a.notPure[p] = 1; }
    const list = checks(f, a, f.w, f.h);
    return { f, a, list, w: px.w, h: px.h, bmp, label };
  }

  // ---------- 一键修好 ----------
  // 透明 → 白；去边框；连通的浅色背景改成纯白（产品不动）；裁掉多余白边，产品占 88% 居中，做成正方形；
  // 最长边不到 1000 时整体放大到 1000（会变软，页面上提示）；转成 sRGB 的 JPEG。
  async function fix(file) {
    const bmp = await decode(file, false);   // 这次按浏览器的色彩管理解码：输出统一成 sRGB
    const long = Math.max(bmp.width, bmp.height);
    const px = pixels(bmp, WORK, true);
    const { w, h, d, x: ctx } = px;
    for (let i = 0; i < d.length; i += 4) {   // 透明部分铺白
      const al = d[i + 3] / 255;
      if (al < 1) { d[i] = d[i] * al + 255 * (1 - al); d[i + 1] = d[i + 1] * al + 255 * (1 - al); d[i + 2] = d[i + 2] * al + 255 * (1 - al); d[i + 3] = 255; }
    }
    const a = analyze(d, w, h);
    // 背景（含边框、产品边上那一圈浅色杂色）全部改成纯白；产品像素不动
    for (let p = 0; p < w * h; p++) if (a.bg[p]) { const i = p * 4; d[i] = d[i + 1] = d[i + 2] = 255; }
    ctx.putImageData(new ImageData(d, w, h), 0, 0);
    const box = a.box || { x: 0, y: 0, w, h };
    const scaleBack = long / Math.max(w, h);   // 分析时缩小过的倍数
    const target = a.fill >= RULES.fill && a.fill <= 0.95 ? a.fill : 0.88;   // 原来就合格的占比不动
    let side = Math.round(Math.max(box.w, box.h) * scaleBack / target);
    let up = 1;
    if (side < RULES.minSide) { up = RULES.minSide / side; side = RULES.minSide; }
    side = Math.min(side, RULES.maxSide);
    const k = (side * target) / Math.max(box.w, box.h);
    const c = document.createElement('canvas'); c.width = side; c.height = side;
    const o = c.getContext('2d');
    o.fillStyle = '#fff'; o.fillRect(0, 0, side, side);
    o.imageSmoothingQuality = 'high';
    const dw = box.w * k, dh = box.h * k;
    o.drawImage(px.c, box.x, box.y, box.w, box.h, (side - dw) / 2, (side - dh) / 2, dw, dh);
    const blob = await new Promise((r) => c.toBlob(r, 'image/jpeg', 0.95));   // 质量高一点，产品边上的压缩杂色少
    return { blob, up };
  }

  // ---------- 页面 ----------
  const busy = (on, text) => { els.busy.hidden = !on; if (text) els.busy.textContent = text; };
  async function run(file) {
    cur = file;
    if (els.dl.href) URL.revokeObjectURL(els.dl.href);
    els.dl.hidden = true; els.note.textContent = '';
    busy(true, '正在检查…');
    await new Promise((r) => setTimeout(r, 30));
    const r = await inspect(file, file.name);
    busy(false);
    if (r.err) { els.res.hidden = true; els.drop.querySelector('span').textContent = r.err; return; }
    els.res.hidden = false; root.classList.add('has');
    render(r.f, r.a, r.list, r.w, r.h, r.bmp);
  }
  els.file.addEventListener('change', () => els.file.files[0] && run(els.file.files[0]));
  ['dragenter', 'dragover'].forEach((t) => els.drop.addEventListener(t, (e) => { e.preventDefault(); els.drop.classList.add('over'); }));
  ['dragleave', 'drop'].forEach((t) => els.drop.addEventListener(t, (e) => { e.preventDefault(); els.drop.classList.remove('over'); }));
  els.drop.addEventListener('drop', (e) => { const f = e.dataTransfer.files[0]; if (f) run(f); });
  els.again.addEventListener('click', () => els.file.click());
  els.show.addEventListener('change', () => { els.ov.style.opacity = els.show.checked ? 1 : 0; });
  els.fix.addEventListener('click', async () => {
    if (!cur) return;
    busy(true, '正在修…');
    await new Promise((r) => setTimeout(r, 30));
    const { blob, up } = await fix(cur);
    const base = cur.name.replace(/\.[^.]+$/, '');
    const r = await inspect(blob, base + '_主图修好.jpg', '修好后');
    busy(false);
    render(r.f, r.a, r.list, r.w, r.h, r.bmp, '修好后');
    els.dl.href = URL.createObjectURL(blob);
    els.dl.download = base + '_主图修好.jpg';
    els.dl.hidden = false;
    els.fix.hidden = true;
    els.note.textContent = (up > 1.05 ? `原图太小，已整体放大到 ${RULES.minSide} 像素，会有点软；有更大的原图最好。` : '') +
      '只改了背景、边框和留白，产品本身没动。下载前请再看一眼产品边缘。';
  });
})();
