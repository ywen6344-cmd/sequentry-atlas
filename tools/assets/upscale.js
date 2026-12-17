// 图片放大（Twinlit 免费工具）：Real-ESRGAN general x4v3（BSD-3，约 4.6 MB），在浏览器里分块放大 2 倍 / 4 倍。图片不上传。
// 放大会补出原图里没有的细节：页面上提醒核对文字和花纹，文件名带“放大”。依赖 assets/tools/kit.js。
(() => {
  const K = window.TLKit;
  const $ = (id) => document.getElementById(id);
  const root = $('up');
  if (!root || !K) return;
  const els = { drop: $('up-drop'), file: $('up-file'), res: $('up-res'), seg: $('up-seg'), go: $('up-go'), status: $('up-status'), bar: $('up-bar'),
    view: $('up-view'), a: $('up-a'), b: $('up-b'), dl: $('up-dl'), fmt: $('up-fmt'), again: $('up-again'), meta: $('up-meta'), note: $('up-note') };
  const MAX_OUT = 6000;     // 放大后最长边最多 6000（再大浏览器内存吃不消）
  const OVER = 12;          // 分块时四周多算 12 像素，拼起来没有接缝
  let sessP = null, src = null, file = null, scale = 2, out = null, alpha = false, busy = false, focus = [0.5, 0.5];

  const say = (t, p) => { els.status.textContent = t; els.bar.style.width = p == null ? '0' : `${Math.round(p * 100)}%`; els.bar.parentElement.hidden = p == null; };
  // _web：原文件把输出尺寸和输入尺寸起了同一个名字，运行时会报尺寸不符，改了名（_生成脚本\build_site_models_web.py）
  const getSession = () => sessP || (sessP = K.session('realesr_general_x4v3_web.onnx', (p, cached, got, total) => {
    say(cached ? '正在启动放大模型…' : `第一次使用，正在下载放大模型 ${total ? K.fmtBytes(got) + ' / ' + K.fmtBytes(total) : ''}`, cached ? null : p);
  }).catch((e) => { sessP = null; throw e; }));

  const maxIn = () => Math.floor(MAX_OUT / scale);
  function ready() {
    if (!src) return;
    const long = Math.max(src.width, src.height);
    const tooBig = long > maxIn();
    els.go.disabled = busy || tooBig;
    say(tooBig ? `这张图最长边 ${long} 像素，放大 ${scale} 倍会超过 ${MAX_OUT} 像素。选 2 倍，或者先用“格式转换”缩小一点。`
      : `原图 ${src.width} × ${src.height}，放大 ${scale} 倍后 ${src.width * scale} × ${src.height * scale}。点“开始放大”。`, null);
  }

  async function upscale() {
    busy = true; els.go.disabled = true; els.dl.disabled = true;
    try {
      const h = await getSession(), { ort } = h, s = h.s;
      const meta = s.inputMetadata && s.inputMetadata[0];
      const dims = meta && meta.shape;
      const fixed = dims && typeof dims[2] === 'number' && dims[2] > 0 ? dims[2] : 0;   // 有的导出版本只收固定大小的块
      const T = fixed ? fixed - OVER * 2 : 192;
      const W = src.width, H = src.height, S = scale;
      const inC = K.toCanvas(src), ix = inC.getContext('2d');
      const all = ix.getImageData(0, 0, W, H).data;
      for (let i = 3; i < all.length; i += 4) if (all[i] < 255) { alpha = true; break; }
      out = document.createElement('canvas'); out.width = W * S; out.height = H * S;
      const ox = out.getContext('2d'); ox.imageSmoothingQuality = 'high';
      const tiles = [];
      for (let y = 0; y < H; y += T) for (let x = 0; x < W; x += T) tiles.push([x, y]);
      const t0 = performance.now();
      for (let n = 0; n < tiles.length; n++) {
        const [x, y] = tiles[n];
        const x0 = Math.max(0, x - OVER), y0 = Math.max(0, y - OVER);
        const x1 = Math.min(W, x + T + OVER), y1 = Math.min(H, y + T + OVER);
        const tw = fixed ? fixed : x1 - x0, th = fixed ? fixed : y1 - y0;
        const f = new Float32Array(3 * tw * th);   // 固定块大小时不够的地方补 0
        const pix = ix.getImageData(x0, y0, x1 - x0, y1 - y0).data, pw = x1 - x0;
        for (let yy = 0; yy < y1 - y0; yy++) for (let xx = 0; xx < pw; xx++) {
          const i = (yy * pw + xx) * 4, j = yy * tw + xx;
          f[j] = pix[i] / 255; f[tw * th + j] = pix[i + 1] / 255; f[2 * tw * th + j] = pix[i + 2] / 255;
        }
        const r = await K.run(h, { [s.inputNames[0]]: new ort.Tensor('float32', f, [1, 3, th, tw]) });
        const o = r[h.s.outputNames[0]], od = o.data, OW = tw * 4, OH = th * 4;
        const tc = document.createElement('canvas'); tc.width = (x1 - x0) * 4; tc.height = (y1 - y0) * 4;
        const tx = tc.getContext('2d'), img = tx.createImageData(tc.width, tc.height), P = OW * OH;
        for (let yy = 0; yy < tc.height; yy++) for (let xx = 0; xx < tc.width; xx++) {
          const j = yy * OW + xx, i = (yy * tc.width + xx) * 4;
          img.data[i] = od[j] * 255; img.data[i + 1] = od[P + j] * 255; img.data[i + 2] = od[2 * P + j] * 255; img.data[i + 3] = 255;
        }
        tx.putImageData(img, 0, 0);
        // 只取这一块中间的部分（去掉四周多算的 OVER），按 S/4 缩放画到结果上
        const cx = (x - x0) * 4, cy = (y - y0) * 4, cw = (Math.min(x + T, W) - x) * 4, ch = (Math.min(y + T, H) - y) * 4;
        ox.drawImage(tc, cx, cy, cw, ch, x * S, y * S, cw * S / 4, ch * S / 4);
        const done = (n + 1) / tiles.length, el = (performance.now() - t0) / 1000;
        say(`正在放大（用${h.s.tlDevice}）… ${n + 1} / ${tiles.length} 块，还要约 ${Math.max(1, Math.round(el / done - el))} 秒`, done);
        await K.nextFrame();
      }
      if (alpha) {   // 透明部分：透明度按普通方式放大，再盖回去
        const m = K.toCanvas(src, W * S, H * S);
        ox.globalCompositeOperation = 'destination-in'; ox.drawImage(m, 0, 0); ox.globalCompositeOperation = 'source-over';
      }
      const sec = ((performance.now() - t0) / 1000).toFixed(1);
      say(`放大好了：${out.width} × ${out.height}（用${h.s.tlDevice}，${sec} 秒）。点上面的图换一个地方对照细节。`, null);
      els.meta.textContent = `${src.width} × ${src.height} → ${out.width} × ${out.height}`;
      els.fmt.value = alpha ? 'png' : 'jpg';
      els.dl.disabled = false;
      drawView();
    } catch (e) {
      console.error(e);
      say(K.explain(e), null);
    } finally { busy = false; els.go.disabled = false; }
  }

  // 上面：整张图（点一下选对照的位置）；下面：同一处放大前（浏览器普通放大）和放大后
  function drawView() {
    if (!src) return;
    const W = els.view.parentElement.clientWidth || 600, k = W / src.width, H = Math.round(src.height * k);
    els.view.width = W; els.view.height = H;
    const vx = els.view.getContext('2d');
    vx.drawImage(out || src, 0, 0, W, H);
    const S = scale, box = Math.min(180, Math.floor(Math.min(src.width, src.height) / 2));
    const cx = Math.round(focus[0] * src.width - box / 2), cy = Math.round(focus[1] * src.height - box / 2);
    const bx = Math.max(0, Math.min(src.width - box, cx)), by = Math.max(0, Math.min(src.height - box, cy));
    vx.strokeStyle = '#38B6FF'; vx.lineWidth = 2; vx.strokeRect(bx * k, by * k, box * k, box * k);
    for (const [c, img, sx, sw, smooth] of [[els.a, src, bx, box, true], [els.b, out, bx * S, box * S, true]]) {
      const size = c.parentElement.clientWidth || 300;
      c.width = size; c.height = size;
      const x = c.getContext('2d');
      x.fillStyle = '#16171A'; x.fillRect(0, 0, size, size);
      if (!img) continue;
      x.imageSmoothingEnabled = smooth; x.imageSmoothingQuality = 'high';
      const sy = img === src ? by : by * S;
      x.drawImage(img, sx, sy, sw, sw, 0, 0, size, size);
    }
  }

  K.pick(els.drop, els.file, async (fs) => {
    file = fs[0]; out = null; alpha = false; els.dl.disabled = true; els.meta.textContent = '';
    els.res.hidden = false; root.classList.add('has');
    try { src = await K.open(file); } catch (e) { say(e.message, null); src = null; return; }
    focus = [0.5, 0.5];
    ready(); drawView();
  });
  els.seg.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b || busy) return;
    scale = +b.dataset.s;
    els.seg.querySelectorAll('button').forEach((x) => x.classList.toggle('on', x === b));
    out = null; els.dl.disabled = true; ready(); drawView();
  });
  els.go.addEventListener('click', () => src && !busy && upscale());
  els.view.addEventListener('click', (e) => { const r = els.view.getBoundingClientRect(); focus = [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; drawView(); });
  els.again.addEventListener('click', () => els.file.click());
  window.addEventListener('resize', drawView);
  els.dl.addEventListener('click', async () => {
    if (!out) return;
    const png = els.fmt.value === 'png';
    const blob = await K.toBlob(out, png ? 'image/png' : 'image/jpeg', 0.95);
    K.download(blob, `${file.name.replace(/\.[^.]+$/, '')}_放大${scale}倍.${png ? 'png' : 'jpg'}`);
  });
})();
