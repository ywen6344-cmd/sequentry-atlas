// 序引海图（Sequentry Atlas）免费视觉工具箱共用基础库：
// 选图 / 拖图、解码图片（含 iPhone HEIC）、模型缓存下载（带进度）、WebGPU / WASM 本地推理、导出下载。
// 图片全程只在用户浏览器中本地处理，不上传任何服务器。
(() => {
  const CFG = window.ATLAS_TOOLS_CONFIG || {};
  const BASE = new URL('./', location.href);
  const VENDOR = CFG.vendorBase || new URL('vendor/', BASE).href;
  const MODELS = CFG.modelsBase || new URL('models/', BASE).href;
  // ONNX Runtime Web 走 jsDelivr 全球加速（免去 26.8 MB WASM 入库，首次加载后由浏览器缓存）
  const ORT_BASE = CFG.ortBase || 'https://cdn.jsdelivr.net/npm/onnxruntime-web@1.30.0/dist/';
  const CACHE = 'sequentry-atlas-models-v1';

  const fmtBytes = (n) => n >= 1048576 ? `${(n / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1024))} KB`;
  const nextFrame = () => new Promise((r) => setTimeout(r, 16));

  function pick(drop, input, onFiles) {
    input.addEventListener('change', () => { if (input.files.length) onFiles([...input.files]); input.value = ''; });
    ['dragenter', 'dragover'].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.add('over'); }));
    ['dragleave', 'drop'].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.remove('over'); }));
    drop.addEventListener('drop', (e) => {
      const fs = [...e.dataTransfer.files].filter((f) => /^image\/|\.(heic|heif)$/i.test(f.type || f.name));
      if (fs.length) onFiles(input.multiple ? fs : fs.slice(0, 1));
    });
  }

  // ---------- 打开图片（兼容 iPhone HEIC） ----------
  const isHeic = async (file) => {
    if (/\.(heic|heif)$/i.test(file.name) || /heic|heif/i.test(file.type)) return true;
    const b = new Uint8Array(await file.slice(0, 12).arrayBuffer());
    const brand = String.fromCharCode(...b.subarray(8, 12));
    return String.fromCharCode(...b.subarray(4, 8)) === 'ftyp' && /^(heic|heix|hevc|heim|heis|mif1|msf1)$/.test(brand);
  };
  let heifP = null;
  const loadHeif = () => heifP || (heifP = new Promise((ok, bad) => {
    const s = document.createElement('script');
    s.src = VENDOR + 'libheif/libheif-bundle.js';
    s.onload = async () => {
      try {
        const m = typeof window.libheif === 'function' ? await window.libheif() : window.libheif;
        ok(m);
      } catch (e) { bad(e); }
    };
    s.onerror = () => bad(new Error('HEIC 解码器加载失败'));
    document.head.appendChild(s);
  }));
  async function decodeHeic(file) {
    const lib = await loadHeif();
    const dec = new lib.HeifDecoder();
    const imgs = dec.decode(new Uint8Array(await file.arrayBuffer()));
    if (!imgs || !imgs.length) throw new Error('这张 HEIC 无法解析');
    const im = imgs[0], w = im.get_width(), h = im.get_height();
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d'), data = x.createImageData(w, h);
    await new Promise((ok, bad) => im.display(data, (r) => (r ? ok() : bad(new Error('这张 HEIC 解码失败')))));
    x.putImageData(data, 0, 0);
    return c;
  }
  async function open(file) {
    if (await isHeic(file)) {
      try { return await createImageBitmap(file); } catch (e) { /* 非 Safari 浏览器走 libheif */ }
      return decodeHeic(file);
    }
    try { return await createImageBitmap(file); }
    catch (e) { throw new Error('浏览器打不开这张图，请先转换为 JPG 或 PNG 再试'); }
  }
  function toCanvas(src, w, h, smooth = true) {
    const c = document.createElement('canvas'); c.width = w || src.width; c.height = h || src.height;
    const x = c.getContext('2d', { willReadFrequently: true });
    x.imageSmoothingEnabled = smooth; x.imageSmoothingQuality = 'high';
    x.drawImage(src, 0, 0, c.width, c.height);
    return c;
  }
  const toBlob = (c, type, q) => new Promise((r) => c.toBlob(r, type, q));
  function download(blob, name) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  }

  // ---------- 本地模型加载与浏览器缓存 ----------
  async function fetchModel(name, onProgress) {
    const url = /^https?:\/\//i.test(name) ? name : (MODELS + name);
    let cache = null;
    try {
      cache = await caches.open(CACHE);
      const hit = await cache.match(url);
      if (hit) {
        onProgress && onProgress(1, true);
        return new Uint8Array(await hit.arrayBuffer());
      }
    } catch (e) { cache = null; }
    const res = await fetch(url);
    if (!res.ok) throw new Error('模型下载失败（HTTP ' + res.status + '）');
    const total = +res.headers.get('content-length') || 0;
    const reader = res.body.getReader(), parts = [];
    let got = 0;
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      parts.push(value); got += value.length;
      onProgress && onProgress(total ? got / total : 0, false, got, total);
    }
    const buf = new Uint8Array(got);
    let o = 0; for (const p of parts) { buf.set(p, o); o += p.length; }
    try { if (cache) await cache.put(url, new Response(buf, { headers: { 'content-type': 'application/octet-stream' } })); } catch (e) { /* 缓存配额不足时忽略 */ }
    return buf;
  }

  let ortP = null;
  const loadOrt = () => ortP || (ortP = import(ORT_BASE + 'ort.webgpu.min.mjs').then((ort) => {
    ort.env.wasm.wasmPaths = ORT_BASE;
    ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, navigator.hardwareConcurrency || 1) : 1;
    return ort;
  }));
  const hasGPU = async () => { try { return !!(navigator.gpu && await navigator.gpu.requestAdapter()); } catch (e) { return false; } };

  async function session(name, onProgress) {
    const [ort, buf] = await Promise.all([loadOrt(), fetchModel(name, onProgress)]);
    const order = (await hasGPU()) ? ['webgpu', 'wasm'] : ['wasm'];
    let err = null;
    for (const ep of order) {
      try {
        const s = await ort.InferenceSession.create(buf, { executionProviders: [ep], graphOptimizationLevel: 'all' });
        s.tlDevice = ep === 'webgpu' ? '显卡' : 'CPU';
        return { ort, s, buf };
      } catch (e) {
        err = e;
        console.warn('模型使用', ep, '启动失败', e);
      }
    }
    throw err || new Error('模型启动失败');
  }

  async function run(h, feeds) {
    try { return await h.s.run(feeds); }
    catch (e) {
      if (h.s.tlDevice !== '显卡') throw e;
      console.warn('WebGPU 推理回退至 CPU', e);
      h.s = await h.ort.InferenceSession.create(h.buf, { executionProviders: ['wasm'], graphOptimizationLevel: 'all' });
      h.s.tlDevice = 'CPU';
      return h.s.run(feeds);
    }
  }

  function toHalf(f32) {
    const out = new Uint16Array(f32.length), fv = new Float32Array(1), iv = new Uint32Array(fv.buffer);
    for (let i = 0; i < f32.length; i++) {
      fv[0] = f32[i]; const x = iv[0];
      const sign = (x >> 16) & 0x8000, e = ((x >> 23) & 0xff) - 112, m = x & 0x7fffff;
      out[i] = e <= 0 ? sign : e >= 31 ? sign | 0x7c00 : sign | (e << 10) | (m >> 13);
    }
    return out;
  }
  function fromHalf(u16) {
    const out = new Float32Array(u16.length);
    for (let i = 0; i < u16.length; i++) {
      const h = u16[i], s = h & 0x8000 ? -1 : 1, e = (h >> 10) & 0x1f, m = h & 0x3ff;
      out[i] = e === 0 ? s * m * 5.960464477539063e-8 : e === 31 ? (m ? NaN : s * Infinity) : s * (1 + m / 1024) * Math.pow(2, e - 15);
    }
    return out;
  }

  const isFile = location.protocol === 'file:';
  if (isFile) {
    document.addEventListener('DOMContentLoaded', () => {
      document.querySelectorAll('.tl-drop').forEach((d) => {
        d.classList.add('tl-blocked');
        d.innerHTML = '<b>请通过网站或本地 HTTP 服务打开本工具</b><span>浏览器安全策略限制 <code>file://</code> 本地双击方式加载 WASM/ONNX 模型。线上访问 <b>atlas.sequentry.com/tools/</b> 可直接使用。</span>';
        d.querySelector('input')?.remove();
      });
    });
  }

  function explain(e) {
    const m = String((e && e.message) || e || '');
    if (isFile) return '请通过 HTTPS/HTTP 服务打开本工具，浏览器不允许 file:// 直接加载模型。';
    if (/Failed to fetch|dynamically imported module|NetworkError/i.test(m)) return '模型或运行库加载失败，请检查网络连通性后刷新重试。';
    if (/bad_alloc|out of memory|Array buffer allocation/i.test(m)) return '图片像素过大，浏览器内存不足，请换一张较小尺寸的图片再试。';
    return '处理出错：' + m + '。建议更换新版 Chrome 或 Edge 浏览器重试。';
  }

  window.TLKit = { isFile, explain, BASE, VENDOR, MODELS, ORT_BASE, fmtBytes, nextFrame, pick, open, toCanvas, toBlob, download, fetchModel, loadOrt, session, run, hasGPU, toHalf, fromHalf };
})();
