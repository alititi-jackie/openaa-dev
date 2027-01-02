# OpenAA Number 手机靓号 · 完整功能表 V1.2

核查日期：2026-12-12
仓库：alititi-jackie/openaa-number（main）
代码基线：c5fdebc909f4af43e94557aba9ca2a2aefc408bd
正式域名：https://number.openaa.com/
性质：源码核查版，未独立构建或生产浏览器验收。

本次补充：2027-01-01（纽约；访问统计专项，其他功能保留此前核查基线）。

## 01. 定位
面向美国华人展示美国手机靓号，重点纽约三连号、四连号及全美精品好记号；网页仅部分库存，实际可售与价格以咨询确认为准。不提供在线订单、支付或自动转网系统。

## 02. 技术架构
Astro ^7.3.8、TypeScript、原生JS/CSS、静态GitHub Pages，项目0.1.0。Node22，@astrojs/sitemap；Playwright用于PR渲染门禁。无本站业务数据库或登录后台。数据及内容由Git仓库维护。

## 03. 号码数据
src/data/numbers.json三组triple、quad、other；字段number（字符串或数字）、price、was、added、sold、hot。基线117/53/31共201条，均有price，无sold标记，归一化十位号码无重复或长度异常；3条降价、18条符合新号候选条件。仅源码快照，不代表实时库存。号码及价格不在开发档案重复保存，避免陈旧副本。

## 04. 首页结构
品牌页首、分类导航、介绍及联系入口、搜索、新号降价区、三连号、四连号、精品号、库存说明、联系方式、选号指南、页脚。首页静态生成全部号码卡片，JS负责分页及搜索。首页CSS/JS按SHA256前8位生成缓存版本。

## 05. 新号及降价
未售且was大于price为降价，按绝对降幅降序，同值按组及原始顺序；非降价、未售、有added为新号候选，按日期字符串降序取12条。降价优先于新号，集中展示全部降价及12个新号，其他分类排除已进入该区的号码。当前15条集中展示。无新号有效期及降价过期规则，不能把旧日期自动解释为近期。

## 06. 号码卡片
NumberCard.astro统一格式，去非数字及11位前导1，十位格式(区号) 前缀-尾号。角标优先级已售、降价金额、新号、热卖；降价显示原价及现价，已售显示已售出，无价格显示请咨询，零价格显示$0。数据属性供搜索及咨询。完整号码单行，canvas测量动态字体8–19px，响应窗口、DOM及字体加载。卡片紧凑、角标不遮挡、价格底部、适当立体感为现有设计要求，清理CSS须保真。

## 07. 分页
三组独立页码，30个卡位；首/末页预留一个导航卡，中间页预留两个，实际29/28个号码；上下分页条及卡片式上一页下一页。静态DOM隐藏非当前页，不删除号码；切换滚动至分类顶部。新号区和搜索结果不分页。

## 08. 搜索
实时input及提交、清空、无结果提示。扫描四区全部静态卡片（含隐藏分页），匹配数字子串、格式化号码、分类、已售、热卖、降价、新号、价格字符串。11位前导1归一化；关键词与数字目前OR式提前返回，非严格组合筛选。结果克隆卡片并隐藏原分类，清空恢复；内页GET /?q=支持首页自动查询。区号和尾号未严格区分位置，价格没有专用范围过滤。

## 09. 咨询弹窗
点击在售卡片打开查询弹窗，已售仅提示；展示所选号码、微信、购买须知、复制微信及号码、完整购买说明链接。Clipboard API优先，execCommand回退，失败显示手动复制文本。成功按钮反馈2秒、弹窗1.5秒关闭；会话编号防旧异步关闭新弹窗。支持遮罩、关闭键、Escape、Tab焦点循环、关闭恢复焦点及滚动锁定。联系方式另有电话链接，实际资料以站内为准。

## 10. 购买及转网规则
现行源码条款：仅出售号码不含套餐，付款前确认库存、最终价格、运营商兼容及转网要求；微信、Zelle等线下付款；购买后提供转网所需账号及密码，由客户自行转网。虚拟运营商号码不保证指定运营商接收；尽量20天内转出，逾期每月$4托管，起算及不足月规则需购买前确认；现行退换条款为售出不退换并受适用消费者保护法律约束。此处记录网站现有表述，不代表法律审查或新业务承诺。不得在公开仓库保存转网凭证或客户资料。

## 11. 内容与指南
src/data/guides.json注册62篇；src/content/guides/*.html原始正文，guide-dates.json发布日期/更新日期，guide-faq.json FAQ。动态静态路径/guides/[slug]/；指南目录、各州及DC、纽约区号、价格、转网、购买、号码类型、商业号码等。GuideLayout统一文章宽度、搜索、页首及页脚，enhanceBody补lead/crumbs及日期。正文缺失时当前回退空字符串，日期缺失可能构建报错；应建立完整性校验。另有about、privacy、purchase-guide、purchase-notice及指南目录，首页共68个正常页面，独立404。

### 关于本站与 OpenAA 品牌（2026-12-26）

/about/ 完善美国手机靓号、区号与号型、选号咨询及购买转网步骤，明确报价库存须确认、无在线支付及自动转网；保持电话微信和网站反馈区分，Astro 构建时复用公共品牌片段、完整八站简介。

本批代码：cdc0bfc452e9629c94fd27b534c3fd1d18613e3d（[PR #12](https://github.com/alititi-jackie/openaa-number/pull/12)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 12. 公共组件
固定openaa-ui提交cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0），构建同步tokens、layout、header/footer、导航、控件、文章、反馈、主题、toast、安装、浮动导航、进度、品牌资产及八站名单。Header.astro左品牌右四方格/分享，Number当前项；二级导航全部号码、三连号、四连号、精品号、联系、购买须知、选号指南。首页ResizeObserver测量吸顶高度，搜索时搜索及结果区紧接导航；IntersectionObserver更新分类高亮。BaseLayout同时加载旧ui.js和公共actions.js，需核查重复事件；保留号码业务交互独立。

## 13. 样式与响应式
home.css含旧全局reset、app-shell宽度560/760/960/1040及后续1040覆盖、背景/阴影/页脚重复规则；chrome.css/site.css及公共样式共同生效。不得仅按文本判断最终视觉，需截图与实际计算样式验证。清理时保持用户确认的卡片外观、号码大小、角标、价格、吸顶无间隙及移动端操作。

## 14. SEO
BaseLayout中文lang、title/description、canonical、OG/Twitter、Logo及manifest。指南Article、BreadcrumbList、可选FAQPage JSON-LD，日期独立维护。Astro sitemap及alias-sitemap生成sitemap.xml，robots及CNAME校验。首页关键词美国手机靓号、纽约区号、三四连号。避免旧域名和内部供应来源泄露；不保证搜索排名。

## 15. PWA与缓存
manifest及公共安装交互；本站install.js注册sw.js。导航网络优先，失败尝试caches.match('/')，但当前worker未主动缓存首页；不能承诺离线可用。仅/icon-*及manifest路径缓存，实际品牌图标路径需核对。activate删除除nm-pwa-v2之外所有origin缓存；应限制自身命名空间，避免旧价误导及缓存非成功响应。

## 16. 安全与隐私
公开展示号码及价格是业务设计；无在线支付、客户账号、转网凭证存储。咨询通过外部联系方式。购买规则与隐私页需定期复核，不公开供应商内部资料；构建检查禁止旧域名及指定内部来源名。原始HTML为受信仓库内容，新增外部内容需审查。

### 统一流量统计接入（2027-01-01）

Astro BaseLayout 统一单次 defer 加载脚本，静态页面构建校验；不采集咨询内容、手机号搜索输入或用户资料。 共用 https://openaa.com/analytics/tracker.js 与 https://openaa.com/api/analytics/page-view，站点 ID number，显式生产域名校验。只采集符合条件的实际前台页面访问，不新增登录、数据库、心跳、轮询或实时连接，不读取输入、查询参数、文件或账号身份。访问统计与隐私说明同步，固定公共文案提交 4b3e63fcea580cd19aa519b025e6a854a591e895，原组件版本不强制升级。各站 PV/UV 在主站后台查看，新接入前历史不回填。[PR #16](https://github.com/alititi-jackie/openaa-number/pull/16) 合并 6edbad5183a2f2cdf5cd99acd5f4a78d9d236053，[正式 Pages 发布](https://github.com/alititi-jackie/openaa-number/actions/runs/53227458503) 成功；线上首页确认脚本仅加载一次，无采集错误，真实页面访问在主站生产数据库出现记录。 本专项不代表全站业务及手机视觉全部重测。

## 17. 构建及部署
npm install、prebuild同步固定UI、astro build、alias-sitemap、validate。validate检查68页（不含404）、sitemap 68 URL、CNAME、robots、title、canonical、图片alt、内部链接、静态资源、号码总数及分组数量；description过短仅警告。PR构建base并运行Chromium截图门禁，保存截图；main直接push不运行PR渲染门禁。Pages artifact按run_attempt命名，main部署。最近三次Actions成功，基线 https://github.com/alititi-jackie/openaa-number/actions/runs/48416002613 。尚未独立运行测试或确认线上当前提交。

## 18. 维护要求
README当前为空。建议补充号码字段、增删改、售出、降价、日期、指南维护、构建验收、回滚及公共组件升级。任何业务规则修改先经站长批准，保留原URL、既有卡片及购买流程。待开发建议见tasks.md。
