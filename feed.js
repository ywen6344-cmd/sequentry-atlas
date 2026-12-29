// 近期动态快照 —— build_feed.py 从 pipeline 生成；近30天去噪 + 每日主线。
window.NAV_FEED = {
 "updated": "2026-12-29",
 "total": 694,
 "source_count": 51,
 "score_min": 60,
 "overview": "运价2027年预计降25%，但美企CFO已提前锁定4%提价、船期延误仍将持续——成本下行不等于履约确定性回归，关税休战只是把不确定性推迟六个月。真正的结构性变化在渠道端：亚马逊开放广告栈、AI代理接管投放与购物，意味着流量分配权正从平台规则转向算法代理。出海团队当下最该盯紧的不是运价曲线，而是自己的定价弹性与AI可发现性——前者决定能否扛住成本波动，后者决定在代理主导的货架里是否还存在。",
 "curated": [
  {
   "t": "美企CFO拟2027年提价4%应对运费成本",
   "s": "FreightWaves",
   "u": "https://www.freightwaves.com/news/freight-costs-are-now-a-top-margin-threat-cfos-plan-to-raise-prices-by-4-in-2027",
   "d": "2026-12-28",
   "p": "P0",
   "m": "US",
   "cat": "supply-ops",
   "score": 87,
   "audience": "美区Amazon FBA卖家",
   "action": "重算2027年物流成本模型，提前与货代锁价并评估4%提价空间。"
  },
  {
   "t": "中美贸易休战延长六个月，鞋类关税暂缓",
   "s": "Footwear News",
   "u": "https://wwd.com/footwear-news/shoe-industry-news/us-china-trade-truce-extension-shoe-brands-duties-tariffs-1239512974/",
   "d": "2026-12-28",
   "p": "P0",
   "m": "US",
   "cat": "compliance-fulfillment",
   "score": 79,
   "audience": "美区鞋类进口卖家",
   "action": "趁窗口期锁定7月前采购与发货计划，并预留关税上调预案。"
  },
  {
   "t": "2027年集装箱运价预计降25%，但船期延误仍将持续",
   "s": "Supply Chain Quarterly",
   "u": "https://www.thescxchange.com/move/lower-container-rates-in-2027-but-shipping-delays-may-persist",
   "d": "2026-12-28",
   "p": "P1",
   "m": "EU",
   "cat": "supply-ops",
   "score": 79,
   "audience": "欧洲线出口卖家",
   "action": "锁定二季度长约运价，同时为上半年欧港拥堵预留缓冲交期。"
  },
  {
   "t": "DHL货代开通肯尼亚至欧洲专属空运航线",
   "s": "FreightWaves",
   "u": "https://www.freightwaves.com/news/dhl-forwarder-adds-dedicated-africa-europe-air-freight-connection",
   "d": "2026-12-28",
   "p": "P1",
   "m": "EU",
   "cat": "supply-ops",
   "score": 79,
   "audience": "欧洲站跨境卖家与货代",
   "action": "评估该航线报价与时效，对比现有非洲至欧盟空运方案后再决定是否切换。"
  },
  {
   "t": "中国完成对美贸易壁垒调查，暂不公布结论",
   "s": "SupplyChainBrain 合规",
   "u": "https://www.supplychainbrain.com/general-scm/global-trade-economics/article/16583574/china-completes-us-trade-barrier-probes-holds-back-findings",
   "d": "2026-12-28",
   "p": "P1",
   "m": "US",
   "cat": "compliance-fulfillment",
   "score": 71,
   "audience": "中美跨境贸易卖家",
   "action": "关注后续调查结论与关税政策动向，提前评估供应链与合规风险。"
  },
  {
   "t": "达飞与洛杉矶港投资10亿美元扩建集装箱码头",
   "s": "SupplyChainBrain 海运",
   "u": "https://www.supplychainbrain.com/logistics/global-gateways/article/16614403/cma-cgm-los-angeles-port-to-invest-1b-to-expand-container-terminal",
   "d": "2026-12-28",
   "p": "P1",
   "m": "GLOBAL",
   "cat": "supply-ops",
   "score": 69,
   "audience": "美西线海运货代与出口卖家",
   "action": "提前与货代确认2028年后美西靠泊与舱位计划，锁定长约运价。"
  },
  {
   "t": "AI代理接管广告投放与购物：亚马逊开放广告栈、屏蔽Meta Muse",
   "s": "Adweek",
   "u": "https://www.adweek.com/media/how-ai-agents-took-over-ad-buying-and-shopping/",
   "d": "2026-12-28",
   "p": "P2",
   "m": "US",
   "cat": "platform-channel",
   "score": 66,
   "audience": "美区Amazon广告与独立站卖家",
   "action": "评估AI代理投放渠道，测试亚马逊广告栈开放接口并关注Meta Muse接入限制。"
  },
  {
   "t": "Xeneta与Keelvar整合承运人评分卡，自动化海运招标",
   "s": "Hellenic Shipping News",
   "u": "https://www.hellenicshippingnews.com/xeneta-and-keelvar-launch-carrier-scorecard-integration-to-automate-ocean-freight-awards-on-price-and-performance/",
   "d": "2026-12-28",
   "p": "P2",
   "m": "GLOBAL",
   "cat": "supply-ops",
   "score": 66,
   "audience": "海运招标货主与物流采购团队",
   "action": "在Keelvar海运招标中接入Xeneta评分卡，按价格与绩效双维度筛选承运人。"
  },
  {
   "t": "美国贸易政策或重塑2027年初航运前景",
   "s": "Hellenic Shipping News",
   "u": "https://www.hellenicshippingnews.com/us-trade-policy-set-to-reshape-shipping-outlook-in-early-2027/",
   "d": "2026-12-28",
   "p": "P2",
   "m": "US",
   "cat": "supply-ops",
   "score": 66,
   "audience": "美线海运及跨境物流卖家",
   "action": "提前评估2027年初美线运价与舱位风险，锁定长约并准备备选航线。"
  },
  {
   "t": "2026年末生成式AI搜索趋势：优化逻辑与传统搜索趋同",
   "s": "Practical Ecommerce",
   "u": "https://www.practicalecommerce.com/genai-search-trends-at-year-end-2026",
   "d": "2026-12-28",
   "p": "P2",
   "m": "US",
   "cat": "platform-channel",
   "score": 66,
   "audience": "美区独立站与SEO团队",
   "action": "将现有SEO关键词与内容优化同步用于生成式AI搜索渠道，并监测点击来源。"
  },
  {
   "t": "2027年时尚品牌多平台销售策略直播",
   "s": "ChannelEngine 多平台洞察",
   "u": "https://www.channelengine.com/en/blog/fashion-marketplace-strategies-2027-webinar",
   "d": "2026-12-28",
   "p": "P1",
   "m": "EU",
   "cat": "platform-channel",
   "score": 62,
   "audience": "欧盟多平台时尚品牌卖家",
   "action": "报名直播，梳理2027年多平台定价与库存策略。"
  },
  {
   "t": "Friangle三角薄脆饼干以三角形为核心品牌视觉",
   "s": "Packaging of World",
   "u": "https://packagingoftheworld.com/2026/12/friangle-%e4%b8%89%e8%a7%92%e8%96%84%e8%84%86%e9%a5%bc%e5%b9%b2%e5%8c%85%e8%a3%85%e8%ae%be%e8%ae%a1.html",
   "d": "2026-12-28",
   "p": "P3",
   "m": "GLOBAL",
   "cat": "brand-retail",
   "score": 46,
   "audience": "零食品牌与包装设计团队",
   "action": "将产品形状提炼为品牌超级符号，用于包装主视觉与货架陈列。"
  }
 ],
 "by_cat": {
  "supply-ops": [
   {
    "t": "美企CFO拟2027年提价4%应对运费成本",
    "s": "FreightWaves",
    "u": "https://www.freightwaves.com/news/freight-costs-are-now-a-top-margin-threat-cfos-plan-to-raise-prices-by-4-in-2027",
    "d": "2026-12-28",
    "p": "P0",
    "m": "US",
    "cat": "supply-ops",
    "score": 87,
    "audience": "美区Amazon FBA卖家",
    "action": "重算2027年物流成本模型，提前与货代锁价并评估4%提价空间。"
   },
   {
    "t": "2027年集装箱运价预计降25%，但船期延误仍将持续",
    "s": "Supply Chain Quarterly",
    "u": "https://www.thescxchange.com/move/lower-container-rates-in-2027-but-shipping-delays-may-persist",
    "d": "2026-12-28",
    "p": "P1",
    "m": "EU",
    "cat": "supply-ops",
    "score": 79,
    "audience": "欧洲线出口卖家",
    "action": "锁定二季度长约运价，同时为上半年欧港拥堵预留缓冲交期。"
   },
   {
    "t": "DHL货代开通肯尼亚至欧洲专属空运航线",
    "s": "FreightWaves",
    "u": "https://www.freightwaves.com/news/dhl-forwarder-adds-dedicated-africa-europe-air-freight-connection",
    "d": "2026-12-28",
    "p": "P1",
    "m": "EU",
    "cat": "supply-ops",
    "score": 79,
    "audience": "欧洲站跨境卖家与货代",
    "action": "评估该航线报价与时效，对比现有非洲至欧盟空运方案后再决定是否切换。"
   },
   {
    "t": "Xeneta与Keelvar整合承运人评分卡，自动化海运招标",
    "s": "Hellenic Shipping News",
    "u": "https://www.hellenicshippingnews.com/xeneta-and-keelvar-launch-carrier-scorecard-integration-to-automate-ocean-freight-awards-on-price-and-performance/",
    "d": "2026-12-28",
    "p": "P2",
    "m": "GLOBAL",
    "cat": "supply-ops",
    "score": 66,
    "audience": "海运招标货主与物流采购团队",
    "action": "在Keelvar海运招标中接入Xeneta评分卡，按价格与绩效双维度筛选承运人。"
   },
   {
    "t": "达飞与洛杉矶港投资10亿美元扩建集装箱码头",
    "s": "SupplyChainBrain 海运",
    "u": "https://www.supplychainbrain.com/logistics/global-gateways/article/16614403/cma-cgm-los-angeles-port-to-invest-1b-to-expand-container-terminal",
    "d": "2026-12-28",
    "p": "P1",
    "m": "GLOBAL",
    "cat": "supply-ops",
    "score": 69,
    "audience": "美西线海运货代与出口卖家",
    "action": "提前与货代确认2028年后美西靠泊与舱位计划，锁定长约运价。"
   },
   {
    "t": "美国贸易政策或重塑2027年初航运前景",
    "s": "Hellenic Shipping News",
    "u": "https://www.hellenicshippingnews.com/us-trade-policy-set-to-reshape-shipping-outlook-in-early-2027/",
    "d": "2026-12-28",
    "p": "P2",
    "m": "US",
    "cat": "supply-ops",
    "score": 66,
    "audience": "美线海运及跨境物流卖家",
    "action": "提前评估2027年初美线运价与舱位风险，锁定长约并准备备选航线。"
   }
  ],
  "compliance-fulfillment": [
   {
    "t": "中美贸易休战延长六个月，鞋类关税暂缓",
    "s": "Footwear News",
    "u": "https://wwd.com/footwear-news/shoe-industry-news/us-china-trade-truce-extension-shoe-brands-duties-tariffs-1239512974/",
    "d": "2026-12-28",
    "p": "P0",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 79,
    "audience": "美区鞋类进口卖家",
    "action": "趁窗口期锁定7月前采购与发货计划，并预留关税上调预案。"
   },
   {
    "t": "中国完成对美贸易壁垒调查，暂不公布结论",
    "s": "SupplyChainBrain 合规",
    "u": "https://www.supplychainbrain.com/general-scm/global-trade-economics/article/16583574/china-completes-us-trade-barrier-probes-holds-back-findings",
    "d": "2026-12-28",
    "p": "P1",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 71,
    "audience": "中美跨境贸易卖家",
    "action": "关注后续调查结论与关税政策动向，提前评估供应链与合规风险。"
   }
  ],
  "platform-channel": [
   {
    "t": "AI代理接管广告投放与购物：亚马逊开放广告栈、屏蔽Meta Muse",
    "s": "Adweek",
    "u": "https://www.adweek.com/media/how-ai-agents-took-over-ad-buying-and-shopping/",
    "d": "2026-12-28",
    "p": "P2",
    "m": "US",
    "cat": "platform-channel",
    "score": 66,
    "audience": "美区Amazon广告与独立站卖家",
    "action": "评估AI代理投放渠道，测试亚马逊广告栈开放接口并关注Meta Muse接入限制。"
   },
   {
    "t": "2026年末生成式AI搜索趋势：优化逻辑与传统搜索趋同",
    "s": "Practical Ecommerce",
    "u": "https://www.practicalecommerce.com/genai-search-trends-at-year-end-2026",
    "d": "2026-12-28",
    "p": "P2",
    "m": "US",
    "cat": "platform-channel",
    "score": 66,
    "audience": "美区独立站与SEO团队",
    "action": "将现有SEO关键词与内容优化同步用于生成式AI搜索渠道，并监测点击来源。"
   },
   {
    "t": "2027年时尚品牌多平台销售策略直播",
    "s": "ChannelEngine 多平台洞察",
    "u": "https://www.channelengine.com/en/blog/fashion-marketplace-strategies-2027-webinar",
    "d": "2026-12-28",
    "p": "P1",
    "m": "EU",
    "cat": "platform-channel",
    "score": 62,
    "audience": "欧盟多平台时尚品牌卖家",
    "action": "报名直播，梳理2027年多平台定价与库存策略。"
   }
  ],
  "brand-retail": [
   {
    "t": "Friangle三角薄脆饼干以三角形为核心品牌视觉",
    "s": "Packaging of World",
    "u": "https://packagingoftheworld.com/2026/12/friangle-%e4%b8%89%e8%a7%92%e8%96%84%e8%84%86%e9%a5%bc%e5%b9%b2%e5%8c%85%e8%a3%85%e8%ae%be%e8%ae%a1.html",
    "d": "2026-12-28",
    "p": "P3",
    "m": "GLOBAL",
    "cat": "brand-retail",
    "score": 46,
    "audience": "零食品牌与包装设计团队",
    "action": "将产品形状提炼为品牌超级符号，用于包装主视觉与货架陈列。"
   }
  ]
 }
};
