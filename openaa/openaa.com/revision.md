# OpenAA 主站 · 完整功能表 V1.4

核查日期：2026-12-14（V1.0 为 2026-12-12）
业务仓库：alititi-jackie/openaa-app
代码基线：aaf8be934c799960e8501a9898da20ec7198b849（main）
正式域名：https://openaa.com/
性质：源码、路由树、模块说明、CI 及本次专项生产只读核查版；未逐行审计所有模块，未替代真实用户设备验收。

本次补充：2027-01-01（纽约；访问统计及维护专项，代码基线 9e4c599eb38323b3ff3823b2e0472d162423e67d；对应生产迁移和 Vercel 证据见第25–26节；其他功能保留此前核查基线）。

## 01. 定位与架构
面向美国华人，重点纽约及周边，移动优先生活信息平台。Next.js App Router 16.4.6、React 19.2.6、TypeScript、Tailwind 4、Lucide、Swiper、qrcode（DMV 分享卡）、@mui/x-internal-exceljs-fork（账本 Excel 导入导出）、Supabase Auth/Postgres/RLS/Storage、Vercel；Node 22/npm ci。主站独立组件，不依赖 openaa-ui；其它站可按批准方案复用主站组件。app/(site) 前台、app/admin 后台、app/api HTTP、features 业务查询/动作/映射、components UI、lib 基础设施。四类帖子共享逻辑。

## 02. 全局布局
Header 吸顶，左纽约快捷导航、中间原版 Logo 与字标、右搜索/四方格/分享；两个菜单互斥。分享按工具路径选择专用元数据，否则主站 URL；Header、PageShareButton、ChannelTopActions 共用 shareLink；原生分享取消不复制不提示成功；不支持或实际失败才回退剪贴板，复制失败按既有入口提示。底部五格固定导航（首页/招聘/房屋/新闻/我的），路由前缀高亮，安全区适配；版宽 560/760/960/1040px。主站公共布局、返回顶部、状态提示、加载条由本仓库维护。

## 03. 首页
app/(site)/page.tsx：Banner、最新滚动信息、快捷宫格、实用工具卡、最新帖子分组、SEO 正文，按 getHomeConfig 配置显示；ticker 间隔及启用开关，广告占位图；revalidate=300。生产构建缺 Supabase 公共配置时明确报错。后台 /admin/home 管理模块、ticker、Banner 和 home sections。跨站接口 /api/home/static-template 向 go/tools/jozl 等站提供首页模板（CORS 放行名单以代码为准）。频道列表单页显示总数。

## 04. 招聘
/jobs、/jobs/[id]、/jobs/publish、/jobs/edit/[id]；招聘/求职模式、工作类型、职位分类、地区、薪资；默认 hiring、hour。列表、筛选、详情、登录发布及作者管理；统一 PostChannelConfig。

## 05. 房屋
/housing 同样四类路由；房屋类型、地区、房型、金额，默认 month，图片配置共用；HousingListBody 独立列表展示。

## 06. 二手
/marketplace（非 secondhand）；出售/求购、分类、地区、价格、状态、图片，默认 selling。列表、详情、发布、编辑及我的发布。

## 07. 本地服务
/services；服务分类、地区、价格、图片；列表、详情、发布、编辑及作者管理。

## 08. 帖子公共组件
features/posts、components/posts、components/forms：列表卡片、频道筛选、分页、置顶标记、详情图片轮播/放大、收藏、分享卡、联系信息揭示、安全提示、发布表单、草稿恢复提示、资料补全提示、图片上传。具体字段选项以 options.ts、validators.ts、formTypes.ts 为准；本次未穷举所有校验值。联系接口 /api/posts/[id]/contact，举报 /report/[id] 与 /api/reports。图片上传上限 5MB，摘要上限 240 字。帖子、新闻封面、广告及占位图片的服务端上传共用 validateImageFile，核对 JPEG/PNG/WebP 声明与实际文件签名，错误拒绝；不等于完整解码或恶意软件扫描。

## 09. 帖子状态与作者权限
正常新帖自动发布；published 可编辑/下架；hidden 无论作者或管理员下架，正常作者可编辑且保存仍下架，返回我的发布，再手动恢复显示，不强制先修改。draft/expired 按表单与状态操作；pending_review 可编辑但不可自行批准；rejected 不可普通编辑/重发；deleted 由管理员恢复。每日发帖上限默认 5 篇，存 site_settings、后台可调。受限、封禁、待完善不能发布、重上架或编辑；受限保留主帖软删除路径。保护归属、类型、管理员历史，子表联系/图片/分类也检查父帖及账号。迁移 20261030174640 与隔离权限测试为依据。

## 10. 新闻
/news、/news/[slug]；分类标签、列表、封面、正文、图片、浏览量。后台新闻分类、草稿、发布、下架、置顶、封面及 SEO；新闻浏览量展示设置独立于帖子。具体正文链接处理见 features/news/bodyLinks.ts。

## 11. 公共导航及个人导航
/navigation、/navigation/my；公共分类/推荐链接及个人导航管理，默认模式切换，打开方式配置（005 迁移）。个人导航与公共导航分离。后台 /admin/navigation 管理公共链接、分类、启用、推荐、顶部快捷链接及站点菜单。排序服务端 reorder.ts 对 top/public/categories 分别检查模块和权限，RPC reorder_admin_navigation 是唯一顺序比较与写入入口，按 sort_order、名称/标题、id 校验完整列表及旧顺序，锁行、原子更新；删除重复且可能错误放行的预查询，错误刷新并拒绝保存；成功重验路径及写审计。四方格 SiteMenu 独立于 openaa-ui；不据家族名单推断实际数据库内容。

## 12. 聚合搜索
/search、/api/search；公开帖子、新闻、导航聚合查询；另有公开帖子 API /api/posts（按类型列表+关键词搜索）；不应返回非公开内容。具体搜索权重与限额需继续核查 queries.ts 及 API。

## 13. 登录与注册
/login、/register、/forgot-password、/reset-password、/auth/callback、/auth-required、/legal/consent；邮箱及 Google 开关开启，Apple/微信/手机关闭；注册同意版本 consent_version=2026-05-31；会话状态端点 /api/auth/session；Google 实际可用性依赖 Provider。Supabase 会话、资料初始化、邮箱确认状态以真实 Auth 为准；主域限制可能令本地绝对链接回生产，须独立测试回调。无配置时公开回退不代表连接成功。

## 14. 用户中心
/profile 动态页面、noindex；登录/访客/资料初始化提示，未读通知、收藏及最近浏览计数（最近 200 条 post_views 去重）；快捷安装与分享；资料编辑、安全、退出、四类发布及我的发布、反馈、平台公告、关于。个人资料允许昵称、头像、介绍、联系方式；管理字段由数据库保护。

## 15. 收藏、最近浏览、通知
/profile/favorites、/profile/recent、/profile/notifications；收藏 API /api/favorites，共用 FAVORITE_VISIBLE_TYPES；最近浏览按 post_views，通知读取及未读计数；后台可主动联系用户。具体收藏目标范围、清除行为及通知保留期未逐项验收。

## 16. 私人工具
/profile/directory 与 /directory 地址电话本，个人资料、地图入口；/navigation/my 私人网址。/profile/business 存在基础商家资料入口，business_profiles_basic=true，不等于完整商家交易平台。

## 17. 生活收支账本
/profile/ledger、/profile/ledger/guide；expense/income/remittance 三类，日期、金额、现金/卡、开支分类、人民币及汇率、备注。分类购物/餐饮/交通/房屋/账单/其它；金额/日期/汇率校验，备注最多 10000 字符；搜索备注或美元/人民币金额。个人云端表 personal_ledger_entries；按 owner、日期范围、类型分页读取，每批 500；save_personal_ledger RPC 含 expected_owner、revision 相关变更；ledger_page RPC 支持汇总、分类、搜索、分页。files/Transfer/HistoryGroup 及 202611230001–005 迁移支持工作簿、偏好、导入、复核、历史与分账本撤销；账本挂专用 manifest（public/ledger.webmanifest），可单独安装到桌面；具体导入冲突及恢复交互待专项验收。CI 已包含账本与工作簿测试。

## 18. DMV 登录版
/dmv、practice、questions、mock-test、sign-test、wrong-questions、progress、tickets；题库浏览、练习、模拟考试、标志、错题、收藏、进度、交通罚单资料。题库唯一数据源为仓库文件 data/dmv/openaa-ny-dmv-questions-v1.json（2026-12-04 起 dmv_questions 的 NY 行已清空，不再从数据库读题），交互 components/dmv。模拟考试 20 题、答对 14 通过；错题连续答对 2 次移出；成绩分享卡带二维码。tickets 页为纽约罚单查询指南+官方入口（停车/超速/红灯/过路费）。/api/dmv/state 固定 NY，认证后按 user_id/state_code 读写 question_states、practice_progress、user_preferences；最多 300 条状态/请求，questionKey 64 字符，计数上限 100000，快照最多 16384 字符；zh/bi/en 语言，分享显示昵称开关，清空记录 cleared_at 防旧设备残留。/api/dmv/attempts 独立考试记录入口。GET 任一查询错误返回500，POST 先验证全部输入，再由 save_dmv_study_state 单事务写入；DELETE 由 clear_dmv_study_state 同事务清空状态、练习进度和更新清空时间，保留偏好。RPC 调用者权限、账号匹配、每用户锁、清空代次比较，过代学习写入返回409；本机代次按 owner 记录，旧代次缓存及旧断点过滤，偏好请求附账号头；不新增轮询。跨设备、考试规则、游客门禁和首次升级旧缓存实际体验仍待专项实测；不与独立 dmv.openaa.com 混同。

## 19. 广告及反馈
/ads/[slug]、/api/ads；后台管理首页及频道广告位、图片外链、跳转、起止时间、启用状态及占位图。/feedback、/contact、/api/support/tickets 支持线索、建议、广告合作咨询及回复管理员；消息中心处理举报、反馈及主动联系。

## 20. 管理后台与权限
/admin、/admin/dashboard、/admin/analytics；角色 super_admin/admin/editor/moderator/support。有效 admin_roles + active profile + 数据库 RPC has_admin_module/has_admin_permission；requireAdmin 区分配置缺失、未登录、无权限、授权。管理员授权仅超级管理员；角色默认模块可调整，限制豁免含每日发帖及保留昵称；至少保留一名启用超级管理员是配置规则，实际数据库约束需验收。不得靠邮箱、前端隐藏或 ADMIN_TOKEN 获权。后台模块：用户发布、回收站、新闻、导航、首页、用户、管理员授权、消息、广告、审计。管理员状态端点 /api/admin；Dashboard 显示消息中心待处理计数；访问概览及各站流量中心入口见第23节。

## 21. 后台内容及用户管理
/admin/user-posts 审核、通过/拒绝、下架、恢复、删除、联系方式权限；/admin/users 查看资料、联系方式、备注、受限/封禁/恢复；/admin/admins 授权、角色、模块、权限点、停用恢复；/admin/audit-logs 操作追溯。后台公共组件集中 components/admin，具体动作由 features 各模块负责。

## 22. 统一回收站
/admin/recycle-bin，模块权限在所有资源数据查询前拒绝，保留各资源自身权限及 RLS；支持 post/news/navigation/ads/reports/feedback/notifications/image-cleanup 八类；帖子及新闻筛选全部、超期、带图片、图片异常，保留期设置、健康检查、孤立收藏提示；帖子恢复先隐藏，永久删除不可恢复，帖子永久删除按钮受超级管理员权限控制。图片清理按来源、搜索、分页、权限及引用保护。保留期代码可调上限 3650 天，具体生产值需查数据库，不能从历史默认值推断。后台菜单回收站露 6 类快捷入口，ads/notifications 仅页内 tab。用户数据不得清库。

## 23. 浏览量与统一统计
/admin/analytics 八站 OpenAA、Go、EN、Nav、DMV、Tools、Box、Number；America/New_York 今天/昨天/7/30 天，PV、各站浏览器 UV、趋势、Top50、来源主机、设备/浏览器/OS/国家地区；跨站 UV 不是去重人数。tracker.js 仅生产允许域名，路径变化、刷新、bfcache、可见性处理，不收集查询参数、输入、点击文字或 cookies；接收 4KiB、来源/路径/ID 验证、常见 bot 过滤、原子限流、UUID 幂等；统计行不存 IP，限流表使用 IP。地理来自 Vercel 头，未知不推断。内容 PV 由 site_page_views 触发器归因 post/news，防重复；帖子展示 detail/list 默认开启，后台与作者仍显示，失败隐藏公开数字，不影响采集。Dashboard 仅统计主站前台，不混入七个子站数据。

### 访问概览及用户统计（第一阶段）

十项指标：今日访客、今日浏览、7天访客、5分钟活跃、今日登录、今日活跃、今日新增、7天活跃、30天活跃、总用户数。640px 起五列两行，小屏三列自动换行；蓝色指标可点击，统计说明默认收起。按纽约自然日统计，7/30天含今日。今日登录按 profiles.last_login_at、今日新增按 created_at、总用户按 profiles 统计；活跃注册用户以主站实际前台访问的 user_id 去重，不等于登录次数。“5分钟活跃”仅指最近5分钟有前台页面访问记录，注册账号与未登录访客分别计数；后台停留、已登录但无访问记录均不代表在线。未登录访客按 visitor_id 去重，只展示数量，不列出身份。无实时连接、心跳、自动轮询。

用户名单按需加载，每页20条，展示昵称、登录/注册/最近访问时间及近5分钟活跃状态，刷新展示最新统计和时间，链接现有用户管理；总用户数直达该管理页。只读 SECURITY INVOKER RPC get_dashboard_user_activity 同时要求管理员、users 模块及 view_users 权限；无权限隐藏名单相关数据，匿名执行被拒，名单不返回邮箱/IP；迁移缺失时流量统计仍可用，用户统计明确不可用。保留旧访问记录，不新增表或采集请求。

### 八站统一流量中心

features/analytics/shared.ts 的 ANALYTICS_SITES、tracker 域名、数据库 CHECK/RPC 均使用明确八站白名单；主站 site ID 为 openaa，其余 go/en/nav/dmv/tools/box/number。与四宫格顺序对应，但主站独立维护，无 openaa-ui 运行依赖。点击站点名称筛选并保留日期范围；无采集记录显示“—”，新站自接入起统计，不补造历史。各站 UV 是浏览器去重口径，不是跨站去重人数；新站静态免登录，不采集账号。采集继续一份 SDK 与现有 /api/analytics/page-view、site_page_views、限流表，Nav CSP 仅放行精确脚本和采集地址。资源开销随实际访问量增长，继续观察用量与数据增长；不采用采样、批量、迁移采集或心跳等复杂方案（原 OPENAA-013 本阶段不实施）。新增站须单独批准、核对名单与隐私，再先迁移、发布主站、发布子站、实际验收。

2027-01-01（纽约）：PR #141、#142、#143、#144 均已合并；主站八站统计正式部署提交 c0bc0665d21e85b672fec49be45abb0ebf7f05e0，CI [53226857682](https://github.com/alititi-jackie/openaa-app/actions/runs/53226857682) 及 Vercel 生产部署通过。生产两项迁移 202701010001_dashboard_user_activity.sql、202701010002_extend_family_analytics.sql 已应用。八站汇总查询、站点白名单及匿名 RPC 拒绝已核实；四个新增站真实访问均入库。后台登录态实际界面与手机视觉仍待验收（OPENAA-027）。本次 22:39 生产只读统计核对八站均有记录；未伪造访问，后台浏览器 HTTP 403，仍需管理员实际验收。

## 24. SEO、PWA 与法律
主域 openaa.com，canonical/sitemap/JSON-LD（落点：全站 layout、新闻详情、DMV 结构化数据）；/app 为 App 下载页（noindex）；后台及私有页 noindex；robots/sitemap/manifest/sw。about/privacy/terms/community-guidelines/legal consent。安装、更新、离线提示组件存在；public/sw.js 安装 skipWaiting、激活删除该 origin 缓存并 claim、fetch 无缓存实现，不承诺离线。原生商店、支付、订单、会员不属当前实现。

### 关于本站与 OpenAA 品牌（2026-12-26）

保留独立 Next.js 组件；scripts/sync-family-sites.mjs 同步固定版本 sites.json 与 about.json 至 data/，/about 读取共同标语及品牌正文、提供八站完整简介和主站核心服务、账户与云端账本说明。保留原联系方式、反馈、SEO 与页面 URL，不引入公共 UI。

本批代码：ee3bae409d3f242458a856a979669aa2bf0b71d0（[PR #135](https://github.com/alititi-jackie/openaa-app/pull/135)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 25. 数据库及安全
历史基线为 47 个迁移文件；本专项新增 202701010001_dashboard_user_activity.sql、202701010002_extend_family_analytics.sql，生产已应用；不以历史文件数量代表当前实际数量。RLS、Storage、服务端受控 service role，app_private 内部函数不公开。生产不可 reset 或重放 baseline/种子。生产新增 DMV 202701010003_dmv_atomic_state.sql（实际迁移历史 20270102033235_dmv_atomic_state UTC），SECURITY INVOKER、匿名无执行权限，RLS 不变。独立 scripts/prepare-fresh-database.mjs 生成新目录并重排 001 表依赖；完整49个迁移在空 PGlite 中成功回放，不改历史 SQL、不接数据库、不覆盖已有目录。非实际 Supabase Auth/Storage 服务验收；历史种子含导入/演示内容，正式空白新项目须另行审核。先核对实际迁移、备份、隔离演练、兼容部署、再验收；代码回滚不回滚数据库。环境变量仅记名称与用途，不记录凭据。

## 26. 构建与验收
CI Node22：npm ci、test:permissions、personal-ledger、ledger-workbook、test:content-views、npm audit --omit=dev、lint、typecheck、unit test、audit:admin、build。当前基线 CI 成功：https://github.com/alititi-jackie/openaa-app/actions/runs/48125044124 。CI 用占位 Supabase 配置，不连接生产；本专项已将 analytics-db.mjs 接入 CI（PR #141），覆盖实际迁移、隔离数据库 RLS、聚合、幂等、时区及用户统计权限；PR #144 的 CI 与 Vercel 正式部署通过。维护专项 [PR #145](https://github.com/alititi-jackie/openaa-app/pull/145)、[PR #146](https://github.com/alititi-jackie/openaa-app/pull/146)、[PR #147](https://github.com/alititi-jackie/openaa-app/pull/147)、[PR #148](https://github.com/alititi-jackie/openaa-app/pull/148) 全部合并；PR CI、生产部署及生产 DMV RPC 权限通过。新增 fresh-database、dmv-state-db、路由、导航 RPC、分享及文件签名回归，[CI 53242736723](https://github.com/alititi-jackie/openaa-app/actions/runs/53242736723) 与 [CI 53243134851](https://github.com/alititi-jackie/openaa-app/actions/runs/53243134851) 通过。实际后台登录 UI、跨设备首次升级、正常图片上传仍待验收；其他历史 Auth、Storage、业务回归非本次全面验收范围。

## 27. 核查问题与任务索引
核查问题与优化建议统一维护在待开发任务（tasks.md），功能表不再自维护清单。2026-12-14 原始审查任务已于 2027-01-01 逐项复核清理，最新有效任务及已归档理由以 tasks.md 为准；技术结构与优化依据见技术架构页（architecture.md）。生产环境验收（Vercel 部署、真实 Auth、Storage、RLS、跨设备同步）仍需授权环境专项进行。

## 28. 维护与证据索引
README.md、package.json、.github/workflows/ci.yml、app/(site)/page.tsx、components/layout/Header.tsx、BottomNav.tsx、app/(site)/profile/page.tsx、features/posts/README.md、channelConfig.ts、features/navigation/reorder.ts、20261207065000_navigation_arrows.sql、features/admin/adminModules.ts、lib/permissions/admin.ts、features/admins/adminRoleConfig.ts、app/admin/recycle-bin/page.tsx、app/api/dmv/state/route.ts、features/ledger/model.ts/store.ts、features/analytics/README.md、lib/config/featureFlags.ts、public/sw.js、supabase/README.md。完整路由树已读取，未逐行读取全部组件；细节未核实处保留待专项核查标记。变更后同步最新功能表、原表红字、任务状态。

<div style="color:red">2027-01-01（纽约）：现场验收修复 [PR #149](https://github.com/alititi-jackie/openaa-app/pull/149) 流量中心筛选框、[PR #150](https://github.com/alititi-jackie/openaa-app/pull/150) DMV 同浏览器旧标签页断点复活、[PR #151](https://github.com/alititi-jackie/openaa-app/pull/151) 后台新闻服务器筛选与50条分页；均已合并，正式基线 71212a1ccb579abf5dd7c8c39138ed2743b4e57b READY，CI 53246891263 成功，三处正式站实际复测通过。新闻 PNG 上传/伪装 JPG 拒绝与生产 Storage 核对通过，OPENAA-018 原验收条件已完成归档；测试新闻恢复为隐藏、永久清理及 Storage 零残留已核实。001/004/027 保留真实设备、低权限和剩余验收边界。无新迁移、心跳、轮询或真实内容删除；功能表 V1.5。</div>
