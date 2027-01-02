# EN 英语 · 完整功能表 V1.3

核查日期：2027-01-02（纽约）
仓库：alititi-jackie/openaa-en（main）
代码基线：86f6be5d550997a8b3737d875b5988eac7494312
正式域名：https://en.openaa.com/
性质：在原完整功能表基础上更新本次学习功能可靠性专项；本次独立构建、自动化浏览器回归及上线校验通过，未进行实体设备发音或逐条内容人工审校。

本次补充：2027-01-02（纽约；EN-002/003/004 学习功能可靠性专项，代码基线 d6fa4ff8afa3c0a34c2c56459656c5a7d8e5159c；未涉及的功能保留此前核查基线及 2027-01-01 访问统计专项记录）。

## 01. 定位与架构
面向美国华人的免费生活英语查询与学习网站。Astro 静态生成、GitHub Pages 发布 dist，无登录、业务数据库或后台。package.json 声明 Astro ^7.3.8、sitemap ^3.7.4、TypeScript ^5.6.0、Playwright 1.51.1；CI Node22。实际安装版本以构建为准。

## 02. 公共框架
BaseLayout.astro 统一 SeoHead、Header、Footer、main、宽版 wrap 与文章 wrap-article。公共 tokens/layout/header/footer/navigation/controls/content/feedback、主题、安装、悬浮导航、进度条、toast；main.css 保留 EN 学习专用样式。固定公共版本 cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0），prebuild 下载至本地；同步品牌资源、八站名单、主题配置。不得改主站或 Go 冻结首页。

## 03. 页首与导航
左双A图标、OpenAA英语频道、返回本站首页；右四方格、分享，八站名单由 src/config/openaa-sites.json 提供，当前 EN 标记 aria-current，其余系列站默认当前窗口。频道导航：首页、英语词典、情景英语、常用句子、发音练习、学习指南、搜索。窄屏当前频道滚入可视区域。保留 Header SVG 与既有布局；菜单绑定和分享操作复用 OpenAAUI 公共能力。

## 04. 首页
美国生活英语大全，中文或英文搜索联想；六个热门搜索（请假、工资条、打卡、房租、退货、预约医生）；词典、情景、句子、发音四入口；十二分类、最多十个精选情景、最近学习、OpenAA相关服务（工作、租房、DMV、工具）。WebSite/SearchAction 结构化数据。最近学习无数据隐藏。

## 05. 内容模型
src/content.config.ts 自定义 JSON loader，文件名去后缀作为 entry.id，parseData/schema 校验。当前文件数：180 words、180 phrases、60 scenes、4 guides，共424。不是已验证的线上页面数量。分类 ID 统一，关联 ID 数组、别名、SEO 可选字段；无后台编辑器，新增资料通过仓库 JSON。注意 CATEGORIES 导入写为 ./src/data/categories，而文件实际在 src/data/categories.ts；需在真实构建环境确认解析行为，不直接认定构建失败。

## 06. 十二生活分类
work 工作与工资、factory 工厂与维修、housing 租房与住房、shopping 超市与购物、medical 医院与看病、driving 汽车与驾驶、banking 银行与付款、phone 电话与网络、education 学校与孩子、restaurant 餐厅与外卖、delivery 快递与邮局、social 日常社交。categories.ts 唯一定义，/categories/[id]/ 生成分类页。

## 07. 英语词典
/words/ 与 /words/[slug]/。字段 english/chinese/partOfSpeech/explanation/examples/categoryIds/relatedWordIds/relatedSceneIds/aliases/SEO。详情展示中英文、可选词性、解释、例句、分类、相关词汇及情景、生态服务；支持朗读、慢速、复制英文、收藏；访问详情记录最近学习。

## 08. 常用句子
/phrases/ 与 /phrases/[slug]/。字段 english/chinese/explanation/categoryIds/sceneIds/alternatives/aliases。只有解释非空或有替代表达才生成详情，避免薄页面；详情有朗读、慢速、复制、收藏、用法、替代表达、分类、关联情景、同分类按 slug 轮转最多五个相关句子。新增数据必须保证索引与详情生成条件一致。

## 09. 情景英语
/scenes/ 与 /scenes/[slug]/。字段 title/summary/categoryIds/featuredPhrase/phrases/dialogue/vocabularyIds/relatedSceneIds/SEO。详情显示适用情况、重点句、常用表达、完整双语对话（角色中英文、逐句朗读/慢速）、重点词汇、分类、相关情景；重点句复制、收藏整个情景、最近学习。

## 10. 学习指南
/guides/、/guides/[category]/、/guides/[category]/[slug]/。分类 watch/methods；现有文件 learn-english-with-cartoons、shadowing-method、subtitle-ladder、zero-beginner-us-life。文章标题、摘要、发布/更新日期、分节段落、可选 YouTube ID、相关情景及指南；视频 youtube-nocookie 懒加载、16:9；Article JSON-LD。指南不在当前三个搜索索引中。

## 11. 本地搜索
scripts/gen-search-index.mjs 生成 words/phrases/scenes 三个 JSON，search.js 懒加载并共享在途索引请求，校验 HTTP 状态与索引结构，失败不固化缓存，可重试。查询和字段统一 NFKC、大小写、标点与空格归一化；完全匹配优先，其次前缀、子串、去空格及分词匹配。首页200ms防抖、最多8条建议，Enter 到 /search/?q=，Escape/外部点击关闭；清空、关闭及新输入使旧请求失效；结果页输入防抖、分类切换实时更新，按三组每组最多30条、显示总数、详情及朗读；失败显示明确提示。

## 12. 发音与练习
浏览器 Web Speech API，优先 en-US，其次英语或系统默认；正常0.9、慢速0.6，localStorage 键 openaa-en:speech-rate。统一语速单选及慢速按钮状态，刷新恢复偏好，保存失败明确提示。每次朗读取消旧任务并延迟60ms；重复两遍以实际 onend 事件推进，不按固定时长截断；快速点击或离页取消旧任务，错误提示，不支持时提示并隐藏现有朗读按钮。/practice/ 列出全部句子、语音状态、语速单选。无录音、评分或云端语音服务。自动化以模拟语音引擎事件验证流程，实体设备实际发音仍按常规维护核验。

## 13. 收藏
localStorage openaa-en:favs，word/phrase/scene 三类 ID 数组；详情按钮 aria-pressed，添加/取消成功后才更新并反馈；/favorites/ 加载搜索索引解析收藏、分类展示、朗读/慢速、取消单条、确认清空。索引失败可重试，读写/清空失败明确提示，损坏或无法读取的收藏不被正常修改覆盖，缺失索引记录不擅自删除。仅本浏览器，清除数据不可恢复，无云同步。收藏页 noindex。

## 14. 最近学习
openaa-en:recent，访问词汇/句子/情景详情记录 kind/id/title/ts，按类型+ID 去重、最新在前、最多30条，首页显示8条。指南不记录；无独立云端学习历史。保留现有键与数据格式，存储无法读取或格式异常时不覆盖原记录，首页跳过不合法展示项。

## 15. 分享、复制及反馈
ui.js 全局事件委托处理 data-share/data-copy/data-fav/data-speak 等；复用 OpenAAUI.copyText、share、bindMenu，取消分享不复制，复制或回退只有实际成功才提示成功，失败可重试。toast 走 OpenAAUI.toast。/about/、/contact/、/help/、/privacy/、/404.astro 存在；联系及帮助具体内容未逐页核查。EcoBlock 按分类连接相关 OpenAA 服务。

### 关于本站与 OpenAA 品牌（2026-12-26）

/about/ 丰富生活及工作英语、词汇、常用句子、情景与发音学习、免登录和本地学习记录说明，调用公共静态关于片段及八站介绍，保留联系、隐私等入口。

本批代码：92a276d04e91f53384b65f112de52fa58e0c963b（[PR #10](https://github.com/alititi-jackie/openaa-en/pull/10)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 16. PWA
/favicon/site.webmanifest，BaseLayout 引用安装组件，ui.js 注册 /sw.js。缓存名 openaa-en-v2，仅清理本 EN 专属旧缓存；只处理同源 GET，页面、索引及 JS/CSS 优先联网，其他静态资源采用后台刷新策略；仅成功响应入缓存并等待写入，网络异常回退已有缓存，离线导航可回退同路径不同查询参数的缓存页面；未缓存页面显示明确离线页面，索引未命中返回 503。保留已访问内容离线学习方式，不做全站离线包，旧 v1 缓存清理后需联网重访建立新缓存；不修改本机学习记录。

## 17. SEO
SeoHead 统一 title/description/canonical/OG/JSON-LD 等，正式域名 en.openaa.com，尾斜杠 always。Astro sitemap 排除404，首页及 phrases lastmod 固定2026-10-28，guides 固定2026-11-27；alias-sitemap.mjs 生成 sitemap.xml。收藏 noindex，其他 noindex 页面是否被 sitemap 排除需检查产物。保留现有URL、百度验证文件、robots 与 canonical；不伪造更新日期。

### 统一流量统计接入（2027-01-01）

BaseLayout.astro 仅加载一次 defer 采集脚本，构建校验首页及隐私等页面。 共用 https://openaa.com/analytics/tracker.js 与 https://openaa.com/api/analytics/page-view，站点 ID en，显式生产域名校验。只采集符合条件的实际前台页面访问，不新增登录、数据库、心跳、轮询或实时连接，不读取输入、查询参数、文件或账号身份。访问统计与隐私说明同步，固定公共文案提交 4b3e63fcea580cd19aa519b025e6a854a591e895，原组件版本不强制升级。各站 PV/UV 在主站后台查看，新接入前历史不回填。[PR #12](https://github.com/alititi-jackie/openaa-en/pull/12) 合并 2c8bfbddec987a8485bada7d0148b33196342fed，[正式 Pages 发布](https://github.com/alititi-jackie/openaa-en/actions/runs/53227471866) 成功；线上首页确认脚本仅加载一次，无采集错误，真实页面访问在主站生产数据库出现记录。 本专项不代表全站业务及手机视觉全部重测。

## 18. 构建发布
prebuild copy-assets + sync-openaa-ui；build gen-search + astro build + alias-sitemap；validate 校验必备文件、sitemap索引、title/canonical、内部链接及 href 静态资源，description/404缺失仅警告；新增搜索索引结构、唯一 ID 与真实详情路径校验。GitHub Actions main/PR/手动，Node22 npm install，build/validate、搜索/缓存单元测试及学习功能浏览器回归，PR 基线 worktree 对比截图并上传，非PR上传 dist、main 部署 Pages；部署后核对正式站 search.js、ui.js、sw.js 与发布源码完全一致，并核验五个代表页面 canonical、pay-stub 索引。2027-01-02 独立构建 451 页、420 搜索条目、8346 内链，0 错误 0 警告。[PR #13](https://github.com/alititi-jackie/openaa-en/pull/13)、[PR 回归](https://github.com/alititi-jackie/openaa-en/actions/runs/53309963943)、[正式发布及上线校验](https://github.com/alititi-jackie/openaa-en/actions/runs/53310146662) 均通过。npm 安装方式未调整，锁文件及 README 属常规维护。

## 19. 维护与验收
保留所有既有学习内容、URL、本地数据及 EN 专用组件。跟版后验证手机/桌面、搜索、收藏、语音、菜单、分享、安装、SEO、旧缓存更新。新增内容校验 ID、分类、关联、索引与可生成详情的一致性。源码发现的问题列 tasks.md 待讨论，获站长确认再施工；本次仅修改已批准 EN-002/003/004（含 EN-005）可靠性功能，不改学习内容、页面布局、URL、公共库版本、本机存储结构；无数据库迁移。390px/1280px Chromium 自动化交互及 PR 视觉门禁通过，实体手机及实际声音未人工测试，未逐条审校学习内容。
