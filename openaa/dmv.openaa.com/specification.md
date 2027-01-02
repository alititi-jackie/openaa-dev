# OpenAA DMV · 完整功能表 V1.4

核查日期：2027-01-02（纽约）
仓库：alititi-jackie/openaa-dmv（main）
代码基线：4d00f31a56f22d375ff8f18c4f2015a139ca444e
正式域名：https://dmv.openaa.com/
性质：原完整功能表加本次可靠性专项，专项独立构建、自动化回归与正式部署通过，未逐题人工官方来源复核或真机人工验收。

本次补充：2027-01-02（DMV-010 英文学习入口，代码基线 8bbbac72c522c052e86b11188b4140b851c36979；同日 DMV-003/004/009 及此前专项功能保留）。

## 01. 定位及独立架构
美国驾照知识学习站，按州提供题库、练习、模拟、标志、错题、办事指南。Next.js 16 App Router、React19、TypeScript、Tailwind4；静态题库 TS/JSON，浏览器 localStorage，无登录、云同步、Supabase 或管理后台。独立于主站登录版，不混用题库、凭据、部署或存储。

## 02. 首页与选州
首页标题、安装入口、StateSearch 选州（live 州使用实际题库计数，其他使用配置计数）、生态互链、首次考驾照说明、纽约免登录及主站登录入口、热门题库、FAQ及结构化数据。未上线州不能伪装成完整题库。纽约入口单独处理。

## 03. 公共外壳
app/layout.tsx 统一 Header、Footer、StorageNotice、NavProgress、GlobalNavigationButtons、ServiceWorkerRegister。公共 CSS tokens/layout/header/footer/content/install/floating-navigation/theme；主题配置提前加载，安装及浮动导航后加载。同步脚本固定 UI cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0）；同步品牌、八站名单、grid/share SVG 转 JSON。React 菜单自行管理打开、外部点击、Escape、当前站标记；分享头部使用 oa-icon 与公共SVG，非头部保留学习按钮样式。不得改主站或 Go 首页。

## 04. 路由
七州 /california、/new-jersey、/pennsylvania、/massachusetts、/washington、/texas、/florida；各有 questions/practice/mock-test/signs/wrong-questions/guide。纽约 /ny 及相同六子页为显式独立路由；/new-york 指向主站 /dmv，/dmv 为本站历史入口。另有 /guide、/about、/privacy、/dmv-hours、/driving-test、/practice-test、/traffic-signs、/road-test、/chinese-license、/real-id、各州预定义 SEO slug、404、robots、sitemap。保留既有URL及纽约双入口。新增 /en/ 英文选州、/en/{州}/mock-test、questions、practice、signs、wrong-questions 五类学习入口，纽约路径为 /en/ny；无重复题库，英文学习页复用原组件与资料。

## 05. 题库规模及考试配置
以 scripts/test.mjs 当前回归断言为数量依据（基线CI成功，未独立运行），而非旧README。纽约150、加州263、新泽西193、宾州184、麻州195、华盛顿190、德州180、佛州197，共1562条州题库记录，跨州共享题不视为独立原创题。README 已按 NJ193、PA184 同步。
纽约20题、4标志、总正确≥14且标志≥2；加州36/46两种历史参考练习模式，80%；NJ50/40；PA18/15；MA25/18、25分钟；WA40/32；TX30、70%练习；FL50/40、60分钟练习倒计时。CA/TX/FL ruleStatus practice；其余 verified 为代码维护标签，不代表本次官方政策核验。

## 06. 七州题库组合
state-question-bank.ts 拒绝纽约；live州必须有专属配置。NJ专属+标志+过滤共享；PA只返回 PennDOT 184题，不混共享、不按题干去重（同题干不同图或答案）；MA专属+JOL+过滤共享；WA专属+过滤共享；TX专属+限速+过滤共享；FL过滤专属及补充+已审计150题sharedCoreBank，不再对共享核心应用宽泛过程词过滤；CA走基础题库及扩展。组合去重按ID及归一化题干，保留州特例。不得为统一而破坏题源。

## 07. 纽约独立架构
data/new-york/openaa-ny-dmv-questions-v1.json、new-york-questions.ts、new-york-bank.ts、new-york-english.ts。稳定ID ny-openaa-1至150，概念及题干去重；回归约束150概念、25标志题、全部英文覆盖。new-york-engine.ts 种子组卷4标志+16非标志，再洗牌；双条件判分。通用题库与考试配置明确拒绝ny/new-york。纽约存储命名空间ny，不得迁成new-york。

## 08. 语言
zh/en/bilingual，按州保存；英文覆盖由 dmv-language.ts 判断，选项位置与中文答案索引对应；不能跨州误套同ID图题。普通题库/练习可中文；TX、FL模拟仅en/bilingual、默认en，州页面有正式语言限制提醒。正式政策需官方复核。英文覆盖测试不等于翻译语义审校。英文入口由路径明确选择英文操作界面和默认英文题目，界面与题目语言可独立；英文路径中手动切换题目语言不覆盖原中文入口的州语言偏好。页首 English/中文切换，中文保持原体验；英文页共享本州普通学习、错题及成绩记录。英文导航、题库、随机/顺序练习、模拟考试、倒计时、答题卡、交卷、结果、错误反馈及错题复习均采用共用组件本地化。原关于、隐私仍是中文内容，英文界面明确标注链接；外站办事指南不重复开发。

## 09. 完整题库
QuestionsClient：每页20题，全部/收藏/类别过滤；练习模式先作答后解析并计进度，学习模式直接显示答案不计正确率/完成/错题；模式及语言本地记忆；收藏、掌握、标志图片、进度统计。最新一次答题正确性更新 correct 集合，不是累计尝试次数正确率。标志页可独立记忆模式。

## 10. 随机与顺序练习
PracticeClient 默认随机、可顺序；全部或收藏范围；种子洗牌、前后题、重新开始、即时答案解析、收藏、掌握、自动下一题（1600ms）、按州语言。显示完成数、正确率、收藏数、准备度。准备度=覆盖率×40+最近模拟分/100×40+掌握数/完成数×20，上限100；仅本站学习指标。不新增续练；去除无效 practice-index 写入，刷新默认随机。关闭自动下一题、切换范围和模式、重新开始或手动移动时取消旧定时器，仅实际排定自动跳题才显示提示。

## 11. 通用模拟考试
MockTestClient、exam-config、exam-engine、random-seed；按州模式、题量、配额、判分组卷，CA选择模式后开始；语言限制；答题卡、未答跳转、移动操作、确认交卷、重新组卷、结果、分类成绩、逐题解析、本次错题复习。未答计错；交卷保存错题；仅完整非bilingual考试更新最近成绩，错题复习及中英对照不覆盖成绩。未提交答案内存保存，刷新离开放弃；清理旧resume键。保留既定行为，不擅自加入续考。

## 12. 纽约模拟
NewYorkMockTestClient 共用考试UI，独立组卷与双通过条件，展示总题及标志要求、分类成绩、错题复习、重新组卷；同样仅完整非bilingual考试更新成绩，未提交刷新放弃。不能用通用百分比替代纽约判分。

## 13. 倒计时
ExamTimer 根据 startedAt、当前时间、finishedAt 计算，秒级更新，交卷冻结；MA25分钟、FL60分钟。到0仅提示仍可完成，不强制交卷；错题复习无倒计时。属于训练节奏而非严格限时考试，文案需一致。

## 14. 标志专项
从州实际题库派生，不独立复制题源；QuestionSignImage、sign-library、sign-visuals 及 public/traffic-signs 本地资源。按稳定ID映射、alt、来源及图形语义维护；PA同题干不同图须保留。加州 SOURCES.md 记录来源，MIT代码许可证不自动覆盖素材权利。

## 15. 错题本
练习/模拟错误进入州错题ID集合；WrongQuestionsClient 订阅 storage 及 openaa-dmv-wrong-update；重新答对后标记已会了移除，清空前需确认，仅清当前州待复习错题及 review 的 answered/correct/mastered/favorites 独立记录；保留题库学习进度、普通收藏、成绩和其他州记录。复习使用独立 review 进度命名空间，已复习显示独立累计数而非与当前待复习总数相比，待复习数量单独显示。标记已会须在复习正确作答后移除，即使历史已掌握仍可移除。错题复习不覆盖正式模拟成绩。

## 16. 存储与兼容
browser-storage.ts 封装 localStorage、失败内存Map、失败通知；readIds 去重并过滤非字符串，成绩兼容 exam:last-score、wrong:last-mock-score、last-score。州命名空间及现有ID保留；收藏/answered/correct/mastered/language/auto-next 等本地。无跨设备同步，存储失败或刷新可能丢失内存记录。不要删除真实学习数据做测试。

## 17. 指南及生态
StateGuideLayout、StateHero、StatePracticeLinks、RuleSection、各州 Rules/SEO 内容；综合指南及主题文章、官方机构链接、主站及生态服务互链。指南、费用、证件、语言、考试政策需要定期官方复核；本站不是政府网站。源码存在的页面不等于已逐篇核查内容。

### 关于本站与 OpenAA 品牌（2026-12-26）

/about 统一说明独立八州免费学习、模拟及交通标志、浏览器记录和纽约主站登录版的区别，明确本站非政府部门、正式政策以官方为准；保留 FAQ、结构化数据与纠错链接。Next.js 读取共享中文品牌及八站数据，新增 PR 关于页构建、链接和 sitemap 验证。

本批代码：0e7e5d0ac42d221cb45b9719065f3949f1714fc2（[PR #342](https://github.com/alititi-jackie/openaa-dmv/pull/342)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 18. PWA与缓存
manifest、安装引导、SW注册；openaa-dmv-v1 预缓存首页、manifest、图标；Next哈希资源及图片cache-first，页面network-first、离线回缓存或首页，其余同源GET stale-while-revalidate；跨域不接管，清理仅旧openaa-dmv缓存。已缓存页面可部分离线，非全站预下载。固定版本和同路径图片可能长期陈旧；其他同源GET离线未命中可能返回undefined。与公共network-only策略不同，保留离线价值须先评估。

## 19. SEO与统计
SITE_URL 固定生产域名，环境模板不改变主域。metadata、canonical、OG、Twitter、JSON-LD、robots、sitemap；sitemap列州、纽约及SEO文章，排除external州但显式加入/ny，所有lastModified当前构建时间，需避免虚假更新信号。CONTENT_YEAR=2026，年度更新应与实际内容审查一致。加载主站 analytics/tracker.js，统计由主站维护，本站无统计后台。隐私说明需与真实采集一致。

### MockDMVTest 英文引流站（2027-01-01，已上线）

站长确认 [MockDMVTest.com](https://mockdmvtest.com/) 定位为 OpenAA DMV 的独立全英文 SEO 推广与流量入口，优先获取美国英文搜索用户；MockDMVTest 负责获客，OpenAA DMV（dmv.openaa.com）负责实际题库、练习、模拟考试、交通标志和错题复习，OpenAA 主站仍独立。外站使用独立仓库 [alititi-jackie/mockdmvtest-site](https://github.com/alititi-jackie/mockdmvtest-site)，GitHub Pages 静态部署，不另建完整题库、考试系统、登录或数据库，不作强制跳转。保留有独立实用价值的英文指南与示例题，避免重复内容、关键词堆砌和纯跳转页。

2027-01-01 已验收外站全英文首页、八州独立落地页、五个备考指南及 14 个 sitemap URL；已实际打开八州模拟考试入口，均指向本站对应 `/<州>/mock-test/`，纽约使用 `/ny/mock-test/`，不可改为跳转主站的 `/new-york`。外站 [PR #1](https://github.com/alititi-jackie/mockdmvtest-site/pull/1) 已合并（`3d680c59fee94b4b01030587cc1828484b83e101`），[Pages 部署](https://github.com/alititi-jackie/mockdmvtest-site/actions/runs/53183795496) 通过。Google Search Console 已重新提交站点地图，确认发现 14 个 URL；首页重新抓取申请提交成功，不等于全部收录或保证排名。主要目标词：mock dmv test、dmv mock test、free dmv practice test、dmv permit practice test、dmv written test、dmv test questions and answers、driver's license test、dmv road signs practice test、州名+相应考试关键词。以后优先观察英文搜索曝光、点击、排名及已有统计能力下的导流效果，建议 30/90 天复核。

2027-01-02 已完成 DMV-010：[OpenAA DMV 英文选州](https://dmv.openaa.com/en/)，各州模拟、题库、练习、标志及错题均有英文操作入口；/en/ 及可公开学习页独立 canonical 并纳入 sitemap，英文错题页 noindex。原中文 URL 与主站不变。MockDMVTest [PR #2](https://github.com/alititi-jackie/mockdmvtest-site/pull/2) 已将全站 25 个不同 OpenAA DMV 跳转目的地指向英文选州与八州考试/题库/标志，仍保留原有指南、SEO 内容和 14 个 sitemap URL。[外站正式部署及八州引流链接校验](https://github.com/alititi-jackie/mockdmvtest-site/actions/runs/53318511611) 通过。实际流量、搜索排名及30/90天趋势按已有统计常规观察，不承诺排名。

## 20. 构建与部署
package-lock存在，CI Node24、npm ci、npm test、GITHUB_PAGES=true npm run build（out静态导出、尾斜杠、图片unoptimized）、本地静态服务8091执行 test-shell.mjs 和 run-browser-tests.sh，再上传Pages artifact并部署。main push、PR 及手动触发；统一 npm ci、lint、Node 回归、静态构建、shell 和 Chromium 门禁，PR 不上传/部署，只有 main 验证成功后发布 Pages；分支保护设置未修改或独立确认。README 同步 Node24、题库数量、部署流程。PR #344 [合并前回归](https://github.com/alititi-jackie/openaa-dmv/actions/runs/53316489469) 与 [正式部署](https://github.com/alititi-jackie/openaa-dmv/actions/runs/53316971540) 通过，29 项 Node 回归及本地 153 页构建通过；lint 零错误、16项已有警告。npm audit --omit=dev 报告4个依赖告警（Next.js critical、sharp/source-map-js high、semver moderate），当时另立 DMV-011 评估更新（现已完成，见下）；静态导出并非运行 Next.js 服务端，不据此宣称无风险。英文阶段 [PR #345](https://github.com/alititi-jackie/openaa-dmv/pull/345) [CI 53317396888](https://github.com/alititi-jackie/openaa-dmv/actions/runs/53317396888) 通过：29 Node 项、21 浏览器回归组（含八州英文作答/交卷/评分/复习和原57路线手机/桌面，无页面错误）、194静态页构建；[正式部署53318024768](https://github.com/alititi-jackie/openaa-dmv/actions/runs/53318024768) 通过并逐一 HTTP 核对八州新版英文入口。首轮英文 PR 因确认按钮残留中文未通过；修正后完整通过。

### DMV-011 依赖安全专项（2027-01-02 已发布）

2027-01-02：DMV-011 依赖安全更新完成。Next.js 与 eslint-config-next 16.3.5 → 16.4.5（锁定）；parse5 7.3.0 → 8.1.1；sharp 0.35.4 → 0.35.6、source-map-js 1.2.1 → 1.3.0、semver 7.8.5 → 7.8.6，兼容更新其余告警涉及的传递依赖。npm audit --omit=dev 从4项（1严重、2高、1中）降至0项；完整 npm audit 从16项（2严重、6高、8中）降至0项，以本次审计为准，不宣称永无风险。只修改 package.json 与 package-lock.json，无强制升级、无题库/业务代码/UI/路由/本机记录或数据库变更。PR #346 首次 CI 因 Node 24 内部 undici 网络断言失败，重跑原提交通过；本地194页生成后公共脚本拉取503，重试通过。合并 4d00f31a56f22d375ff8f18c4f2015a139ca444e；PR CI 53320638190 与 main 正式部署 53321138592 均通过。Node 29项、Chromium 21组（含57路线双尺寸、八州英文学习）、194页构建、线上八州英文入口通过；CI lint 0错误16既有警告（本地生成公共脚本另有2警告）。实体设备未人工复测。

[PR #346](https://github.com/alititi-jackie/openaa-dmv/pull/346) · [合并前回归](https://github.com/alititi-jackie/openaa-dmv/actions/runs/53320638190) · [正式部署及线上入口校验](https://github.com/alititi-jackie/openaa-dmv/actions/runs/53321138592)。

## 21. 验收与维护
保留题库稳定ID、州差异、纽约双入口、PA专属184题、语言限制、成绩与本地记录。回归覆盖数量、ID、英文选项、组卷、判分、存储、JSON-LD等；浏览器与真实设备、官方规则、图片来源、缓存升级另验。开发建议列tasks.md，未获确认不施工；本日修改已批准的练习、错题可靠性、测试门禁及英文学习模式，新增英文路径但保留原中文路径，未改变题库、规则、本地学习记录格式或数据库；实体设备未人工复测。
