# OpenAA 主站 · 技术架构

- 审查日期：2026-12-14
- 审查对象：仓库 `alititi-jackie/openaa-app`，HEAD `aaf8be9`（Show total count on single-page channel lists）
- 审查方式：只读代码审查，所有数字为实测（git ls-files / wc / grep），结论均标注文件路径；无法从代码确认的事项明确标注「未确认」。
- 用途：供开发人员了解全貌并评估优化项，可直接转发。

## 背景约束（优化决策的前提）

- OpenAA 是面向美国华人的生活平台，核心版块为招聘（jobs）、房屋（housing）、二手（marketplace）、本地服务（services），加新闻（news）、DMV 题库登录版、导航/地址簿、个人账本（ledger）等。
- 部署在 Vercel，**曾经因 Vercel 超用量被停站**，因此 Vercel 用量（函数调用次数、图片优化计费、带宽）是硬约束：避免 next/image 优化计费、避免高频函数调用、避免大流量经 Vercel 出站。
- 图片走 Supabase Storage 直连（另有 img.openaa.com 图床），不经 Vercel 中转。
- 后端为 Supabase（Auth + Postgres + RLS + Storage），生产项目不在本仓库内，迁移文件在 `supabase/migrations/`。

---

## 1. 总览

### 1.1 技术栈（package.json 实读）

| 层 | 选型与版本 |
| --- | --- |
| 框架 | Next.js **16.4.6**（App Router；注意 README 写 16.4.3，已漂移） |
| UI | React 19.2.6、TypeScript 5.9.3（strict: true）、Tailwind CSS 4.3（PostCSS 插件） |
| 图标/轮播/二维码 | lucide-react 0.556（85 个文件引用）、swiper 12.2（仅 2 处）、qrcode 1.5.4（DMV 分享卡） |
| Excel | `@mui/x-internal-exceljs-fork` 5.0.1（仅个人账本导入导出，`features/ledger/files.ts`） |
| 数据 | @supabase/supabase-js 2.87.1、@supabase/ssr 0.8.0 |
| 工具链 | ESLint 9.39 + eslint-config-next 16.4.3、Node 22（CI）、npm（package-lock 锁定） |
| 测试 | node:test 单元测试 + PGlite（隔离 Postgres）集成测试，见 §8 |

运行时依赖只有 9 个，克制且新；无状态管理库、无 UI 组件库、无 ORM（直接用 Supabase 查询构造器）。

### 1.2 部署方式

- Vercel 托管 Next.js（README 明示；仓库内无 vercel.json，部署配置在 Vercel 后台，**未确认**具体函数区域/用量设置）。
- GitHub Actions CI（`.github/workflows/ci.yml`）：PR 与 main 推送时跑权限集成测试、账本测试、内容浏览测试、npm audit（omit=dev）、lint、typecheck、单元测试、admin 审计脚本、next build。
- PWA：`app/manifest.ts` + `public/sw.js`（service worker 只做 skipWaiting/清缓存，**无离线业务缓存**，README 亦明示）。

### 1.3 仓库规模（实测）

- 跟踪文件 **623** 个；TypeScript/TSX 共 **475 个文件、59,718 行**。
- 按目录（文件数 / 代码行数）：

| 目录 | 文件 | 行数 | 说明 |
| --- | ---: | ---: | --- |
| components/ | 222 | 23,362 | UI 组件（其中 132 个文件带 "use client"） |
| features/ | 133 | 23,054 | 业务逻辑：查询、Server Actions、校验、映射 |
| app/ | 106 | 7,991 | 路由层：72 个 page.tsx、16 个 route.ts（含 auth callback） |
| supabase/ | 50 | 5,734 | 47 个 SQL 迁移 + config.toml |
| lib/ | 27 | 4,455 | 基础设施（含生成的 database.ts 3,197 行） |
| tools/ | 18 | 4,218 | 历史内容导入/清理脚本（archive） |
| tests/ | 19 | 1,175 | 11 个单元测试 + 5 个集成测试 |
| docs/ | 19 | 1,634 | 架构/权限/SEO 等文档 |
| public/ | 12 | — | 图标、og 图、sw.js、analytics/tracker.js |
| data/ | 1 | — | DMV 题库 JSON（158KB，150 题双语） |
| scripts/ | 2 | 192 | admin 审计、超管 bootstrap SQL |

---

## 2. 目录结构地图

### 2.1 app/ 路由全表

路由分三组：`(site)` 前台（route group，不占 URL）、`admin` 后台、`api` 接口；另有 `auth/callback`。

**前台页面（56 个 page.tsx）**

| 路径 | 说明 |
| --- | --- |
| `/` | 首页（revalidate 300） |
| `/jobs`、`/housing`、`/marketplace`、`/services` | 四大版块列表（revalidate 300） |
| `/jobs/[id]` 等四版块详情 | force-dynamic（见 §7 风险点） |
| `/jobs/publish`、`/jobs/edit/[id]` 等 ×4 版块 | 发布/编辑（登录） |
| `/news`、`/news/[slug]` | 新闻列表/详情（revalidate 300） |
| `/dmv`、`/dmv/practice`、`/dmv/questions`、`/dmv/mock-test`、`/dmv/sign-test`、`/dmv/wrong-questions`、`/dmv/tickets`、`/dmv/progress` | DMV 登录版（全部 force-dynamic，登录门禁） |
| `/search` | 聚合搜索 |
| `/navigation`、`/navigation/my`、`/directory` | 导航页、我的导航、地址簿 |
| `/ads/[slug]` | 广告落地页（force-dynamic） |
| `/login`、`/register`、`/forgot-password`、`/reset-password`、`/auth-required` | 认证 |
| `/profile` 及 `/profile/{edit,posts,favorites,recent,notifications,security,business,directory,ledger,ledger/guide}` | 用户中心（账本在 profile/ledger） |
| `/about`、`/contact`、`/feedback`、`/privacy`、`/terms`、`/community-guidelines`、`/legal/consent`、`/app`、`/report/[id]` | 静态/法务/举报 |

**后台页面（15 个，全部 force-dynamic）**：`/admin`（重定向 dashboard）、`dashboard`、`home`（首页运营）、`navigation`、`ads`、`news`、`user-posts`、`user-posts/[id]`、`users`、`admins`、`messages`、`analytics`（流量中心）、`audit-logs`、`recycle-bin`、`recycle-bin/[type]/[id]`。

**API routes（15 个 + auth callback）**

| 路径 | 用途 |
| --- | --- |
| `/api/analytics/page-view` | 全站（含子站）页面浏览采集写入 |
| `/api/posts`、`/api/posts/[id]/contact`、`/api/posts/view-display` | 帖子列表、联系方式揭示、浏览量展示开关 |
| `/api/news/views` | 新闻浏览量 |
| `/api/search` | 搜索接口 |
| `/api/favorites` | 收藏 |
| `/api/reports` | 举报提交（带限流） |
| `/api/support/tickets` | 客服工单（带限流） |
| `/api/dmv/state`、`/api/dmv/attempts` | DMV 学习状态/考试记录同步 |
| `/api/ads` | 广告投放数据 |
| `/api/auth/session` | 会话查询 |
| `/api/admin` | 管理员身份查询（requireAdmin） |
| `/api/home/static-template` | 首页静态模板（revalidate 300，供子站复用） |
| `/auth/callback` | OAuth/邮件确认回调 |

**特殊文件**：根 `layout.tsx`、`(site)/layout.tsx`（含站点 JSON-LD 与浏览采集组件）、`admin/layout.tsx`、`globals.css`（仅 45 行，Tailwind 4 入口）、`sitemap.ts`、`robots.ts`、`manifest.ts`、`not-found.tsx`、`admin/not-found.tsx`。无 loading.tsx / error.tsx（未发现）。

### 2.2 components/（222 文件）

按域分目录，最大的是 `posts/`（42）、`admin/`（37）、`dmv/`（25）、`home/`（15）、`forms/`（13，含 PostForm 584 行、ImageUploader 客户端压缩）、`profile/`（12）、`common/`（12）、`navigation/`（10）、`news/`（9）、`layout/`（9）。根部两个散件：`BackToTopButton.tsx`、`PageTitleCard.tsx`。

### 2.3 features/（133 文件）

业务层，与 components 按域对应：`posts/`（28 文件，四版块共享的查询/发布/后台逻辑）、`news/`（11）、`navigation/`（10）、`ledger/`（9，个人账本）、`dmv/`（7）、`home/`（6）、`notifications/`、`messages/`、`analytics/`、`ads/`（各 5），以及 favorites、directory、admin-home、users、site-menu、image-cleanup、auth、admins、settings、search、reports、channels、audit-logs、admin、support、seo。约定见 `features/README.md`：页面在 app/ 组装，UI 在 components/，业务查询与 Server Actions 在 features/，权限与基础设施在 lib/。22 个文件带 `"use server"`（Server Actions 入口）。

### 2.4 lib/（27 文件）

- `lib/supabase/`：四种客户端（见 §3.2）+ `database.ts`（生成的表类型，3,197 行，勿手改）+ `types.ts`、`profile.ts`。
- `lib/permissions/`：`admin.ts`（管理员判定/模块权限）、`adminAuditLog.ts`。
- `lib/seo/`：`siteConfig.ts`（域名/canonical 规则）、`metadata.ts`（统一 metadata 构造）、`jsonLd.ts`、`toolShare.ts`。
- `lib/auth/`：确认邮件、错误文案、密码策略、重定向。
- `lib/config/`：`featureFlags.ts`（邮箱+Google 登录开，Apple/微信/手机关）、`env.ts`。
- `lib/rateLimit/server.ts`、`lib/validation/url.ts`、`lib/utils/cn.ts`、`lib/displayName.ts`、`lib/constants/`。

### 2.5 supabase/（50 文件）

`migrations/` 共 47 个 SQL：001–033 为序号命名（基线 schema、RLS、加固、种子数据、统计、限流、分析等），其后为时间戳命名（2026-10 至 2026-12：账号/帖子权限保护、内容浏览、个人账本 5 个、DMV 学习表 4 个、导航箭头）。无 Edge Functions 目录（`supabase/functions/` 不存在）——后端逻辑全在 Next.js 服务端 + Postgres 函数/RLS。

### 2.6 其余

- `data/dmv/openaa-ny-dmv-questions-v1.json`：DMV 题库唯一数据源（文件供数，不走数据库）。
- `scripts/`：`audit-admin-backend.ts`（CI 中运行）、`bootstrap-super-admin.sql`。
- `tools/archive/`：历史内容导入（898 行）、演示帖清理等一次性脚本。
- `tests/`：见 §8。
- `docs/`：18 份主题文档 + `docs/ai/OPENAA_KNOWLEDGE_BASE.md`，覆盖架构、RLS、权限、SEO 策略、图片策略等，维护较认真。
- 根目录：`proxy.ts`（Next 16 的 middleware 改名，Supabase 会话刷新）、`next.config.ts`、`.env.example`。

---

## 3. 数据层

### 3.1 Supabase 表（从迁移归纳，约 62 张）

- **帖子域**：`posts`（四版块共用主表）+ `post_details_jobs/housing/marketplace/services`（分版块详情表）+ `post_images`、`post_contacts`、`post_stats`、`post_views`、`post_reports`、`post_admin_events`。
- **用户域**：`profiles`、`business_profiles`、`user_settings`、`user_favorites`、`user_blocks`、`user_consents`、`user_auth_identities`、`user_security_logs`、`account_deletion_requests`、`personal_directory_items`、`user_navigation_links/settings`。
- **管理员域**：`admin_roles`、`admin_permissions`、`admin_role_permissions`、`admin_module_permissions`、`admin_user_permissions`、`admin_user_modules`、`admin_user_exemptions`、`admin_audit_logs`（细粒度 RBAC）。
- **内容运营**：`news_posts`、`news_categories`、`news_stats`、`ads`、`home_banners`、`home_sections`、`latest_ticker*`（3 张）、`navigation_categories/links`、`top_quick_links`、`site_settings`、`feature_flags`、`cities`、`image_assets`。
- **互动**：`notifications`、`notification_templates`、`support_tickets`、`support_ticket_events/settings`、`search_logs`。
- **统计**：`site_page_views`、`rate_limits`。
- **DMV**：`dmv_question_states`、`dmv_practice_progress`、`dmv_exam_attempts`、`dmv_user_preferences`（另有 dmv_questions 等旧表，题库已改文件供数，旧表是否仍在用**未确认**）。
- **账本**：`personal_ledger_entries`、`ledger_book_undo`、`ledger_import_undo`。

Postgres 函数约 28 个：权限判定（`is_admin`、`has_admin_permission`、`has_admin_module`、`is_super_admin` 等）、浏览计数（`record_post_view`、`count_content_page_view`）、统计聚合（`get_unified_analytics` 等）、限流（`consume_rate_limit`）、账本事务（`save_personal_ledger` 等）。RLS：161 条 `create policy`，基线 + 多轮加固迁移。

### 3.2 四种 Supabase 客户端（lib/supabase/）

| 客户端 | 文件 | 用途 | 引用文件数 |
| --- | --- | --- | ---: |
| Server（anon + cookie 会话） | `server.ts` | 登录态服务端取数/写，受 RLS 约束 | 65 |
| Public（anon，无会话，fetch 缓存） | `public.ts` | 公开内容取数，默认 force-cache + revalidate 300，1.5s 超时 | 10 |
| Admin（service role，绕 RLS） | `admin.ts` | 后台/系统写入，`server-only` 保护 | 24 |
| Browser | `client.ts` | 客户端组件直连（收藏、DMV 状态等） | 12 |

模式清晰：公开页走 Public 客户端吃 Next fetch 缓存；登录态走 Server 客户端；service role 只在服务端且 24 个文件引用（多为 adminActions 与采集/工单接口）。

### 3.3 缓存与 revalidate 策略

- ISR 300 秒：首页、四版块列表、新闻列表/详情、导航页、`/api/home/static-template`。
- Public 客户端 fetch 默认 `force-cache` + `revalidate: 300`（`lib/supabase/public.ts`），sitemap 查询单独 revalidate 3600。
- `unstable_cache` 仅 1 处：站点菜单（`features/site-menu/queries.ts`）。
- 写操作后 `revalidatePath` 失效（各 adminActions、reports/tickets 接口）。
- **force-dynamic 共 56 处**：全部后台页、用户中心、发布/编辑、DMV、登录页属合理；但**四版块帖子详情页与广告详情页也是 force-dynamic**（见 §7 P1）。
- sitemap 路由本身 force-dynamic（查询层有 3600 缓存兜底）。

### 3.4 图片存储与引用

- Supabase Storage 四个 bucket：`post-images`、`news-cover-images`、`ad-images`、`avatars`；另引用 img.openaa.com 图床（新闻封面等）。
- 上传前客户端压缩：`components/forms/ImageUploader.tsx` 用 canvas 多档尺寸/质量压到目标体积再经 Server Action 上传（`features/posts/actions.ts` 校验大小与扩展名）；Server Actions body 上限 6mb（next.config）。
- 展示：`next/image` 仅 6 个文件 20 处使用，普通 `<img>` 25 处；next.config 的 `images.remotePatterns` 放行 img.openaa.com 与 Supabase 域名——**即 next/image 优化是开启状态**（见 §7 P1）。

---

## 4. 认证与权限

- 登录方式：邮箱密码 + Google OAuth（`lib/config/featureFlags.ts`；Apple/微信/手机开关关闭）。回调 `app/auth/callback/route.ts`；新用户 profile 由 DB 触发器 `handle_new_auth_user_profile` 创建。
- 会话：`proxy.ts` → `lib/supabase/middleware.ts` 在几乎每个请求上 `auth.getUser()` 刷新会话（matcher 仅排除静态资源与 page-view 接口）。**这是函数调用热点，见 §7。**
- 管理员判定：`lib/permissions/admin.ts` 的 `requireAdmin()` 查 `admin_roles`（is_active）+ `profiles.status='active'`；细粒度权限经 RPC `has_admin_permission` / `has_admin_module` 与 DB 函数同源。后台页面统一用 `AdminAuthGate` 组件包裹（逐页核对 15 个后台页均有门禁；但 `app/admin/layout.tsx` 本身不做校验，靠每页自觉，见 §10 P2）。
- 数据层防线：RLS 161 条策略 + 服务端校验双写（features/README 明示原则）；权限集成测试用 PGlite 在 CI 验证（`tests/integration/account-post-permissions.mjs`）。
- 限流：`lib/rateLimit/server.ts` + DB `consume_rate_limit`，用于 page-view 采集、举报、工单接口。
- 审计：`admin_audit_logs` + `lib/permissions/adminAuditLog.ts`。

---

## 5. 核心模块

### 5.1 四大版块（jobs/housing/marketplace/services）

共享一套帖子系统：`features/posts/`（28 文件）以 `post_type` 区分，`channelConfig.ts` 定义各版块字段/分类，列表查询 `queries.ts`（859 行，含 ilike 搜索与筛选）、发布/编辑 Server Actions `actions.ts`（605 行）、后台 `adminQueries.ts`（1,197 行，全仓第二大文件）+ `adminActions.ts`（1,061 行）。详情页组装上下文（上一篇/下一篇/相关推荐）在 `getPublicPostDetailContext`：先查帖子，再拉同版块最近 80 条在内存里算相邻与相关（见 §10 P2）。联系方式经 `/api/posts/[id]/contact` 揭示（防爬）。浏览量由全局采集统一写（`PostViewTracker` 只读展示）。

### 5.2 新闻

`features/news/`（11 文件）+ `components/news/`（9 文件，含 931 行的 NewsAdminForm）。列表/详情 ISR 300；正文渲染为纯文本段落+小标题+链接（无 Markdown 图片）；浏览量 `/api/news/views`；详情页带 Article + Breadcrumb JSON-LD。

### 5.3 DMV 登录版

题库文件供数（`data/dmv/*.json`，`features/dmv/questions.ts` 服务端 import，158KB JSON 进服务端包、不下发客户端全量——各练习页服务端取题后传给客户端组件）。学习状态云同步：`/api/dmv/state`（212 行）、`/api/dmv/attempts`；收藏/错题/进度/语言偏好存 Supabase 四张表。未登录门禁弹窗引导去登录或免登录版（dmv.openaa.com）。分享卡用 qrcode 生成。

### 5.4 后台 admin

15 页覆盖内容（帖子/新闻/用户）、运营（首页/导航/广告/消息/工单）、系统（管理员授权、审计日志、回收站、流量中心）。回收站统一处理帖子/新闻/通知等软删除恢复，含图片清理（`features/image-cleanup/`）。流量中心聚合 openaa.com 及子站 page-view（`features/analytics/`，采集脚本 `public/analytics/tracker.js` 被子站引用，数据回 POST 到主站接口）。

### 5.5 搜索

`/search` + `/api/search`，`features/search/queries.ts` 聚合帖子/新闻/导航；帖子搜索为 `title/summary/body/category/subcategory` 五列 `ilike '%词%'` OR（`features/posts/queries.ts:199`），无全文索引/trigram 线索（迁移中未发现 pg_trgm，**未确认**生产库是否另有索引）。

### 5.6 发布流程与图片上传

登录 → PostForm（584 行，四版块共用，含草稿恢复 DraftRestoreBanner）→ ImageUploader 客户端压缩 → Server Action 校验（大小、扩展名、字段校验 `features/posts/validators.ts`）→ 写 posts + 详情表 + post_images，图片入 `post-images` bucket。匿名发帖有专门迁移支持（032）与展示规则。

### 5.7 其他模块

个人账本（`features/ledger/` 9 文件 2,618 行，含 Excel 导入导出、撤销、多账本，独立子系统体量）；导航/地址簿（`features/navigation/` 10 文件 + directory）；通知、收藏、举报、工单、广告位、站点菜单（unstable_cache）。

---

## 6. SEO 现状

- **Metadata**：72 个页面中 73 处 metadata 声明（`generateMetadata`/`export const metadata`，含 layout），统一经 `lib/seo/metadata.ts` 的 `buildPageMetadata` 生成 title/description/canonical/OG；后台与用户中心页带 noIndex。
- **Canonical**：`lib/seo/siteConfig.ts` 强制主域名 openaa.com（www/ny/openaa.app 等别名归一化），canonical 恒指向 openaa.com。
- **Sitemap**：`app/sitemap.ts` 动态生成：静态路由 + 全部已发布新闻（slug）+ 四版块公开帖子（上限 45,000 条，500/页分页拉取，查询缓存 3600 秒）。注意帖子只收默认城市（纽约）slug。
- **Robots**：`app/robots.ts`，allow /，disallow noindex 前缀（admin/profile 等，清单在 siteConfig）。
- **结构化数据**：站点级 JSON-LD（`(site)/layout.tsx`）、新闻 Article+Breadcrumb、DMV 页结构化数据（`features/dmv/structuredData.tsx`）；帖子详情页未发现 JobPosting 等版块级结构化数据（**未确认**是否在组件内生成——grep 仅命中上述 4 处）。
- 详情页 force-dynamic 对 SEO 本身无碍（服务端渲染），但影响抓取成本与缓存（见 §7）。

---

## 7. 性能与 Vercel 用量风险点

站长约束重申：Vercel 曾因超用量停站。以下按用量影响排序。

### 7.1 函数调用热点

1. **帖子详情页 force-dynamic**（`app/(site)/{jobs,housing,marketplace,services}/[id]/page.tsx`、`ads/[slug]/page.tsx`）：每一次详情页访问（含搜索引擎爬虫）都是一次 Vercel 函数调用 + 至少 2 次 Supabase 查询（帖子 + 80 条上下文）。详情页通常是分类信息站流量大头。数据本身走 Public 客户端 fetch 缓存（300 秒），但页面渲染不缓存。改 ISR（revalidate 300 + 编辑/删除时 revalidatePath，现有 adminActions 已有失效机制可复用）可把绝大多数访问挡在 CDN。需注意：页面含管理员返回链接（`getAdminPostReturnHref` 读 searchParams）与登录态元素，改造时需把个性化部分拆到客户端或 Suspense 动态洞。
2. **proxy 中间件全站 getUser**（`proxy.ts` + `lib/supabase/middleware.ts`）：matcher 覆盖除静态资源外的几乎所有请求，每个请求都调一次 Supabase Auth 校验/刷新会话。公开列表/详情/新闻页的匿名访问也付这个成本（函数调用 + Auth 请求）。可优化为：无 auth cookie 时直接放行；或仅对需登录路径（profile/admin/publish 等）执行刷新，公开路径跳过。注意 Supabase SSR 会话刷新语义，改造需回归登录态。
3. **页面浏览采集**（`public/analytics/tracker.js` → `POST /api/analytics/page-view`，146 行，service role 写库 + 限流检查）：八个家族站点（OpenAA、Go、EN、Nav、DMV、Tools、Box、Number）实际页面浏览都打一次主站 Vercel 函数并写一行 DB。这是自建统计的固有成本，但量级随全站流量线性增长。可选优化：客户端采样/批量合并、只记路径聚合（DB 侧已有 unified analytics 聚合函数）、或把采集端点迁到 Supabase Edge Function/直连 RPC 绕开 Vercel。`SitePageViewTracker` 在主站内同样触发。
4. **sitemap force-dynamic**（`app/sitemap.ts`）：每次抓取都执行函数（查询层有 3600 秒 fetch 缓存，DB 压力小，但函数调用照付）。改 `export const revalidate = 3600` 即可。
5. 新闻浏览量、帖子浏览展示等小接口（`/api/news/views`、`/api/posts/view-display`）为客户端逐页请求，量级小于上述三项，但可合并进页面数据或延长缓存。

### 7.2 图片

- `next/image` 优化开启（remotePatterns 放行 Supabase 与 img.openaa.com），20 处 `<Image>` 使用。**Vercel 图片优化按转换次数计费**，与站长约束冲突；且上传时已在客户端压缩到目标体积，服务端再优化收益有限。建议给这些 Image 加 `unoptimized` 或全局 `images.unoptimized: true`，图片直连 Supabase/img 域名出站，Vercel 只出 HTML。改前确认现有 sizes/响应式 srcset 依赖（全仓 `sizes=` 仅 5 处，依赖度低）。
- 普通 `<img>` 25 处已是直连，符合约束；两套并存，建议统一策略并写进 docs/IMAGE_STRATEGY.md。

### 7.3 客户端包体积线索

- 132 个 "use client" 文件；大客户端组件：`DmvHomeClient.tsx` 667 行、`DmvMockTestClient.tsx` 541 行、账本 `Ledger.tsx` 800 行 + `Transfer.tsx` 713 行。
- `@mui/x-internal-exceljs-fork`（ExcelJS 量级，数百 KB）经 `features/ledger/files.ts` 静态 import，账本页 `Ledger` 组件直接引用——**未确认**是否已动态 import 分包；若未，账本页首屏包会显著变大。建议 `next/dynamic` 或动态 `import()` 仅在导入/导出时加载。
- swiper 仅首页横幅与详情图轮播 2 处，可评估用 CSS scroll-snap 替代以减包（收益中，风险低）。
- lucide-react 85 文件引用，具名导入可 tree-shake，问题不大。
- DMV 题库 JSON 158KB 服务端 import，不进客户端包（questions.ts 带 server-only），但练习页把题目数据传给客户端组件，单页 payload 需留意（**未实测**传输体积）。

### 7.4 大文件清单（实测行数 Top 15，TS/TSX）

| 行数 | 文件 |
| ---: | --- |
| 3,197 | lib/supabase/database.ts（生成文件，正常） |
| 1,197 | features/posts/adminQueries.ts |
| 1,061 | features/posts/adminActions.ts |
| 931 | components/news/NewsAdminForm.tsx |
| 898 | tools/archive/import-legacy-content.ts（一次性脚本） |
| 859 | features/posts/queries.ts |
| 852 | components/ads/AdminAdsManagement.tsx |
| 825 | features/home/queries.ts |
| 800 | features/ledger/Ledger.tsx |
| 793 | features/admin-home/actions.ts |
| 713 | features/ledger/Transfer.tsx |
| 694 | features/dmv/tickets.ts |
| 667 | components/dmv/DmvHomeClient.tsx |
| 634 | features/ads/adminActions.ts |
| 606 | components/directory/DirectoryManager.tsx |

### 7.5 重复代码线索

- 后台管理组件呈同构模式（Admin*Management.tsx 多个 450–850 行：ads/news/posts/messages/users），列表/筛选/分页/批量操作逻辑疑似各写一份，可抽共享表格/筛选组件（与家族站「先查通用组件」原则一致）。
- 四版块详情/发布/编辑页为薄封装共用 posts 逻辑，这点做得好，无重复。
- `features/posts/` 内 queries/adminQueries/actions/adminActions 四个大文件职责有交叉（公开查询与后台查询各一份 select 拼装），拆分时一并梳理。

---

## 8. 代码质量

- **TypeScript**：strict 开启；全仓 `: any`/`as any` **0 处**（实测），TODO/FIXME **0 处**，console.* 32 处（多为服务端错误日志），ts-ignore/eslint-disable 合计 27 处。质量纪律明显高于一般项目。
- **Lint**：eslint-config-next 的 core-web-vitals + typescript 两套，无自定义规则。
- **测试**：单元测试 11 个文件（node:test，`npm test`）：分析采集/时区、DMV 成绩与分享卡、导航筛选、新闻正文链接、帖子表单校验、浏览展示、站点菜单、工具分享、校验。集成测试 5 个（PGlite 隔离库）：账号/帖子权限、个人账本、账本 Excel、内容浏览、分析 DB。CI 全跑 + build + audit。**缺口**：无组件测试、无 E2E（发布/登录/审批等核心流程靠人工验收，README 亦提醒「构建成功不等于流程验收」）。
- **依赖**：9 个运行时依赖，版本新（Next 16.4.6、React 19.2.6）；无明显过时/重复依赖。`@mui/x-internal-exceljs-fork` 是 MUI 内部 fork 包，长期维护风险需留意（上游可能停更），且体积大（见 §7.3）。
- **死代码线索**：`tools/archive/` 一次性导入脚本 4,218 行仍在仓内（可归档移出或标注）；DMV 旧表（dmv_questions 等）与文件供数并存，表是否仍被引用**未确认**；README 版本号与 package.json 漂移（16.4.3 vs 16.4.6）。

---

## 9. 安全面（代码层面，未做渗透）

- **密钥管理**：环境变量注入（`.env.example` 只有占位符）；service role 仅在 `lib/supabase/admin.ts` 读取且带 `server-only`；全仓扫描硬编码密钥特征（JWT/sk-/AKIA/PEM 头、password/secret 字面量赋值）**0 命中**。本档案不含任何密钥值。
- **响应头**（next.config.ts）：X-Frame-Options DENY、nosniff、Referrer-Policy、Permissions-Policy 已设，poweredByHeader 关；**无 Content-Security-Policy**。
- **管理员接口**：`/api/admin` 有 requireAdmin；后台页逐页 AdminAuthGate；后台写操作走 adminActions + 权限 RPC + 审计日志。service role 客户端 24 个文件引用，均在服务端路径。
- **输入校验**：帖子字段校验在 `features/posts/validators.ts` + 表单校验测试覆盖；URL 校验 `lib/validation/url.ts`；举报/工单接口带限流。
- **上传校验**：`features/posts/actions.ts` 校验文件大小（上限见 imageConfig）与扩展名，contentType 取自 `file.type`（客户端可伪造）；**未发现文件头魔数校验**，建议服务端按魔数复核图片类型（bucket 若为公开读，伪造类型文件的影响主要是存储滥用与内容托管风险）。
- **RLS**：161 条策略 + 权限集成测试，防线完整；生产库策略与迁移文件是否一致**未确认**（需连库核对，不在本审查范围）。

---

## 10. 优化建议清单

### P1（直接关系 Vercel 用量与停站风险）

1. **帖子详情页改 ISR**问题：四版块详情 + 广告详情 force-dynamic，每次访问（含爬虫）都跑函数。证据：`app/(site)/{jobs,housing,marketplace,services}/[id]/page.tsx`、`ads/[slug]/page.tsx`。改法：revalidate 300 + 编辑/删除/上下架时 revalidatePath 失效；管理员返回链接等个性化元素拆客户端。收益：详情流量大头转 CDN 缓存，函数调用量级下降。风险：中（需处理登录态元素与失效时机，回归四版块详情）。
2. **proxy 中间件按需刷新会话**问题：几乎每请求 auth.getUser()。证据：`proxy.ts`、`lib/supabase/middleware.ts`。改法：无 auth cookie 直接放行；公开路径（列表/详情/新闻/导航）跳过刷新，仅登录相关路径执行。收益：匿名流量不再付函数+Auth 成本。风险：中（会话刷新语义需回归：登录保持、过期跳转）。
3. **关闭 next/image 优化**问题：图片优化按次计费且上传已客户端压缩。证据：`next.config.ts` images.remotePatterns、20 处 `<Image>`。改法：`images.unoptimized: true` 或逐处 unoptimized，图片直连 Supabase/img 域名。收益：消除图片优化计费与 Vercel 图片带宽。风险：低（确认 5 处 sizes 依赖与 LCP 图尺寸，上传压缩已保证体积）。
4. **浏览采集端点降本**问题：八站实际页面浏览 POST 主站函数写库；2027-01-01 站长确认继续现有轻量采集，以下仅为历史备选方案，现阶段不实施。证据：`public/analytics/tracker.js`、`app/api/analytics/page-view/route.ts`。改法（三选一）：客户端采样（如 1/5）或批量合并；采集迁 Supabase Edge Function/RPC 直连；或只保留聚合计数。收益：函数调用随流量线性项被砍。风险：低-中（统计口径变化需站长确认）。

### P2（性能/可维护性/安全加固）

5. **sitemap 路由改 revalidate 3600**证据：`app/sitemap.ts` force-dynamic。改法：一行配置。收益：爬虫抓取不再跑函数。风险：低。
6. **搜索加索引**：五列 ilike '%词%' 全表扫描风险（`features/posts/queries.ts:199`）。改法：pg_trgm GIN 索引或 tsvector 全文检索（中文需分词评估，trigram 对中文子串更友好）。收益：帖子量增长后搜索不拖垮 DB。风险：中（迁移+查询改写，先 EXPLAIN 实测）。
7. **详情上下文查询瘦身**：为上一篇/下一篇/相关拉 80 条帖子（`getPublicPostDetailContext`）。改法：相邻帖用 created_at 范围查询各 1 条（已有 getAdjacentPublicPost 兜底逻辑可转正），相关推荐单独 limit 查询。收益：详情页 DB 行数与 payload 下降。风险：低-中。
8. **ExcelJS 动态加载**：账本 files.ts 静态 import 大包。改法：导入/导出时动态 import。收益：账本页首屏包减小。风险：低。
9. **后台门禁收口到 layout**：`app/admin/layout.tsx` 不校验、靠 15 页逐页 AdminAuthGate（当前逐页核对均有）。改法：layout 统一 requireAdmin，页面只做模块级权限。收益：新增后台页不会漏门禁。风险：低。
10. **上传魔数校验**：服务端按文件头复核图片类型，不只信扩展名/file.type（`features/posts/actions.ts` 及 news/ads 上传同理）。风险：低。
11. **补 CSP 响应头**：next.config headers 增加 Content-Security-Policy（先 report-only 观察再 enforce，注意 Supabase/img 域名与内联 JSON-LD）。风险：中（配置不当会误伤资源加载）。
12. **核心流程 E2E 冒烟**：登录、发布、编辑、审批、DMV 做题各一条 Playwright 冒烟进 CI。收益：替代部分人工验收。风险：低（投入工时）。

### P3（清理与长期）

13. **大文件拆分**：adminQueries/adminActions/NewsAdminForm/Home queries 按子域拆分（§7.4 清单），降低改动冲突。风险：低（纯重构，需测试兜底）。
14. **后台管理组件抽共享件**：Admin*Management 同构逻辑抽通用表格/筛选/分页组件。风险：中。
15. **swiper 替代评估**：仅 2 处使用，CSS scroll-snap 可替代减包。风险：低。
16. **归档 tools/archive 与旧 DMV 表**：一次性脚本移出主仓或标注归档；确认 dmv_questions 等旧表无引用后在迁移中清理。风险：低（先确认生产无引用）。
17. **文档防漂移**：README 版本号改为引用 package.json 或 CI 校验；图片策略（next/image 与 img 并存）写明统一口径。风险：低。
18. **帖子详情结构化数据**：jobs 详情加 JobPosting、housing 加 Offer 等 JSON-LD，提升搜索富结果机会。风险：低（注意 Google 规范字段必填项）。

---

## 附：审查边界

- 本档案基于仓库代码静态审查，未连接生产数据库、未查 Vercel 后台用量、未做线上抓取验证；标注「未确认」项需在对应环境核实。
- 仓库规模与行数为 HEAD aaf8be9 实测；后续提交会使数字变化。


## 2027-01-01 访问统计专项补充

主站访问概览新增只读用户统计 RPC 与按需分页；八站统一采集沿用 site_page_views、rate_limits、get_unified_analytics。数据库扩展白名单及 RPC，不新增表、心跳或轮询；生产迁移与实际部署验证见完整功能表第23节。其余架构数量与建议为历史核查快照，不代表已重新全量审计。

## 2027-01-01 主站维护专项补充

实际变更以 V1.4 功能表为准：排序不再做重复前置查询，回收站模块鉴权先于资源读取，三个分享入口共用取消/回退逻辑，帖子、新闻、广告统一服务端文件签名核验；原“未发现魔数校验”是历史审查结果。DMV 新增两个调用者权限原子 RPC 与清空代次，无新表、无额外心跳。新库独立生成工具及完整49条迁移 PGlite 测试已通过；不重放生产历史。旧优化建议是否保留以 tasks.md 为准，未重新全量审计架构。
