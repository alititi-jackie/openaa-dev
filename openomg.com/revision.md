# OpenOMG · 惊奇世界 完整功能表 V1.0

建档日期：2026-12-12
正式域名：https://openomg.com/
业务仓库：alititi-jackie/openomg-site（main）
源码基线：52368221489ecda579be05bcd760503ff518ef3b
性质：源码核查版；网页检索返回旧栏目，尚未独立浏览器确认线上版本。

## 01. 定位
独立中文全球精彩内容发现与知识分享平台，标语 Open the World. Say OMG! 打开世界，发现惊奇。以真实奇闻、自然、科技、工程、创新、文化、知识和官方视频为核心。无账号、业务数据库、付费内容或自建视频流。

## 02. 架构
Astro ^5.1.0、TypeScript、Markdown内容集合、Pagefind ^1.2.0、RSS及Sitemap集成。npm run build执行astro build及pagefind --site dist。GitHub Pages部署dist，Node22、npm ci。public/CNAME存在时正式域名根路径，否则GitHub项目预览路径。u()统一BASE_URL路径。

## 03. 内容模型
src/content/articles 40个Markdown、facts 15个、records 3个，videos.json 20条published记录，共78条源内容；文章等文件数量不等于公开数量。三集合使用Astro glob loader及Zod。状态draft/pending/published/archived，当前默认published。公开页面及统一catalog仅取published。

## 04. 文章分类
七类永久键：trending热门发现、amazing奇闻惊奇、nature自然奇观、technology科学科技、engineering超级工程、innovations创意发现、culture世界文化。src/data/site.ts统一栏目名称、介绍及导航；视频独立入口。源码与网页检索旧栏目不一致，待生产核验。

## 05. 首页
按publishedAt倒序取文章；hero数字排序指定主推及两侧卡，无标记回退featured及最新；全局used集合排除重复文章。今日惊奇从featured或全部池按UTC日序号选择未用文章，回退其他文章；构建时计算，不随浏览器日期自动更新。各分类最多4条，首类lead、第三类rank、其余grid；视频最新4条、知识3条、纪录3条、随机发现入口。heroMain在无公开文章时可能为空。todayOmg字段存在但当前首页选择逻辑未使用。

## 06. 分类页
/[category]/静态生成七类，按发布时间倒序，trending初始featured优先；支持最新/最早切换，初始12条，加载更多，空栏目提示。无服务器分页。

## 07. 文章详情
/articles/{slug}/，字段title、originalTitle、description、category、tags、coverImage、coverAlt、imageCredit、imageLicense、author、sourceName/Url、references、keyPoints、publishedAt、updatedAt、verifiedDate、featured、hero、todayOmg、status。正文Markdown渲染，H2/H3目录，按每400非空白字符估算阅读分钟，上一篇下一篇、同类推荐最多4条不足补其他分类，来源及参考资料、图片署名、收藏分享、图片灯箱。微博、Facebook、X及复制链接供微信分享。

## 08. 趣味知识
/facts/及/facts/{slug}/，title、summary、category、tags、可选封面及alt、sourceName/Url、publishedAt、status。首页换一批随机取3条，当前随机排序并通过innerHTML渲染，未保证不重复或均匀抽样。

## 09. 世界之最
/records/及/records/{slug}/，title、description、recordValue、holder、category、tags、封面、alt、署名许可、verifiedDate、sourceName/Url、references、publishedAt、status。应保留核查日期并复核纪录是否更新，不把旧纪录当永久事实。

## 10. 视频
/videos/及/videos/watch/{stableId}/，JSON含id、stableId、platform、videoId、标题原题、简介、来源频道、原片URL、缩略图、分类标签、duration、publishedAt、addedAt、aspectRatio、isShort、embeddable、featured、relatedArticles、status、lastCheckedAt。20条源记录均published；示例channelId为空。详情点击后加载youtube-nocookie官方iframe，autoplay=1，提供来源及相关视频/文章；未独立验证每条播放。不得下载转载或绕过限制。

## 11. 随机发现
/discover/，getCatalog统一文章、视频、知识、纪录的type/id/title/href/cover/kind/desc/cat/key。主题可按分类及内容类型选择；优先未看且本轮未展示，候选耗尽重置本轮并回退；每日惊喜与首页使用相同构建日期及排重算法。无候选提示。页面noindex。

## 12. 收藏及浏览记录
/favorites/本机收藏，localStorage openomg-favorites-v1保存类型、ID、标题、路径、封面等快照，分类筛选及清空；无云同步。openomg-viewed-v1记录详情打开，去重保留40条，供随机发现使用；不是视频实播证据。收藏写入未捕获存储异常，读取未验证数组形状；收藏快照可能过时。

## 13. 搜索
/search/使用Pagefind静态索引及UI，支持中文，读取q参数，搜索文章、视频、知识、纪录；无数据库查询。搜索页noindex。实际索引范围及草稿排除须通过产物核验。

## 14. 标签及RSS
/tags/及/tags/{tag}/聚合四类公开内容。标签仅一条或更少视为薄页，noindex并排除Sitemap。rss.xml聚合四类公开内容按发布日期排序。Astro配置另用正则解析Markdown frontmatter计算标签数及lastmod，存在与实际集合解析不一致风险。

## 15. 公共交互及品牌
Header/Footer/Base统一外壳，独立OpenOMG Logo及OMG标识；七站四方格硬编码，public/openaa-ui/actions.js及toast.js本地副本。站内分享调用OpenAAUI；顶部3px加载进度5秒到70%、10秒复位、bfcache复位及减少动效；返回顶部超过700显示。图片灯箱点击、关闭及Escape，未完整键盘焦点管理。保留独立品牌与布局，不强制套核心站外壳。

## 16. 图片及版权
文章与纪录要求封面、alt、署名及许可。scripts/fetch_covers.py从Wikimedia Commons检索开放许可图片并转WebP，cover-report.json记录结果；首页及卡片使用640衍生图及原图srcset。自动检索不等于授权确认，需核对原图、作者、许可、修改说明及缩略图来源。不得擅自搬运第三方内容。

## 17. 编辑审核
README要求来源及图片授权，候选进入candidates/或pending，人工审核后published。candidates README描述流程，reports README为空；未发现自动采集/定时验播工作流。事实、纪录及新闻时间敏感性须人工复核。当前集合默认published与人工审核原则存在冲突。

## 18. SEO
SEO组件生成title、description、canonical、robots、OG、Twitter、发布时间及修改时间；Base生成WebSite/SearchAction；文章Article及BreadcrumbList，视频VideoObject及官方embedUrl。RSS、Sitemap；搜索/收藏/随机发现/404及薄标签排除。lastmod由文章/知识/纪录日期映射，视频未纳入该映射，项目预览base路径也需核对。独立404、about、privacy、more。

## 19. 安全与隐私
无账号及服务器收藏，第三方播放器点击加载。收藏及冷知识使用innerHTML，JSON脚本使用set:html序列化；当前数据来自受控仓库，不代表已证实攻击，但新增内容及本机存储须做转义、类型及URL校验。隐私政策需与第三方资源实际请求一致。未见service worker，不承诺离线PWA。

## 20. 校验及部署
scripts/validate_content.py检查部分必填字段、分类、重复视频ID/stableId及缩略图，Markdown使用正则，封面存在检查仅覆盖特定引号格式。CI仅push main及手动触发，npm ci/build/upload/deploy，未调用内容校验或astro check，无PR门禁及浏览器回归。最近三次Actions成功，最新基线 https://github.com/alititi-jackie/openomg-site/actions/runs/48467515194 。未独立构建、验播、逐页或移动端验收。

## 21. 维护边界
保留独立品牌、永久slug、来源署名及现有页面功能。内容发布须人工审核，未经站长批准不增加自动发布、数据库或改动业务规则。待开发建议见tasks.md。

<div style="color:red">2026-12-12：初次建档V1.0，核查源码，新增11项待讨论建议；未修改业务代码。</div>
