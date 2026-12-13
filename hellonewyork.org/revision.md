# Hello New York · 完整功能表 V1.0

建档日期：2026-12-12
正式域名：https://hellonewyork.org/
业务仓库：alititi-jackie/hellonewyork-site（main）
源码基线：6b1727cb54f42f25231984c07c885b15a56c1568
状态：源码核查及首页线上核查，非全面生产验收。

## 01. 项目定位
独立品牌的免费公益性质纽约生活信息导航，无需注册；非政府网站，不宣称税务认可非营利身份。服务纽约生活、工作、求学、新移民华人；全美通用生活需求可纳入，其他州本地政策不纳入。以解决问题并引导至OpenAA具体落地页为目标，不复制动态业务数据库。

## 02. 架构
原生HTML/CSS/JS、Python 3.12标准库静态生成、GitHub Pages。无业务数据库、登录、在线支付或Vercel依赖。index.html是模板，scripts/build.py生成dist；styles.css、article.css、script.js、topics.js内容哈希版本。资产本地WebP，资讯封面例外引用远程HTTPS图片。

## 03. 首页
独立品牌Logo、五项导航、六图轮播、实用指南六类入口、最新三条纽约资讯、初到纽约、生活指南、城市探索、实用资源、OpenAA引导及页脚。三个构建占位符SITE_HEADER、HOME_GUIDE_CATEGORIES、HOME_NEWS各须恰好一次。保留城市摄影及独立视觉风格。

## 04. 轮播
六张本地纽约照片，首图预加载及高优先级，其他lazy；5秒切换，圆点手动选择、点击非按钮区域切换，鼠标悬停及页面隐藏暂停，减少动态效果偏好关闭自动播放，自动切换跳过未成功加载图片。加载后预取其余图。现无明确常驻暂停按钮。

## 05. 导航与公共交互
site_header统一生成桌面及移动导航：实用指南、初到纽约、生活指南、城市探索、实用资源，指向首页锚点。首页IntersectionObserver滚动高亮；内页实用指南高亮。四方格含OpenAA、Go、EN、DMV、Tools、Box、Number七站，外链新窗口。分享当前页面，系统分享优先、取消不复制、剪贴板回退及toast。script.js内嵌标注0.17.0的公共动作代码，未发现固定版本自动同步脚本；保持独立品牌，不强制套核心站外壳。

## 06. 指南分类及数据
content/dmv.json 8篇、paperwork 7、community 7、visit 7、phone 6、tools 6，共41篇。字段slug、image、title、summary、keywords、resource、published、updated、sections、faq、sources、related、可选recommendation。构建按分类交错排列，而非统一按日期倒序。

## 07. 指南目录及分页
/topics/总目录、/topics/category/{category}/分类、/page/{n}/后续页，每页12篇，第一页不带page/1。分类栏全部、纽约资讯、六分类；当前项高亮。静态HTML无JS可浏览，JS渐进增强。文章地址/topics/{slug}/。

## 08. 搜索
/topics/index.json包含标题、摘要、分类、关键词、路径、图片及alt。topics.js加载成功后显示搜索框；NFKC及小写归一化，空白分词AND匹配标题、摘要、分类及关键词，不搜索完整正文或资讯。实时更新、分页、分类保留关键词、history push/replace及popstate；索引失败保留静态目录。动态更新标题及面包屑，canonical等仍为原始文档。

## 09. 指南详情
标题、摘要、最近核查日期、可选主资源卡片、封面授权、分节正文、3–5个FAQ、指定后续指南、参考资料、跨分类推荐最多4篇。正文由结构化文本转义生成；recommendation在指定唯一段落插入统一登记资源。主入口优先OpenAA具体功能，官方来源用于事实核对。外链新窗口，站内同页。

## 10. 纽约资讯
content/news.json当前19条，按日期倒序；首页最新3条，/news/及分页每页12，详情/news/{slug}/。字段日期、标题、slug、摘要、图片及alt、OpenAA原文URL，可选要点和相关指南。只提供摘要与要点，不搬全文；原文链接及封面链接跳转OpenAA。封面直接引用远程图片。维护文档要求OpenAA新文章同步，但仓库未发现自动同步任务，当前为静态数据维护。

## 11. 外部资源
首页引导驾照、移民办事、工具、租房、招聘、服务、导航、景点及品牌门店；官方入口NYC.gov、纽约州DMV、官方旅游、NY.gov。政策、资格、费用及开放时间以官方最新说明为准。不得把外部网站业务误记为本站功能。

## 12. 内容维护纪律
先核对选题与现有内容，再核对真实落地页；记录搜索问题、适用范围、分类、目标URL、用户动作。优先更新已有同题文章；保留首次发布日期，更新核查日期。新文章封面须独立、有授权、相关；WebP文件及alt登记。推荐资源由recommendation-resources.json统一登记。维护文档仍有旧NumberMobi及Go.OpenAA页首描述，待修正。

## 13. 图片及版权
photo-credits.json登记31个封面资源的作者、来源、许可及alt；首页分类图有折叠授权说明，指南按登记显示署名及缩放转换说明。首页轮播授权在页脚，早期Unsplash来源在README。资讯远程封面不进入本地登记，需核实转载许可与失效回退。不得擅自复制第三方内容。

## 14. SEO与迁移
首页WebSite JSON-LD、canonical、OG、Twitter、站点验证；内页BreadcrumbList、Article或NewsArticle、日期及封面。资讯详情当前og:type仍为website。sitemap自动生成正常URL及lastmod；4条旧地址静态meta refresh、noindex及目标canonical，不是HTTP 301。独立404含首页、指南、资讯入口且noindex。按现有数据推算73个canonical页面（首页1、指南总目录4、分类6、指南41、资讯目录2、资讯19），另4迁移页及404；未独立构建验证。

## 15. 样式与可访问性
独立响应式styles.css及article.css；桌面导航、手机导航、分类吸顶、跳正文、图片alt、当前项及搜索状态提示。维护文档要求样式追加末尾，存在累积覆盖风险，清理必须保留视觉。首页manifest及独立图标；未发现service worker，不承诺离线PWA。

## 16. 构建验证
build.py检查指南slug、标题、摘要、图片唯一、分类、图片存在、日期顺序、至少3节、FAQ 3–5、来源关键词、相关链接、推荐资源及HTTPS引用；资讯检查日期、slug、OpenAA原文和HTTPS图片。check.py核对sitemap集合、迁移映射、标题/摘要/H1唯一、canonical、OG URL、指南结构化数据、重复ID、alt、内部路径及锚点。外部链接被跳过；404非index.html未进入该遍历。CI运行build/check/node --check topics.js，未包含script.js语法检查或浏览器回归。

## 17. 部署与维护
.github/workflows/static.yml：PR/main及手动触发，Python3.12，构建校验，main上传dist并部署Pages。最近三次Actions成功，基线 https://github.com/alititi-jackie/hellonewyork-site/actions/runs/48659735007 。正式首页已读取确认主要栏目及七站菜单；未独立执行构建、逐页外链或手机浏览器验收。README及docs/guide-content-maintenance.md为业务维护依据。更新须从最新HEAD合并，禁止旧文件覆盖生成模板。

## 18. 安全与边界
公开内容及外链导航，不记录用户账户或私密数据。外链、图片、政策与资讯须核对来源；不把公益性质等同注册非营利组织。所有优化先看待开发任务，未经站长确认不改业务代码、品牌、页面URL及发布规则。

<div style="color:red">2026-12-12：初次建档V1.0，核查源码及正式首页，新增9项待讨论建议；未修改业务代码。</div>
