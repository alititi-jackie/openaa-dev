# OpenAA 主站 · 初始核查档案

日期：2026-12-12

状态：初步仓库目录核查，非完整功能表，未完成生产验收。

## 01. 项目及代码基线

项目：openaa.com

业务仓库：alititi-jackie/openaa-app

分支：main

已核查 Git tree：aaf8be934c799960e8501a9898da20ec7198b849

## 02. 已核实的代码结构

Next.js；仓库存在 CI 工作流。

## 03. 后续核查范围

逐项阅读实际源码、配置、依赖、权限、数据来源、部署及线上页面，整理完整功能表；区分代码存在与实际可用。不得将本初步档案视为完整规格或开发授权。

## 04. 统一规范

遵循系列规范及全站统一开发规范。业务仓库保持独立。

<div style="color:red">2026-12-12：根据实际主站源码、路由、模块说明及 CI 建立 V1.0；未修改业务代码，未核验生产数据库或部署。</div>

---

## 附：完整功能表 V1.0 原文（2026-12-12）

# OpenAA 主站 · 完整功能表 V1.0

核查日期：2026-12-12
业务仓库：alititi-jackie/openaa-app
代码基线：aaf8be934c799960e8501a9898da20ec7198b849（main）
正式域名：https://openaa.com/
性质：源码、路由树、模块说明及 CI 核查版；不是生产验收证明。未逐行审计所有模块，未连接生产数据库或核验 Vercel 当前部署。

## 01. 定位与架构
面向美国华人，重点纽约及周边，移动优先生活信息平台。Next.js App Router 16.4.6、React 19、TypeScript、Tailwind 4、Lucide、Swiper、Supabase Auth/Postgres/RLS/Storage、Vercel；Node 22/npm ci。主站独立组件，不依赖 openaa-ui；其它站可按批准方案复用主站组件。app/(site) 前台、app/admin 后台、app/api HTTP、features 业务查询/动作/映射、components UI、lib 基础设施。四类帖子共享逻辑。

## 02. 全局布局
Header 吸顶，左纽约快捷导航、中间原版 Logo 与字标、右搜索/四方格/分享；两个菜单互斥。分享按工具路径选择专用元数据，否则主站 URL；原生分享失败回退剪贴板及提示。底部五格固定导航，路由前缀高亮，安全区适配；版宽 560/760/960/1040px。主站公共布局、返回顶部、状态提示、加载条由本仓库维护。

## 03. 首页
app/(site)/page.tsx：Banner、最新滚动信息、快捷宫格、实用工具卡、最新帖子分组、SEO 正文，按 getHomeConfig 配置显示；ticker 间隔及启用开关，广告占位图；revalidate=300。生产构建缺 Supabase 公共配置时明确报错。后台 /admin/home 管理模块、ticker、Banner 和 home sections。

## 04. 招聘
/jobs、/jobs/[id]、/jobs/publish、/jobs/edit/[id]；招聘/求职模式、工作类型、职位分类、地区、薪资；默认 hiring、hour。列表、筛选、详情、登录发布及作者管理；统一 PostChannelConfig。

## 05. 房屋
/housing 同样四类路由；房屋类型、地区、房型、金额，默认 month，图片配置共用；HousingListBody 独立列表展示。

## 06. 二手
/marketplace（非 secondhand）；出售/求购、分类、地区、价格、状态、图片，默认 selling。列表、详情、发布、编辑及我的发布。

## 07. 本地服务
/services；服务分类、地区、价格、图片；列表、详情、发布、编辑及作者管理。

## 08. 帖子公共组件
features/posts、components/posts、components/forms：列表卡片、频道筛选、分页、置顶标记、详情图片轮播/放大、收藏、分享卡、联系信息揭示、安全提示、发布表单、草稿恢复提示、资料补全提示、图片上传。具体字段选项以 options.ts、validators.ts、formTypes.ts 为准；本次未穷举所有校验值。联系接口 /api/posts/[id]/contact，举报 /report/[id] 与 /api/reports。

## 09. 帖子状态与作者权限
正常新帖自动发布；published 可编辑/下架；hidden 无论作者或管理员下架，正常作者可编辑且保存仍下架，返回我的发布，再手动恢复显示，不强制先修改。draft/expired 按表单与状态操作；pending_review 可编辑但不可自行批准；rejected 不可普通编辑/重发；deleted 由管理员恢复。受限、封禁、待完善不能发布、重上架或编辑；受限保留主帖软删除路径。保护归属、类型、管理员历史，子表联系/图片/分类也检查父帖及账号。迁移 20261030174640 与隔离权限测试为依据。

## 10. 新闻
/news、/news/[slug]；分类标签、列表、封面、正文、图片、浏览量。后台新闻分类、草稿、发布、下架、置顶、封面及 SEO；新闻浏览量展示设置独立于帖子。具体正文链接处理见 features/news/bodyLinks.ts。

## 11. 公共导航及个人导航
/navigation、/navigation/my；公共分类/推荐链接及个人导航管理，默认模式切换，打开方式配置（005 迁移）。个人导航与公共导航分离。后台 /admin/navigation 管理公共链接、分类、启用、推荐、顶部快捷链接及站点菜单。排序服务端 reorder.ts 对 top/public/categories 分别检查模块和权限，RPC reorder_admin_navigation 校验完整列表及旧顺序、锁行、原子更新，重验路径及写审计；排序冲突拒绝。四方格 SiteMenu 独立于 openaa-ui；不据家族名单推断实际数据库内容。

## 12. 聚合搜索
/search、/api/search；公开帖子、新闻、导航聚合查询；不应返回非公开内容。具体搜索权重与限额需继续核查 queries.ts 及 API。

## 13. 登录与注册
/login、/register、/forgot-password、/reset-password、/auth/callback、/auth-required、/legal/consent；邮箱及 Google 开关开启，Apple/微信/手机关闭；Google 实际可用性依赖 Provider。Supabase 会话、资料初始化、邮箱确认状态以真实 Auth 为准；主域限制可能令本地绝对链接回生产，须独立测试回调。无配置时公开回退不代表连接成功。

## 14. 用户中心
/profile 动态页面、noindex；登录/访客/资料初始化提示，未读通知、收藏及最近浏览计数（最近 200 条 post_views 去重）；快捷安装与分享；资料编辑、安全、退出、四类发布及我的发布、反馈、平台公告、关于。个人资料允许昵称、头像、介绍、联系方式；管理字段由数据库保护。

## 15. 收藏、最近浏览、通知
/profile/favorites、/profile/recent、/profile/notifications；收藏 API /api/favorites，共用 FAVORITE_VISIBLE_TYPES；最近浏览按 post_views，通知读取及未读计数；后台可主动联系用户。具体收藏目标范围、清除行为及通知保留期未逐项验收。

## 16. 私人工具
/profile/directory 与 /directory 地址电话本，个人资料、地图入口；/navigation/my 私人网址。/profile/business 存在基础商家资料入口，business_profiles_basic=true，不等于完整商家交易平台。

## 17. 生活收支账本
/profile/ledger、/profile/ledger/guide；expense/income/remittance 三类，日期、金额、现金/卡、开支分类、人民币及汇率、备注。分类购物/餐饮/交通/房屋/账单/其它；金额/日期/汇率校验，备注最多 10000 字符；搜索备注或美元/人民币金额。个人云端表 personal_ledger_entries；按 owner、日期范围、类型分页读取，每批 500；save_personal_ledger RPC 含 expected_owner、revision 相关变更；ledger_page RPC 支持汇总、分类、搜索、分页。files/Transfer/HistoryGroup 及 202611230001–005 迁移支持工作簿、偏好、导入、复核、历史与分账本撤销；具体导入冲突及恢复交互待专项验收。CI 已包含账本与工作簿测试。

## 18. DMV 登录版
/dmv、practice、questions、mock-test、sign-test、wrong-questions、progress、tickets；题库浏览、练习、模拟考试、标志、错题、收藏、进度、交通罚单资料。题目 dmv_questions，交互 components/dmv。/api/dmv/state 固定 NY，认证后按 user_id/state_code 读写 question_states、practice_progress、user_preferences；最多 300 条状态/请求，questionKey 64 字符，计数上限 100000，快照最多 16384 字符；zh/bi/en 语言，分享显示昵称开关，清空记录 cleared_at 防旧设备残留。/api/dmv/attempts 独立考试记录入口。跨设备同步、考试规则、游客门禁和清空完整性需专项实测；不与独立 dmv.openaa.com 混同。

## 19. 广告及反馈
/ads/[slug]、/api/ads；后台管理首页及频道广告位、图片外链、跳转、起止时间、启用状态及占位图。/feedback、/contact、/api/support/tickets 支持线索、建议、广告合作咨询及回复管理员；消息中心处理举报、反馈及主动联系。

## 20. 管理后台与权限
/admin、/admin/dashboard、/admin/analytics；角色 super_admin/admin/editor/moderator/support。有效 admin_roles + active profile + 数据库 RPC has_admin_module/has_admin_permission；requireAdmin 区分配置缺失、未登录、无权限、授权。管理员授权仅超级管理员；角色默认模块可调整，限制豁免含每日发帖及保留昵称；至少保留一名启用超级管理员是配置规则，实际数据库约束需验收。不得靠邮箱、前端隐藏或 ADMIN_TOKEN 获权。后台模块：用户发布、回收站、新闻、导航、首页、用户、管理员授权、消息、广告、审计。

## 21. 后台内容及用户管理
/admin/user-posts 审核、通过/拒绝、下架、恢复、删除、联系方式权限；/admin/users 查看资料、联系方式、备注、受限/封禁/恢复；/admin/admins 授权、角色、模块、权限点、停用恢复；/admin/audit-logs 操作追溯。后台公共组件集中 components/admin，具体动作由 features 各模块负责。

## 22. 统一回收站
/admin/recycle-bin，支持 post/news/navigation/ads/reports/feedback/notifications/image-cleanup 八类；帖子及新闻筛选全部、超期、带图片、图片异常，保留期设置、健康检查、孤立收藏提示；帖子恢复先隐藏，永久删除不可恢复，帖子永久删除按钮受超级管理员权限控制。图片清理按来源、搜索、分页、权限及引用保护。保留期具体生产值需查数据库，不能从历史默认值推断。用户数据不得清库。

## 23. 浏览量与统一统计
/admin/analytics 四站 OpenAA/DMV/Tools/Go；America/New_York 今天/昨天/7/30 天，PV、各站浏览器 UV、趋势、Top50、来源主机、设备/浏览器/OS/国家地区；跨站 UV 不是去重人数。tracker.js 仅生产允许域名，路径变化、刷新、bfcache、可见性处理，不收集查询参数、输入、点击文字或 cookies；接收 4KiB、来源/路径/ID 验证、常见 bot 过滤、原子限流、UUID 幂等；统计行不存 IP，限流表使用 IP。地理来自 Vercel 头，未知不推断。内容 PV 由 site_page_views 触发器归因 post/news，防重复；帖子展示 detail/list 默认开启，后台与作者仍显示，失败隐藏公开数字，不影响采集。原 dashboard 仅主站。生产四站接入与迁移状态未核验。

## 24. SEO、PWA 与法律
主域 openaa.com，canonical/sitemap/JSON-LD；后台及私有页 noindex；robots/sitemap/manifest/sw。about/privacy/terms/community-guidelines/legal consent。安装、更新、离线提示组件存在；public/sw.js 安装 skipWaiting、激活删除该 origin 缓存并 claim、fetch 无缓存实现，不承诺离线。原生商店、支付、订单、会员不属当前实现。

## 25. 数据库及安全
迁移 001–033，后续账号帖子保护、统一内容浏览、展示设置、账本五项、DMV 四项、导航箭头 20261207065000；RLS、Storage、服务端受控 service role，app_private 内部函数不公开。生产不可 reset 或重放 baseline/种子。全新建库 001 存在前向外键依赖，隔离测试重排不等于修复。先核对实际迁移、备份、隔离演练、兼容部署、再验收；代码回滚不回滚数据库。环境变量仅记名称与用途，不记录凭据。

## 26. 构建与验收
CI Node22：npm ci、test:permissions、personal-ledger、ledger-workbook、test:content-views、npm audit --omit=dev、lint、typecheck、unit test、audit:admin、build。当前基线 CI 成功：https://github.com/alititi-jackie/openaa-app/actions/runs/48125044124 。CI 用占位 Supabase 配置，不连接生产；analytics-db.mjs 仍未列入 CI。Vercel 当前部署、真实 Auth、Storage、RLS、业务回归未独立核验。

## 27. 核查问题与建议（未批准开发）
1. README 将 Next 与 eslint-config-next 均写 16.4.3，实际 Next 16.4.6、eslint-config-next 16.4.3；CI 与迁移章节亦落后于当前账本/DMV/导航测试和迁移。建议同步文档，不盲目升级依赖。
2. DMV state GET 未区分各查询 error 与空数据；POST 先写状态再验证进度大小，DELETE 多次独立写入，可能部分成功。建议验证前置、错误明确及事务化，先核查客户端合并与数据库约束。
3. 导航 currentOrderMatches 查询失败返回 true，且仅按 sort_order 排序，RPC 按 sort_order/名称/id 排序；RPC 仍会完整校验，不能据此断言越权。建议统一排序规则并明确查询错误。
4. 回收站页面在模块权限拒绝前调用部分查询，需核实查询自身权限及 RLS，建议先门禁再取数据；未证实泄露。
5. Header 原生分享取消也回退复制，建议区分 AbortError，避免用户取消后仍复制。
6. Service Worker 激活删除所有该 origin CacheStorage，若以后增加其它缓存须限定命名范围；当前无离线业务缓存。
7. 全新数据库初始化依赖问题已在 README 记录；建议独立建库测试，不动生产。
8. 统一统计独立数据库测试尚未进入 CI；建议评估纳入。
9. 管理角色配置含固定站长邮箱常量，需核查用途是否仅保护所有者而非授权来源；不在公开档案复述地址。
10. 实际 Vercel 部署、生产迁移、账号与四类发布、账本/DMV 跨设备、后台权限及导航排序仍需授权环境验收。以上建议未自动立项。

## 28. 维护与证据索引
README.md、package.json、.github/workflows/ci.yml、app/(site)/page.tsx、components/layout/Header.tsx、BottomNav.tsx、app/(site)/profile/page.tsx、features/posts/README.md、channelConfig.ts、features/navigation/reorder.ts、20261207065000_navigation_arrows.sql、features/admin/adminModules.ts、lib/permissions/admin.ts、features/admins/adminRoleConfig.ts、app/admin/recycle-bin/page.tsx、app/api/dmv/state/route.ts、features/ledger/model.ts/store.ts、features/analytics/README.md、lib/config/featureFlags.ts、public/sw.js、supabase/README.md。完整路由树已读取，未逐行读取全部组件；细节未核实处保留待专项核查标记。变更后同步最新功能表、原表红字、任务状态。

<div style="color:red">2026-12-14 功能表升 V1.1：对照代码 aaf8be9 逐章复核，纠正 §18 题库来源（仓库文件供数、dmv_questions NY 行已清空），§27 改为任务索引（问题已立项 OPENAA-001 至 024），补全依赖清单、底栏构成、跨站模板接口、公开帖子 API、每日发帖上限、DMV 考试规则与分享卡、账本独立 PWA、/app 下载页、JSON-LD 落点、迁移实数 47 等；章节数仍 28。V1.0 原文附于本页。</div>
