# -*- coding: utf-8 -*-
"""序引海图数据快照生成器
   从 pipeline 的 briefing.json + signals_archive.json (近30天) + daily_overviews.json 生成：
   - atlas/feed.js + atlas/data/commerce.json（跨境经营信号，近30天去噪 + 每日主线台账）
   - atlas/aihot.js + atlas/data/aihot.json（海图自采 AI / AI电商动态，100% 自主信源零第三方再分发）
   运行：python build_feed.py
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parent.parent / "pipeline"
if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))
import seller_filter

SRC = PIPELINE_DIR / "briefing.json"
SIGNALS = PIPELINE_DIR / "signals.json"
ARCHIVE = PIPELINE_DIR / "signals_archive.json"
OVERVIEWS = PIPELINE_DIR / "archive" / "daily_overviews.json"
TITLE_CACHE = PIPELINE_DIR / "title_cache.json"
BRIEF_CACHE = PIPELINE_DIR / "briefing_cache.json"
DESK_TITLES = PIPELINE_DIR / "desk" / "titles.json"

ATLAS_DIR = Path(__file__).resolve().parent
OUT = ATLAS_DIR / "feed.js"
AIHOT_JS = ATLAS_DIR / "aihot.js"
INDEX = ATLAS_DIR / "index.html"
COMMERCE_OUT = ATLAS_DIR / "data" / "commerce.json"
AIHOT_OUT = ATLAS_DIR / "data" / "aihot.json"

N = 6                 # 首页每个模块最多取几条
HISTORY_DAYS = 30     # 对外信号中心支持近 30 天回看
FULL_SCORE_MIN = 60
SUMMARY_MAX_CHARS = 520

THEME2CAT = {
    "平台政策": "platform-channel",
    "AI电商":   "platform-channel",
    "关税合规": "compliance-fulfillment",
    "物流履约": "supply-ops",
    "消费趋势": "market-product",
    "品牌·DTC": "brand-retail",
}

RAW2CAT = {
    "platform": "platform-channel",
    "compliance": "compliance-fulfillment",
    "market": "market-product",
    "demand": "market-product",
    "media": "brand-retail",
    "supply": "supply-ops",
}

COMPLIANCE_CN_TERMS = (
    "合规", "关税", "税务", "海关", "监管", "法规", "物流", "履约", "支付",
    "清关", "进口", "出口", "港口", "供应链", "贸易", "跨境", "制裁", "认证", "召回",
)
COMPLIANCE_EN_TERMS = (
    "compliance", "tariff", "customs", "regulation", "logistics", "fulfillment",
    "payment", "port", "import", "export", "supply chain", "trade", "sanction", "recall",
)

AI_TITLE_RE = re.compile(
    r"\b(ai|llm|gpt|openai|anthropic|claude|gemini|agentic|shopping agent|ai agent|"
    r"copilot|generative|midjourney|sora|deepseek|perplexity|mcp|chatgpt)\b|"
    r"人工智能|大模型|智能体|代理式电商|AI电商|AI购物|AI助手|AI广告|AI搜索|AI工具",
    re.I,
)

MARKET_DEMAND_RE = re.compile(
    r"\b(consumer|consumers|shopper|shoppers|holiday sales|holiday shopping|holiday season|"
    r"black friday|cyber monday|cyber 5|retail sales|ecommerce sales|online sales|spending|"
    r"market share|gen z|demand|returns?|conversion|cart abandonment|bestsellers?|top sellers|"
    r"winning .* categories|fastest[- ]growing|category|categories|survey|study|report|forecast)\b|"
    r"消费|需求|选品|品类|类目|榜单|畅销|市场份额|市场增长|增长|退货|弃单|黑五|网一|假日季|拉美|东南亚|出海机会|高客单",
    re.I,
)


def normalized_title(item):
    value = item.get("title_src") or item.get("title_cn") or ""
    value = unicodedata.normalize("NFKC", value).casefold()
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", value)


def canonical_url(value):
    return str(value or "").split("?", 1)[0].rstrip("/")


def clean_summary(value, max_chars=SUMMARY_MAX_CHARS):
    text = str(value or "")
    for _ in range(2):
        text = html.unescape(text)
    text = re.sub(r"<script\b[^>]*>.*?</script>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<style\b[^>]*>.*?</style>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= max_chars:
        return text
    clipped = text[: max_chars + 1]
    boundaries = [clipped.rfind(mark) for mark in ("。", "！", "？", ". ", "! ", "? ", "; ")]
    boundary = max(boundaries)
    if boundary >= int(max_chars * 0.58):
        clipped = clipped[: boundary + 1]
    else:
        clipped = clipped[:max_chars].rstrip(" ,，;；:：")
    return clipped.rstrip() + "…"


def relevant_to_category(item, cat):
    if cat != "compliance-fulfillment":
        return True
    haystack = " ".join(
        str(item.get(key) or "")
        for key in ("title_cn", "title_src", "reason")
    ).casefold()
    if any(term in haystack for term in COMPLIANCE_CN_TERMS):
        return True
    return any(
        re.search(r"(?<![a-z])" + re.escape(term) + r"(?![a-z])", haystack)
        for term in COMPLIANCE_EN_TERMS
    )


def load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return default


b = load_json(SRC, {})
today_date = dt.date.today()
cutoff_day = (today_date - dt.timedelta(days=HISTORY_DAYS - 1)).isoformat()

# Load 30-day signal pool from signals_archive.json (fallback signals.json)
raw_signals = load_json(ARCHIVE, []) or load_json(SIGNALS, [])
if isinstance(raw_signals, dict):
    raw_signals = list(raw_signals.values())

# Mark date_unknown heuristically for stacked crawler timestamps (same as build_briefing)
from collections import Counter
ts_cnt = Counter((s.get("source_id"), s.get("ts")) for s in raw_signals if isinstance(s, dict))

signal_by_url = {}
signals_window = []
for s in raw_signals:
    if not isinstance(s, dict):
        continue
    if s.get("date_known") is False or ts_cnt[(s.get("source_id"), s.get("ts"))] >= 4:
        continue
    dstr = str(s.get("ts") or "")[:10]
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", dstr):
        continue
    if dstr < cutoff_day:
        continue
    signals_window.append(s)
    su = canonical_url(s.get("url"))
    if su and su not in signal_by_url:
        signal_by_url[su] = s

title_cache = load_json(TITLE_CACHE, {})
brief_cache = load_json(BRIEF_CACHE, {})
desk_titles = load_json(DESK_TITLES, {})
daily_overviews_raw = load_json(OVERVIEWS, {})

# Keep recent daily overviews (+ today's fresh briefing overview)
daily_overviews = {}
if isinstance(daily_overviews_raw, dict):
    for dkey, val in daily_overviews_raw.items():
        if isinstance(val, dict) and val.get("text"):
            daily_overviews[dkey] = str(val["text"]).strip()
        elif isinstance(val, str) and val.strip():
            daily_overviews[dkey] = val.strip()

updated = (b.get("generated_at") or "")[:10] or today_date.isoformat()
today_ov = clean_summary(b.get("overview") or "", max_chars=520)
if today_ov:
    daily_overviews[updated] = today_ov


def resolve_title(sig_id: str, raw_title: str, fallback: str = "") -> str:
    if raw_title in desk_titles and desk_titles[raw_title]:
        return str(desk_titles[raw_title]).strip()
    cb = brief_cache.get(sig_id) if isinstance(brief_cache.get(sig_id), dict) else {}
    if cb.get("title_cn"):
        return str(cb["title_cn"]).strip()
    ct = title_cache.get(sig_id)
    if isinstance(ct, str) and ct.strip():
        return ct.strip()
    return fallback or raw_title


# 1) Today's curated briefing items (for home page & featured flag)
by = {}
featured_items = []
seen = set()
for it in b.get("items", []):
    cat = THEME2CAT.get(it.get("theme"))
    url = it.get("url") or ""
    signal = signal_by_url.get(canonical_url(url))
    check_obj = signal or {
        "source_id": it.get("source_id", ""),
        "source_name": it.get("source", ""),
        "title": it.get("title_src") or it.get("title_cn") or "",
        "url": url,
    }
    if seller_filter.is_blocked_source(check_obj) or seller_filter.is_noise_text(check_obj):
        continue
    sig_id = str((signal or {}).get("id") or it.get("id") or "")
    raw_t = it.get("title_src") or it.get("title_cn") or ""
    title = resolve_title(sig_id, raw_t, it.get("title_cn") or raw_t)
    if (
        cat in ("brand-retail", "platform-channel")
        and it.get("source_id") not in ("shopify-changelog", "shopify-changelog-merchant")
        and (MARKET_DEMAND_RE.search(title) or MARKET_DEMAND_RE.search(raw_t))
    ):
        cat = "market-product"
    key = normalized_title(it)
    if not cat or not title or not url or not key or key in seen:
        continue
    if not relevant_to_category(it, cat):
        continue
    seen.add(key)
    ts = ((signal or {}).get("ts") or it.get("ts") or "")[:10]
    rule_aud, rule_act = seller_filter.infer_audience_and_action(signal or it, it.get("theme"))
    audience = (it.get("audience") or "").strip() or rule_aud
    action = (it.get("action") or "").strip() or rule_act
    compact_item = {
        "t": title,
        "s": it.get("source", ""),
        "u": url,
        "d": ts,
        "p": it.get("priority", ""),
        "m": it.get("market", ""),
        "cat": cat,
        "score": it.get("score"),
        "audience": audience,
        "action": action,
    }
    lst = by.setdefault(cat, [])
    if len(lst) < N:
        lst.append(compact_item)
    featured_items.append({
        "id": sig_id or canonical_url(url) or key,
        "channel": "commerce",
        "title": title,
        "original_title": raw_t if raw_t != title else "",
        "summary": clean_summary(it.get("reason", "")),
        "audience": audience,
        "action": action,
        "source": it.get("source", ""),
        "published_at": ts,
        "category": cat,
        "theme": it.get("theme", ""),
        "market": it.get("market", ""),
        "priority": it.get("priority", ""),
        "internal_score": it.get("score"),
        "original_url": url,
        "verified_date": True,
    })

# 2) Build 30-day de-noised commerce pool + self-collected AI signals pool (B方案)
featured_by_url = {canonical_url(item.get("original_url")): item for item in featured_items}
featured_urls = set(featured_by_url.keys())
commerce_items = []
ai_items = []
full_seen = set()
ai_seen = set()

for signal in signals_window:
    if seller_filter.is_blocked_source(signal) or seller_filter.is_noise_text(signal):
        continue
    try:
        score = int(signal.get("score") or 0)
    except (TypeError, ValueError):
        score = 0
    if score < FULL_SCORE_MIN:
        continue
    url = signal.get("url") or ""
    original_title = (signal.get("title") or "").strip()
    key = canonical_url(url) or normalized_title({"title_src": original_title})
    if not key or not original_title:
        continue

    signal_id = str(signal.get("id") or key)
    cached_brief = brief_cache.get(signal_id) if isinstance(brief_cache.get(signal_id), dict) else {}
    feat_match = featured_by_url.get(canonical_url(url)) or {}
    title = resolve_title(signal_id, original_title, feat_match.get("title") or original_title)
    summary = clean_summary(cached_brief.get("reason") or feat_match.get("summary") or signal.get("summary") or "", max_chars=260)
    if summary and original_title and summary.lower().startswith(original_title[:36].lower()):
        summary = ""
    raw_category = str(signal.get("category") or "")
    theme = cached_brief.get("theme") or feat_match.get("theme") or seller_filter.classify_seller_theme(signal)
    pub_day = str(signal.get("ts") or "")[:10]

    # Check if belongs to self-collected AI / AI-Commerce channel
    is_ai_item = (
        raw_category == "ai_dev"
        or theme == "AI电商"
        or bool(AI_TITLE_RE.search(original_title))
        or bool(AI_TITLE_RE.search(title))
    )

    if is_ai_item and key not in ai_seen:
        ai_seen.add(key)
        ai_items.append({
            "id": signal_id,
            "channel": "aihot",
            "title": title,
            "title_en": original_title if original_title != title else "",
            "summary": summary,
            "source": signal.get("source_name") or "行业信源",
            "published_at": pub_day,
            "category": "AI 电商" if theme == "AI电商" else "AI 动态",
            "source_score": score,
            "selected": score >= 75 or canonical_url(url) in featured_urls,
            "permalink": url,
            "original_url": url,
            "attribution": {
                "source": signal.get("source_name") or "原始信源",
                "canonical": url,
            },
        })

    if not seller_filter.is_seller_relevant(signal):
        continue
    if key in full_seen:
        continue
    full_seen.add(key)

    rule_aud, rule_act = seller_filter.infer_audience_and_action(signal, theme)
    audience = (cached_brief.get("audience") or feat_match.get("audience") or "").strip() or rule_aud
    action = (cached_brief.get("action") or feat_match.get("action") or "").strip() or rule_act
    cat = THEME2CAT.get(theme) or RAW2CAT.get(raw_category, raw_category or "other")
    # 细化「市场与需求」维度：把真实消费趋势、品类需求、市场数据与假日销售研究独立归入 market-product
    if raw_category in ("market", "demand", "crowdfunding") or (
        cat in ("brand-retail", "platform-channel")
        and signal.get("source_id") not in ("shopify-changelog", "shopify-changelog-merchant")
        and (MARKET_DEMAND_RE.search(title) or MARKET_DEMAND_RE.search(original_title))
    ):
        cat = "market-product"

    commerce_items.append({
        "id": signal_id,
        "channel": "commerce",
        "title": title,
        "original_title": original_title if original_title != title else "",
        "summary": summary,
        "audience": audience,
        "action": action,
        "source": signal.get("source_name", ""),
        "source_id": signal.get("source_id", ""),
        "published_at": pub_day,
        "category": cat,
        "raw_category": raw_category,
        "theme": theme,
        "market": signal.get("market", ""),
        "priority": signal.get("priority", ""),
        "internal_score": score,
        "tier": signal.get("tier", ""),
        "confirmations": signal.get("confirmations", 0),
        "escalated": bool(signal.get("escalated")),
        "original_url": url,
        "verified_date": True,
        "featured": canonical_url(url) in featured_urls,
    })

commerce_items.sort(
    key=lambda item: (str(item.get("published_at") or ""), int(item.get("internal_score") or 0)),
    reverse=True,
)
ai_items.sort(
    key=lambda item: (
        str(item.get("published_at") or ""),
        1 if re.search(r"[\u4e00-\u9fff]", item.get("title") or "") else 0,
        int(item.get("source_score") or 0),
    ),
    reverse=True,
)

# Keep top 80 self-collected AI items (last 30d) for crisp, fast Atlas public experience
ai_items = ai_items[:80]
hot_topics = [it["title"] for it in ai_items[:5]]

# 首页「今日雷达」精选池：优先当日去噪 featured + 中文跨境高优信号，限制单信源最多 2 条
curated_pool = sorted(
    featured_items if featured_items else commerce_items[:40],
    key=lambda item: (
        1 if re.search(r"[\u4e00-\u9fff]", item.get("title") or "") else 0,
        str(item.get("published_at") or ""),
        int(item.get("internal_score") or 0),
    ),
    reverse=True,
)
curated_zh = []
src_quota = {}
seen_curated_urls = set()
for item in curated_pool + commerce_items[:60]:
    u = canonical_url(item.get("original_url"))
    if not u or u in seen_curated_urls:
        continue
    src_name = item.get("source") or "行业信源"
    if src_quota.get(src_name, 0) >= 2:
        continue
    seen_curated_urls.add(u)
    src_quota[src_name] = src_quota.get(src_name, 0) + 1
    curated_zh.append({
        "t": item.get("title", ""),
        "s": src_name,
        "u": item.get("original_url", ""),
        "d": item.get("published_at", ""),
        "p": item.get("priority", ""),
        "m": item.get("market", ""),
        "cat": item.get("category", ""),
        "score": item.get("internal_score"),
        "audience": item.get("audience", ""),
        "action": item.get("action", ""),
    })
    if len(curated_zh) >= 12:
        break

# Keep only daily_overviews relevant to our 30d window (plus 2026-11-23 if in range)
filtered_overviews = {
    d: txt for d, txt in sorted(daily_overviews.items(), reverse=True)
    if d >= cutoff_day
}

gen_ts = b.get("generated_at") or dt.datetime.now(dt.timezone.utc).isoformat()

# Write feed.js
data = {
    "updated": updated,
    "total": len(commerce_items),
    "source_count": len({item.get("source_id") for item in commerce_items if item.get("source_id")}),
    "score_min": FULL_SCORE_MIN,
    "overview": today_ov,
    "curated": curated_zh,
    "by_cat": by,
}
out = "// 近期动态快照 —— build_feed.py 从 pipeline 生成；近30天去噪 + 每日主线。\n"
out += "window.NAV_FEED = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
OUT.write_text(out, encoding="utf-8")

# Write data/commerce.json
COMMERCE_OUT.parent.mkdir(parents=True, exist_ok=True)
commerce_snapshot = {
    "schema_version": 2,
    "provider": "Sequentry Feed Collectors",
    "generated_at": gen_ts,
    "history_days": HISTORY_DAYS,
    "count": len(commerce_items),
    "featured_count": len(featured_items),
    "source_count": len({item.get("source_id") for item in commerce_items if item.get("source_id")}),
    "score_min": FULL_SCORE_MIN,
    "overview": today_ov,
    "daily_overviews": filtered_overviews,
    "items": commerce_items,
}
COMMERCE_OUT.write_text(
    json.dumps(commerce_snapshot, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)

# Write self-collected AI snapshot (data/aihot.json + aihot.js for index.html compatibility)
ai_snapshot = {
    "schema_version": 2,
    "provider": "序引海图 · 自采 AI 信源",
    "provider_url": "https://atlas.sequentry.com/briefs/",
    "fetched_at": gen_ts,
    "stale": False,
    "count": len(ai_items),
    "items": ai_items,
    "hot_topics": hot_topics,
}
AIHOT_OUT.write_text(
    json.dumps(ai_snapshot, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
AIHOT_JS.write_text(
    "window.AIHOT_FEED = " + json.dumps(ai_snapshot, ensure_ascii=False, separators=(",", ":")) + ";\n",
    encoding="utf-8",
)

# Refresh cache-buster version on index.html for BOTH feed.js and aihot.js
if INDEX.exists():
    index_html = INDEX.read_text(encoding="utf-8")
    version = re.sub(r"\D", "", gen_ts)[:14] or updated.replace("-", "")
    refreshed = re.sub(
        r'<script src="feed\.js(?:\?v=[^"]*)?"></script>',
        f'<script src="feed.js?v={version}"></script>',
        index_html,
        count=1,
    )
    refreshed = re.sub(
        r'<script src="aihot\.js(?:\?v=[^"]*)?"></script>',
        f'<script src="aihot.js?v={version}"></script>',
        refreshed,
        count=1,
    )
    if refreshed != index_html:
        INDEX.write_text(refreshed, encoding="utf-8")

print("updated:", updated)
print("out:", OUT)
print("commerce:", COMMERCE_OUT, len(commerce_items), f"(window={HISTORY_DAYS}d, overviews={len(filtered_overviews)})")
print("ai_self:", AIHOT_OUT, len(ai_items))
print("index:", INDEX)
for c, l in by.items():
    print(" ", c, len(l))
