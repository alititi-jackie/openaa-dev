# OpenAA UI · 公共组件库完整功能表

档案版本：V1.6
核查日期：2026-12-15
实际组件版本：0.26.1（VERSION）
仓库：alititi-jackie/openaa-ui，main
其他功能核查基线：ec537329ffa7e6b7e（0.23.1）；本批关于功能提交：cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0）
预览站：https://ui.openaa.com/
状态：关于模块 0.25.0 八站部署及 HTTP 验收完成；隐私模块 0.26.0 公共库和八站适配均已合并，正式发布及八站 HTTP 验证通过，实际手机与电脑视觉复验待完成（https://github.com/alititi-jackie/openaa-dev/actions/runs/51995485409）。其他公共组件历史功能依原核查记录。

本次补充：2027-01-01（纽约；访问统计专项，其他功能保留此前核查基线）。

## 最高优先级：主站独立开发、子站统一开发（2026-12-26 站长确认）

- **OpenAA 主站（openaa.com / openaa-app）是独立项目，不属于 openaa-ui 的统一开发、同步、批量修改或发布范围。** 主站独立维护 UI、页面结构、导航、用户账号、登录、数据库、后台、业务功能与反馈。任何子站公共组件、样式、模板、SEO、PWA 或文案更新均不得自动改动主站仓库、后台数据或触发主站部署。
- **默认统一开发范围是七个子站：** Go、EN、Nav、DMV、Tools、Box、Number。共用部分由 openaa-ui 维护，按各站接入范围、固定版本和已批准例外逐站同步；各站专用业务及数据继续独立。Go 首页冻结区、Box 自有全宽布局等既定例外保留。Domains 仍按已有单独跟版约定处理，不擅自加入七站批量任务。
- **八站家族链接/品牌名单等于展示范围，不等于开发或发布范围。** 主站可作为视觉与品牌参考；历史上经站长明确授权的主站品牌、名单、关于与隐私文案数据同步属于单独任务，不构成以后自动修改主站的授权。涉及主站须由站长明确要求，单独核查、开发、测试和部署；不得以“全系”“统一”“跟版”等措辞隐含主站授权。
- **反馈：主站始终使用 https://openaa.com/feedback；七个子站使用 https://go.openaa.com/feedback/?site=<id>。** 不将主站反馈、账号、后台或业务数据迁入 Go。与本条冲突的历史规范以本条为准。

## 01. 定位与范围

静态 CSS、原生 JavaScript、SVG、品牌资源、HTML 模板及主题配置的共享设计系统；无业务数据库、用户权限或独立业务后台。各业务站本地固定提交同步，禁止运行时跨站加载公共 CSS。新增公共资源须站长批准；单站专用组件留本站。主站不属于本库统一开发、同步或发布范围，独立维护，仅作为视觉基准、家族链接以及明确单独批准的数据参考。Go 内页、EN、DMV、Tools、Number、Domains 六站采用公共框架；Box 部分接入 tokens、页首、返回顶部，保留全宽及自有页脚，不要求对齐公共页首。Go 根首页保留独立几何布局，复用品牌、名单、行为与主题。Domains 仍跟版，但不列入菜单或页脚八站名单。Nav 采用公共框架并已用生成器原型验证方案 B。共享库发布不等于各站发布。

## 02. 家族名单

sites.json 唯一来源，依次为 OpenAA（openaa.com）、Go搜索（go.openaa.com，2026-12-14 由 Go导航改名）、EN英语（en.openaa.com）、Nav导航（nav.openaa.com，2026-12-14 新增）、DMV题库（dmv.openaa.com）、Tools工具（tools.openaa.com）、Box百宝箱（box.openaa.com）、Number手机靓号（number.openaa.com），共 8 站。当前站 aria-current 加粗，Domains 不出现（成员资格管跟版、名单管露链接）。家族链接（菜单、页脚家族行、反馈、404 按钮）一律本窗口打开（2026-12-15 站长定，废除新窗口惯例）。名单不等于发布目标清单。主站导航由自己的后台管理。

### 关于本站与 OpenAA 品牌（2026-12-26）

about.json 统一简体中文及英文品牌标题、标语、介绍和系列网站小标题；sites.json 在原八站名单增加 labelEn、description、descriptionEn，仍是唯一名单源。shell.mjs 提供 getAboutContent(locale) 和 renderAboutOpenAA(locale)，在构建时生成语义化正文、八站简介及链接，无运行时远程请求。静态站按现有框架使用，主站与 React 适配仅同步共享数据。公共组件预览、测试及 Pages 部署通过；八站均已合并，正式 HTML 验收通过；实际视觉人工复验统一跟踪 UI-ABOUT-20261226。本次只核查关于页及相关依赖，不代表其他公共组件全部重新验收。

本批代码：cf8b88f5d239e1bea18afd741db2f33c71b789d1。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。 [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 03. 品牌资源

assets/brand/logo.png、logo.webp、favicon.ico；favicon/ 下 16、32、192、512 像素图标、Apple Touch Icon、ICO 与 webmanifest。icons/grid.svg、share.svg 为原版图标，保留 viewBox、线宽、端点等，不重绘。品牌蓝 #1a73e8，hover #1765cc、active #185abc；清理旧 #2563eb 系蓝。超简与节日主题有明确配色例外。

## 04. 令牌与外框

tokens.css：--oa-page 默认 560px，768px 起 760px，1024px 起 960px，1280px 起 1040px；--oa-content 跟随外框，--oa-gutter 16px，--oa-article 960px。layout.css：html.oa-layout 底色 #fdfefe，body 透明、居中、最小视口高度、左右 1px #1976d2 蓝线、无外框阴影；oa-wrap 正文容器，oa-wrap-article 最大宽为文章宽加双侧 gutter，仍受父容器约束。页首/页脚经典色带 #f2f7fe，边框令牌 #d5dce6，正文 #111827、次字 #6b7280、白色 surface。全局选中文字淡蓝，键盘焦点蓝色轮廓。内容区不另加淡色背景，功能色除外；标准卡片可有轻阴影。

## 05. 公共页首

header.css、templates/header.html。oa-header 吸顶 top 0、z-index 100；oa-header-inner 最小高 56px，桌面左右 16px，Logo 34px，按钮 44px、SVG 21px。实际 CSS 在宽度 ≤760px 时内边距 12px、Logo 32px，≤390px 内边距 10px。品牌行含 OpenAA 字标、圆点、站名；右侧四方格和分享。菜单右对齐，宽 136px、圆角 12px，项最小高 38px，当前站 aria-current 加粗。禁止额外带边距容器导致偏移。页首由 shell.mjs renderHeader 构建时生成（品牌小字、四方格菜单、分享钮、icons 原件），站点只传 siteId/siteName/label/home/logo 参数，不得再自拼页首 HTML 或手写内联图标。

## 06. 公共页脚

footer.css、templates/footer.html、shell.mjs renderFooter：三行完整规定并由生成器输出。第一行定死四项、无插槽（2026-12-15 站长定）：关于本站 /about/、隐私政策 /privacy/、子站联系与反馈 https://go.openaa.com/feedback/?site=<siteId>（主站例外，继续使用 https://openaa.com/feedback）、添加到桌面按钮（data-install）；EN 页脚「我的收藏」接入时删除。第二行家族行按 sites.json 生成，当前站 aria-current。第三行「© 年 OpenAA · 站名 · 标语」，年份构建时 UTC。顶部间距 48px，内边距 24px 16px 28px，链接 14px、版权 12px。DMV 专属介绍及州列表保留在公共页脚之前。Box 自有页脚例外，但名单数据与反馈 site 参数须跟版修正。

## 07. 菜单、复制与分享行为

scripts/actions.js：OpenAAUI.bindMenu(button, menu, beforeToggle) 返回关闭函数；切换 hidden 与 aria-expanded，点击外部或 Escape 关闭。copyText(value) 优先安全上下文 Clipboard API，失败使用临时 textarea 与 execCommand，返回布尔值。share(data, notify) 优先 navigator.share，用户取消不提示，其他失败回退复制 URL 并调用 notify。通过 Object.assign 合并命名空间，不冻结或替换，允许与 toast 任意加载顺序。

## 08. 一级导航、面包屑与筛选

navigation.css：oa-crumbs 13px、上下 14px、CSS 生成 ›、当前页深色加粗；文字返回链接用“返回 + 上级页名”。oa-sitenav 吸顶 top 57px、横滑、白底、14px、选中蓝字加粗与 2px 下划线。oa-chips 30px 圆角、14px、选中品牌色白字；oa-chips-scroll 横滑；oa-chips-bar 吸顶 top 56px，手机横滑；oa-chips-pin 手机首项固定。oa-close 44px 圆形关闭按钮，弹窗右上 8px，父容器 relative。业务内部标签不强制套用。

## 09. 二级及三级导航

subnav.css：oa-subnav 不吸顶，宽度随正文减双侧 gutter，12px 圆角浅底容器；oa-subnav-in 横滑隐藏滚动条，链接或 button 项 13px、8px 圆角，.on 或链接 aria-current=page 选中白底深蓝加粗轻阴影；≤640px 缩为 12px。按钮状态由业务 JS 同步。oa-jump 为不吸顶的页内锚点胶囊横滑行，12px 字、999px 圆角。

## 10. 控件套

controls.css：oa-btn 主按钮最小高 44px、圆角 12px、14px/800、品牌蓝白字；oa-btn-secondary 独立次按钮，默认边框使用 --oa-border；oa-btn-sm 36px、oa-btn-block 全宽、oa-text-btn 文字按钮。oa-field 输入/下拉/多行最小高 48px、16px、圆角 12px，textarea 最小高 96px；聚焦品牌色边及光圈。oa-search 48px 胶囊搜索框，内部按钮最小高 38px，含清除钮 oa-search-clear；标记由 shell.mjs renderSearch 生成，行为（过滤/跳转）归各站。Go 首页搜索等业务控件例外。

## 11. 内容套与文章

content.css：oa-card 白底、16px 圆角及内边距、轻阴影；标题 16px、描述 13px。oa-content 16px/1.9，段距 14px，h1 28px、h2 21px 加 4px 蓝左线、h3 17px、列表项距 7px。正文链接品牌色，悬停下划线，0.20.0 排除 oa-btn 与 oa-btn-secondary，防蓝底蓝字。oa-article-meta 分类及双日期；oa-lead 无底色导语（一篇一个）；oa-toc 目录；oa-faq details 手风琴；oa-note 功能提示框；oa-sources 来源；oa-related 相关阅读。oa-empty 一般空状态，最大宽 420px，不再用于 404。0.23.0 正文元素补全：表格、figure 图注、.oa-video 16:9 嵌入、引用块、代码块。空状态/卡片/按钮为唯一标准，新页面必须用，旧页面随轮次回收。

## 12. 文章及 SEO 规范

README 0.17.0 定版：slug/title/description/category/publishedAt/updatedAt 必备；JSON-LD Article 含 headline、description、inLanguage、datePublished、dateModified、articleSection、author、publisher、mainEntityOfPage，作者 Organization；双日期同步。页面标题“页面标题｜OpenAA 站名”，meta theme-color 与 manifest theme_color #1a73e8。0.23.0 起库提供 SEO head 生成器 shell.mjs renderSeoHead（标题格式、description、canonical、OG、Twitter card、文章时间/分类、JSON-LD 透传），各站不得再手写 head 元信息。上一篇/下一篇、tags、分页维持暂不进标准。

## 13. 反馈提示

feedback.css、toast.js：OpenAAUI.toast(message, ms)，默认 2500ms，单元素复用、重置计时器，role=status、aria-live=polite；底部 80px 加安全区，最大宽 480px、圆角 12px、深灰白字、减少动态效果时无过渡。禁止各站自制提示或 alert（适用公共提示范围）。通用弹窗 dialog.css/js（0.22.0，源自 Tools：焦点陷阱、Esc、遮罩关闭、焦点恢复，OpenAAUI.openDialog/closeDialog）；图片灯箱 lightbox.css/js（img[data-lightbox] 点击全屏）；skip-link（renderSkipLink + layout.css .oa-skip）为全站标配；关于/隐私骨架 templates/about.html、templates/privacy.html。

## 14. 悬浮导航

floating-navigation.css/js：自动创建返回顶部及返回上一页，44px 圆钮、22px 图标，距底默认 24px 加安全区，右侧跟随版心，--oa-floating-bottom 可避让。滚动超过 600px 显示返回顶部，根路径不显示自动创建的返回按钮；有历史 history.back()，否则 body[data-oa-back-fallback] 或 /。弹窗、指定业务遮罩及移动键盘出现时隐藏，打印隐藏，减少动态效果时即时滚动。Go、EN、DMV、Tools、Number、Domains 适用，Box 部分接入；DMV 保留 React GlobalNavigationButtons 适配。

## 15. 顶部加载条

progress.css/js：3px、品牌蓝，5 秒缓动至 70%，10 秒兜底复位，pageshow 复位；仅普通同源跨路径或查询导航，排除锚点、下载、外链、新窗口、修饰键及减少动态效果。落地不补满不淡出。Go、EN、DMV、Tools、Number 适用，DMV 使用 React NavProgress 同规格。阅读进度条 oa-readprogress 自 0.19.0 删除，不得混同加载条。

## 16. 安装及 PWA

scripts/install.js、install.css：data-install 入口捕获 beforeinstallprompt，原生安装或弹窗提示 Safari/浏览器菜单；已安装隐藏按钮，data-install-keep-visible 保留显示（Go 特殊需求），独立模式点击不重复安装。manifest.template.json：id/start_url/scope 为 /，standalone，白底、主题蓝、zh-CN、192/512 图标；各站适配名称等。pwa/sw.js 仅 network-only 基线，skipWaiting/clients.claim，不提供离线缓存，不覆盖已有离线 worker。

## 17. 独立 404

templates/404.html 为唯一共享模板：纯白、无页首页脚外框加载条悬浮按钮，CSS 内联，原版 Logo 56–72px，Playfair Display 700 字标及衬线回退，标语“生活在美国，发现更多精彩”，h1 404 桌面 64px、≤480px 56px，说明“这个页面找不到了，可能已被移动或删除。”，三胶囊按钮回首页、GO 首页、OpenAA 主站；三按钮一律本窗口打开（0.21.0 起）。404 由 shell.mjs render404 按站名生成，各站不得再存手抄副本。主站保留带壳独立实现；Box 自有代码实现同款正文。外链 Google Fonts 和本地 logo/favicon 仍为资源依赖。

## 18. 基础主题

themes/theme.css、theme.js、config.json、go-home.css。classic 默认；minimal 纯白底、#f6f7f9 色带、#344054 品牌色；dark 深底 #0b1220、浅字、#39485e 边框，主要覆盖公共壳，正文对比未全适配，暂不作为生产主题。主题不得改变 URL、业务行为、固定布局、触控区、原版品牌图及业务语义。

## 19. 节日主题及日历

config.json 默认 classic、enabled true、America/New_York；christmas 2026-12-15 至 12-27、newyear 2026-12-31 至 2027-01-04、spring 2027-02-01 至 02-21，三个事件当前均 disabled。开始含当天、结束不含当天，按 priority 取最高有效事件。主题 JS 每分钟及 pageshow、visibilitychange 刷新，无效配置回退 classic；预览参数仅 data-oa-preview 生效。春节/圣诞/元旦固定顶部径向淡晕、左右固定挂饰（≤900px 隐藏右侧）、页首渐变金线、页脚金线；不平铺节日底色。日历问候独立于装饰开关，含固定节日及 2026–2028 日期与前夕提示，通过 OpenAAHomeGreeting 和 oa-greeting 事件供首页消费。Go 首页由 go-home.css 只负责绘制适配，保留布局。

## 20. 预览与测试

index.html、preview.js、tests/subnav.html。预览站可选三基础主题、四节日状态、日期模拟、手机/宽屏、原版对比、复制预览链接；通过 Go home-preview iframe 显示首页，样板页首页脚由模板和名单生成。预览依赖本地资源 fetch 及 Go 线上 iframe，不等于所有组件交互均已测试。preview-check.yml 使用 Node 22、Playwright 1.55.1、Chrome，320/390/1440 三宽度及 12 主题组合，检查属性、横向溢出、菜单 Escape、线上 Pages 和 Go 春节预览。上一版 0.20.0 基线 GitHub Actions 两次成功：https://github.com/alititi-jackie/openaa-ui/actions/runs/48402044269 与 https://github.com/alititi-jackie/openaa-ui/actions/runs/48402042397 。未独立重跑浏览器测试，未逐站验收。

## 21. 发布与维护

shell.mjs（0.21.0 方案 B 构建模板）为生成入口：renderHead/renderScripts 输出标准清单 OA_CSS/OA_JS（内容哈希版本号），renderHeader/renderFooter/renderSitenav/renderCrumbs/renderSearch/render404/renderSeoHead/renderSkipLink 生成静态 HTML，浏览器端零渲染；各站同步时须含 shell.mjs、templates/、icons/、sites.json。加载顺序以 OA_CSS 为准。各站固定提交同步原文件，框架适配仅处理参数、插槽、事件和生命周期，不重绘、不正则改公共资源、不用同名本地样式覆盖。生成页改生成模板。发布前检查手机桌面、主题及节日组合、日期边界、焦点、菜单、分享、安装、缓存、离线及业务回归，记录各站固定版本、构建、部署和线上结果。公共库新增资源须站长同意。保留各站独立 URL、SEO、业务及免责声明。

## 22. 核查发现及未验证事项

0.21.0–0.23.1 为模板补全批（2026-12-15）：生成器、页脚定死、本窗口、弹窗/灯箱/skip-link/关于隐私骨架、SEO 生成、正文元素。专业口径：未经生产验证的组件不预先入库（骨架屏/表单状态/图标库/通用错误页已撤下，等真实站点验好再收编）；此前 ui 自 0.23.1 冻结，先 Go 试点接入验证生成器，再逐站推广；本次经站长确认共享关于模块升级至 0.25.0（EN/Tools/Number/DMV/Nav/Box，主站后台单独改本窗口，域名馆归 GPT）。旧站能用就用、影响美观可暂不用；新站一律优先用已验证模板。深夜黑继续暂不正式启用。各站接入与线上验收进行中。

## 23. 源码索引

VERSION、README.md、AGENTS.md、sites.json；tokens.css、layout.css、header.css、footer.css、navigation.css、subnav.css、controls.css、content.css、feedback.css、toast.js、floating-navigation.css/js、progress.css/js、install.css、scripts/actions.js、scripts/install.js、pwa/manifest.template.json、pwa/sw.js、themes/config.json、themes/theme.css、themes/theme.js、themes/go-home.css、shell.mjs、dialog.css、dialog.js、lightbox.css、lightbox.js、templates/header.html、templates/footer.html、templates/404.html、templates/about.html、templates/privacy.html、assets/brand、icons、index.html、preview.js、tests/subnav.html、.github/workflows/preview-check.yml、CNAME。

## 24. 隐私政策统一（2026-12-26）

privacy.json 按站点选择适用条款，统一更新时间、数据管理、第三方服务、信息保护、反馈及政策更新说明。UI 0.26.0 提供 getPrivacyContent(siteId,locale,options) 与 renderPrivacyContent，返回正文而不改变既有布局。Box 中英文同步；主站仅消费固定版本的数据。2027-01-01 起八站均接入同一轻量页面访问统计，替代此前四站范围；主站统计客户端仅传来源 origin（不含路径和查询参数），原有服务器安全日志与账号数据不改变。Nav 保留搜索网址及定位权限的实际说明。发布与手机电脑验收分别记录，不以构建通过代替正式验收。

### 八站统一访问统计规范（2027-01-01）

[PR #12](https://github.com/alititi-jackie/openaa-ui/pull/12) 已合并（f21d6807e90d273b4d676572ebb7210506f4bfae），公共 README 与 privacy.json 更新，组件 VERSION 未改。本次四个新增站仅固定隐私文案提交 4b3e63fcea580cd19aa519b025e6a854a591e895；不要求全站升级组件。公共 UI 管理共享政策与接入规范，不承担主站业务采集、用户身份或部署。八站名单是明确范围，Domains/ACF/WQTA 等未批准站不接入。各站共用主站 tracker，保持静态站免登录、无新数据库、心跳及轮询；不得上传工具输入、文件、搜索关键词、URL 查询参数或账号身份。Nav 保留精确 CSP 例外。主站独立，隐私数据按明确批准同步，反馈仍独立。四个新站正式部署及真实访问入库通过；原已接入 Go/DMV/Tools 未因本次修改强制重发，原有隐私采集说明继续适用。

## 25. 主站反馈入口例外（2026-12-26）

站长确认：OpenAA 主站所有反馈及隐私请求使用原主站 /feedback 页面，保持原反馈表单与处理流程；不得跳转至 Go 反馈页或使用 site=main。Go、EN、Nav、DMV、Tools、Box、Number 等子站继续使用 Go 的 /feedback/?site=<id>。公共 UI 0.26.1 的 getFeedbackUrl、隐私渲染和页脚生成器均遵守这项规则；其他子站输出不变，无须为这次例外单独升级发布。主站保留独立架构。


2027-01-01 状态复核：关于/隐私两项已完成公共源、站点适配部署和 HTTP 检查；按站长授权移除重复人工视觉专项任务，后续在相关页面更新时复验。未完成的真机视觉、生产保留周期核查不冒称已通过；不改功能版本及业务边界。
