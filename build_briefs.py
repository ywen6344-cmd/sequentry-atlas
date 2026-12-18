#!/usr/bin/env python3
"""Build the standalone Sequentry Atlas public signal center from local snapshots.

Brand v4.0 居中清爽版式 + 日航/夜航双主题 + 近30天可点击日趋势 + 每日主线回看 + 扁平直读信号流。
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AIHOT_PATH = ROOT / "data" / "aihot.json"
COMMERCE_PATH = ROOT / "data" / "commerce.json"
OUT = ROOT / "briefs" / "index.html"


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def script_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def build_payload() -> dict:
    aihot = read_json(AIHOT_PATH)
    commerce = read_json(COMMERCE_PATH)
    items = []
    seen_urls = set()

    for item in commerce.get("items", []):
        if not isinstance(item, dict):
            continue
        url = str(item.get("original_url") or "").strip()
        if url:
            seen_urls.add(url.split("?", 1)[0].rstrip("/"))
        items.append({
            "id": item.get("id", ""),
            "ch": "commerce",
            "t": item.get("title", ""),
            "orig": item.get("original_title", ""),
            "sum": item.get("summary", ""),
            "aud": item.get("audience", ""),
            "act": item.get("action", ""),
            "src": item.get("source", ""),
            "d": str(item.get("published_at") or "")[:10],
            "cat": item.get("category", "platform-channel"),
            "theme": item.get("theme", ""),
            "mkt": item.get("market", ""),
            "sc": int(item.get("internal_score") or 0),
            "tier": item.get("tier", ""),
            "hi": bool(item.get("priority") == "P0" or item.get("escalated") or int(item.get("internal_score") or 0) >= 82),
            "feat": bool(item.get("featured")),
            "u": url,
        })

    ai_only_count = 0
    for item in aihot.get("items", []):
        if not isinstance(item, dict):
            continue
        url = str(item.get("original_url") or item.get("permalink") or "").strip()
        canon = url.split("?", 1)[0].rstrip("/")
        # Keep AI channel entries distinct even if URL also appears in commerce (marked ch='ai')
        ai_only_count += 1
        items.append({
            "id": "ai_" + str(item.get("id") or ai_only_count),
            "ch": "ai",
            "t": item.get("title", ""),
            "orig": item.get("title_en", ""),
            "sum": item.get("summary", ""),
            "aud": "",
            "act": "",
            "src": item.get("source", "行业信源"),
            "d": str(item.get("published_at") or "")[:10],
            "cat": "ai",
            "theme": item.get("category", "AI 动态"),
            "mkt": "",
            "sc": int(item.get("source_score") or 70),
            "tier": "",
            "hi": bool(item.get("selected") or int(item.get("source_score") or 0) >= 82),
            "feat": bool(item.get("selected")),
            "u": url,
            "dup": canon in seen_urls,
        })

    items.sort(
        key=lambda x: (x["d"], 1 if x["feat"] else 0, x["sc"]),
        reverse=True,
    )

    # Build daily counts for 30-day timeline bar chart (based on commerce + non-duplicate AI)
    day_tot = Counter()
    day_hi = Counter()
    for it in items:
        if it.get("dup"):
            continue
        if re.match(r"^\d{4}-\d{2}-\d{2}$", it["d"]):
            day_tot[it["d"]] += 1
            if it["hi"]:
                day_hi[it["d"]] += 1

    timeline = [
        {"d": d, "n": day_tot[d], "h": day_hi[d]}
        for d in sorted(day_tot.keys())[-30:]
    ]

    commerce_ts = commerce.get("generated_at", "")
    aihot_ts = aihot.get("fetched_at", "")
    latest_ts = max([t for t in (commerce_ts, aihot_ts) if t], default="")

    return {
        "generated_at": latest_ts,
        "history_days": commerce.get("history_days", 30),
        "commerce_count": commerce.get("count", 0),
        "ai_count": ai_only_count,
        "featured_count": commerce.get("featured_count", 0),
        "source_count": commerce.get("source_count", 0),
        "overview": commerce.get("overview", ""),
        "daily_overviews": commerce.get("daily_overviews", {}),
        "timeline": timeline,
        "items": items,
    }


HTML_TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="序引海图信号中心：近 30 天跨境政策、平台规则、供应链与 AI 电商信号的每日聚合与主线回看，由序引延航（Sequentry）维护。">
  <meta name="theme-color" content="#0A2133">
  <link rel="icon" type="image/svg+xml" href="../assets/brand/icons/favicon-atlas.svg?v=4.0">
  <link rel="apple-touch-icon" href="../assets/brand/icons/atlas-apple-touch-icon.png?v=4.0">
  <link rel="stylesheet" href="../assets/brand/tokens/brand-tokens.css">
  <script>(function(){try{if(localStorage.getItem("sq_atlas_theme")==="dark")document.documentElement.dataset.theme="dark";}catch(e){}})();</script>
  <title>信号中心 · 序引海图 Sequentry Atlas</title>
  <style>
    :root{
      --bg:#F5F3EC; --paper:#FCFBF7; --panel:#EDEAE0;
      --ink:#0A2133; --ink-2:#475A69; --muted:#6C7D8A;
      --line:rgba(10,33,51,.12); --line-strong:rgba(10,33,51,.24);
      --blue:#1A4BB8; --ai:#0D7A70; --amber:#945912; --signal:#BD4825; --foil:#DFC092;
      --header:62px; --ease:cubic-bezier(.22,1,.36,1);
    }
    :root[data-theme="dark"]{
      color-scheme:dark;
      --bg:#0A2133; --paper:#112D43; --panel:#0D2538;
      --ink:#F5F3EC; --ink-2:#A9BAC6; --muted:#7F95A6;
      --line:rgba(245,243,236,.12); --line-strong:rgba(245,243,236,.26);
      --blue:#7EA3FF; --ai:#4BC6B8; --amber:#E8AD5A; --signal:#FF9D73; --foil:#DFC092;
    }
    *{box-sizing:border-box}
    html{background:var(--bg)}
    body{margin:0;background:var(--bg);color:var(--ink);font:14.5px/1.6 "Noto Sans SC","PingFang SC","Microsoft YaHei UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
    a{color:inherit;text-decoration:none}
    button,input,select{font:inherit;color:inherit}
    button,select{cursor:pointer}
    .mono{font-family:"Geist Mono","JetBrains Mono",Consolas,monospace}
    .serif{font-family:"Noto Serif SC","Source Han Serif SC","Songti SC",Georgia,serif}

    .brand img.mark-dark{display:none}
    :root[data-theme="dark"] .brand img.mark-light{display:none}
    :root[data-theme="dark"] .brand img.mark-dark{display:block}

    /* 居中顶栏（与全站日航/夜航无缝统一） */
    .topbar{height:var(--header);border-bottom:1px solid var(--line);background:rgba(245,243,236,.94);backdrop-filter:blur(10px);position:sticky;top:0;z-index:20}
    :root[data-theme="dark"] .topbar{background:rgba(10,33,51,.94)}
    .topbar-inner{max-width:1280px;height:100%;margin:0 auto;padding:0 28px;display:flex;align-items:center;gap:18px}
    .brand{display:flex;align-items:center;gap:10px;min-width:max-content}
    .brand img{width:30px;height:30px;display:block}
    .brand-copy{display:flex;align-items:baseline;gap:8px;font-weight:700;font-size:16px;letter-spacing:.02em}
    .brand-copy small{font:500 10px/1 "Geist Mono",Consolas,monospace;letter-spacing:.13em;color:var(--muted)}
    .topnav{margin-left:auto;display:flex;gap:6px;align-items:center}
    .topnav a{color:var(--ink-2);font-size:13px;padding:6px 12px;border:1px solid transparent;border-radius:6px;transition:all .18s var(--ease)}
    .topnav a[aria-current="page"]{color:#F5F3EC;background:#0A2133;font-weight:600}
    :root[data-theme="dark"] .topnav a[aria-current="page"]{color:#0A2133;background:#F5F3EC}
    .topnav a:hover:not([aria-current="page"]){color:var(--ink);border-color:var(--line);background:var(--paper)}
    .theme-btn{display:inline-flex;align-items:center;gap:5px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink-2);padding:6px 10px;font-size:12px;white-space:nowrap;transition:all .18s var(--ease)}
    .theme-btn:hover{border-color:var(--ink);color:var(--ink)}
    .theme-btn svg{width:13px;height:13px;flex:none}
    .theme-btn .ic-sun{display:none}
    :root[data-theme="dark"] .theme-btn .ic-moon{display:none}
    :root[data-theme="dark"] .theme-btn .ic-sun{display:block}
    :root[data-theme="dark"] .theme-btn{border-color:rgba(223,192,146,.32);background:rgba(223,192,146,.10);color:var(--foil)}

    /* 居中主骨架：无底色粘性左栏 + 清晰主阅读区 */
    .shell{max-width:1280px;margin:0 auto;padding:24px 28px 64px;display:grid;grid-template-columns:224px minmax(0,1fr);gap:28px;align-items:start}
    .rail{position:sticky;top:calc(var(--header) + 20px);display:flex;flex-direction:column;gap:16px}
    .rail-sec h4{margin:0 0 6px;padding:0 10px;font-size:11px;letter-spacing:.08em;color:var(--muted);font-weight:600}
    .nav-list{display:flex;flex-direction:column;gap:3px}
    .nav-btn{width:100%;display:flex;align-items:center;gap:8px;padding:8px 10px;border:0;border-radius:6px;background:transparent;color:var(--ink-2);font-size:13.5px;text-align:left;transition:all .16s var(--ease)}
    .nav-btn:hover{background:var(--panel);color:var(--ink)}
    .nav-btn.on{background:#0A2133;color:#F5F3EC;font-weight:600}
    :root[data-theme="dark"] .nav-btn.on{background:#F5F3EC;color:#0A2133}
    .nav-btn .dot{width:7px;height:7px;border-radius:50%;flex:none}
    .nav-btn .cnt{margin-left:auto;font:11.5px "Geist Mono",Consolas,monospace;color:var(--muted);background:var(--panel);padding:1px 7px;border-radius:99px}
    .nav-btn.on .cnt{background:rgba(255,255,255,.18);color:inherit}
    :root[data-theme="dark"] .nav-btn.on .cnt{background:rgba(10,33,51,.14);color:#0A2133}

    .rail-tools{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:13px 14px}
    .rail-tools strong{display:block;font-size:13px;color:var(--ink);margin-bottom:4px}
    .rail-tools p{margin:0 0 10px;font-size:12px;color:var(--muted);line-height:1.55}
    .rail-tools a{display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-top:1px solid var(--line);font-size:12.5px;color:var(--ink-2)}
    .rail-tools a:hover{color:var(--blue)}

    .main{min-width:0}
    .hero{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-bottom:16px;margin-bottom:16px;border-bottom:1px solid var(--line)}
    .hero h1{margin:0;font-size:26px;line-height:1.25;letter-spacing:.01em}
    .hero-sub{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:6px;font-size:13px;color:var(--muted)}
    .live-pill{display:inline-flex;align-items:center;gap:6px;background:var(--panel);padding:3px 9px;border-radius:99px;font-size:11.5px;color:var(--ink-2)}
    .live-pill i{width:7px;height:7px;border-radius:50%;background:var(--signal);display:inline-block}
    .kpis{display:flex;gap:10px;flex-wrap:wrap}
    .kpi{background:var(--paper);border:1px solid var(--line);border-radius:7px;padding:9px 14px;min-width:104px}
    .kpi b{display:block;font:700 20px/1.1 "Geist Mono",Consolas,monospace;color:var(--ink)}
    .kpi span{display:block;font-size:11px;color:var(--muted);margin-top:3px}

    /* 每日主线精装卡片（纯净呈现 DeepSeek 研判，无规则废话稀释） */
    .mainline{background:#0A2133;color:#F5F3EC;border-radius:8px;padding:18px 20px;margin-bottom:16px;border:1px solid rgba(223,192,146,.22)}
    :root[data-theme="dark"] .mainline{background:#112D43;border-color:rgba(223,192,146,.28)}
    .ml-top{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:8px}
    .ml-kicker{display:inline-flex;align-items:center;gap:8px;font:600 11.5px "Geist Mono",Consolas,monospace;letter-spacing:.06em;color:var(--foil)}
    .ml-kicker i{width:7px;height:7px;border-radius:50%;background:#FF9D73;display:inline-block}
    .ml-nav{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
    .ml-chip{border:1px solid rgba(245,243,236,.22);background:transparent;color:#C8D6E0;border-radius:99px;padding:3px 9px;font:11.5px "Geist Mono",Consolas,monospace;transition:all .15s}
    .ml-chip:hover,.ml-chip.on{background:rgba(223,192,146,.18);border-color:var(--foil);color:#F5F3EC}
    .mainline p{margin:0;font-size:14.5px;line-height:1.78;color:#ECECE6}
    .mainline .ml-note{margin-top:8px;font-size:11.5px;color:#8FA4B5}

    /* 近 30 天可点击日趋势柱状图 */
    .chart-box{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:13px 16px 11px;margin-bottom:14px}
    .chart-head{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px}
    .chart-head strong{font-size:13px;color:var(--ink)}
    .chart-head span{font-size:11.5px;color:var(--muted)}
    .bars{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:4px;align-items:end;height:74px;padding-top:6px}
    .dbar{height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:4px;border:0;background:transparent;padding:0}
    .dbar .col{width:100%;max-width:22px;border-radius:3px 3px 0 0;background:rgba(10,33,51,.22);position:relative;overflow:hidden;min-height:3px;transition:background .15s}
    :root[data-theme="dark"] .dbar .col{background:rgba(245,243,236,.22)}
    .dbar .col .hi{position:absolute;bottom:0;left:0;right:0;background:var(--signal)}
    .dbar:hover .col{background:var(--blue)}
    .dbar.on .col{background:var(--ink);outline:2px solid var(--ink);outline-offset:1px}
    .dbar small{font:10px "Geist Mono",Consolas,monospace;color:var(--muted);line-height:1}
    .dbar.on small{color:var(--ink);font-weight:700}

    /* 紧凑筛选条 */
    .controls{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:11px 14px;margin-bottom:14px;display:flex;flex-direction:column;gap:9px}
    .ctrl-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
    .pills{display:flex;flex-wrap:wrap;gap:5px}
    .pill{border:1px solid var(--line);background:var(--bg);color:var(--ink-2);padding:5px 11px;border-radius:99px;font-size:12.5px;transition:all .15s}
    .pill:hover{border-color:var(--ink);color:var(--ink)}
    .pill.on{background:#0A2133;border-color:#0A2133;color:#F5F3EC;font-weight:600}
    :root[data-theme="dark"] .pill.on{background:#F5F3EC;border-color:#F5F3EC;color:#0A2133}
    .input,select{border:1px solid var(--line);background:var(--bg);border-radius:6px;padding:6px 10px;font-size:13px;color:var(--ink)}
    .input{flex:1;min-width:190px}
    select{max-width:180px}
    .chk{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:var(--ink-2);cursor:pointer;user-select:none}
    .chk input{accent-color:var(--ink);width:14px;height:14px}
    .res-meta{margin-left:auto;font:12px "Geist Mono",Consolas,monospace;color:var(--muted)}

    /* 扁平直读信号卡片（严格零左侧色块） */
    .feed{display:flex;flex-direction:column;gap:10px}
    .card{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:15px 18px;transition:border-color .16s var(--ease)}
    .card:hover{border-color:var(--line-strong)}
    .card-meta{display:flex;align-items:center;flex-wrap:wrap;gap:7px;font-size:12px;color:var(--muted);margin-bottom:7px}
    .tag{display:inline-flex;align-items:center;padding:2px 8px;border-radius:4px;font-size:11.5px;font-weight:600;line-height:1.4}
    .tag.cat{background:rgba(26,75,184,.10);color:var(--blue)}
    .tag.ai{background:rgba(13,122,112,.12);color:var(--ai)}
    .tag.hi{background:rgba(189,72,37,.12);color:var(--signal)}
    .tag.mkt{background:var(--panel);color:var(--ink-2);font-weight:500}
    .card-date{margin-left:auto;font:12px "Geist Mono",Consolas,monospace;color:var(--muted)}
    .card-title{display:block;font-size:16px;font-weight:600;line-height:1.48;color:var(--ink)}
    .card-title:hover{color:var(--blue)}
    .card-orig{font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.45}
    .card-sum{font-size:13px;color:var(--ink-2);margin-top:7px;line-height:1.68}
    .advice{margin-top:10px;padding:9px 12px;background:var(--bg);border:1px solid var(--line);border-radius:6px;font-size:12.5px;line-height:1.6;display:grid;gap:3px;color:var(--ink-2)}
    .advice b{font-weight:600;margin-right:6px;color:var(--blue)}
    .advice .act b{color:var(--ai)}

    .pager{display:flex;align-items:center;justify-content:center;gap:12px;margin-top:20px;font-size:13px;color:var(--muted)}
    .btn{border:1px solid var(--line);background:var(--paper);color:var(--ink);border-radius:6px;padding:6px 13px;font-size:12.5px;transition:all .16s}
    .btn:hover:not(:disabled){border-color:var(--ink)}
    .btn:disabled{opacity:.42;cursor:not-allowed}
    .empty{background:var(--paper);border:1px dashed var(--line-strong);border-radius:8px;padding:42px 20px;text-align:center;color:var(--muted);font-size:13.5px}

    footer{margin-top:36px;padding-top:16px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--muted)}
    footer a{color:var(--ink-2)}
    footer a:hover{color:var(--blue)}

    @media(max-width:940px){
      .shell{grid-template-columns:1fr;padding:16px 16px 48px;gap:16px}
      .topbar-inner{padding:0 16px}
      .rail{position:static}
      .nav-list{flex-direction:row;flex-wrap:wrap}
      .nav-btn{width:auto}
      .rail-tools{display:none}
    }
    @media(max-width:600px){
      .brand-copy small,.theme-btn span{display:none}
      .topnav a{padding:5px 8px;font-size:12px}
      .kpis{width:100%}.kpi{flex:1}
    }
    @media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
  </style>
  <!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "9b292109e7a543dda6114054b88c8294"}'></script><!-- End Cloudflare Web Analytics -->
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="../" aria-label="返回序引海图导航首页">
        <img class="mark-light" src="../assets/brand/logo/svg/sequentry-atlas-mark-primary.svg" alt="">
        <img class="mark-dark" src="../assets/brand/logo/svg/sequentry-atlas-mark-reverse.svg" alt="">
        <span class="brand-copy">序引海图 <small>SEQUENTRY ATLAS</small></span>
      </a>
      <nav class="topnav" aria-label="主导航">
        <a href="../">导航</a>
        <a href="../tools/">工具箱</a>
        <a href="./" aria-current="page">信号</a>
        <a href="../markets/">市场</a>
        <a href="https://www.sequentry.com/" target="_blank" rel="noopener">序引延航 ↗</a>
        <button class="theme-btn mono" id="themeBtn" type="button" aria-label="切换日航/夜航主题">
          <svg class="ic-moon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45"><path d="M13.2 9.8A5.6 5.6 0 0 1 6.2 2.8a5.8 5.8 0 1 0 7 7z"/></svg>
          <svg class="ic-sun" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45"><circle cx="8" cy="8" r="2.8"/><path d="M8 1.6v1.6M8 12.8v1.6M1.6 8h1.6M12.8 8h1.6M3.5 3.5l1.1 1.1M11.4 11.4l1.1 1.1M12.5 3.5l-1.1 1.1M4.6 11.4l-1.1 1.1"/></svg>
          <span id="themeLbl">夜航</span>
        </button>
      </nav>
    </div>
  </header>

  <div class="shell">
    <aside class="rail" id="rail"></aside>
    <main class="main" id="main"></main>
  </div>

  <script type="application/json" id="atlas-briefs-data">__DATA_JSON__</script>
  <script>
  'use strict';
  const D = JSON.parse(document.getElementById('atlas-briefs-data').textContent);
  const $ = s => document.querySelector(s);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const safeUrl = u => /^https?:\/\//i.test(String(u || '')) ? String(u) : '#';

  const CATS = [
    ['all', '全部分类', '#6C7D8A'],
    ['platform-channel', '平台政策', '#1A4BB8'],
    ['compliance-fulfillment', '合规履约', '#BD4825'],
    ['supply-ops', '供应链物流', '#475A69'],
    ['brand-retail', '品牌与零售', '#0D7A70'],
    ['market-product', '市场与需求', '#945912'],
    ['ai', 'AI 电商动态', '#0D7A70'],
  ];
  const CAT_LABEL = Object.fromEntries(CATS.map(([k, l]) => [k, l]));
  const ALL_DAYS = [...new Set(D.items.map(x => x.d).filter(Boolean))].sort().reverse();
  const LATEST_DAY = ALL_DAYS[0] || '';
  const ALL_MKTS = [...new Set(D.items.map(x => x.mkt).filter(Boolean))].sort();
  const OV_DAYS = Object.keys(D.daily_overviews || {}).sort().reverse();

  const state = {
    ch: 'all',          // all | featured | commerce | ai
    cat: 'all',
    range: '3',         // 1 | 3 | 7 | 30 | exact
    exactDay: '',
    mkt: '',
    q: '',
    hiOnly: false,
    sort: 'date',       // date | score
    page: 0,
  };

  function fmtUpdated(iso) {
    if (!iso) return '本地快照';
    const dt = new Date(iso);
    if (Number.isNaN(dt.getTime())) return String(iso).slice(0, 16);
    return new Intl.DateTimeFormat('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false, timeZone: 'Asia/Shanghai' }).format(dt) + ' 更新';
  }

  function inRange(dStr) {
    if (state.exactDay) return dStr === state.exactDay;
    if (state.range === '30') return true;
    if (!LATEST_DAY || !dStr) return true;
    const diff = (new Date(LATEST_DAY + 'T00:00:00Z') - new Date(dStr + 'T00:00:00Z')) / 86400000;
    return diff >= 0 && diff < Number(state.range);
  }

  function getFiltered() {
    const q = state.q.trim().toLowerCase();
    const terms = q ? q.split(/\s+/).filter(Boolean) : [];
    let out = D.items.filter(it => {
      if (state.ch === 'all' && it.dup) return false;
      if (state.ch === 'featured' && (!it.feat || it.dup)) return false;
      if (state.ch === 'commerce' && it.ch !== 'commerce') return false;
      if (state.ch === 'ai' && it.ch !== 'ai') return false;
      if (state.cat !== 'all' && it.cat !== state.cat) return false;
      if (!inRange(it.d)) return false;
      if (state.mkt && it.mkt !== state.mkt) return false;
      if (state.hiOnly && !it.hi) return false;
      if (terms.length) {
        const hay = (it.t + ' ' + it.orig + ' ' + it.sum + ' ' + it.src + ' ' + it.mkt + ' ' + it.theme).toLowerCase();
        if (!terms.every(t => hay.includes(t))) return false;
      }
      return true;
    });
    if (state.sort === 'score') {
      out = [...out].sort((a, b) => (b.sc - a.sc) || b.d.localeCompare(a.d));
    }
    return out;
  }

  function renderRail() {
    const totalAll = D.items.filter(x => !x.dup).length;
    const featAll = D.items.filter(x => x.feat && !x.dup).length;
    const comAll = D.items.filter(x => x.ch === 'commerce').length;
    const aiAll = D.items.filter(x => x.ch === 'ai').length;

    const chBtns = [
      ['all', '全部信号', '#0A2133', totalAll],
      ['featured', '精选推荐', '#BD4825', featAll],
      ['commerce', '跨境经营信号', '#1A4BB8', comAll],
      ['ai', 'AI 电商动态', '#0D7A70', aiAll],
    ].map(([k, lab, col, cnt]) => `<button class="nav-btn${state.ch === k ? ' on' : ''}" data-ch="${k}"><span class="dot" style="background:${col}"></span>${lab}<span class="cnt">${cnt}</span></button>`).join('');

    const catBtns = CATS.map(([k, lab, col]) => {
      const cnt = k === 'all'
        ? totalAll
        : D.items.filter(x => (!x.dup || k === 'ai') && x.cat === k).length;
      return `<button class="nav-btn${state.cat === k ? ' on' : ''}" data-cat="${k}"><span class="dot" style="background:${col}"></span>${lab}<span class="cnt">${cnt}</span></button>`;
    }).join('');

    $('#rail').innerHTML = `
      <div class="rail-sec"><h4>频道视图</h4><div class="nav-list">${chBtns}</div></div>
      <div class="rail-sec"><h4>业务分类</h4><div class="nav-list">${catBtns}</div></div>
      <div class="rail-tools">
        <strong>纯本地免费视觉工具</strong>
        <p>在浏览器本地运行，商品图不上传服务器。</p>
        <a href="../tools/main-image-check.html"><span>亚马逊主图体检</span><span>→</span></a>
        <a href="../tools/format-convert.html"><span>批量格式转换压缩</span><span>→</span></a>
        <a href="../tools/upscale.html"><span>图片 2×/4× 无损放大</span><span>→</span></a>
      </div>`;
  }

  function renderMainline() {
    const activeDay = state.exactDay || LATEST_DAY;
    const saved = (D.daily_overviews || {})[activeDay];
    let text = '';
    let label = '';
    let note = '';

    if (saved) {
      label = activeDay === LATEST_DAY ? '今日主线研判' : `${activeDay} 原版主线`;
      text = saved;
      note = '基于当日去噪跨境信号自动研判，并随每日更新持久化留档。';
    } else {
      const dayItems = D.items.filter(x => x.d === activeDay && !x.dup);
      const hiCnt = dayItems.filter(x => x.hi).length;
      const topCats = Object.entries(dayItems.reduce((a, x) => { a[x.cat] = (a[x.cat] || 0) + 1; return a; }, {}))
        .sort((a, b) => b[1] - a[1]).slice(0, 3).map(([k, n]) => `${CAT_LABEL[k] || k}（${n}条）`).join('、');
      label = `${activeDay} 当日概览`;
      text = dayItems.length
        ? `${activeDay} 共收录 ${dayItems.length} 条去噪信号（高优 ${hiCnt} 条），主要集中在${topCats || '多类目动态'}。点击右上角日期可回看已留档的原版深度主线。`
        : `${activeDay} 暂无收录记录，可点击下方柱状图切换有数据的日期。`;
      note = '该日期早于主线逐日留档启用时间，展示当日归档事实概览。';
    }

    const chips = OV_DAYS.slice(0, 6).map(d => `<button class="ml-chip${activeDay === d ? ' on' : ''}" data-pick-day="${esc(d)}">${esc(d.slice(5))}</button>`).join('');
    return `
      <section class="mainline" aria-label="每日主线">
        <div class="ml-top">
          <span class="ml-kicker"><i></i>${esc(label)} · ${esc(activeDay)}</span>
          ${chips ? `<div class="ml-nav"><span style="font-size:11px;color:#8FA4B5">主线回看：</span>${chips}</div>` : ''}
        </div>
        <p>${esc(text)}</p>
        <div class="ml-note">${esc(note)}</div>
      </section>`;
  }

  function renderCard(it) {
    const isAI = it.ch === 'ai';
    const catLbl = isAI ? (it.theme || 'AI 动态') : (CAT_LABEL[it.cat] || it.theme || '跨境信号');
    const adv = (!isAI && (it.aud || it.act)) ? `
      <div class="advice">
        ${it.aud ? `<div><b>适用卖家</b>${esc(it.aud)}</div>` : ''}
        ${it.act ? `<div class="act"><b>建议动作</b>${esc(it.act)}</div>` : ''}
      </div>` : '';
    return `
      <article class="card">
        <div class="card-meta">
          <span class="tag ${isAI ? 'ai' : 'cat'}">${esc(catLbl)}</span>
          ${it.hi ? '<span class="tag hi">高优</span>' : ''}
          ${it.mkt ? `<span class="tag mkt">${esc(it.mkt)}</span>` : ''}
          <span>${esc(it.src)}</span>
          <span class="card-date">${esc(it.d)}</span>
        </div>
        <a class="card-title" href="${safeUrl(it.u)}" target="_blank" rel="noopener noreferrer">${esc(it.t)} ↗</a>
        ${it.orig ? `<div class="card-orig">${esc(it.orig)}</div>` : ''}
        ${it.sum ? `<div class="card-sum">${esc(it.sum)}</div>` : ''}
        ${adv}
      </article>`;
  }

  function renderMain() {
    const list = getFiltered();
    const perPage = 24;
    const totalPages = Math.max(1, Math.ceil(list.length / perPage));
    if (state.page >= totalPages) state.page = totalPages - 1;
    const slice = list.slice(state.page * perPage, state.page * perPage + perPage);

    const maxBar = Math.max(1, ...D.timeline.map(x => x.n));
    const bars = D.timeline.map((x, idx) => {
      const h = Math.max(6, Math.round(x.n / maxBar * 100));
      const hh = x.n ? Math.round(x.h / x.n * 100) : 0;
      const lbl = (idx === 0 || idx === D.timeline.length - 1 || idx % 5 === 0) ? x.d.slice(5) : '';
      return `<button class="dbar${state.exactDay === x.d ? ' on' : ''}" data-bar-day="${esc(x.d)}" title="${esc(x.d)}：${x.n} 条（高优 ${x.h} 条），点击锁定该日">
        <div class="col" style="height:${h}%">${hh ? `<div class="hi" style="height:${hh}%"></div>` : ''}</div>
        <small>${esc(lbl)}</small>
      </button>`;
    }).join('');

    const rangePills = [['1','今日'],['3','近 3 天'],['7','近 7 天'],['30','近 30 天']].map(([k, lab]) =>
      `<button class="pill${!state.exactDay && state.range === k ? ' on' : ''}" data-range="${k}">${lab}</button>`
    ).join('');

    const dayOpts = ALL_DAYS.map(d => `<option value="${esc(d)}"${state.exactDay === d ? ' selected' : ''}>${esc(d)}</option>`).join('');
    const mktOpts = ALL_MKTS.map(m => `<option value="${esc(m)}"${state.mkt === m ? ' selected' : ''}>${esc(m)}</option>`).join('');

    $('#main').innerHTML = `
      <div class="hero">
        <div>
          <h1 class="serif">信号中心</h1>
          <div class="hero-sub">
            <span class="live-pill"><i></i>${esc(fmtUpdated(D.generated_at))}</span>
            <span>近 ${D.history_days} 天去噪跨境政策、平台规则、供应链与自采 AI 电商信号</span>
          </div>
        </div>
        <div class="kpis">
          <div class="kpi"><b>${D.commerce_count}</b><span>跨境信号(30天)</span></div>
          <div class="kpi"><b>${D.ai_count}</b><span>AI 电商动态</span></div>
          <div class="kpi"><b>${D.source_count}</b><span>活跃信源</span></div>
        </div>
      </div>

      ${renderMainline()}

      <section class="chart-box" aria-label="近30天信号趋势">
        <div class="chart-head">
          <strong>近 ${D.timeline.length} 天信号走势（陶橙为高优占比）</strong>
          <span>点击任意一天锁定当日信号与主线 · 再点取消</span>
        </div>
        <div class="bars">${bars}</div>
      </section>

      <section class="controls" aria-label="筛选与搜索">
        <div class="ctrl-row">
          <div class="pills">${rangePills}</div>
          <select id="daySel" aria-label="按具体日期回看"><option value="">按具体日期回看…</option>${dayOpts}</select>
          <select id="mktSel" aria-label="按市场筛选"><option value="">全部市场</option>${mktOpts}</select>
          <select id="sortSel" aria-label="排序方式"><option value="date"${state.sort === 'date' ? ' selected' : ''}>按日期最新</option><option value="score"${state.sort === 'score' ? ' selected' : ''}>按信号强度</option></select>
        </div>
        <div class="ctrl-row">
          <input class="input" id="qInput" type="search" value="${esc(state.q)}" placeholder="搜索标题、摘要、来源或市场（按 / 聚焦）…">
          <label class="chk"><input type="checkbox" id="hiChk"${state.hiOnly ? ' checked' : ''}>仅看高优信号</label>
          <span class="res-meta">当前匹配 ${list.length} 条</span>
        </div>
      </section>

      <div class="feed">${slice.length ? slice.map(renderCard).join('') : '<div class="empty">当前筛选条件下暂无信号，试试切回「近 7 天」或「近 30 天」。</div>'}</div>

      ${list.length > perPage ? `
        <div class="pager">
          <button class="btn" data-pg="${state.page - 1}"${state.page <= 0 ? ' disabled' : ''}>上一页</button>
          <span>第 ${state.page + 1} / ${totalPages} 页（共 ${list.length} 条）</span>
          <button class="btn" data-pg="${state.page + 1}"${state.page >= totalPages - 1 ? ' disabled' : ''}>下一页</button>
        </div>` : ''}

      <footer>
        <span>© 2026 序引海图（Sequentry Atlas）· 序引延航出品</span>
        <span>信息均来自公开原始信源，直链原文供行业研究参考 · <a href="../tools/">免费视觉工具箱</a> · <a href="https://www.sequentry.com/" target="_blank" rel="noopener">序引延航官网 ↗</a></span>
      </footer>`;

    bindEvents();
  }

  function render() {
    renderRail();
    renderMain();
  }

  function bindEvents() {
    const q = $('#qInput');
    if (q) {
      q.addEventListener('input', e => {
        state.q = e.target.value;
        state.page = 0;
        const pos = q.selectionStart;
        renderMain();
        const again = $('#qInput');
        if (again) { again.focus(); again.setSelectionRange(pos, pos); }
      });
    }
    const ds = $('#daySel');
    if (ds) ds.addEventListener('change', e => {
      state.exactDay = e.target.value;
      state.range = state.exactDay ? 'exact' : '3';
      state.page = 0;
      renderMain();
    });
    const ms = $('#mktSel');
    if (ms) ms.addEventListener('change', e => { state.mkt = e.target.value; state.page = 0; renderMain(); });
    const ss = $('#sortSel');
    if (ss) ss.addEventListener('change', e => { state.sort = e.target.value; state.page = 0; renderMain(); });
    const hc = $('#hiChk');
    if (hc) hc.addEventListener('change', e => { state.hiOnly = e.target.checked; state.page = 0; renderMain(); });
  }

  document.addEventListener('click', e => {
    const ch = e.target.closest('[data-ch]');
    if (ch) {
      state.ch = ch.dataset.ch;
      state.cat = 'all';
      // Smart anti-empty: when switching to AI channel, widen range to 30d if current range has 0 items
      if (state.ch === 'ai' && !getFiltered().length) { state.exactDay = ''; state.range = '30'; }
      state.page = 0;
      render();
      return;
    }
    const cat = e.target.closest('[data-cat]');
    if (cat) {
      state.cat = cat.dataset.cat;
      if (state.cat === 'ai') state.ch = 'ai';
      else if (state.ch === 'ai') state.ch = 'all';
      if (!getFiltered().length && state.range === '1') { state.exactDay = ''; state.range = '7'; }
      state.page = 0;
      render();
      return;
    }
    const rg = e.target.closest('[data-range]');
    if (rg) { state.range = rg.dataset.range; state.exactDay = ''; state.page = 0; renderMain(); return; }

    const bd = e.target.closest('[data-bar-day]');
    if (bd) {
      state.exactDay = state.exactDay === bd.dataset.barDay ? '' : bd.dataset.barDay;
      state.range = state.exactDay ? 'exact' : '3';
      state.page = 0;
      renderMain();
      return;
    }
    const pd = e.target.closest('[data-pick-day]');
    if (pd) {
      state.exactDay = pd.dataset.pickDay;
      state.range = 'exact';
      state.page = 0;
      renderMain();
      return;
    }
    const pg = e.target.closest('[data-pg]');
    if (pg && !pg.disabled) { state.page = Number(pg.dataset.pg); renderMain(); window.scrollTo({ top: 0, behavior: 'smooth' }); }
  });

  document.addEventListener('keydown', e => {
    if (e.key === '/' && !['INPUT','TEXTAREA','SELECT'].includes(document.activeElement?.tagName)) {
      e.preventDefault();
      $('#qInput')?.focus();
    }
  });

  (function initTheme() {
    const btn = $('#themeBtn'), lbl = $('#themeLbl');
    function sync() { if (lbl) lbl.textContent = document.documentElement.dataset.theme === 'dark' ? '日航' : '夜航'; }
    sync();
    if (btn) btn.addEventListener('click', () => {
      const dark = document.documentElement.dataset.theme === 'dark';
      if (dark) delete document.documentElement.dataset.theme;
      else document.documentElement.dataset.theme = 'dark';
      try { localStorage.setItem('sq_atlas_theme', dark ? 'light' : 'dark'); } catch (e) {}
      sync();
    });
  })();

  render();
  </script>
</body>
</html>
"""


def main() -> int:
    payload = build_payload()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html_out = HTML_TEMPLATE.replace("__DATA_JSON__", script_json(payload))
    OUT.write_text(html_out, encoding="utf-8")
    print(f"briefs: {OUT}")
    print(f"signals: {len(payload['items'])} (commerce={payload['commerce_count']}, ai={payload['ai_count']}, timeline={len(payload['timeline'])}d)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
