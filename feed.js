// 近期动态快照 —— build_feed.py 从 pipeline 生成；近30天去噪 + 每日主线。
window.NAV_FEED = {
 "updated": "2027-01-02",
 "total": 597,
 "source_count": 49,
 "score_min": 60,
 "overview": "关税与合规正在从\"成本项\"变成\"准入项\"：美国对精炼铜、加拿大汽车零部件接连加码，Zalando 直接封禁无包装 EPR 号卖家，海关对货代报关行的担责警示同步收紧——平台与监管正把履约链条上的每一环都变成可追责节点。与此同时，FBA 涨价、促销利润失真、专属运力溢价这些信号指向同一件事：粗放增长的红利已经结束。出海团队当下最该盯紧的不是选品和流量，而是把关税、EPR、报关责任和真实履约成本算进单位经济模型，先确认自己\"合规且赚钱\"，再谈扩张。",
 "curated": [
  {
   "t": "可预测性溢价：专属运力模式应对财务风险",
   "s": "SupplyChainBrain 合规",
   "u": "https://www.supplychainbrain.com/whitepapers/whitepaper/16583490/werner-enterprises-inc-the-predictability-premium-navigating-financial-risk-with-dedicated-capacity-models",
   "d": "2027-01-01",
   "p": "P1",
   "m": "GLOBAL",
   "cat": "supply-ops",
   "score": 92,
   "audience": "跨境物流与供应链负责人",
   "action": "评估专属运力合约，锁定运价并测算保险成本对冲方案。"
  },
  {
   "t": "美国1月1日起对精炼铜加征15%关税",
   "s": "Supply Chain Dive",
   "u": "https://www.supplychaindive.com/news/us-to-install-15-tariff-on-refined-copper-starting-jan-1/886822/",
   "d": "2027-01-01",
   "p": "P0",
   "m": "US",
   "cat": "compliance-fulfillment",
   "score": 87,
   "audience": "美国市场铜制品及五金类卖家",
   "action": "核算铜原料成本，1月前调整采购与定价，评估转嫁或备货。"
  },
  {
   "t": "Shopify 子区域市场支持按半径或邮编设运费",
   "s": "Shopify Developer Changelog",
   "u": "https://shopify.dev/changelog/zone-markets-in-the-admin-api",
   "d": "2027-01-01",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 84,
   "audience": "Shopify 独立站及 App 开发团队",
   "action": "升级至 2027-01 API，在 marketCreate 中用 zone 配置子区域运费，并兼容 MarketRegionZone 类型。"
  },
  {
   "t": "FBA费用上涨后，哪些产品该提价？",
   "s": "SellerLabs 亚马逊实操",
   "u": "https://www.sellerlabs.com/blog/fba-fee-increase-which-products-need-a-price-increase/",
   "d": "2027-01-01",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 79,
   "audience": "美区Amazon FBA卖家",
   "action": "按新费率逐SKU测算提价与原价的利润差，仅对销量损失可承受的SKU提价。"
  },
  {
   "t": "美贸易代表称2026年美国出口创250年新高",
   "s": "USTR 美国贸易代表",
   "u": "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/year-two-trade-wins-president-trump-delivers-historic-trade-deals-and-results-american-farmers",
   "d": "2026-12-31",
   "p": "P0",
   "m": "US",
   "cat": "compliance-fulfillment",
   "score": 87,
   "audience": "美国市场出口型跨境卖家",
   "action": "梳理对美出口品类关税与协议条款，评估成本并调整定价与备货。"
  },
  {
   "t": "特朗普将加拿大汽车及零部件关税上调至35%",
   "s": "Supply Chain Dive",
   "u": "https://www.supplychaindive.com/news/trump-hikes-tariffs-on-cars-auto-parts-from-canada/886823/",
   "d": "2026-12-31",
   "p": "P0",
   "m": "US",
   "cat": "supply-ops",
   "score": 82,
   "audience": "美区汽配及整车跨境卖家",
   "action": "核查加拿大产汽车零部件在美清关的HS编码与税率，重算到岸成本并调整报价。"
  },
  {
   "t": "黑五促销到一月利润：你的促销真的赚钱了吗",
   "s": "SellerLabs 亚马逊实操",
   "u": "https://www.sellerlabs.com/blog/black-friday-promotion-january-profit-scorecard/",
   "d": "2026-12-31",
   "p": "P1",
   "m": "US",
   "cat": "market-product",
   "score": 74,
   "audience": "美区 Amazon FBA 卖家",
   "action": "按黑五订单逐笔核对退款与费用返还，用利润记分卡决定是否复投该促销。"
  },
  {
   "t": "英国税务海关总署更新投资金币增值税免税清单",
   "s": "UK HMRC 税务海关",
   "u": "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a",
   "d": "2026-12-31",
   "p": "P1",
   "m": "UK",
   "cat": "compliance-fulfillment",
   "score": 74,
   "audience": "英国站贵金属及收藏品卖家",
   "action": "核对在售金币是否列入清单，未列入的按标准税率计税并调整定价。"
  },
  {
   "t": "Gofo 已重新派送 50% 的 UniUni 滞留包裹",
   "s": "FreightWaves",
   "u": "https://www.freightwaves.com/news/gofo-redelivers-50-of-abandoned-uniuni-packages-requested-by-retailers",
   "d": "2026-12-31",
   "p": "P1",
   "m": "US",
   "cat": "supply-ops",
   "score": 74,
   "audience": "美区使用 UniUni 尾程的卖家",
   "action": "核查在途 UniUni 订单，联系 Gofo 确认重派进度并评估切换备用尾程。"
  },
  {
   "t": "美联邦汽车运输安全管理局反货运欺诈关键人物离职",
   "s": "FreightWaves",
   "u": "https://www.freightwaves.com/news/fmcsa-loses-key-figure-in-fight-against-trucking-fraud",
   "d": "2026-12-31",
   "p": "P1",
   "m": "US",
   "cat": "supply-ops",
   "score": 74,
   "audience": "美线卡车运输与货运代理卖家",
   "action": "复核现有承运商资质与注册信息，并关注FMCSA后续注册审核政策变化。"
  },
  {
   "t": "2027年AI代理电商格局展望",
   "s": "Modern Retail",
   "u": "https://www.modernretail.co/technology/how-agentic-commerce-could-shake-out-in-2027/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss",
   "d": "2026-12-31",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 74,
   "audience": "美区DTC独立站团队",
   "action": "关注AI代理购物入口，试点接入对话式导购工具并监测转化。"
  },
  {
   "t": "Uncommon Goods创始人谈趋势预判与AI卖货张力",
   "s": "The Robin Report",
   "u": "https://therobinreport.com/2026-its-a-wrap/",
   "d": "2026-12-31",
   "p": "P1",
   "m": "US",
   "cat": "supply-ops",
   "score": 74,
   "audience": "美区DTC独立站卖家",
   "action": "选品先小批量测试再放量，用AI辅助推荐但保留人工选品把关。"
  }
 ],
 "by_cat": {
  "supply-ops": [
   {
    "t": "可预测性溢价：专属运力模式应对财务风险",
    "s": "SupplyChainBrain 合规",
    "u": "https://www.supplychainbrain.com/whitepapers/whitepaper/16583490/werner-enterprises-inc-the-predictability-premium-navigating-financial-risk-with-dedicated-capacity-models",
    "d": "2027-01-01",
    "p": "P1",
    "m": "GLOBAL",
    "cat": "supply-ops",
    "score": 92,
    "audience": "跨境物流与供应链负责人",
    "action": "评估专属运力合约，锁定运价并测算保险成本对冲方案。"
   },
   {
    "t": "特朗普将加拿大汽车及零部件关税上调至35%",
    "s": "Supply Chain Dive",
    "u": "https://www.supplychaindive.com/news/trump-hikes-tariffs-on-cars-auto-parts-from-canada/886823/",
    "d": "2026-12-31",
    "p": "P0",
    "m": "US",
    "cat": "supply-ops",
    "score": 82,
    "audience": "美区汽配及整车跨境卖家",
    "action": "核查加拿大产汽车零部件在美清关的HS编码与税率，重算到岸成本并调整报价。"
   },
   {
    "t": "Gofo 已重新派送 50% 的 UniUni 滞留包裹",
    "s": "FreightWaves",
    "u": "https://www.freightwaves.com/news/gofo-redelivers-50-of-abandoned-uniuni-packages-requested-by-retailers",
    "d": "2026-12-31",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美区使用 UniUni 尾程的卖家",
    "action": "核查在途 UniUni 订单，联系 Gofo 确认重派进度并评估切换备用尾程。"
   },
   {
    "t": "美联邦汽车运输安全管理局反货运欺诈关键人物离职",
    "s": "FreightWaves",
    "u": "https://www.freightwaves.com/news/fmcsa-loses-key-figure-in-fight-against-trucking-fraud",
    "d": "2026-12-31",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美线卡车运输与货运代理卖家",
    "action": "复核现有承运商资质与注册信息，并关注FMCSA后续注册审核政策变化。"
   },
   {
    "t": "Uncommon Goods创始人谈趋势预判与AI卖货张力",
    "s": "The Robin Report",
    "u": "https://therobinreport.com/2026-its-a-wrap/",
    "d": "2026-12-31",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美区DTC独立站卖家",
    "action": "选品先小批量测试再放量，用AI辅助推荐但保留人工选品把关。"
   },
   {
    "t": "C.H. Robinson 公布2027年保险续保情况",
    "s": "The Loadstar",
    "u": "https://theloadstar.com/ch-robinson-provides-update-on-2027-insurance-renewal/",
    "d": "2026-12-31",
    "p": "P2",
    "m": "GLOBAL",
    "cat": "supply-ops",
    "score": 51,
    "audience": "使用C.H. Robinson的美线货主卖家",
    "action": "向货代确认2027年保单限额与免赔额，评估自身货损赔付风险。"
   }
  ],
  "compliance-fulfillment": [
   {
    "t": "美贸易代表称2026年美国出口创250年新高",
    "s": "USTR 美国贸易代表",
    "u": "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/year-two-trade-wins-president-trump-delivers-historic-trade-deals-and-results-american-farmers",
    "d": "2026-12-31",
    "p": "P0",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 87,
    "audience": "美国市场出口型跨境卖家",
    "action": "梳理对美出口品类关税与协议条款，评估成本并调整定价与备货。"
   },
   {
    "t": "美国1月1日起对精炼铜加征15%关税",
    "s": "Supply Chain Dive",
    "u": "https://www.supplychaindive.com/news/us-to-install-15-tariff-on-refined-copper-starting-jan-1/886822/",
    "d": "2027-01-01",
    "p": "P0",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 87,
    "audience": "美国市场铜制品及五金类卖家",
    "action": "核算铜原料成本，1月前调整采购与定价，评估转嫁或备货。"
   },
   {
    "t": "英国税务海关总署更新投资金币增值税免税清单",
    "s": "UK HMRC 税务海关",
    "u": "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a",
    "d": "2026-12-31",
    "p": "P1",
    "m": "UK",
    "cat": "compliance-fulfillment",
    "score": 74,
    "audience": "英国站贵金属及收藏品卖家",
    "action": "核对在售金币是否列入清单，未列入的按标准税率计税并调整定价。"
   },
   {
    "t": "美海关执法趋严，货代报关行被警示担责风险",
    "s": "The Loadstar",
    "u": "https://theloadstar.com/forwarders-warned-over-customs-liability-as-us-enforcement-bites/",
    "d": "2026-12-31",
    "p": "P2",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 61,
    "audience": "美线货代与报关行",
    "action": "建立申报信息独立核验流程，留存核验记录，勿仅凭客户口头保证。"
   }
  ],
  "platform-channel": [
   {
    "t": "FBA费用上涨后，哪些产品该提价？",
    "s": "SellerLabs 亚马逊实操",
    "u": "https://www.sellerlabs.com/blog/fba-fee-increase-which-products-need-a-price-increase/",
    "d": "2027-01-01",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 79,
    "audience": "美区Amazon FBA卖家",
    "action": "按新费率逐SKU测算提价与原价的利润差，仅对销量损失可承受的SKU提价。"
   },
   {
    "t": "Shopify 子区域市场支持按半径或邮编设运费",
    "s": "Shopify Developer Changelog",
    "u": "https://shopify.dev/changelog/zone-markets-in-the-admin-api",
    "d": "2027-01-01",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 84,
    "audience": "Shopify 独立站及 App 开发团队",
    "action": "升级至 2027-01 API，在 marketCreate 中用 zone 配置子区域运费，并兼容 MarketRegionZone 类型。"
   },
   {
    "t": "2027年AI代理电商格局展望",
    "s": "Modern Retail",
    "u": "https://www.modernretail.co/technology/how-agentic-commerce-could-shake-out-in-2027/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss",
    "d": "2026-12-31",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 74,
    "audience": "美区DTC独立站团队",
    "action": "关注AI代理购物入口，试点接入对话式导购工具并监测转化。"
   },
   {
    "t": "Omnisend 与 Shopify Email 两周实测对比",
    "s": "Omnisend DTC 留存",
    "u": "https://www.omnisend.com/blog/omnisend-vs-shopify-email/",
    "d": "2026-12-31",
    "p": "P2",
    "m": "GLOBAL",
    "cat": "platform-channel",
    "score": 51,
    "audience": "Shopify 独立站运营团队",
    "action": "先用 Shopify Email 跑通基础邮件流程，再按需评估是否升级 Omnisend。"
   },
   {
    "t": "AI收件箱优化的三种方法",
    "s": "Practical Ecommerce",
    "u": "https://www.practicalecommerce.com/3-approaches-to-ai-inbox-optimization",
    "d": "2026-12-31",
    "p": "P2",
    "m": "US",
    "cat": "platform-channel",
    "score": 51,
    "audience": "美区邮件营销卖家",
    "action": "测试邮件主题与正文结构，确保AI助手能准确识别并归类促销信息。"
   }
  ],
  "market-product": [
   {
    "t": "黑五促销到一月利润：你的促销真的赚钱了吗",
    "s": "SellerLabs 亚马逊实操",
    "u": "https://www.sellerlabs.com/blog/black-friday-promotion-january-profit-scorecard/",
    "d": "2026-12-31",
    "p": "P1",
    "m": "US",
    "cat": "market-product",
    "score": 74,
    "audience": "美区 Amazon FBA 卖家",
    "action": "按黑五订单逐笔核对退款与费用返还，用利润记分卡决定是否复投该促销。"
   },
   {
    "t": "网红与AI重塑消费者信任，品牌营销面临新挑战",
    "s": "Multichannel Merchant",
    "u": "https://www.chiefmarketer.com/influencers-ai-and-the-new-fight-for-consumer-trust/",
    "d": "2026-12-31",
    "p": "P1",
    "m": "US",
    "cat": "market-product",
    "score": 64,
    "audience": "美区DTC品牌营销团队",
    "action": "梳理网红与AI渠道的品牌信息触点，统一对外口径并监测信任反馈。"
   }
  ]
 }
};
