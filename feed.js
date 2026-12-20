// 近期动态快照 —— build_feed.py 从 pipeline 生成；近30天去噪 + 每日主线。
window.NAV_FEED = {
 "updated": "2026-12-20",
 "total": 810,
 "source_count": 49,
 "score_min": 60,
 "overview": "反倾销终裁与核心PPI 4.9%的涨幅指向同一件事：关税已从政策变量变成成本常量，并沿供应链向上游传导。与此同时，亚马逊2027年落地葡萄牙站、英国CBAM核查指南出台，说明渠道扩张与合规门槛正同步抬升。出海团队当下最该盯紧的不是选哪个新市场，而是把关税、碳排与平台API依赖（如Shopify闲置180天停权）纳入同一张履约与合规成本表，重新核算单市场盈亏平衡点。",
 "curated": [
  {
   "t": "美国核心生产者价格涨4.9%，关税与AI供应链冲击推高",
   "s": "Supply Chain Dive",
   "u": "https://www.supplychaindive.com/news/core-producer-prices-rise-49-spurred-by-tariffs-ai-supply-shocks/886023/",
   "d": "2026-12-18",
   "p": "P0",
   "m": "US",
   "cat": "supply-ops",
   "score": 82,
   "audience": "美区Amazon FBA卖家",
   "action": "重算美区采购与头程成本，提前锁定Q4报价并评估调价窗口。"
  },
  {
   "t": "关税动荡与网络风险笼罩2027跨太平洋航运前景",
   "s": "Seatrade Maritime",
   "u": "https://www.seatrade-maritime.com/ports-logistics/tariff-turmoil-and-cyber-risks-cloud-2027-transpacific-outlook",
   "d": "2026-12-18",
   "p": "P0",
   "m": "GLOBAL",
   "cat": "compliance-fulfillment",
   "score": 82,
   "audience": "美线海运货代与出口卖家",
   "action": "提前锁定2027长约运价，并为关键航线准备关税情景备选方案。"
  },
  {
   "t": "Shopify Polaris 2.1 RC 更新：表格筛选与日期选择器事件变更",
   "s": "Shopify Developer Changelog",
   "u": "https://shopify.dev/changelog/polaris-2-1-release-candidate-update",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 79,
   "audience": "Shopify 应用开发者",
   "action": "升级至 2.1-rc 后测试日期选择器与 App Bridge 保存栏，确认代码写入不触发商家编辑状态。"
  },
  {
   "t": "Shopify 商家自建应用闲置180天将暂停API访问",
   "s": "Shopify Developer Changelog",
   "u": "https://shopify.dev/changelog/merchant-organization-custom-apps-are-now-paused-after-180-days-of-no-activity",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 79,
   "audience": "Shopify 商家自建应用团队",
   "action": "排查Dev Dashboard中闲置自建应用，按需恢复或卸载，避免接口403。"
  },
  {
   "t": "MHI与德勤：AI居2027供应链趋势榜首",
   "s": "Supply Chain Quarterly",
   "u": "https://www.thescxchange.com/tech-infrastructure/technology/ai-tops-mhi-and-deloittes-supply-chain-trends-for-2027",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "supply-ops",
   "score": 78,
   "audience": "美国供应链与物流运营团队",
   "action": "梳理需求预测等环节的AI试点，同步评估人才与数据安全投入。"
  },
  {
   "t": "通用汽车放缓供应链撤离中国，要求供应商囤积中国零件",
   "s": "SupplyChainBrain 供应链风险",
   "u": "https://www.supplychainbrain.com/industries/automotive/article/16582347/gm-decelerates-effort-to-pull-supply-chains-from-china-sources-say",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "compliance-fulfillment",
   "score": 78,
   "audience": "美区汽配及工业品供应商",
   "action": "核查对美客户订单，评估中国零件备货周期与库存资金占用，提前锁定产能。"
  },
  {
   "t": "并发拣选模式可提升AMR仓库生产力",
   "s": "Supply Chain Quarterly",
   "u": "https://www.thescxchange.com/move/store/how-concurrent-pick-modes-can-boost-amr-productivity",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 74,
   "audience": "美国仓配履约运营团队",
   "action": "按巷道宽度、SKU密度与订单特征分区，为AMR配置不同并发拣选模式。"
  },
  {
   "t": "2026假日季揭示的五大电商趋势",
   "s": "Digital Commerce 360",
   "u": "https://www.digitalcommerce360.com/2026/12/18/ecommerce-trends-holiday-shopping-season/",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "market-product",
   "score": 74,
   "audience": "美区电商卖家与独立站团队",
   "action": "复盘2026假日季转化率与AI流量数据，据此调整2027年Q1投放与选品。"
  },
  {
   "t": "Shopify Tax 交易费可按订单查看明细",
   "s": "Shopify 商家更新日志",
   "u": "https://changelog.shopify.com/posts/see-shopify-tax-transaction-fees-by-order",
   "d": "2026-12-18",
   "p": "P1",
   "m": "GLOBAL",
   "cat": "platform-channel",
   "score": 74,
   "audience": "Shopify 独立站运营与财务团队",
   "action": "账单页点 Shopify Tax 行「View report」，逐单核对费用并留存对账。"
  },
  {
   "t": "美国20个品牌假日营销活动盘点",
   "s": "Multichannel Merchant",
   "u": "https://www.eventmarketer.com/article/20-merry-and-bright-holiday-activations/",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "brand-retail",
   "score": 74,
   "audience": "美区品牌营销与独立站团队",
   "action": "梳理文中20个案例的联名与怀旧玩法，挑选1个低成本形式在下一节点复刻测试。"
  },
  {
   "t": "选多渠软件前必问的签约问题",
   "s": "SellerLabs 亚马逊实操",
   "u": "https://www.sellerlabs.com/blog/pick-multichannel-software-bobby-peloquin/",
   "d": "2026-12-18",
   "p": "P1",
   "m": "US",
   "cat": "platform-channel",
   "score": 74,
   "audience": "美区多平台卖家",
   "action": "签约前列出适配与厂商投入清单，逐项向供应商书面确认后再决定。"
  },
  {
   "t": "英国发布CBAM排放监测核查技术指南",
   "s": "UK HMRC 税务海关",
   "u": "https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-technical-guidance-for-monitoring-verifying-and-reporting-emissions",
   "d": "2026-12-18",
   "p": "P1",
   "m": "UK",
   "cat": "compliance-fulfillment",
   "score": 74,
   "audience": "英国市场进口商与海外工厂",
   "action": "核对自身是否属CBAM责任方，按指南建立排放监测与报告流程。"
  }
 ],
 "by_cat": {
  "platform-channel": [
   {
    "t": "Shopify Polaris 2.1 RC 更新：表格筛选与日期选择器事件变更",
    "s": "Shopify Developer Changelog",
    "u": "https://shopify.dev/changelog/polaris-2-1-release-candidate-update",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 79,
    "audience": "Shopify 应用开发者",
    "action": "升级至 2.1-rc 后测试日期选择器与 App Bridge 保存栏，确认代码写入不触发商家编辑状态。"
   },
   {
    "t": "Shopify 商家自建应用闲置180天将暂停API访问",
    "s": "Shopify Developer Changelog",
    "u": "https://shopify.dev/changelog/merchant-organization-custom-apps-are-now-paused-after-180-days-of-no-activity",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 79,
    "audience": "Shopify 商家自建应用团队",
    "action": "排查Dev Dashboard中闲置自建应用，按需恢复或卸载，避免接口403。"
   },
   {
    "t": "并发拣选模式可提升AMR仓库生产力",
    "s": "Supply Chain Quarterly",
    "u": "https://www.thescxchange.com/move/store/how-concurrent-pick-modes-can-boost-amr-productivity",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 74,
    "audience": "美国仓配履约运营团队",
    "action": "按巷道宽度、SKU密度与订单特征分区，为AMR配置不同并发拣选模式。"
   },
   {
    "t": "Shopify Tax 交易费可按订单查看明细",
    "s": "Shopify 商家更新日志",
    "u": "https://changelog.shopify.com/posts/see-shopify-tax-transaction-fees-by-order",
    "d": "2026-12-18",
    "p": "P1",
    "m": "GLOBAL",
    "cat": "platform-channel",
    "score": 74,
    "audience": "Shopify 独立站运营与财务团队",
    "action": "账单页点 Shopify Tax 行「View report」，逐单核对费用并留存对账。"
   },
   {
    "t": "选多渠软件前必问的签约问题",
    "s": "SellerLabs 亚马逊实操",
    "u": "https://www.sellerlabs.com/blog/pick-multichannel-software-bobby-peloquin/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "platform-channel",
    "score": 74,
    "audience": "美区多平台卖家",
    "action": "签约前列出适配与厂商投入清单，逐项向供应商书面确认后再决定。"
   },
   {
    "t": "亚马逊将于2027年上线葡萄牙站 Amazon.pt",
    "s": "Cross-Border Magazine",
    "u": "https://cross-border-magazine.com/amazon-pt-launch-2027/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "EU",
    "cat": "platform-channel",
    "score": 74,
    "audience": "欧洲站 Amazon 卖家",
    "action": "通过西班牙卖家中心提前准备葡萄牙语Listing，暂不备货，待费率与配送政策公布。"
   }
  ],
  "supply-ops": [
   {
    "t": "MHI与德勤：AI居2027供应链趋势榜首",
    "s": "Supply Chain Quarterly",
    "u": "https://www.thescxchange.com/tech-infrastructure/technology/ai-tops-mhi-and-deloittes-supply-chain-trends-for-2027",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 78,
    "audience": "美国供应链与物流运营团队",
    "action": "梳理需求预测等环节的AI试点，同步评估人才与数据安全投入。"
   },
   {
    "t": "美国核心生产者价格涨4.9%，关税与AI供应链冲击推高",
    "s": "Supply Chain Dive",
    "u": "https://www.supplychaindive.com/news/core-producer-prices-rise-49-spurred-by-tariffs-ai-supply-shocks/886023/",
    "d": "2026-12-18",
    "p": "P0",
    "m": "US",
    "cat": "supply-ops",
    "score": 82,
    "audience": "美区Amazon FBA卖家",
    "action": "重算美区采购与头程成本，提前锁定Q4报价并评估调价窗口。"
   },
   {
    "t": "美国EPA'27柴油机氮氧化物排放新规落地",
    "s": "FreightWaves",
    "u": "https://www.freightwaves.com/news/changes-in-epa-27-going-through-with-earlier-proposals",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美线卡车运输与物流卖家",
    "action": "提前核算2027款柴油车采购与运输成本，评估运价上调并调整报价。"
   },
   {
    "t": "美初创公司推挂车尾部广告，为承运商增收",
    "s": "FreightWaves",
    "u": "https://www.freightwaves.com/news/big-rig-partners-trailer-advertising-carriers",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美国物流承运商与车队运营方",
    "action": "评估挂车后门广告位出租方案，测算单车年增收与合同条款。"
   },
   {
    "t": "卡车司机短缺推高金宝汤运费成本",
    "s": "Supply Chain Dive",
    "u": "https://www.supplychaindive.com/news/campbells-freight-costs-pushed-higher-by-truck-driver-shortage/886112/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美区食品类目卖家",
    "action": "复核美线卡车运价与旺季附加费，提前锁定Q2运力并重算到岸成本。"
   },
   {
    "t": "Uncommon Goods 创始人谈新奇商品与AI张力",
    "s": "The Robin Report",
    "u": "https://therobinreport.com/uncommon-goods-trades-on-novelty/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "supply-ops",
    "score": 74,
    "audience": "美区独立站与DTC卖家",
    "action": "借鉴其小步测试法：先小批量上新测款，再按数据放量，避免库存积压。"
   }
  ],
  "compliance-fulfillment": [
   {
    "t": "关税动荡与网络风险笼罩2027跨太平洋航运前景",
    "s": "Seatrade Maritime",
    "u": "https://www.seatrade-maritime.com/ports-logistics/tariff-turmoil-and-cyber-risks-cloud-2027-transpacific-outlook",
    "d": "2026-12-18",
    "p": "P0",
    "m": "GLOBAL",
    "cat": "compliance-fulfillment",
    "score": 82,
    "audience": "美线海运货代与出口卖家",
    "action": "提前锁定2027长约运价，并为关键航线准备关税情景备选方案。"
   },
   {
    "t": "英国发布CBAM排放监测核查技术指南",
    "s": "UK HMRC 税务海关",
    "u": "https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-technical-guidance-for-monitoring-verifying-and-reporting-emissions",
    "d": "2026-12-18",
    "p": "P1",
    "m": "UK",
    "cat": "compliance-fulfillment",
    "score": 74,
    "audience": "英国市场进口商与海外工厂",
    "action": "核对自身是否属CBAM责任方，按指南建立排放监测与报告流程。"
   },
   {
    "t": "英国税务海关总署发布英欧增值税合作委员会透明度数据",
    "s": "UK HMRC 税务海关",
    "u": "https://www.gov.uk/government/publications/trade-specialised-committee-on-administrative-co-operation-in-vat-and-recovery-of-taxes-and-duties-third-meeting",
    "d": "2026-12-18",
    "p": "P1",
    "m": "UK",
    "cat": "compliance-fulfillment",
    "score": 74,
    "audience": "英国站及欧盟跨境卖家",
    "action": "查阅HMRC透明度数据，核查增值税申报与税款追缴合规风险。"
   },
   {
    "t": "通用汽车放缓供应链撤离中国，要求供应商囤积中国零件",
    "s": "SupplyChainBrain 供应链风险",
    "u": "https://www.supplychainbrain.com/industries/automotive/article/16582347/gm-decelerates-effort-to-pull-supply-chains-from-china-sources-say",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 78,
    "audience": "美区汽配及工业品供应商",
    "action": "核查对美客户订单，评估中国零件备货周期与库存资金占用，提前锁定产能。"
   },
   {
    "t": "DX收购Countrywide Freight，强化英爱跨境物流",
    "s": "Parcel & Postal Tech",
    "u": "https://www.parcelandpostaltechnologyinternational.com/news/business-diversification/dx-expands-cross-border-logistics-with-countrywide-freight-group-acquisition.html",
    "d": "2026-12-18",
    "p": "P2",
    "m": "US",
    "cat": "compliance-fulfillment",
    "score": 61,
    "audience": "英爱市场跨境物流与独立站卖家",
    "action": "评估英爱线路尾程与清关外包方案，对比DX新网络报价与时效"
   },
   {
    "t": "印度出口量增长，海运运价将再度上涨",
    "s": "The Loadstar",
    "u": "https://theloadstar.com/ocean-freight-rates-ex-india-set-to-rise-as-export-volumes-grow/",
    "d": "2026-12-18",
    "p": "P2",
    "m": "IN",
    "cat": "compliance-fulfillment",
    "score": 61,
    "audience": "印度出口及经印中转的跨境卖家",
    "action": "核对已订舱位与船期，提前锁定运价并预留涨价缓冲成本。"
   }
  ],
  "market-product": [
   {
    "t": "2026假日季揭示的五大电商趋势",
    "s": "Digital Commerce 360",
    "u": "https://www.digitalcommerce360.com/2026/12/18/ecommerce-trends-holiday-shopping-season/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "market-product",
    "score": 74,
    "audience": "美区电商卖家与独立站团队",
    "action": "复盘2026假日季转化率与AI流量数据，据此调整2027年Q1投放与选品。"
   },
   {
    "t": "WooCommerce 11.4 发布：商店向 AI 购物者开放",
    "s": "WooCommerce 官方博客",
    "u": "https://woocommerce.com/posts/woocommerce-11-4/",
    "d": "2026-12-18",
    "p": "P2",
    "m": "GLOBAL",
    "cat": "market-product",
    "score": 69,
    "audience": "WooCommerce 独立站卖家",
    "action": "升级至 11.4 并测试 AI 购物入口与商品筛选，确认商品数据可被智能体读取。"
   },
   {
    "t": "黑五暴涨219%，TikTok Shop巴西排名升至第四",
    "s": "白鲸出海",
    "u": "http://www.baijing.cn/article/57760",
    "d": "2026-12-18",
    "p": "P2",
    "m": "CN",
    "cat": "market-product",
    "score": 44,
    "audience": "巴西TikTok Shop卖家",
    "action": "复盘黑五爆款与达人素材，提前备货布局下一波大促。"
   }
  ],
  "brand-retail": [
   {
    "t": "美国20个品牌假日营销活动盘点",
    "s": "Multichannel Merchant",
    "u": "https://www.eventmarketer.com/article/20-merry-and-bright-holiday-activations/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "brand-retail",
    "score": 74,
    "audience": "美区品牌营销与独立站团队",
    "action": "梳理文中20个案例的联名与怀旧玩法，挑选1个低成本形式在下一节点复刻测试。"
   },
   {
    "t": "Mirakl预测2027年AI重塑电商、平台与零售媒体",
    "s": "ChannelX",
    "u": "https://channelx.world/2026/12/how-ai-is-set-to-reshape-ecommerce-marketplaces-and-retail-media-in-2027/",
    "d": "2026-12-18",
    "p": "P1",
    "m": "US",
    "cat": "brand-retail",
    "score": 64,
    "audience": "美区多平台及独立站卖家",
    "action": "优化商品标题与属性，确保能被AI购物助手识别并匹配长尾搜索。"
   }
  ]
 }
};
