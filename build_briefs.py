#!/usr/bin/env python3
"""Build the standalone Sequentry signal center from local snapshots."""

from __future__ import annotations

import json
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
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def build_payload() -> dict:
    aihot = read_json(AIHOT_PATH)
    commerce = read_json(COMMERCE_PATH)
    items = []

    for item in aihot.get("items", []):
        if not isinstance(item, dict):
            continue
        items.append({
            "id": item.get("id", ""),
            "channel": "aihot",
            "title": item.get("title", ""),
            "summary": item.get("summary", ""),
            "source": item.get("source", "AI 资讯"),
            "published_at": item.get("published_at", ""),
            "category": item.get("category", "AI 动态"),
            "raw_category": "ai",
            "source_score": item.get("source_score"),
            "permalink": item.get("permalink", ""),
            "original_url": item.get("original_url", ""),
        })

    for item in commerce.get("items", []):
        if not isinstance(item, dict):
            continue
        items.append({
            "id": item.get("id", ""),
            "channel": "commerce",
            "title": item.get("title", ""),
            "summary": item.get("summary", ""),
            "audience": item.get("audience", ""),
            "action": item.get("action", ""),
            "source": item.get("source", ""),
            "published_at": item.get("published_at", ""),
            "category": item.get("category", "跨境信号"),
            "raw_category": item.get("raw_category", ""),
            "theme": item.get("theme", ""),
            "market": item.get("market", ""),
            "priority": item.get("priority", ""),
            "internal_score": item.get("internal_score"),
            "tier": item.get("tier", ""),
            "source_id": item.get("source_id", ""),
            "featured": bool(item.get("featured")),
            "original_title": item.get("original_title", ""),
            "confirmations": item.get("confirmations", 0),
            "original_url": item.get("original_url", ""),
        })

    items.sort(
        key=lambda item: (
            str(item.get("published_at") or ""),
            item.get("channel") == "commerce",
            int(item.get("internal_score") or item.get("source_score") or 0),
        ),
        reverse=True,
    )
    commerce_ts = commerce.get("generated_at", "")
    aihot_ts = aihot.get("fetched_at", "")
    latest_ts = max([t for t in (commerce_ts, aihot_ts) if t], default="")
    return {
        "generated_at": latest_ts,
        "aihot_updated_at": aihot_ts,
        "commerce_updated_at": commerce_ts,
        "aihot_stale": bool(aihot.get("stale")),
        "hot_topics": aihot.get("hot_topics", []),
        "commerce_total": commerce.get("count", 0),
        "source_count": commerce.get("source_count", 0),
        "score_min": commerce.get("score_min", 60),
        "editorial_overview": commerce.get("overview", ""),
        "items": items,
    }


def build_html(payload: dict) -> str:
    data = script_json(payload)
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="序引海图信号中心：AI 动态、跨境政策与市场经营信号的每日聚合，由序引延航（Sequentry）维护。">
  <meta name="theme-color" content="#0A2133">
  <link rel="icon" type="image/svg+xml" href="../assets/brand/icons/favicon-atlas.svg?v=4.0">
  <link rel="apple-touch-icon" href="../assets/brand/icons/atlas-apple-touch-icon.png?v=4.0">
  <link rel="stylesheet" href="../assets/brand/tokens/brand-tokens.css">
  <script>(function(){{try{{if(localStorage.getItem("sq_atlas_theme")==="dark")document.documentElement.dataset.theme="dark";}}catch(e){{}}}})();</script>
  <title>信号中心 · 序引海图 Sequentry Atlas</title>
  <style>
    :root{{--ink:#0A2133;--ink-2:#475A69;--muted:#607382;--light:#7F919E;--line:rgba(10,33,51,.10);--line-strong:rgba(10,33,51,.22);--panel:#F2F1EC;--bg:#F8F7F4;--paper:#FFFFFF;--blue:#1A4BB8;--signal:#BD4825;--foil:#DFC092;--ai:#0D7A70;--red:#BD4825;--cat-platform:#1A4BB8;--cat-brand:#0D7A70;--cat-market:#945912;--cat-compliance:#BD4825;--cat-ops:#475A69;--header:60px}}
    *{{box-sizing:border-box}}
    html{{scroll-behavior:smooth;background:var(--bg)}}
    body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
    a{{color:inherit}}
    button,input,select{{font:inherit}}
    .mono{{font-family:"Geist Mono","JetBrains Mono","SFMono-Regular",Consolas,monospace}}
    .brand img.brand-mark-dark{{display:none}}
    :root[data-theme="dark"] .brand img.brand-mark-light{{display:none}}
    :root[data-theme="dark"] .brand img.brand-mark-dark{{display:block}}

    /* 顶栏（与首页 SaaS App Shell 统一） */
    .topbar{{height:var(--header);display:flex;align-items:center;border-bottom:1px solid var(--line);background:rgba(248,247,244,.94);backdrop-filter:blur(10px);position:sticky;top:0;z-index:20}}
    .topbar-inner{{width:100%;padding:0 22px;display:flex;align-items:center;gap:20px}}
    .brand{{display:flex;align-items:center;gap:10px;text-decoration:none;min-width:max-content}}
    .brand img{{width:32px;height:32px;display:block}}
    .brand-copy{{display:flex;align-items:baseline;gap:8px;font-weight:700;font-size:16px;letter-spacing:.02em;color:var(--ink)}}
    .brand-copy small{{font-size:10px;letter-spacing:.14em;color:var(--muted);font-family:"Geist Mono","JetBrains Mono",Consolas,monospace;font-weight:500}}
    .topnav{{margin-left:auto;display:flex;gap:6px;align-items:center}}
    .topnav a{{text-decoration:none;color:var(--ink-2);font-size:13px;padding:6px 11px;border:1px solid transparent;border-radius:7px;transition:all .15s}}
    .topnav a[aria-current="page"]{{color:#F5F3EC;border-color:var(--ink);background:var(--ink);font-weight:600}}
    .topnav a:hover:not([aria-current="page"]){{color:var(--ink);border-color:var(--line);background:var(--paper)}}
    .theme-btn{{display:inline-flex;align-items:center;gap:5px;border:1px solid var(--line);border-radius:7px;background:var(--paper);color:var(--ink-2);padding:6px 10px;font-size:11px;cursor:pointer;white-space:nowrap;transition:all .15s}}
    .theme-btn:hover{{border-color:var(--ink);color:var(--ink)}}
    .theme-btn svg{{width:12px;height:12px;flex:none}}
    .theme-btn .ic-sun{{display:none}}
    :root[data-theme="dark"] .theme-btn .ic-moon{{display:none}}
    :root[data-theme="dark"] .theme-btn .ic-sun{{display:block}}

    /* 全宽 SaaS 双栏工作台 */
    .layout{{width:100%;display:grid;grid-template-columns:244px minmax(0,1fr);min-height:calc(100vh - var(--header))}}
    .rail{{position:sticky;top:var(--header);height:calc(100vh - var(--header));overflow:auto;background:var(--panel);border-right:1px solid var(--line);padding:14px 12px 24px;display:flex;flex-direction:column;gap:14px;scrollbar-width:none}}
    .rail::-webkit-scrollbar{{width:0;height:0}}
    .rail-ws{{display:flex;align-items:center;gap:9px;padding:4px 6px 12px;border-bottom:1px solid var(--line)}}
    .rail-ws-badge{{width:26px;height:26px;border-radius:7px;background:var(--ink);color:#F5F3EC;display:grid;place-items:center;font:11px/1 "Geist Mono",Consolas,monospace;font-weight:700;flex:none}}
    .rail-ws strong{{display:block;font-size:13px;line-height:1.2;color:var(--ink)}}
    .rail-ws small{{display:block;font:9.5px/1.1 "Geist Mono",Consolas,monospace;color:var(--muted);letter-spacing:.08em}}
    .eyebrow{{font-size:10px;letter-spacing:.12em;color:var(--muted);font-weight:700;text-transform:uppercase}}
    .rail-sec-title{{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--light);padding:0 8px;margin:0 0 6px}}
    .filter-list{{display:grid;gap:3px}}
    .filter{{appearance:none;border:1px solid transparent;border-radius:8px;background:transparent;text-align:left;padding:8px 10px;display:flex;align-items:center;justify-content:space-between;gap:10px;cursor:pointer;color:var(--ink-2);transition:all .14s}}
    .filter:hover{{background:rgba(255,255,255,.72);color:var(--ink)}}
    .filter.active{{background:var(--paper);color:var(--ink);border-color:var(--line);box-shadow:0 1px 3px rgba(10,33,51,.05)}}
    .filter b{{font-size:12.5px;font-weight:600;display:flex;align-items:center;gap:8px}}
    .filter .f-dot{{width:6px;height:6px;border-radius:50%;background:var(--light);flex:none}}
    .filter.active .f-dot{{background:var(--signal)}}
    .filter span{{font-size:10px;color:var(--muted);background:rgba(10,33,51,.06);padding:3px 7px;border-radius:99px}}
    .filter.active span{{background:rgba(189,72,37,.12);color:var(--signal);font-weight:700}}
    .rail-block{{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:12px}}
    .topic-list{{margin:8px 0 0;padding:0;list-style:none}}
    .topic-list li{{font-size:11.5px;line-height:1.5;color:var(--ink-2);padding:7px 0;border-bottom:1px solid var(--line)}}
    .topic-list li:last-child{{border-bottom:0;padding-bottom:0}}
    .source-note{{font-size:10.5px;line-height:1.55;color:var(--muted);margin:10px 0 0}}

    /* 右侧主工作流 */
    .desk-main{{min-width:0;padding:22px 28px 64px}}
    .desk-inner{{max-width:1120px;margin:0 auto}}
    .hero{{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:0 0 16px;margin-bottom:14px;border-bottom:1px solid var(--line)}}
    .hero-l{{min-width:0}}
    .hero-title-row{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}}
    .hero h1{{font-family:"Noto Serif SC","Source Han Serif SC","Songti SC",Georgia,serif;font-size:26px;line-height:1.15;letter-spacing:-.01em;margin:0;color:var(--ink)}}
    .hero p{{margin:5px 0 0;color:var(--muted);font-size:13px;line-height:1.55}}
    .status{{display:inline-flex;align-items:center;gap:7px;font-size:11px;color:var(--muted);background:var(--panel);padding:4px 9px;border-radius:99px}}
    .status-dot{{width:7px;height:7px;border-radius:50%;background:var(--light);position:relative;flex:none}}
    .status-dot.live{{background:var(--signal)}}
    .status-dot.live::after{{content:"";position:absolute;inset:-3px;border-radius:50%;border:1.5px solid var(--signal);animation:sq-radar-ping 1.9s cubic-bezier(.22,1,.36,1) infinite}}
    .hero-stats{{display:flex;gap:10px;flex:none}}
    .stat{{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:9px 14px;min-width:112px}}
    .stat b{{display:block;font-size:20px;line-height:1.05;letter-spacing:-.02em;color:var(--ink)}}
    .stat span{{display:block;margin-top:3px;font-size:10px;color:var(--muted)}}

    /* 紧凑整合控制卡（2 行替代原 4 层条） */
    .filter-deck{{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:12px 14px;display:grid;gap:10px;margin-bottom:14px;box-shadow:0 1px 3px rgba(10,33,51,.03)}}
    .deck-row{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
    .deck-row+.deck-row{{padding-top:10px;border-top:1px solid var(--line)}}
    .facet-label{{font-size:10px;letter-spacing:.08em;color:var(--light);text-transform:uppercase;flex:none}}
    .facet-options{{display:flex;flex-wrap:wrap;gap:5px;align-items:center}}
    .facet{{appearance:none;border:1px solid transparent;border-radius:6px;background:var(--panel);color:var(--ink-2);padding:5px 10px;font-size:11.5px;cursor:pointer;transition:all .14s}}
    .facet:hover{{background:var(--bg);border-color:var(--line);color:var(--ink)}}
    .facet.active{{background:var(--ink);border-color:var(--ink);color:#F5F3EC;font-weight:600}}
    .date-system{{display:inline-flex;align-items:center;gap:6px}}
    .date-select{{height:28px;min-width:168px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink-2);padding:0 24px 0 8px;font-size:11px;cursor:pointer;outline:0}}
    .date-select:hover,.date-select:focus{{border-color:var(--blue);color:var(--ink)}}
    .date-availability{{display:none}}
    .deck-right{{margin-left:auto;display:flex;align-items:center;gap:8px;flex-wrap:wrap}}
    .view-options{{display:inline-flex;gap:2px;background:var(--panel);padding:3px;border-radius:7px}}
    .view-options .facet{{padding:4px 9px;font-size:11px;background:transparent;border:0}}
    .view-options .facet.active{{background:var(--paper);color:var(--ink);box-shadow:0 1px 3px rgba(10,33,51,.08)}}
    .search{{width:240px;display:flex;align-items:center;gap:7px;background:var(--bg);border:1px solid var(--line);border-radius:7px;height:32px;padding:0 10px}}
    .search:focus-within{{border-color:var(--blue);background:var(--paper)}}
    .search span{{color:var(--light);font-size:12px}}
    .search input{{width:100%;border:0;outline:0;background:transparent;color:var(--ink);font-size:12px}}
    .result-count{{font-size:10.5px;color:var(--muted);white-space:nowrap}}

    /* 轻量可折叠核心摘要（无左侧模板粗色条） */
    .core-brief{{background:var(--panel);border:1px solid var(--line);border-radius:11px;padding:12px 15px;margin-bottom:14px}}
    .core-brief-head{{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:6px}}
    .core-brief-head-l{{display:flex;align-items:center;gap:8px;min-width:0}}
    .cb-pill{{font-size:10px;font-weight:700;color:var(--signal);background:rgba(189,72,37,.11);padding:3px 7px;border-radius:5px;white-space:nowrap}}
    .core-brief h2{{margin:0;font-size:14px;font-weight:700;color:var(--ink)}}
    .cb-toggle{{border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink-2);padding:4px 9px;font-size:11px;cursor:pointer;white-space:nowrap}}
    .cb-toggle:hover{{border-color:var(--ink);color:var(--ink)}}
    .core-brief p{{margin:0;color:var(--ink-2);font-size:12.5px;line-height:1.7;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}}
    .core-brief.expanded p{{display:block;-webkit-line-clamp:unset}}
    .core-brief-meta{{margin-top:6px;color:var(--muted);font-size:10px}}

    /* 列表顶控制行 */
    .feed-head{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:4px 2px 10px;color:var(--muted);font-size:10.5px}}
    .feed-head-tools{{display:flex;gap:10px}}
    .feed-head-tools button{{appearance:none;border:0;background:transparent;color:var(--muted);padding:0;cursor:pointer;font-size:11px}}
    .feed-head-tools button:hover{{color:var(--blue);text-decoration:underline}}

    /* 现代分组与信号卡片流 */
    .day{{margin-top:16px}}
    .day:first-child{{margin-top:0}}
    .day-label{{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin-bottom:10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
    .day-label h2{{margin:0;font-size:15px;font-weight:700;color:var(--ink)}}
    .day-label span{{font-size:10px;color:var(--muted)}}
    .category-group,.timeline-group{{margin-top:10px}}
    .category-toggle{{appearance:none;width:100%;border:1px solid var(--line);border-radius:9px;background:var(--paper);color:var(--ink);display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:14px;padding:10px 14px;text-align:left;cursor:pointer;transition:border-color .15s}}
    .category-toggle:hover{{border-color:var(--line-strong)}}
    .category-toggle-name{{display:flex;align-items:center;gap:9px;font-size:13.5px;font-weight:700}}
    .category-dot{{width:7px;height:7px;border-radius:50%;background:var(--ink-2);flex:0 0 auto}}
    .category-dot.platform-channel{{background:var(--cat-platform)}}
    .category-dot.compliance-fulfillment{{background:var(--cat-compliance)}}
    .category-dot.market-product{{background:var(--cat-market)}}
    .category-dot.brand-retail{{background:var(--cat-brand)}}
    .category-dot.supply-ops{{background:var(--cat-ops)}}
    .category-toggle-meta{{font-size:10px;color:var(--muted);white-space:nowrap}}
    .category-toggle-state{{font-size:10px;color:var(--blue);min-width:26px;text-align:right}}
    .category-sources[hidden],.source-items[hidden],.timeline-track[hidden]{{display:none}}
    .category-sources{{padding:8px 0 4px 12px;display:grid;gap:10px}}
    .source-group{{display:grid;gap:7px}}
    .source-toggle{{appearance:none;width:100%;border:0;border-radius:7px;background:var(--panel);color:var(--ink);display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:12px;padding:7px 11px;text-align:left;cursor:pointer}}
    .source-toggle:hover{{color:var(--blue)}}
    .source-toggle-name{{font-size:11.5px;font-weight:700}}
    .source-toggle-meta{{font-size:10px;color:var(--muted)}}
    .source-toggle-state{{font-size:10px;color:var(--blue);min-width:26px;text-align:right}}
    .source-items,.timeline-day-items{{display:grid;gap:8px}}
    .timeline-track{{padding:8px 0 4px 14px;border-left:1px solid var(--line);display:grid;gap:12px}}
    .timeline-day{{display:grid;grid-template-columns:88px minmax(0,1fr);gap:12px;align-items:start}}
    .timeline-marker{{padding-top:12px;color:var(--muted);font-size:10.5px}}

    /* 单条信号卡片（干净圆角 SaaS 卡，无宽空白） */
    .signal{{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:13px 15px;display:grid;gap:7px;transition:border-color .16s ease,box-shadow .18s ease,transform .18s ease}}
    .signal:hover{{border-color:var(--line-strong);box-shadow:0 8px 20px -12px rgba(10,33,51,.14);transform:translateY(-1px)}}
    .sig-top{{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}}
    .sig-top-l{{display:flex;align-items:center;gap:8px;flex-wrap:wrap;min-width:0}}
    .sig-badge{{display:inline-flex;align-items:center;gap:5px;padding:3px 7px;border-radius:5px;font-size:10px;font-weight:650;background:rgba(26,75,184,.10);color:var(--blue)}}
    .sig-badge i{{width:5px;height:5px;border-radius:50%;background:currentColor;display:inline-block}}
    .sig-badge.ai{{background:rgba(13,122,112,.11);color:var(--ai)}}
    .sig-badge.high{{background:rgba(189,72,37,.11);color:var(--signal)}}
    .source-name{{font-size:11.5px;font-weight:650;color:var(--ink)}}
    .sig-chip{{font-size:10px;color:var(--muted);background:var(--panel);padding:2px 6px;border-radius:4px}}
    .sig-top-r{{display:flex;align-items:center;gap:10px;flex:none;font-size:10px;color:var(--muted)}}
    .strength-bar{{display:inline-grid;grid-template-columns:repeat(4,5px);gap:2px;vertical-align:middle}}
    .strength-bar i{{display:block;height:4px;border-radius:1px;background:var(--line)}}
    .strength-bar i.on{{background:var(--signal)}}
    .signal-main h3{{font-size:15px;font-weight:650;line-height:1.45;margin:0;color:var(--ink);overflow-wrap:anywhere}}
    .signal-main h3 a{{text-decoration:none}}
    .signal-main h3 a:hover{{color:var(--blue)}}
    .summary{{font-size:12.5px;line-height:1.68;color:var(--ink-2);margin:6px 0 0;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;overflow-wrap:anywhere}}
    .summary.expanded{{display:block;-webkit-line-clamp:unset;overflow:visible}}
    .sig-advice{{margin:8px 0 0;padding:8px 10px;border-radius:7px;background:var(--panel);border:1px solid var(--line);display:grid;gap:4px;font-size:12px;line-height:1.55;color:var(--ink-2)}}
    .sig-advice-row{{display:flex;gap:6px;align-items:baseline}}
    .sig-advice b{{flex:none;font-size:10.5px;font-weight:700;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:1px 6px}}
    .sig-advice b.act{{color:var(--signal);border-color:rgba(189,72,37,.24);background:rgba(189,72,37,.07)}}
    :root[data-theme="dark"] .sig-advice{{background:#0D2538;border-color:rgba(245,243,236,.10)}}
    :root[data-theme="dark"] .sig-advice b{{background:#112D43;color:#F5F3EC}}
    :root[data-theme="dark"] .sig-advice b.act{{color:#FF9D73;border-color:rgba(255,157,115,.30);background:rgba(255,157,115,.12)}}
    .sig-foot{{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:2px;font-size:11px;color:var(--muted)}}
    .sig-foot-l{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
    .summary-toggle{{appearance:none;border:0;background:transparent;color:var(--blue);padding:0;font-size:11px;cursor:pointer}}
    .summary-toggle:hover{{text-decoration:underline}}
    .sig-open{{display:inline-flex;align-items:center;gap:4px;border:1px solid var(--line);border-radius:6px;padding:4px 10px;font-size:11px;color:var(--ink-2);text-decoration:none;background:var(--bg);transition:all .14s;white-space:nowrap}}
    .sig-open:hover{{border-color:var(--ink);background:var(--ink);color:#F5F3EC}}

    .empty{{padding:48px 16px;text-align:center;color:var(--muted);font-size:13px;background:var(--paper);border:1px dashed var(--line-strong);border-radius:10px}}
    .load-wrap{{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:20px 0}}
    .load-note{{font-size:11px;color:var(--muted)}}
    .load-more{{border:1px solid var(--line);border-radius:7px;background:var(--paper);color:var(--ink);padding:8px 16px;font-size:12px;font-weight:600;cursor:pointer}}
    .load-more:hover{{border-color:var(--ink)}}
    footer{{border-top:1px solid var(--line);padding:18px 0 0;margin-top:32px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;color:var(--muted);font-size:10.5px;line-height:1.6}}

    /* 夜航深海模式 */
    :root[data-theme="dark"]{{color-scheme:dark;--bg:#0A2133;--paper:#112D43;--panel:#0D2538;--ink:#F5F3EC;--ink-2:#A9BAC6;--muted:#7E97AA;--light:#647E92;--line:rgba(245,243,236,.10);--line-strong:rgba(245,243,236,.24);--blue:#7EA3FF;--signal:#FF9D73;--foil:#DFC092;--ai:#4BC6B8;--red:#FF9D73;--cat-platform:#7EA3FF;--cat-brand:#4BC6B8;--cat-market:#E8AD5A;--cat-compliance:#FF9D73;--cat-ops:#A9BAC6}}
    :root[data-theme="dark"] .topbar{{background:rgba(10,33,51,.93)}}
    :root[data-theme="dark"] .rail{{background:#081B2B}}
    :root[data-theme="dark"] .rail-ws-badge{{background:#F5F3EC;color:#0A2133}}
    :root[data-theme="dark"] .filter:hover{{background:rgba(245,243,236,.06)}}
    :root[data-theme="dark"] .filter.active{{background:#112D43;border-color:rgba(223,192,146,.24);box-shadow:none}}
    :root[data-theme="dark"] .topnav a[aria-current="page"],:root[data-theme="dark"] .facet.active{{background:#F5F3EC;border-color:#F5F3EC;color:#0A2133}}
    :root[data-theme="dark"] .view-options .facet.active{{background:#163852;color:#F5F3EC;box-shadow:none}}
    :root[data-theme="dark"] .theme-btn{{border-color:rgba(223,192,146,.32);background:rgba(223,192,146,.10);color:#DFC092}}
    :root[data-theme="dark"] .sig-open:hover{{background:#F5F3EC;border-color:#F5F3EC;color:#0A2133}}
    :root[data-theme="dark"] .signal:hover{{background:#15364F;border-color:rgba(223,192,146,.32);box-shadow:0 10px 24px -10px rgba(0,0,0,.45)}}

    @media(max-width:960px){{.layout{{grid-template-columns:1fr}}.rail{{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);padding:12px 14px}}.rail-ws,.rail-block,.rail-sec-title{{display:none}}.filter-list{{grid-template-columns:repeat(3,1fr)}}.desk-main{{padding:16px 14px 48px}}.deck-right{{margin-left:0;width:100%}}.search{{width:100%;flex:1}}}}
    @media(max-width:620px){{.topbar-inner{{padding:0 12px;gap:10px}}.brand-copy small{{display:none}}.topnav{{gap:3px}}.topnav a{{white-space:nowrap;font-size:11px;padding:6px 6px}}.theme-btn span{{display:none}}.theme-btn{{padding:5px 6px}}.hero-stats{{width:100%}}.stat{{flex:1}}.timeline-day{{grid-template-columns:1fr;gap:4px}}.category-sources{{padding-left:0}}}}
    @media(prefers-reduced-motion:reduce){{*{{scroll-behavior:auto!important;transition:none!important}}}}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="../" aria-label="返回序引海图导航首页">
        <img class="brand-mark-light" src="../assets/brand/logo/svg/sequentry-atlas-mark-primary.svg" alt="">
        <img class="brand-mark-dark" src="../assets/brand/logo/svg/sequentry-atlas-mark-reverse.svg" alt="">
        <span class="brand-copy">序引海图 <small>SEQUENTRY ATLAS</small></span>
      </a>
      <nav class="topnav" aria-label="主导航">
        <a href="../">导航</a>
        <a href="../tools/">工具箱</a>
        <a href="./" aria-current="page">信号</a>
        <a href="../markets/">市场</a>
        <a href="https://www.sequentry.com/" target="_blank" rel="noopener">序引延航 ↗</a>
        <button class="theme-btn mono" id="briefThemeToggle" type="button" aria-label="切换日航/夜航主题">
          <svg class="ic-moon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45"><path d="M13.2 9.8A5.6 5.6 0 0 1 6.2 2.8a5.8 5.8 0 1 0 7 7z"/></svg>
          <svg class="ic-sun" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45"><circle cx="8" cy="8" r="2.8"/><path d="M8 1.6v1.6M8 12.8v1.6M1.6 8h1.6M12.8 8h1.6M3.5 3.5l1.1 1.1M11.4 11.4l1.1 1.1M12.5 3.5l-1.1 1.1M4.6 11.4l-1.1 1.1"/></svg>
          <span id="briefThemeLabel">夜航</span>
        </button>
      </nav>
    </div>
  </header>
  <main class="layout">
    <aside class="rail" aria-label="信号筛选">
      <div class="rail-ws">
        <span class="rail-ws-badge">讯</span>
        <div><strong>情报工作台</strong><small>SIGNAL DESK · LIVE</small></div>
      </div>
      <div>
        <p class="rail-sec-title mono">频道切换</p>
        <div class="filter-list" id="channelFilters"></div>
      </div>
      <div class="rail-block">
        <div class="eyebrow">近期 AI 热点</div>
        <ul class="topic-list" id="hotTopics"></ul>
        <p class="source-note">AI 资讯汇集公开来源，优先展示原始信源与原文链接，仅供行业参考。</p>
      </div>
    </aside>
    <section class="desk-main"><div class="desk-inner">
      <div class="hero">
        <div class="hero-l">
          <div class="hero-title-row">
            <h1>信号中心</h1>
            <div class="status"><span class="status-dot" id="statusDot"></span><span id="updatedAt">读取本地快照</span></div>
          </div>
          <p>汇集全球平台政策、合规、市场、品牌、供应链与 AI 动态，帮助出海团队快速识别变化、风险与机会。</p>
        </div>
        <div class="hero-stats">
          <div class="stat"><b id="commerceCount">0</b><span>跨境信号</span></div>
          <div class="stat"><b id="aiCount">0</b><span>AI 资讯</span></div>
        </div>
      </div>
      <div class="filter-deck" aria-label="日期、分类与检索">
        <div class="deck-row">
          <span class="facet-label mono">日期</span>
          <div class="facet-options" id="dateFilters"></div>
          <div class="deck-right">
            <div class="view-options" id="viewFilters"></div>
          </div>
        </div>
        <div class="deck-row">
          <span class="facet-label mono">分类</span>
          <div class="facet-options" id="categoryFilters"></div>
          <div class="deck-right">
            <label class="search"><span>⌕</span><input id="searchInput" type="search" placeholder="搜索标题、摘要、来源、市场" autocomplete="off"></label>
            <div class="result-count mono" id="resultCount">0 条</div>
          </div>
        </div>
      </div>
      <section class="core-brief" id="coreBriefBox" aria-labelledby="coreBriefTitle">
        <div class="core-brief-head">
          <div class="core-brief-head-l">
            <span class="cb-pill mono">核心摘要</span>
            <h2 id="coreBriefTitle">当前信息主线</h2>
          </div>
          <button class="cb-toggle" id="coreBriefToggle" type="button">展开全文</button>
        </div>
        <p id="coreBriefText">正在归纳当前范围内的信息主题、重点来源与高强度事件。</p>
        <div class="core-brief-meta mono" id="coreBriefMeta">依据当前信息整理 · 重要信息请以原始来源为准</div>
      </section>
      <div class="feed-head mono"><span id="feedStructureLabel">按日期、分类与信源归并</span><span id="viewHint" style="display:none"></span><span class="feed-head-tools"><button id="expandAllGroups" type="button">展开全部</button><button id="collapseAllGroups" type="button">折叠全部</button></span></div>
      <div id="feed"></div>
      <div class="load-wrap" id="loadWrap"><span class="load-note mono" id="loadNote"></span><button class="load-more" id="loadMore" type="button">继续加载</button></div>
      <footer><span>© 2026 序引海图（Sequentry Atlas）· 序引延航出品</span><span>信息来自公开来源，版权归原作者及发布机构所有。内容仅供行业研究，不构成商业、投资或法律建议。</span></footer>
    </div></section>
  </main>
  <script>
    const DATA={data};
    const state={{channel:'all',date:'1',exactDate:'',category:'all',query:'',view:'date',limit:120,groupOverrides:new Map()}};
    const labels={{all:'全部信号',commerce:'跨境资讯',aihot:'AI 资讯'}};
    const dateOptions=[['1','今日'],['3','近 3 天'],['7','近 7 天'],['30','近 30 天'],['all','全部日期']];
    const categoryOptions=[['all','全部分类'],['platform-channel','平台政策'],['compliance-fulfillment','合规履约'],['market-product','市场需求'],['brand-retail','品牌媒体'],['supply-ops','供应链物流'],['ai','AI 资讯']];
    const categoryLabels=Object.fromEntries(categoryOptions);
    const viewOptions=[['date','日期视图'],['category','分类时间线'],['source','信源时间线']];
    const viewHints={{date:'按日期查看大分类与信源',category:'按模块查看跨日期变化',source:'按媒体查看跨日期报道'}};
    const categoryInterpretations={{
      'platform-channel':'平台政策与产品能力更新较集中，卖家运营流程、流量入口和平台依赖关系可能发生调整。',
      'compliance-fulfillment':'合规与政策变化正在提高进入门槛，应优先核查税务、认证、关务和平台执行节点。',
      'market-product':'市场需求与消费变化较多，选品和区域机会需要结合趋势、竞争与转化数据继续验证。',
      'brand-retail':'品牌与媒体动作集中，内容、渠道组合和品牌表达正成为主要竞争信号。',
      'supply-ops':'供应链与物流信号密集，成本、时效和运输稳定性是当前最直接的经营变量。',
      'ai':'AI 资讯以产品与工具更新为主，更适合作为自动化、研发和内容效率的补充观察。'
    }};
    const esc=value=>String(value??'').replace(/[&<>"']/g,char=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[char]));
    const safeUrl=value=>/^https?:\/\//i.test(String(value||''))?String(value):'#';
    const day=value=>String(value||'').slice(0,10)||'日期待核验';
    const fmtUpdated=value=>{{if(!value)return '暂无更新时间';const d=new Date(value);return Number.isNaN(d.getTime())?String(value):new Intl.DateTimeFormat('zh-CN',{{month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false,timeZone:'Asia/Shanghai'}}).format(d)+' 更新';}};
    const strength=score=>{{const n=Number(score);if(!Number.isFinite(n))return 0;if(n>=90)return 4;if(n>=80)return 3;if(n>=70)return 2;return 1;}};
    const latestDay=DATA.items.map(item=>day(item.published_at)).filter(value=>/^\d{{4}}-\d{{2}}-\d{{2}}$/.test(value)).sort().reverse()[0]||day(new Date().toISOString());
    function itemText(item){{return [item.title,item.original_title,item.summary,item.source,item.category,item.theme,item.market].join(' ').toLowerCase();}}
    function itemCategory(item){{return item.channel==='aihot'?'ai':(item.category||item.raw_category||'other');}}
    function matchesChannelAndQuery(item){{const q=state.query.trim().toLowerCase();return (state.channel==='all'||item.channel===state.channel)&&(!q||itemText(item).includes(q));}}
    function matchesNonDate(item){{return matchesChannelAndQuery(item)&&(state.category==='all'||itemCategory(item)===state.category);}}
    function matchesDate(item){{if(state.exactDate)return day(item.published_at)===state.exactDate;if(state.date==='all')return true;const a=new Date(latestDay+'T00:00:00Z');const b=new Date(day(item.published_at)+'T00:00:00Z');const delta=(a-b)/86400000;return Number.isFinite(delta)&&delta>=0&&delta<Number(state.date);}}
    function availableDateCounts(){{return DATA.items.filter(matchesNonDate).reduce((acc,item)=>{{const value=day(item.published_at);if(/^\d{{4}}-\d{{2}}-\d{{2}}$/.test(value))acc[value]=(acc[value]||0)+1;return acc;}},{{}});}}
    function filtered(){{return DATA.items.filter(item=>matchesNonDate(item)&&matchesDate(item)).sort((a,b)=>{{const dateOrder=day(b.published_at).localeCompare(day(a.published_at));if(dateOrder)return dateOrder;const channelOrder=(b.channel==='commerce')-(a.channel==='commerce');if(channelOrder)return channelOrder;return Number(b.internal_score||0)-Number(a.internal_score||0);}});}}
    function signalMarkup(item){{
      const isAI=item.channel==='aihot';
      const label=isAI?'AI 资讯':(categoryLabels[item.category]||item.theme||'跨境信号');
      const isHigh=!isAI&&Number(item.internal_score||0)>=80;
      const badgeCls=isAI?'ai':(isHigh?'high':'');
      const primary=safeUrl(item.original_url||item.permalink);
      const meter=!isAI&&item.internal_score!=null?`<span class="strength-bar" title="序引信号强度 ${{item.internal_score}}">${{[1,2,3,4].map(n=>`<i class="${{n<=strength(item.internal_score)?'on':''}}"></i>`).join('')}}</span>`:'';
      const tier=!isAI&&item.tier?`<span class="sig-chip mono">${{esc(item.tier)}} 级源</span>`:'';
      const market=item.market?`<span class="sig-chip mono">${{esc(item.market)}}</span>`:'';
      const hasLongSummary=String(item.summary||'').length>140;
      const summaryMarkup=item.summary?`<p class="summary">${{esc(item.summary)}}</p>`:'';
      const adviceMarkup=(!isAI&&(item.audience||item.action))?`<div class="sig-advice">${{item.audience?`<div class="sig-advice-row"><b>适用卖家</b><span>${{esc(item.audience)}}</span></div>`:''}}${{item.action?`<div class="sig-advice-row"><b class="act">建议动作</b><span>${{esc(item.action)}}</span></div>`:''}}</div>`:'';
      const toggleBtn=hasLongSummary?'<button class="summary-toggle" type="button" data-summary-toggle aria-expanded="false">展开摘要</button>':'';
      const attribution=isAI?'<span>摘要经智能整理 · 以原文为准</span>':'';
      return `<article class="signal">
        <div class="sig-top">
          <div class="sig-top-l"><span class="sig-badge ${{badgeCls}}"><i aria-hidden="true"></i>${{esc(label)}}</span><strong class="source-name">${{esc(item.source||'原始信源')}}</strong>${{tier}}${{market}}</div>
          <div class="sig-top-r mono">${{meter}}<span>${{esc(day(item.published_at))}}</span></div>
        </div>
        <div class="signal-main"><h3><a href="${{primary}}" target="_blank" rel="noopener noreferrer">${{esc(item.title)}}</a></h3>${{summaryMarkup}}${{adviceMarkup}}</div>
        <div class="sig-foot"><div class="sig-foot-l">${{toggleBtn}}${{attribution}}</div><a class="sig-open" href="${{primary}}" target="_blank" rel="noopener noreferrer">查看原文 ↗</a></div>
      </article>`;
    }}
    function renderFilters(){{
      const counts={{all:DATA.items.length,aihot:DATA.items.filter(x=>x.channel==='aihot').length,commerce:DATA.items.filter(x=>x.channel==='commerce').length}};
      document.getElementById('channelFilters').innerHTML=Object.keys(labels).map(key=>`<button class="filter ${{state.channel===key?'active':''}}" type="button" data-channel="${{key}}"><b><i class="f-dot" aria-hidden="true"></i>${{labels[key]}}</b><span class="mono">${{counts[key]}}</span></button>`).join('');
      document.querySelectorAll('[data-channel]').forEach(button=>button.addEventListener('click',()=>{{state.channel=button.dataset.channel;state.category='all';state.limit=120;render();}}));
      document.getElementById('aiCount').textContent=counts.aihot;document.getElementById('commerceCount').textContent=counts.commerce;
    }}
    function renderFacets(){{
      const dateCounts=availableDateCounts();
      const availableDates=Object.keys(dateCounts).sort().reverse();
      if(state.exactDate&&!dateCounts[state.exactDate]){{state.exactDate='';state.date='1';}}
      const categoryScope=DATA.items.filter(item=>matchesChannelAndQuery(item)&&matchesDate(item));
      const quickDates=dateOptions.map(option=>`<button class="facet ${{!state.exactDate&&state.date===option[0]?'active':''}}" type="button" data-date="${{option[0]}}">${{option[1]}}</button>`).join('');
      const exactOptions=availableDates.map(value=>`<option value="${{value}}" ${{state.exactDate===value?'selected':''}}>${{value}} · ${{dateCounts[value]}} 条</option>`).join('');
      const availability=availableDates.length?`可选 ${{availableDates.length}} 天 · ${{availableDates.at(-1)}}—${{availableDates[0]}}`:'当前条件无可选日期';
      document.getElementById('dateFilters').innerHTML=quickDates+`<span class="date-system"><select class="date-select" id="exactDateSelect" aria-label="选择有信号的具体日期"><option value="">选择具体日期（仅列有数据日期）</option>${{exactOptions}}</select><span class="date-availability mono">${{availability}}</span></span>`;
      document.getElementById('categoryFilters').innerHTML=categoryOptions.map(option=>{{const count=option[0]==='all'?categoryScope.length:categoryScope.filter(item=>itemCategory(item)===option[0]).length;return `<button class="facet ${{state.category===option[0]?'active':''}}" type="button" data-category="${{option[0]}}">${{option[1]}} <span class="mono">${{count}}</span></button>`;}}).join('');
      document.querySelectorAll('[data-date]').forEach(button=>button.addEventListener('click',()=>{{state.date=button.dataset.date;state.exactDate='';state.limit=120;render();}}));
      document.getElementById('exactDateSelect').addEventListener('change',event=>{{if(!event.target.value)return;state.exactDate=event.target.value;state.date='exact';state.limit=120;render();}});
      document.querySelectorAll('[data-category]').forEach(button=>button.addEventListener('click',()=>{{state.category=button.dataset.category;state.limit=120;render();}}));
    }}
    function renderTopics(){{
      const topics=Array.isArray(DATA.hot_topics)?DATA.hot_topics.slice(0,5):[];
      document.getElementById('hotTopics').innerHTML=topics.length?topics.map(topic=>`<li>${{esc(typeof topic==='string'?topic:(topic.title||topic.topic||topic.name||JSON.stringify(topic)))}}</li>`).join(''):'<li>等待下一次热点快照</li>';
    }}
    function ranked(items,keyFn){{
      const counts={{}};
      items.forEach(item=>{{const key=String(keyFn(item)||'').trim();if(key)counts[key]=(counts[key]||0)+1;}});
      return Object.entries(counts).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));
    }}
    function compactTitle(value,limit=38){{const text=String(value||'').trim();return text.length>limit?text.slice(0,limit).trim()+'…':text;}}
    function scopeLabel(){{
      const relative=(dateOptions.find(option=>option[0]===state.date)||[])[1]||'当前日期';
      const parts=[state.exactDate||relative];
      if(state.channel!=='all')parts.push(labels[state.channel]);
      if(state.category!=='all')parts.push(categoryLabels[state.category]||state.category);
      if(state.query.trim())parts.push(`搜索“${{compactTitle(state.query.trim(),14)}}”`);
      return parts.join(' / ');
    }}
    function renderCoreBrief(items){{
      const title=document.getElementById('coreBriefTitle');
      const text=document.getElementById('coreBriefText');
      const meta=document.getElementById('coreBriefMeta');
      title.textContent=scopeLabel()+' · 信息主线';
      if(!items.length){{text.textContent='当前条件下暂无可汇总的信息，请调整日期、来源、分类或搜索条件。';meta.textContent='当前范围暂无信息';return;}}
      const commerce=items.filter(item=>item.channel==='commerce');
      const ai=items.length-commerce.length;
      const categories=ranked(items,item=>itemCategory(item)).filter(entry=>categoryLabels[entry[0]]).slice(0,3);
      const sources=ranked(items,item=>item.source).slice(0,3);
      const strong=commerce.filter(item=>Number(item.internal_score||0)>=80).sort((a,b)=>Number(b.internal_score||0)-Number(a.internal_score||0)).slice(0,2);
      const parts=[];
      const useEditorial=Boolean(DATA.editorial_overview)&&!state.exactDate&&state.date==='1'&&state.channel==='all'&&state.category==='all'&&!state.query.trim();
      if(useEditorial)parts.push(`今日精选研判：${{String(DATA.editorial_overview).trim()}}`);
      parts.push(`当前范围共收录 ${{items.length}} 条信号，其中跨境资讯 ${{commerce.length}} 条、AI 资讯 ${{ai}} 条。`);
      if(categories.length)parts.push(`信息主要集中在${{categories.map(entry=>`${{categoryLabels[entry[0]]}}（${{entry[1]}}）`).join('、')}}。`);
      if(sources.length)parts.push(`高频来源包括${{sources.map(entry=>`${{entry[0]}}（${{entry[1]}}）`).join('、')}}。`);
      if(strong.length)parts.push(`高强度事件优先指向${{strong.map(item=>`「${{compactTitle(item.title)}}」`).join('与')}}。`);
      const leadCategory=categories[0]?.[0];
      if(leadCategory&&categoryInterpretations[leadCategory])parts.push(`整体解读：${{categoryInterpretations[leadCategory]}}`);
      text.textContent=parts.join('');
      meta.textContent=`依据当前筛选结果整理 · ${{sources.length?`涉及至少 ${{ranked(items,item=>item.source).length}} 个公开来源 · `:''}}重要信息请以原始来源为准`;
    }}
    function maxGroupScore(items){{return items.reduce((max,item)=>Math.max(max,Number(item.internal_score||0)),0);}}
    function sourceGroups(items){{
      const groups={{}};
      items.forEach(item=>{{const source=String(item.source||'来源信息待补充').trim()||'来源信息待补充';(groups[source]??=[]).push(item);}});
      return Object.entries(groups).sort((a,b)=>{{
        const aiOrder=Number(a[1].every(item=>item.channel==='aihot'))-Number(b[1].every(item=>item.channel==='aihot'));
        if(aiOrder)return aiOrder;
        const scoreOrder=maxGroupScore(b[1])-maxGroupScore(a[1]);
        if(scoreOrder)return scoreOrder;
        return b[1].length-a[1].length||a[0].localeCompare(b[0]);
      }});
    }}
    function categoryGroups(items){{
      const groups={{}};
      items.forEach(item=>{{const category=itemCategory(item);(groups[category]??=[]).push(item);}});
      return Object.entries(groups).sort((a,b)=>{{
        const aiOrder=Number(a[0]==='ai')-Number(b[0]==='ai');
        if(aiOrder)return aiOrder;
        const scoreOrder=maxGroupScore(b[1])-maxGroupScore(a[1]);
        if(scoreOrder)return scoreOrder;
        return b[1].length-a[1].length||a[0].localeCompare(b[0]);
      }});
    }}
    function categoryIsOpen(date,category,dateIndex,categoryIndex){{
      if(state.query.trim()||state.category!=='all'||state.channel!=='all')return true;
      const key=`category::${{date}}::${{category}}`;
      if(state.groupOverrides.has(key))return state.groupOverrides.get(key);
      return dateIndex===0&&categoryIndex<2;
    }}
    function sourceIsOpen(date,category,source,dateIndex,sourceIndex){{
      if(state.query.trim())return true;
      const key=`source::${{date}}::${{category}}::${{source}}`;
      if(state.groupOverrides.has(key))return state.groupOverrides.get(key);
      return dateIndex===0&&sourceIndex<2;
    }}
    function sourceGroupMarkup(date,category,items,dateIndex){{
      return sourceGroups(items).map((entry,sourceIndex)=>{{
        const [source,sourceItems]=entry;
        const key=`source::${{date}}::${{category}}::${{source}}`;
        const panelId=`source-${{date.replace(/[^a-z0-9-]/gi,'-')}}-${{category.replace(/[^a-z0-9-]/gi,'-')}}-${{sourceIndex}}`;
        const open=sourceIsOpen(date,category,source,dateIndex,sourceIndex);
        const strongCount=sourceItems.filter(item=>Number(item.internal_score||0)>=80).length;
        const meta=[`${{sourceItems.length}} 条`,strongCount?`${{strongCount}} 条高强度`:'' ].filter(Boolean).join(' · ');
        return `<section class="source-group" data-source-group="${{esc(key)}}">
          <button class="source-toggle" type="button" data-group-toggle data-group-key="${{esc(key)}}" aria-expanded="${{open}}" aria-controls="${{panelId}}">
            <span class="source-toggle-name">${{esc(source)}}</span><span class="source-toggle-meta mono">${{esc(meta)}}</span><span class="source-toggle-state group-toggle-state">${{open?'收起':'展开'}}</span>
          </button>
          <div class="source-items" id="${{panelId}}" ${{open?'':'hidden'}}>${{sourceItems.map(signalMarkup).join('')}}</div>
        </section>`;
      }}).join('');
    }}
    function categoryGroupMarkup(date,items,dateIndex){{
      return categoryGroups(items).map((entry,categoryIndex)=>{{
        const [category,categoryItems]=entry;
        const key=`category::${{date}}::${{category}}`;
        const panelId=`category-${{date.replace(/[^a-z0-9-]/gi,'-')}}-${{categoryIndex}}`;
        const open=categoryIsOpen(date,category,dateIndex,categoryIndex);
        const strongCount=categoryItems.filter(item=>Number(item.internal_score||0)>=80).length;
        const meta=[`${{categoryItems.length}} 条`,`${{sourceGroups(categoryItems).length}} 个信源`,strongCount?`${{strongCount}} 条高强度`:'' ].filter(Boolean).join(' · ');
        return `<section class="category-group" data-category-group="${{esc(key)}}">
          <button class="category-toggle" type="button" data-group-toggle data-group-key="${{esc(key)}}" aria-expanded="${{open}}" aria-controls="${{panelId}}">
            <span class="category-toggle-name"><i class="category-dot ${{esc(category)}}"></i>${{esc(categoryLabels[category]||'其它信号')}}</span><span class="category-toggle-meta mono">${{esc(meta)}}</span><span class="category-toggle-state group-toggle-state">${{open?'收起':'展开'}}</span>
          </button>
          <div class="category-sources" id="${{panelId}}" ${{open?'':'hidden'}}>${{sourceGroupMarkup(date,category,categoryItems,dateIndex)}}</div>
        </section>`;
      }}).join('');
    }}
    function timelineDaysMarkup(items){{
      const groups={{}};
      items.forEach(item=>{{(groups[day(item.published_at)]??=[]).push(item);}});
      return Object.keys(groups).sort().reverse().map(date=>`<section class="timeline-day"><div class="timeline-marker mono">${{esc(date)}}</div><div class="timeline-day-items">${{groups[date].sort((a,b)=>Number(b.internal_score||0)-Number(a.internal_score||0)).map(signalMarkup).join('')}}</div></section>`).join('');
    }}
    function timelineGroupIsOpen(mode,key,groupIndex){{
      if(state.query.trim()||state.category!=='all'||state.channel!=='all')return true;
      const overrideKey=`timeline::${{mode}}::${{key}}`;
      if(state.groupOverrides.has(overrideKey))return state.groupOverrides.get(overrideKey);
      return groupIndex<2;
    }}
    function timelineGroupMarkup(mode,key,items,groupIndex){{
      const overrideKey=`timeline::${{mode}}::${{key}}`;
      const panelId=`timeline-${{mode}}-${{groupIndex}}`;
      const open=timelineGroupIsOpen(mode,key,groupIndex);
      const dates=new Set(items.map(item=>day(item.published_at))).size;
      const relatedCount=mode==='category'?sourceGroups(items).length:categoryGroups(items).length;
      const relatedLabel=mode==='category'?'个信源':'个分类';
      const meta=`${{items.length}} 条 · ${{dates}} 个日期 · ${{relatedCount}} ${{relatedLabel}}`;
      const name=mode==='category'?(categoryLabels[key]||'其它信号'):key;
      const dot=mode==='category'?`<i class="category-dot ${{esc(key)}}"></i>`:'';
      return `<section class="timeline-group">
        <button class="category-toggle" type="button" data-group-toggle data-group-key="${{esc(overrideKey)}}" aria-expanded="${{open}}" aria-controls="${{panelId}}">
          <span class="category-toggle-name">${{dot}}${{esc(name)}}</span><span class="category-toggle-meta mono">${{esc(meta)}}</span><span class="category-toggle-state group-toggle-state">${{open?'收起':'展开'}}</span>
        </button>
        <div class="timeline-track" id="${{panelId}}" ${{open?'':'hidden'}}>${{timelineDaysMarkup(items)}}</div>
      </section>`;
    }}
    function renderTimeline(mode,items){{
      const groups=mode==='category'?categoryGroups(items):sourceGroups(items);
      return groups.map((entry,index)=>timelineGroupMarkup(mode,entry[0],entry[1],index)).join('');
    }}
    function renderViewFilters(){{
      document.getElementById('viewFilters').innerHTML=viewOptions.map(option=>`<button class="facet ${{state.view===option[0]?'active':''}}" type="button" data-view="${{option[0]}}" aria-pressed="${{state.view===option[0]}}">${{option[1]}}</button>`).join('');
      document.getElementById('viewHint').textContent=viewHints[state.view];
      document.getElementById('feedStructureLabel').textContent=state.view==='date'?'按日期、分类与信源归并':state.view==='category'?'按分类查看跨日期时间线':'按信源查看跨日期时间线';
      document.querySelectorAll('[data-view]').forEach(button=>button.addEventListener('click',()=>{{state.view=button.dataset.view;state.limit=120;render();}}));
    }}
    function setVisibleGroups(open){{
      document.querySelectorAll('[data-group-toggle]').forEach(button=>{{
        state.groupOverrides.set(button.dataset.groupKey,open);
        button.setAttribute('aria-expanded',String(open));
        const panel=document.getElementById(button.getAttribute('aria-controls'));
        if(panel)panel.hidden=!open;
        const label=button.querySelector('.group-toggle-state');
        if(label)label.textContent=open?'收起':'展开';
      }});
    }}
    function renderFeed(){{
      const matched=filtered();const items=state.view==='date'?matched.slice(0,state.limit):matched;document.getElementById('resultCount').textContent=`${{matched.length}} 条信号`;
      renderCoreBrief(matched);
      let feedMarkup='';
      if(items.length&&state.view==='date'){{
        const groups={{}};items.forEach(item=>{{(groups[day(item.published_at)]??=[]).push(item);}});
        feedMarkup=Object.keys(groups).sort().reverse().map((date,dateIndex)=>`<section class="day"><div class="day-label"><h2>${{esc(date)}}</h2><span class="mono">${{groups[date].length}} 条信号 · ${{categoryGroups(groups[date]).length}} 个分类 · ${{sourceGroups(groups[date]).length}} 个信源</span></div>${{categoryGroupMarkup(date,groups[date],dateIndex)}}</section>`).join('');
      }}else if(items.length){{feedMarkup=renderTimeline(state.view,items);}}
      document.getElementById('feed').innerHTML=feedMarkup||'<div class="empty">当前条件下暂无相关信号，请调整日期、来源、分类或搜索词。</div>';
      document.getElementById('loadWrap').style.display=state.view==='date'&&matched.length?'flex':'none';document.getElementById('loadMore').style.display=matched.length>items.length?'inline-flex':'none';document.getElementById('loadNote').textContent=`已显示 ${{items.length}} / ${{matched.length}} 条`;
    }}
    function render(){{renderFilters();renderFacets();renderViewFilters();renderFeed();}}
    document.getElementById('searchInput').addEventListener('input',event=>{{state.query=event.target.value;state.limit=120;render();}});
    document.getElementById('loadMore').addEventListener('click',()=>{{state.limit+=120;renderFeed();}});
    document.getElementById('expandAllGroups').addEventListener('click',()=>setVisibleGroups(true));
    document.getElementById('collapseAllGroups').addEventListener('click',()=>setVisibleGroups(false));
    document.addEventListener('click',event=>{{
      const groupButton=event.target.closest('[data-group-toggle]');
      if(groupButton){{
        const open=groupButton.getAttribute('aria-expanded')!=='true';
        state.groupOverrides.set(groupButton.dataset.groupKey,open);
        groupButton.setAttribute('aria-expanded',String(open));
        const panel=document.getElementById(groupButton.getAttribute('aria-controls'));
        if(panel)panel.hidden=!open;
        const label=groupButton.querySelector('.group-toggle-state');
        if(label)label.textContent=open?'收起':'展开';
        return;
      }}
      const button=event.target.closest('[data-summary-toggle]');
      if(!button)return;
      const summary=button.closest('.signal')?.querySelector('.summary');
      if(!summary)return;
      const expanded=summary.classList.toggle('expanded');
      button.setAttribute('aria-expanded',String(expanded));
      button.textContent=expanded?'收起摘要':'展开摘要';
    }});
    const updParts=[];
    if(DATA.commerce_updated_at)updParts.push('跨境信号 '+fmtUpdated(DATA.commerce_updated_at));
    if(DATA.aihot_updated_at)updParts.push('AI 资讯 '+fmtUpdated(DATA.aihot_updated_at)+(DATA.aihot_stale?'（缓存）':''));
    document.getElementById('updatedAt').textContent=updParts.join(' · ')||fmtUpdated(DATA.generated_at);
    document.getElementById('statusDot').classList.toggle('live',DATA.items.length>0);
    renderTopics();render();
    (function(){{
      var cbBtn=document.getElementById("coreBriefToggle"),cbBox=document.getElementById("coreBriefBox");
      if(cbBtn&&cbBox)cbBtn.addEventListener("click",function(){{var ex=cbBox.classList.toggle("expanded");cbBtn.textContent=ex?"收起摘要":"展开全文";}});
      var btn=document.getElementById("briefThemeToggle"),lbl=document.getElementById("briefThemeLabel");
      function sync(){{if(lbl)lbl.textContent=document.documentElement.dataset.theme==="dark"?"日航":"夜航";}}
      sync();
      if(btn)btn.addEventListener("click",function(){{
        var dark=document.documentElement.dataset.theme==="dark";
        if(dark)delete document.documentElement.dataset.theme;
        else document.documentElement.dataset.theme="dark";
        try{{localStorage.setItem("sq_atlas_theme",dark?"light":"dark");}}catch(e){{}}
        sync();
      }});
    }})();
  </script>
</body>
</html>
'''


def main() -> int:
    payload = build_payload()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build_html(payload), encoding="utf-8")
    print(f"briefs: {OUT}")
    print(f"signals: {len(payload['items'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
