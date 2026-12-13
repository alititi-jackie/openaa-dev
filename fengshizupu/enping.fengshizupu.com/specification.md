# 恩平冯氏族谱 · 完整功能表 V1.0

日期：2026-12-12
域名：https://enping.fengshizupu.com/
仓库：alititi-jackie/enpingfengshi-site（main）
源码基线：6f2f81752abe4930119d9af3ef6d575a7f1188b3
性质：主要源码核查版；线上网页读取失败，未独立构建验收。

## 01. 定位与架构
1995年重修版原书及各村增修资料查阅。Python静态生成site/，原生JS，GitHub Pages，无业务数据库及登录。主站负责全国入口。

## 02. 原书目录
data/toc.json按原书转录，README记录634条目录、247支系、163村庄。首页、toc.html、branch/{id}.html、villages.html提供原书目录、支系及村庄索引，跳转原书对应扫描图。另有buy.html购买联系、about及404。

## 03. 页码口径
data/book-pagination.json定义连续扫描区段及特殊页，book_pagination.py校验连续范围、总数及数字映射冲突。1301张扫描图不等于印刷页数。reader.html?p=永久表示扫描序号。两组目录均印1–13，数字搜索及跳页优先后组。1299张为目录标1269的繁简对照表，1300续页，1301封底。无印刷页码按区段名称及序号显示。

## 04. 原书渲染
Release PDF为固定源，render_book.py校验SHA256，Poppler 200dpi按40页批次转PNG，再加站点标识、WebP quality80，删除临时PNG。原始PDF不覆盖，派生图不入Git。输出p0001.webp至p1301.webp。

## 05. 原书阅读
original-reader.js读取页码映射、支系范围及p参数，显示原书标签、扫描序号及所属支系链接。默认连看，localStorage readerMode记忆单页/连看。前后页、键盘方向键、跳页、放大弹窗。跳页按原书数字映射而非扫描序号。URL replaceState保持当前扫描位置。

## 06. 连看性能
原书连看初始当前页前后各7张，距离边缘3张时追加或前插，超出窗口阈值裁剪，恢复滚动锚点；图片懒加载。原书动态HTML含标签及支系文本，需保持转义及安全数据约束。

## 07. 村庄更新资料
data/village-editions.json登记villageId、村庄、镇、别名、bookVillage、房支、year、archiveId、来源及PDF文件。当前一册小湴村凝斋房2026版。/editions/按村庄及年份分组，村庄页可显示profile及原书村庄链接。新版本新增条目，旧地址保留。

## 08. 新版档案结构
/editions/{villageId}/{year}/{archiveId}/，当前正式路径 /editions/v000100/2026/a000100/。data含archives、archive_pages、persons、relationships、person_sources及可选changes。media含原谱、图式谱页、封面凡例、全名索引、PDF。构建校验档案路径唯一、谱页ID唯一及原谱SHA256；复制media到发布目录。

## 09. 新版档案首页
档案来源、权利说明、村庄资料、查姓名、整版阅读、PDF下载、姓名及谱页搜索、图式谱页卡片、原谱档案。谱页按sequence排序，独立pages/{pageId}/展示图式图、原印页码、前后张、本页人物及单页PDF。

## 10. 人物资料
persons/{personId}/仅发布有当前档案谱页出处的人物；显示原名、世次、编号、备注、原谱依据及转录、祖先与后代。person_sources关联人物及谱页。缺失被引用人物时报错；未被引用人物不发布。不得擅改原名、编号或关系。

## 11. 世系关系
仅使用当前已发布人物间parent_child关系，分别建立父母及子女邻接表；递归details展示祖先和后代，路径seen防无限循环，重复相邻关系去重。未见独立全图循环、悬空关系或重复人物ID校验；不能把防递归视为数据正确性证明。

## 12. 新版整版阅读
read/按封面、凡例、图式谱页、全名索引顺序展示，支持整版PDF下载、单页/连看、前后页、跳页、放大。默认连看，p为新版整版页序，与原书扫描序号不同。图片懒加载，全部figure在DOM中，滚动逐页判断当前位置。

## 13. 原谱及修改记录
originals/保留原谱照片，若changes.json存在则显示按日期更正记录，说明更正仅针对网站人物及重排谱页，原谱保留原貌。新版本、历史编号及出处须持续保留。

## 14. 搜索索引
首页assets/search-index.json含original、editions、people、numeric、scopedPages；每册person-index.json及page-index.json。按需fetch并缓存Promise，HTTP失败清缓存，revision防止旧请求覆盖新结果。首页支持GET q。

## 15. 搜索交互
首页及目录支持村庄、房支、目录、数字页码、卷首及前后组目录、指定新版页码。首页纯数字按原书页码；p1与p000001按人物编号匹配。首页每组先12条，可显示其余；独立姓名页纯数字按人物编号，档案混合搜索纯数字可同时显示谱页及人物。普通结果最多50条，独立姓名页支持列出全部。首页多索引Promise.all，单册失败可能影响全部人物搜索。

## 16. 公共组件
主站固定版本6c5a7fc3eb03e034c0675c55fbfdcfe31f571c51，清单四文件：genealogy-theme.css、site.js、reader-controls.js、family_ui.py。构建校验SHA256，主题内容版本号；不在本站直接改公共文件。阅读控制共用，业务页码逻辑独立。

## 17. SEO及隐私
生成title、description、canonical、OG、robots、Sitemap；原书reader、新版人物、姓名搜索、整版阅读及原谱档案noindex。noindex不等于访问控制，人物索引及media公开，发布前需审查在世人员隐私和授权；主站索引同步更正。

## 18. 构建校验
check_site.py验证1301张WebP文件名及RIFF/WEBP头、内部根路径链接、锚点、搜索索引链接、扫描p范围、Sitemap唯一及canonical/noindex一致。--without-scans用于本地轻量检查。当前不完整解码图像或逐张比对源页，未校验全部人物关系约束。

## 19. 部署
GitHub Actions main push、PR、手动；ubuntu24.04，公共哈希、生成、读取Release源哈希及URL、按源SHA及渲染脚本哈希缓存分页图，缓存无效才下载渲染。Playwright1.58.2 Chromium桌面及手机测试，上传Pages，main非PR部署。最近三次成功，最新 https://github.com/alititi-jackie/enpingfengshi-site/actions/runs/48120761150 。未独立执行测试。

## 20. 维护边界
原谱、页码、人物ID、关系及永久链接不可擅改。新增版本须保留历史资料及来源，审核后生成；公共组件从主站同步。待开发建议需确认后实施。
