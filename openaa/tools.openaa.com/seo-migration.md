# Tools → Go SEO 文章迁移执行表（2026-12-15）

站长已确定总体方向。以下为实施映射草案，不表示新URL已上线，也不授权提前删除旧页面。源仓库实际读取两份 JSON 共 20 篇；目标为 Go 现有纽约攻略生成器，原20篇对应 19 个目标，3个现有页面与16个拟新增页面。Woodbury 两篇归一。通用维修/退货/购物税文章可在最终审校时改入 Go 生活指南，并同步本映射；不要先发布再改路径。

旧域名 https://tools.openaa.com；目标域名 https://go.openaa.com。（历史记录）当时 PR Tools #43、Go #21 尚未合并；现均已合并上线，见文末当前进度。

| 原文章 | 旧路径 | 拟新路径 | 处理 | 原复核日期 |
| --- | --- | --- | --- | --- |
| 纽约必去景点有哪些？第一次去看这10个 | /tools/nyc-attractions/nyc-bi-qu-jing-dian/ | /travel/new-york/best-attractions/ | 合并现有 | 2026-10-03 |
| 纽约周边一日游去哪？5条华人最爱线路 | /tools/nyc-attractions/nyc-zhou-bian-yi-ri-you/ | /travel/new-york/day-trips/ | 合并现有 | 2026-10-03 |
| 纽约法拉盛美食攻略：这10家本地人排队 | /tools/nyc-attractions/nyc-fa-la-sheng-mei-shi/ | /travel/new-york/flushing-food/ | 新稿待审 | 2026-10-03 |
| Woodbury奥特莱斯攻略：怎么去最省钱 | /tools/nyc-attractions/nyc-outlet-gou-wu/ | /travel/new-york/woodbury-outlets/ | 两篇合并 | 2026-10-03 |
| 纽约看夜景哪里好？5个机位亲测推荐 | /tools/nyc-attractions/nyc-ye-jing/ | /travel/new-york/photo-spots/ | 合并现有 | 2026-10-03 |
| 纽约博物馆哪几个值得去？4家深度对比 | /tools/nyc-attractions/nyc-bo-wu-guan/ | /travel/new-york/museums/ | 新稿待审 | 2026-10-03 |
| 纽约唐人街攻略：曼哈顿和法拉盛去哪个 | /tools/nyc-attractions/nyc-tang-ren-jie/ | /travel/new-york/chinatown-flushing/ | 新稿待审 | 2026-10-03 |
| 纽约华人超市攻略：大华99怎么逛最省 | /tools/nyc-attractions/nyc-hua-ren-chao-shi/ | /travel/new-york/chinese-supermarkets/ | 新稿待审 | 2026-10-03 |
| 纽约旅游几天合适？3/5/7天行程照抄 | /tools/nyc-attractions/nyc-lv-you-ji-tian/ | /travel/new-york/multi-day-itinerary/ | 新稿待审 | 2026-10-03 |
| 华人第一次去纽约旅游全指南（2026版） | /tools/nyc-attractions/nyc-hua-ren-zhi-nan/ | /travel/new-york/first-visit/ | 新稿待审 | 2026-10-03 |
| 第五大道旗舰店怎么逛？一次走完纽约最贵一条街的品牌店 | /tools/brand-stores/di-wu-dadao-qi-jian-dian-xun-li/ | /travel/new-york/fifth-avenue-shopping/ | 新稿待审 | 2026-11-08 |
| SoHo 购物怎么逛？纽约最适合慢慢逛的品牌街区全攻略 | /tools/brand-stores/soho-gouwu-zhinan/ | /travel/new-york/soho-shopping/ | 新稿待审 | 2026-11-08 |
| 法拉盛品牌店怎么找？华人商圈购物、中文服务全攻略 | /tools/brand-stores/falasheng-huaren-shangquan-pinpai-dian/ | /travel/new-york/flushing-shopping/ | 新稿待审 | 2026-11-08 |
| Woodbury 奥特莱斯怎么去？纽约出发一日游全攻略 | /tools/brand-stores/woodbury-aote-laisi-gonglue/ | /travel/new-york/woodbury-outlets/ | 两篇合并 | 2026-11-08 |
| Costco 和 IKEA 大件购物怎么安排？纽约新家采购全攻略 | /tools/brand-stores/costco-ikea-da-jian-gouwu/ | /travel/new-york/costco-ikea-shopping/ | 新稿待审 | 2026-11-08 |
| 纽约美妆品牌店怎么逛？Sephora、Ulta 与专卖店全攻略 | /tools/brand-stores/meizhuang-pinpai-dian-gouwu/ | /travel/new-york/beauty-shopping/ | 新稿待审 | 2026-11-08 |
| 纽约运动品牌旗舰店怎么逛？Nike、Adidas 限定款与定制攻略 | /tools/brand-stores/yundong-pinpai-qi-jian-dian/ | /travel/new-york/sports-brand-shopping/ | 新稿待审 | 2026-11-08 |
| 苹果店 Genius Bar 怎么预约？维修、保修与 AppleCare 全攻略 | /tools/brand-stores/apple-store-genius-bar-yuyue/ | /travel/new-york/apple-genius-bar/ | 新稿待审 | 2026-11-08 |
| 美国品牌店退换货政策怎么看？各品类退货期与避坑指南 | /tools/brand-stores/pinpai-dian-tui-huan-huo-zheng-ce/ | /travel/new-york/store-return-policy/ | 新稿待审 | 2026-11-08 |
| 纽约游客购物能退税吗？折扣季与游客优惠全攻略 | /tools/brand-stores/youke-gouwu-tui-shui-zhe-kou-ji/ | /travel/new-york/tourist-shopping-tax/ | 新稿待审 | 2026-11-08 |

## 内容审查重点

- 旧文中有不应原样搬运的断言：OMNY 12次封顶、CityPASS 包含 Met、Woodbury 超过110美元只对超出部分征税、Genius Bar 24小时可预约、携带或交付 Apple ID 密码、保修与电池免费更换等。迁移须核对官方资料或删去未经证实的细节，不虚构亲测，不保证安全、价格、排队时间。密码由用户自己输入，不交给维修人员。
- 餐馆、品牌门店、营业时间、优惠、退换货、税务、交通和门票逐篇核查；不把旧 reviewed 日期改成当前已复核。保留真实原始日期及来源，实际修改与复核分别记录。
- 对应 Nav 地址、品牌、交通、购物入口；Tools 相关计算器与 DMV 等按主题自然互链，系列链接同窗口。检查真实参数和结果，避免无关链接。
- 先发布并验收新页，再逐篇启用旧URL跳转；优先真实HTTP 301，不可用时明确HTML兼容跳转性质。同步canonical、sitemap、站内外链接，验证旧路径和查询参数，禁止批量跳首页。保持老PWA、收藏ID及本地数据兼容。
- 旧文章仍为当前正式发布页时，不发布重复全文的可索引新页；切换时协调索引及跳转。无权控制Cloudflare时记录阻碍，不声称301已完成。

## 当前进度（2026-12-16 核查更新）

迁移已完成并上线：Go 旅游栏目 26 篇（原 10 篇 + 新迁 16 篇，Woodbury 两篇合一），Tools 20 个旧文章网址已逐一跳转对应 Go 新页（canonical + meta refresh，非真 HTTP 301；站长 2026-12-16 决定不做 Cloudflare 真 301），/usa/nyc-attractions/ 跳 Nav 纽约地址分类。相关 PR：Tools #43/#46、Go #21/#22、Dev #8/#9 均已合并。2026-12-16 我方接手核查：20/20 旧网址落点正确、26 篇互链入口齐全、8 个 Nav/Tools 外链落点全 200；Tools（PR #47）、Nav（PR #32）同步 openaa-ui 0.24.1 并验活，主站四方格菜单 8 条改当前窗口。
