# 冯氏族谱主站 · 完整功能表 V1.0

日期：2026-12-12
域名：https://fengshizupu.com/
仓库：alititi-jackie/fengshizupu-site（main）
源码基线：d8e7ae7ffd5156520306908194462411d5ee9c78
性质：主要源码核查版，未独立执行构建及线上验收。

## 01. 定位
全国冯氏族谱入口、宗亲资讯及寻根指南。主站不承担恩平新版人物资料编辑或收藏站原书托管。独立品牌，无业务数据库。

## 02. 架构
Next.js 16.4.6、React 19.2.4、TypeScript 5.9、Python辅助生成，GitHub Pages静态导出。Node24、Python3.12。npm ci、assets、build（含链接检查）、typecheck。

## 03. 首页
标语寻根有据，世系有源；统一搜索；最新两条资讯；恩平全书入口；全国族谱目录；宗亲网站链接；1995年卷首影印入口。

## 04. 导航
首页、资讯、族谱、关于四栏，当前路径高亮及分享。SiteLink按站内、族谱子域和外部链接区分打开方式，外部新窗口，族谱子域默认当前窗口。独立页面布局。

## 05. 地区配置
lib/places.ts 的 genealogySites 当前登记恩平，slug、place、title、url、description及GET搜索参数q。genealogyCollections登记小湴新版及25部收藏谱。地区文章与地区配置关联；新增地区需核对搜索地址。

## 06. 族谱目录
/archives/、/archives/zp2/、/archives/zp3/。总页数取collection.page最大值，首尾分页，第一页另显示地区站。主站登记25部收藏谱（zp1九部、zp2十三部、zp3三部），另有小湴新版卡片。书目名称、描述、链接由主站独立维护，非自动读取子站。

## 07. 资讯
/news/、/news/{category}/、/news/{category}/{slug}/。lib/feng-news.ts及lib/news.ts登记，general为通用文章；地区文章有统一搜索，资讯总页、地区列表、通用文章无搜索框。legacyNews维护旧资讯地址，Sitemap仅列正式地址。

## 08. 统一搜索入口
首页及地区文章通过RegionalSearch调用SearchForm，GET /search/?q=，旧site参数保留但不再按地区分开搜。搜索页客户端读取q并加载/search-index.json；无查询显示示例，加载中及失败有提示。

## 09. 搜索索引
public/search-index.json当前2178条：恩平984、新版及人物1134、收藏25、资讯35；numeric含1269个页码键。条目g/t/d/u/s/ts，分组、numeric、scoped、t2s。索引快照数量不代表实时子站数量。搜索不包含收藏谱全文OCR。

## 10. 搜索匹配
查询逐字符繁转简并小写，空白分词全部匹配，标题命中数优先、首词位置次之、原顺序兜底；每组最多显示40条，提示缩小范围。纯数字匹配恩平原书页码；卷首、目录（前组）、目录（后组）加数字支持分卷页码，括号转换为全角；当前分卷正则不接受中间空格。空白查询可能命中全部。索引fetch未检查HTTP状态或数据结构。

## 11. 索引生成
scripts/build-search-index.py汇总恩平线上原书及新版索引、people数组第一份人物索引、三个收藏仓库main的books.json、主站线上Sitemap及文章OG。人物检索去除重复版本前缀，避免村名匹配所有人。OpenCC繁简转换及TSCharacters字符表；缺依赖时退化原文。60秒请求超时，输出静态JSON。当前CI未调用npm run search-index，索引更新依赖独立操作；线上旧内容与浮动main混合来源存在版本不一致风险。

## 12. 卷首影印
/enping-fengshi-juanshou/展示17页，原书顺序连续阅读，首图立即加载，其余懒加载；点击图片打开React ReadingImageDialog，支持放大切换，显示页数及恩平全书入口。scripts/build-juanshou.py构建页图。原始PDF及扫描顺序不得改动。

## 13. 恩平站边界
恩平站负责1995原书、村庄增修、新版姓名及人物编号搜索、世系及PDF。主站保留小湴凝斋房2026正式入口 /editions/v000100/2026/a000100/，不重复维护原谱及人物业务数据。

## 14. 关于及投稿
/about/说明用途及更正方式，/contribute/独立投稿说明页面。CopyEmailButton等组件提供联系辅助；本次未逐项核验投稿交互，不记录私人联系方式。

## 15. 公共主题
public/assets/genealogy-theme.css为五站公共源；正文系统字体，标题宋体风格，桌面/手机正文18/16px，普通标题42/30px，二级标题27/22px（维护文档口径）。主站React使用同一CSS，独有布局留本地。禁止复制整套主页CSS或运行时跨域加载浮动版本。

## 16. 公共阅读控制
reader-controls.js读取p参数并验证整数范围，replaceState更新页码，绑定前后页、单页/连看、跳页展开、Enter确认、Escape关闭及焦点恢复；输入控件、弹窗及修饰键时不拦截方向键。模式更新scrollmode及aria-pressed。实际印刷页码映射由子站实现。

## 17. 公共生成模板
shared/python/family_ui.py提供asset_version（SHA256前12位）、image_dialog、reader_toolbar、浮动返回及顶部按钮、分享脚本。顶部按钮超过900px显示，返回history.back，分享优先系统分享否则剪贴板；失败静默。site.js负责图片对话框绑定。shared/python/collection_site.py为收藏站共用生成器；详细生成及数据规则在zp1后续完整核查，当前不宣称已逐行审计。

## 18. 同步及校验
scripts/sync-family.py接收本地主站及多个目标目录，复制主题、site.js、reader-controls.js、family_ui.py；有data/site.json的目标另复制collection_site.py及collection-browser.cjs至tests/browser.cjs。记录主站HEAD及每文件SHA256到data/family-ui.json，复制check_family.py。子站构建校验本地文件与清单哈希，不自动拉取最新版。当前未拒绝dirty source，校验器仅遍历清单已有项，未校验必需文件集合或上游提交内容。维护文档仍称四站并遗漏zp3。

## 19. SEO及永久地址
app/sitemap.ts静态输出首页、三页目录、关于、投稿、卷首、资讯总页、分类及正式文章；搜索和旧资讯地址不列入。app/robots.ts、metadata.ts及not-found.tsx存在。保留旧资讯兼容及原谱链接；新增zp4时需核对实际路由与Sitemap，不仅修改page值。

## 20. 构建部署
.github/workflows/static.yml支持main push、PR及手动。npm ci、Python依赖、assets、build、typecheck、Playwright Chromium，启动本地out验证浏览器，上传截图及Pages产物；main非PR部署。最近三次成功，基线运行 https://github.com/alititi-jackie/fengshizupu-site/actions/runs/44217960798 。未独立运行或线上验收。

## 21. 数据及隐私边界
保护原谱、印刷页码、人物编号及世系，新增公开人物资料须审查授权与隐私。主站搜索索引公开可下载，删除展示不等于移除索引；更正及撤回需跨站同步。档案不复制人物详情。

## 22. 维护原则
五站独立部署，公共源集中维护，新增收藏站沿用生成器。未批准建议仅列tasks.md，不修改业务代码。收藏生成器及恩平细节将在各站独立核查后补充交叉引用。


---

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


---

# 族谱收藏第一站 · 完整功能表 V1.0

日期：2026-12-12
域名：https://zp1.fengshizupu.com/
仓库：alititi-jackie/fengshizupu-zp1（main）
源码基线：9383097a109cdbe44725456b91b15bc1a38c8866
性质：主要源码核查，未独立运行构建或线上验收。

## 01. 定位
各地图书馆藏冯氏族谱影印收藏，按册在线阅读及下载。README规定仅收公有领域馆藏，实际授权须逐部核实。无登录、数据库、人物世系编辑或全文OCR。

## 02. 架构
Python3.12静态生成、原生JS、PyMuPDF及Pillow渲染、GitHub Pages。源PDF及下载版在本站Release b-20261116，不入Git；生成site/。

## 03. 书目规模
data/books.json 当前9部、45个册/卷文件、11289扫描页，下载版标注大小合计1419 MB（不等于Pages产物大小）。实际PDF与发布图片未逐册验证。

## 04. 配置及公共生成器
data/site.json配置domain、downloads、pagination。scripts/generate.py调用collection_site.py，公共生成器由主站同步，输出首页、book/{slug}.html、read/{slug}-{id}.html、assets、图标、CNAME、robots及Sitemap。重新生成时暂存并恢复site/img，可能保留旧图。当前分页1/2，下一站zp2，与现有三站不一致。

## 05. 首页
统一品牌、标语、本站书目搜索、书目及页数统计、上下分页、书卡、恩平全书入口。书卡显示名称、年代、地区、册数、页数及阅读入口。仅筛选本站书目，关键词来自title及keywords，不搜索原谱全文。

## 06. 书目字段
slug、title、province、place、era、editors、source、keywords、intro、volumes；可选article及article_title。每册id、name、pages、url、dl_mb。url为原始来源记录，构建从Release取文件。书目slug及册ID为永久链接，不擅改。

## 07. 书籍详情
显示年代、纂辑者、藏本来源、全书册数及页数、简介、可选主站介绍文章、各册阅读入口。当前部分书目年代描述存在内部差异（代州谱era为1933，intro为1934），须核对原谱，不自行修正。

## 08. 阅读页面
/read/{slug}-{id}.html，数据含title、base、pages、numeric、start。p参数为该册扫描序号，不保证等于原印页码。图路径/img/{slug}/{id}/pNNNN.webp。返回目录、前后页、跳页、单页/连看、放大、下载行位于阅读栏下。

## 09. 连看机制
volume-reader.js沿用恩平阅读逻辑，默认连看，localStorage readerMode记忆模式；初始前后各7页，距边缘3页追加或前插，超阈值裁剪并恢复滚动锚点；懒加载、replaceState更新p。公共reader-controls.js处理键盘、跳页及模式，图片dialog由site.js绑定。动态HTML包含书名，需安全转义。

## 10. 原谱渲染
render_pages.py读取本地{slug}-{id}.pdf，优先抽取每页首个内嵌图，无图则150dpi渲染；加站点页眉后WebP quality80。页眉左上，按局部亮度选择深红或米白，字体Noto Serif CJK等。保留原始馆藏水印的设计意图；首图抽取可能遗漏其他图层、旋转或页面内容，需验证。PDF页数不符仅WARN，仍继续生成。

## 11. 下载PDF
make_download_pdfs.py独立生成-dl.pdf，复用stamp；优先最大内嵌图，无图或抽取失败则200dpi渲染，JPEG88按原页尺寸重新组装，原PDF不修改。下载版不在CI自动生成，人工上传Release，dl_mb非空才显示下载链接。标注大小由维护者记录。

## 12. 容量与扩容
README约900MB为本站Pages规划上限，不是下载PDF总大小。render_pages.py输出WebP总页数及MiB，未见强制容量门槛。扩容新增仓库及子域名，沿用公共代码；主站书目、搜索索引及各站分页须同步。

## 13. 公共UI
固定主站版本79ee0b449644ee80586eed748c4a63076c6ed86a，data/family-ui.json记录主题、site.js、reader-controls.js、family_ui.py、collection_site.py及browser.cjs六文件哈希。构建check_family.py校验。四项主导航链接主站，首页品牌返回本站；共享样式按内容哈希版本。volume-reader.js、render_pages.py及下载脚本不在该清单中，后续需核对三站是否一致。

## 14. SEO
title、description、OG、Twitter及分享图；Sitemap包含首页、9书页、45阅读页，共55条；robots允许抓取。生成器未见canonical及独立404。部分文本直接插入HTML属性及JSON script，需统一转义和路径校验。

## 15. 自动构建
main push、PR、手动；ubuntu24.04，非PR安装渲染依赖并从固定Release下载全部PDF（每册600秒超时），公共哈希校验、生成、全量渲染、Node24及Playwright1.58.2测试、截图、Pages产物，main非PR部署。下载地址在workflow硬编码，与site.json重复；未见源PDF哈希校验及增量缓存。concurrency包含sha，不能保证不同提交串行部署。

## 16. 浏览器验收
320/390/1440px，首页宽度及字号、无结果筛选、首书首册、单页图解码、前后页、跳页、放大、连看、下载链接存在及JS错误。PR复用线上图片，不能证明新书图完整；未逐册验证PDF下载及所有页图。

## 17. 发布流程
核实馆藏及授权、册数页数，上传原PDF和下载版、更新books.json、构建部署、核对主站入口及Sitemap。最新三次Actions成功，最新 https://github.com/alititi-jackie/fengshizupu-zp1/actions/runs/48120665522 。未独立构建或测量产物容量。

## 18. 维护边界
三个收藏站共享生成器及阅读规范，业务差异优先配置化。保护原PDF、扫描顺序、馆藏署名及永久URL。未经确认不实施优化；后续对照zp2/zp3实际文件及哈希补充差异。


---

# 族谱收藏第二站 · 完整功能表 V1.0

日期：2026-12-12
域名：https://zp2.fengshizupu.com/
仓库：alititi-jackie/fengshizupu-zp2（main）
源码基线：6914b9cbe342d63503218a1bf402ea6c43d166c6
性质：主要源码核查，未独立运行构建或线上验收。

## 01. 定位
各地图书馆藏冯氏族谱影印收藏，按册在线阅读及下载。README规定仅收公有领域馆藏，实际授权须逐部核实。无登录、数据库、人物世系编辑或全文OCR。

## 02. 架构
Python3.12静态生成、原生JS、PyMuPDF及Pillow渲染、GitHub Pages。源PDF及下载版在本站Release b-20261116，不入Git；生成site/。

## 03. 书目规模
data/books.json 当前13部、27个册/卷文件、6601扫描页，下载版标注大小合计1170.7 MB（不等于Pages产物大小）。实际PDF与发布图片未逐册验证。

## 04. 配置及公共生成器
data/site.json配置domain、downloads、pagination。scripts/generate.py调用collection_site.py，公共生成器由主站同步，输出首页、book/{slug}.html、read/{slug}-{id}.html、assets、图标、CNAME、robots及Sitemap。重新生成时暂存并恢复site/img，可能保留旧图。当前分页2/3，上一站zp1、下一站zp3，配置正确。

## 05. 首页
统一品牌、标语、本站书目搜索、书目及页数统计、上下分页、书卡、恩平全书入口。书卡显示名称、年代、地区、册数、页数及阅读入口。仅筛选本站书目，关键词来自title及keywords，不搜索原谱全文。

## 06. 书目字段
slug、title、province、place、era、editors、source、keywords、intro、volumes；可选article及article_title。每册id、name、pages、url、dl_mb。url为原始来源记录，构建从Release取文件。书目slug及册ID为永久链接，不擅改。

## 07. 书籍详情
显示年代、纂辑者、藏本来源、全书册数及页数、简介、可选主站介绍文章、各册阅读入口。书目年代及来源须逐部对照原谱及馆藏记录，不自行修正。

## 08. 阅读页面
/read/{slug}-{id}.html，数据含title、base、pages、numeric、start。p参数为该册扫描序号，不保证等于原印页码。图路径/img/{slug}/{id}/pNNNN.webp。返回目录、前后页、跳页、单页/连看、放大、下载行位于阅读栏下。

## 09. 连看机制
volume-reader.js沿用恩平阅读逻辑，默认连看，localStorage readerMode记忆模式；初始前后各7页，距边缘3页追加或前插，超阈值裁剪并恢复滚动锚点；懒加载、replaceState更新p。公共reader-controls.js处理键盘、跳页及模式，图片dialog由site.js绑定。动态HTML包含书名，需安全转义。

## 10. 原谱渲染
render_pages.py读取本地{slug}-{id}.pdf，优先抽取每页首个内嵌图，无图则150dpi渲染；加站点页眉后WebP quality80。页眉左上，按局部亮度选择深红或米白，字体Noto Serif CJK等。保留原始馆藏水印的设计意图；首图抽取可能遗漏其他图层、旋转或页面内容，需验证。PDF页数不符仅WARN，仍继续生成。

## 11. 下载PDF
make_download_pdfs.py独立生成-dl.pdf，复用stamp；优先最大内嵌图，无图或抽取失败则200dpi渲染，JPEG88按原页尺寸重新组装，原PDF不修改。下载版不在CI自动生成，人工上传Release，dl_mb非空才显示下载链接。标注大小由维护者记录。

## 12. 容量与扩容
README约900MB为本站Pages规划上限，不是下载PDF总大小。render_pages.py输出WebP总页数及MiB，未见强制容量门槛。扩容新增仓库及子域名，沿用公共代码；主站书目、搜索索引及各站分页须同步。

## 13. 公共UI
固定主站版本79ee0b449644ee80586eed748c4a63076c6ed86a，data/family-ui.json记录主题、site.js、reader-controls.js、family_ui.py、collection_site.py及browser.cjs六文件哈希。构建check_family.py校验。四项主导航链接主站，首页品牌返回本站；共享样式按内容哈希版本。volume-reader.js、render_pages.py及下载脚本不在该清单中，已通过Git blob SHA核实与zp1完全一致，zp3待核查。

## 14. SEO
title、description、OG、Twitter及分享图；Sitemap包含首页、13书页、27阅读页，共41条；robots允许抓取。生成器未见canonical及独立404。部分文本直接插入HTML属性及JSON script，需统一转义和路径校验。

## 15. 自动构建
main push、PR、手动；ubuntu24.04，非PR安装渲染依赖并从固定Release下载全部PDF（每册600秒超时），公共哈希校验、生成、全量渲染、Node24及Playwright1.58.2测试、截图、Pages产物（第二站测试额外启用DEBUG=pw:api及120秒timeout），main非PR部署。下载地址在workflow硬编码，与site.json重复；未见源PDF哈希校验及增量缓存。concurrency包含sha，不能保证不同提交串行部署。

## 16. 浏览器验收
320/390/1440px，首页宽度及字号、无结果筛选、首书首册、单页图解码、前后页、跳页、放大、连看、下载链接存在及JS错误。PR复用线上图片，不能证明新书图完整；未逐册验证PDF下载及所有页图。

## 17. 发布流程
核实馆藏及授权、册数页数，上传原PDF和下载版、更新books.json、构建部署、核对主站入口及Sitemap。最新三次Actions成功，最新 https://github.com/alititi-jackie/fengshizupu-zp2/actions/runs/48120690668 。未独立构建或测量产物容量。

## 18. 维护边界
三个收藏站共享生成器及阅读规范，业务差异优先配置化。保护原PDF、扫描顺序、馆藏署名及永久URL。未经确认不实施优化；已对照zp1全部21个文件，17个完全一致，仅README、books.json、site.json及workflow不同。公共优化统一引用zp1的ZP1-001至009，不重复立项。第二站README仍写装满后开zp2，应按实际扩容规则修订。

## 19. 本站书目
浙江鄞县浣溪、后仓浣锦、诸暨燕山、安徽祁门中井河东、湖南湘潭石潭、裕家湾、花溪上党、浙江义乌孝、慈谿、江苏宜兴祝堂、湖南湘乡山田、岳阳、江西遂川，共13部。具体册数及来源以books.json为准。


---

# 族谱收藏第三站 · 完整功能表 V1.0

日期：2026-12-12
域名：https://zp3.fengshizupu.com/
仓库：alititi-jackie/fengshizupu-zp3（main）
源码基线：e8d96761dfa3a939c341eb7f3cbccca537c907ad
性质：主要源码核查，未独立运行构建或线上验收。

## 01. 定位
各地图书馆藏冯氏族谱影印收藏，按册在线阅读及下载。README规定仅收公有领域馆藏，实际授权须逐部核实。无登录、数据库、人物世系编辑或全文OCR。

## 02. 架构
Python3.12静态生成、原生JS、PyMuPDF及Pillow渲染、GitHub Pages。实际工作流从books.json的url下载源PDF，下载版自动上传本站Release b-20261117；源PDF是否另有固定Release备份未核实。生成site/。

## 03. 书目规模
data/books.json 当前3部、7个册/卷文件、9209扫描页，下载版标注大小合计960.7 MB（不等于Pages产物大小）。实际PDF与发布图片未逐册验证。

## 04. 配置及公共生成器
data/site.json配置domain、downloads、pagination。scripts/generate.py调用collection_site.py，公共生成器由主站同步，输出首页、book/{slug}.html、read/{slug}-{id}.html、assets、图标、CNAME、robots及Sitemap。重新生成时暂存并恢复site/img，可能保留旧图。当前分页3/3，上一站zp2，无下一站，配置正确。

## 05. 首页
统一品牌、标语、本站书目搜索、书目及页数统计、上下分页、书卡、恩平全书入口。书卡显示名称、年代、地区、册数、页数及阅读入口。仅筛选本站书目，关键词来自title及keywords，不搜索原谱全文。

## 06. 书目字段
slug、title、province、place、era、editors、source、keywords、intro、volumes；可选article及article_title。每册id、name、pages、url、dl_mb。url既是来源记录，也是当前构建实际下载地址，与README不同。书目slug及册ID为永久链接，不擅改。

## 07. 书籍详情
显示年代、纂辑者、藏本来源、全书册数及页数、简介、可选主站介绍文章、各册阅读入口。书目年代及来源须逐部核实。

## 08. 阅读页面
/read/{slug}-{id}.html，数据含title、base、pages、numeric、start。p参数为该册扫描序号，不保证等于原印页码。图路径/img/{slug}/{id}/pNNNN.webp。返回目录、前后页、跳页、单页/连看、放大、下载行位于阅读栏下。

## 09. 连看机制
volume-reader.js沿用恩平阅读逻辑，默认连看，localStorage readerMode记忆模式；初始前后各7页，距边缘3页追加或前插，超阈值裁剪并恢复滚动锚点；懒加载、replaceState更新p。公共reader-controls.js处理键盘、跳页及模式，图片dialog由site.js绑定。动态HTML包含书名，需安全转义。

## 10. 原谱渲染
render_pages.py读取本地{slug}-{id}.pdf，优先抽取每页首个内嵌图，无图则150dpi渲染；加站点页眉后WebP quality80。页眉左上，按局部亮度选择深红或米白，字体Noto Serif CJK等。保留原始馆藏水印的设计意图；首图抽取可能遗漏其他图层、旋转或页面内容，需验证。PDF页数不符仅WARN，仍继续生成。

## 11. 下载PDF
make_download_pdfs.py独立生成-dl.pdf，复用stamp；优先最大内嵌图，无图或抽取失败则200dpi渲染，JPEG88按原页尺寸重新组装，原PDF不修改。非PR构建自动生成下载版，使用gh release upload --clobber覆盖同名资产，发生在浏览器验收之前。dl_mb非空才显示下载链接；标注大小未见自动回写。

## 12. 容量与扩容
README约900MB为本站Pages规划上限，不是下载PDF总大小。render_pages.py输出WebP总页数及MiB，未见强制容量门槛。扩容新增仓库及子域名，沿用公共代码；主站书目、搜索索引及各站分页须同步。

## 13. 公共UI
固定主站版本79ee0b449644ee80586eed748c4a63076c6ed86a，data/family-ui.json记录主题、site.js、reader-controls.js、family_ui.py、collection_site.py及browser.cjs六文件哈希。构建check_family.py校验。四项主导航链接主站，首页品牌返回本站；共享样式按内容哈希版本。volume-reader.js、render_pages.py及下载脚本不在该清单中，已核实与zp1、zp2一致。

## 14. SEO
title、description、OG、Twitter及分享图；Sitemap包含首页、3书页、7阅读页，共11条；robots允许抓取。生成器未见canonical及独立404。部分文本直接插入HTML属性及JSON script，需统一转义和路径校验。

## 15. 自动构建
main push、PR、手动；ubuntu24.04，非PR从books.json的url逐册curl下载，失败重试8次、间隔30秒、册间等待5秒；公共哈希校验、生成、全量渲染、生成下载PDF并上传Release b-20261117（--clobber），然后Node24及Playwright1.58.2测试（120秒超时）、截图、Pages产物，main非PR部署。contents:write用于Release写入。无源哈希及增量缓存；不同提交并发可能覆盖同名资产，验收失败前已可能改变下载版。README声称从Release下载且人工上传，与实际工作流不一致。

## 16. 浏览器验收
320/390/1440px，首页宽度及字号、无结果筛选、首书首册、单页图解码、前后页、跳页、放大、连看、下载链接存在及JS错误。PR复用线上图片，不能证明新书图完整；未逐册验证PDF下载及所有页图。

## 17. 发布流程
核实馆藏及授权、册数页数，更新books.json、构建从外部来源下载原PDF并自动上传下载版、部署、核对主站入口及Sitemap。最新三次Actions成功，最新 https://github.com/alititi-jackie/fengshizupu-zp3/actions/runs/48120733478 。未独立构建或测量产物容量。

## 18. 维护边界
三个收藏站共享生成器及阅读规范，业务差异优先配置化。保护原PDF、扫描顺序、馆藏署名及永久URL。未经确认不实施优化；已对照zp1全部21个文件，17个完全一致，仅README、books.json、site.json及workflow不同。公共优化引用ZP1-001至009，不重复立项。

## 19. 本站书目
湖南长沙冯氏续修甲寅谱（2册2037页）、江苏毗陵冯氏宗谱（2册3445页）、浙江海宁赭山冯氏家谱（3册3727页）。

<div style="color:red">2026-12-12：五站V1.0统一整合为V1.1，新增总体规划，业务代码未修改；旧档案保留历史参考。</div>
