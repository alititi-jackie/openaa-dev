# Go 搜索 · 完整功能表 V1.2

初次核查日期：2026-12-12；GO-004 专项验收日期：2027-01-02
仓库：alititi-jackie/openaa-go（main）
代码基线：c0fb1c9249bb549ece0103a7627bc135d121f8bc
正式域名：https://go.openaa.com/
性质：原版为源码核查；GO-004 专项已完成构建、Chrome CI 与正式部署验证，其他既有功能未重新逐篇核实内容及外链。

本次补充：2026-12-26（关于本站及共享品牌功能）；2027-01-02（仅 GO-004 地名验证与可复现构建，合并 GO-005；其他章节保留原核查基线，未重新全面核查）。

GO-004 代码基线：961bce68e4e76960f3672f62ab83f2143b26696e（[PR #32](https://github.com/alititi-jackie/openaa-go/pull/32)、[PR #33](https://github.com/alititi-jackie/openaa-go/pull/33)）；[PR CI 53303990259](https://github.com/alititi-jackie/openaa-go/actions/runs/53303990259)、[正式部署 53305034358](https://github.com/alititi-jackie/openaa-go/actions/runs/53305034358) 通过。

## 01. 定位与技术架构
美国华人上网入口、搜索跳转、生活指南、中文地名、旅游攻略及常用导航。无登录、业务数据库或独立后台。GitHub Pages 发布 dist；Node >=22.12，Astro 5.16.6、Cheerio 1.0.0、pinyin-pro 3.26.0、Playwright 1.51.1、TypeScript 5.9.3。首页与导航静态 HTML，指南 Astro，地名旅游数据生成。源码与产物分离，不提交 dist/screens/node_modules/.go-cache。

## 02. 首页冻结区
index.html：顶部操作、Logo、标语、搜索、引擎切换、快捷圆钮至 OpenAA.com 链接，未经站长指令不得改变布局。当前实际顶部只有四方格、分享两个悬浮圆钮，桌面40px、手机38px，独立 fixed 定位；browser-test 明确断言无 navButton/installButton。历史四键要求与当前两键存在差异，须站长确认，不能自行恢复。安装入口在页脚。首页独立 footer.css，主题绘制由公共库负责。

## 03. 搜索
Google/Bing/百度/AI（Perplexity）/OpenAA 五引擎，Google 默认；下拉及标签同步、占位词更新，localStorage 保存选择；输入最多300字符，空值聚焦。识别 HTTP(S)、localhost、域名直接打开，其他内容编码后交对应引擎，新窗口 noopener/noreferrer。不是本站 AI 模型或全站内容搜索；构建另生成 search-index.json，未核实有独立消费入口。

## 04. 品牌互动
原版双 A 图标；字标点击/键盘切换字体，标语点击/键盘切换短句，随机时段问候，公共主题 oa-greeting 事件覆盖节日问候。Logo 点击随机探索八个站点/栏目，长按2秒或 Shift+Enter 打开历史探索卡，移动超过10px取消长按；弹窗可换一个、关闭、点击外部关闭。

## 05. 快捷入口与推荐
16个快捷入口按源码顺序：OpenAA、DMV、手机靓号、Tools、常用App、英语、旅游、购物、OpenAA导航、Box、Hello New York、OpenDTV、OpenOMG、中国蓝天视界、域名馆、冯氏族谱。桌面默认一行、手机两行，按列数计算容量，更多/收起及 resize/ResizeObserver 重排。下方精选攻略、庇护/旅游/地名更多链接；这些内容可独立维护，不等同冻结区。历史指定排序与当前末两项及 Box 位置不同，需确认后再调整。

## 06. 公共内页框架
tools/sections.json 唯一栏目登记：Go首页、生活指南、中文地名、旅游攻略、常用导航；关于、反馈、隐私不进入一级导航。普通页 data-go-header/footer 占位，build.mjs 注入共享模板、家族名单、SVG、一级导航、页脚；Astro 通过 Guide.astro/shell.ts 渲染同类外壳。版心560/760/960/1040，oa-layout、主题、安装、悬浮导航、toast；指南/旅游加载条。页脚在柱子层，不能放窄 wrap 内。导航栏目额外加载 subnav.css。

## 07. 家族组件与版本
sync-home-ui.mjs 固定 cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0）；构建从 GitHub 拉取原资源并本地发布，校验 logo/favicon 字节；同步 sites.json 八站、grid/share SVG、actions、tokens/layout/header/footer/navigation/controls/content/feedback、install、floating-navigation、progress、toast、subnav、主题与404。首页仅替换名单和图标，不改变冻结几何。本批升级至 0.25.0。主站独立，不将 Go 专用组件擅自上收公共库。

### 关于本站与 OpenAA 品牌（2026-12-26）

/about/ 区分快速搜索及生活指南、Nav 导航的职责，构建工具注入公共关于 OpenAA 片段并保留本站反馈、免责声明。首页冻结区不改几何布局；页脚改用正确的 Go 搜索称呼。原有跨站导航测试改为等待筛选真正完成，原断言保留。

本批代码：11a4ddc7843764eaa7738f51204eb9c0ac6859f0（[PR #27](https://github.com/alititi-jackie/openaa-go/pull/27)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 08. 主题
共享 theme.css、go-home.css、config.json 转 config.js、theme.js；经典/超简/深夜黑与节日装饰，生产由固定版本配置决定；本站不独立改开关。home-preview.html 构建生成，data-oa-preview 允许模拟主题/日期，noindex，移除 manifest/统计并禁用首页 SW 注册。主题不得改变首页几何，深夜黑不正式启用。

## 09. 生活指南架构
astro-go/src/content.config.ts：glob 加载 hub.json 及 guides/**/*.json，Zod 校验；routes.json 显式映射108个输出（目录首页及107篇文章）。旧 .html 深链保留；Astro Guide.astro 共享布局，hub.js 保留展开、键盘、哈希交互；build-astro.mjs 仅复制映射产物及三个专用资源。当前已非两页样板，docs/astro/pilot.md 仍旧。

## 10. 指南内容模型
九类加庇护共十类：asylum/dmv/housing/jobs/marketplace/navigation/news/openaa/search/services。文章 JSON 包含 title/meta/canonical/category/tag/accent/heading/description/publishedAt/updatedAt/crumbs/callout/lead/blocks/related。块类型 toc/h2/p/ul/ol/note/table/faq/sources，部分 html、unknown items 保留富文本。来源、免责声明、双日期、文内锚点、相关链接；不将文章正文重新混回整页 HTML。内容事实及政策时效须独立核查。

## 11. 中文地名
places/data/geo-states.json、states-zh.json、places-curated.json；places/tools/import-census.mjs 导入数据，build.mjs 生成首页、50州+DC、州详情、华人常用地名、地点详情、搜索及 FAQ。中文/英文/拼音/相关 ZIP 查询，热门州及地点，Google Maps 经纬度、Apple Maps 名称及坐标链接。data.mjs 统一源数据校验与州/地点 URL：ID、州代码、slug、字段、坐标、可选别名/ZIP、重复路径；生成后 validate.mjs 校验 title/description/canonical/h1/内链、地名搜索索引、全站搜索索引及根 sitemap 完整对应，搜索页 noindex。当前源数据 51 州级记录、45 精选地名，构建 109 地名页面、96 地名搜索记录、108 可索引页面。现有精选记录均未填写 ZIP；ZIP 功能通过隔离测试索引验证，未添加虚构资料。资料和坐标的现实准确性、邮政边界仍需编辑人工核对。

## 12. 旅游攻略
travel/data/articles.json、images.json；build.mjs 生成旅游首页、纽约栏目、文章详情。标题、描述、更新日期、阅读时长、图片署名、导语、段落、提示、时间线、列表、相关攻略、官方来源。图片授权登记原始页、作者、许可、署名、核实日期，不使用AI图。validate.mjs 检查SEO、内链、图片。README 记9篇，实际数量须以数据为准；未逐篇核实价格/开放时间。

## 13. 常用导航
/nav/shop.html 为栏目默认入口；二级购物、常用APP、AI工具、银行金融、DMV官网、纽约地址（Tools外链）、OpenAA导航（主站外链）。购物等静态分类链接及搜索，外站新窗口；交易由外站负责。/nav/onegobuy.html 保留 noindex、canonical、meta refresh 和 JS 跳转到 shop；旧 /apps/ 目录不在当前树，APP入口 /nav/apps.html。

## 14. 常用APP
单页 HTML 内置 APPS 数据和链接卡；中文/英文/别名/描述/分类搜索；Android 默认 Google Play，其他默认 Apple，localStorage 保存手选。按包名或 Apple ID 生成商店详情，无ID时搜索；搜索时底部提供商店搜索入口，空结果提示。updateStore 更新卡片但未同步已显示的商店搜索链接，切换时可能仍指旧商店。当前 CI 仅先切换再输入，未覆盖反向操作。未逐项核验商店 ID。

## 15. 分享、安装及反馈
首页使用 OpenAAUI.bindMenu/share，toast 不可用时 alert；内页 go-shell.js 注册 SW、动态加载 actions 并兼容旧冻结对象。指南 share.js 自写复制/分享，购物及旅游也有重复实现；取消 AbortError 不复制。反馈页选择站点、内容及联系方式，静态邮件入口，无本站工单数据库；关于/隐私静态页。反馈站点名单及发送交互待专项核验。

## 16. PWA
site.webmanifest id/start_url/scope=/，standalone，192/512图标，白色背景及 theme_color；与公共默认蓝色不同，首页例外是否延伸至 manifest 待确认。sw-go.js network-only，skipWaiting/clients.claim，不提供离线内容缓存。安装由公共 install.js，首页页脚 data-install，已安装隐藏规则按固定版本。

## 17. SEO 与索引
正式域名唯一，robots Allow /，根 sitemap 生成自实际可发布 HTML；排除 noindex、404、验证页，canonical 唯一且无 query/hash。指南 lastmod 来自内容 JSON Git 历史，地名旅游按栏目 data 历史，生成根及指南 sitemap；search-index 只含启用搜索且可索引页面。地名专用索引与全部地名详情一一对应；全站地名索引及 sitemap 与实际可索引地名页完全对应，搜索页不纳入。保留原 URL、meta、JSON-LD、锚点。404 由公共模板生成无壳版，Go 首页链接改本站。Baidu 验证文件保留。

## 18. 构建与发布
build.mjs 从 git ls-files 复制，排除 Astro 源码及映射旧页、生成 HTML、Markdown等；同步公共资源到缓存，构建 Astro，校验地名源数据后生成地名/旅游，验证旅游，注入壳，检查栏目、唯一组件、内链，生成根 sitemap/全站搜索索引后校验最终地名产物，再移除工具目录、生成预览。两次构建比较全量 SHA256，失败不发布；保持公共家族链接准备流程。CI 固定已验证 Node 22.23.5/npm 10.9.9，提交 package-lock.json，npm ci --ignore-scripts，不主动升级直接依赖。PR 预览，main Pages artifact 按 run_attempt 命名；部署后验证 Astro URL、纽约旅游及地名两份索引、sitemap 和代表页面。原有构建回归保留，AGENTS.md 已订正同步及校验顺序。

## 19. 浏览器测试
browser-test.mjs 本地 HTTP、阻止外链与 SW，320/375/390/430/1280/1440 六宽度，首页、反馈、指南、旅游、地名；检查横向溢出、首页两按钮、内页导航与菜单、主题预览几何及 768/1024 内容对齐。390/1440 新增地名中文、英文、拼音、ZIP（隔离测试索引）、无结果及进入详情回归。validate.test.mjs 对源数据和复制后的生成产物做故意破坏测试，拒绝错误 ID、州代码、坐标、slug、ZIP、重复 canonical、缺失或重复搜索记录、无效索引及 sitemap 遗漏；不修改正式数据。PR 涉及 astro-go/tools 时对 audit/baseline-20261215 构建基线进行内容、URL/SEO 和截图比较。上述 CI 通过；不等同真实所有手机设备、PWA、全部地名事实及外链逐条验收。

## 20. 待开发与维护
GO-004（含 GO-005）完成并归档，待处理任务 0 项。保持首页冻结区、既有 URL、内容及公共 UI 不变；无数据库或迁移。地名事实及邮编收录随日常内容维护核实。其他章节保留上次核查基线，不代表全网站重新验收。
