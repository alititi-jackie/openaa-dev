# OpenAA Tools 工具库 · 完整功能表 V1.2

核查日期：2027-01-02（纽约）
仓库：alititi-jackie/openaa-tools（main）
代码基线：9ce8f1406fa18260c2a1b9f7fda2204be2aae60c
正式域名：https://tools.openaa.com/
性质：保留原完整功能表，隐私及缓存专项源码、独立构建、自动回归及发布通过；未逐项计算、逐篇攻略审校或人工真机验收。

本次补充：2026-12-26（仅关于本站及共享品牌功能，其他功能保留上次核查基线）。

## 01. 定位及架构
美国华人免费中文在线工具库，Astro 7.3.5 静态HTML、TypeScript6、浏览器按需JS，无登录、业务数据库或跨设备自动同步。外部查询、统计及链接需要联网。独立于Box和主站登录工具；不混用存储或凭据。

## 02. 工具注册与路由
src/data/tools.json 唯一注册表，62个工具、7类；tools.ts 提供分类及关联工具，相关工具优先跨类映射、同类及热门补足，目标6–8个。动态 [...route].astro 按path生成，构建读取features/<id>.html；life-ledger使用独立页面。保留已有URL，四个DMV历史.html路径由postbuild转换为实际文件。/tools/不是目录入口。

## 03. 首页
唯一目录/，搜索及分类参数category/q，清除搜索、匹配数量、空状态、跨分类结果、最近使用、收藏、生态链接。美国生活中旧开支/汇率工具排在后面。DMV分类额外外链题库卡不属于62个注册工具。首页描述仍提OCR，但注册表无该工具，待修正。

## 04. 七分类及全部工具清单
美国生活（9）：nyc-attractions纽约景点、brand-stores品牌店、life-ledger生活收支账本、expense-record开支记录、usd-rmb汇率记录、area-code区号、zip-code邮编、china-us-time中美时间、us-holidays美国节日。
日常生活（21）：qr-generator、age、bmi-calculator、chinese-converter、clothing-size、countdown、time-calculator、date-difference、discount、gpa-calculator、kinship、lunar-calendar、mattress-size、mortgage、mortgage-prepay、password-generator、qr-decoder、random-picker、rent-vs-buy、shoe-size、word-counter。
图片（2）：image-compressor、image-converter。
DMV证件（4）：6-points-calculator、document-checker、real-id-checker、real-id-vs-standard-vs-enhanced。
汽车（5）：parking-qr、car-monthly-cost、car-payment、gas-cost、mpg。
单位换算（8）：area、distance、hp-kw、length、psi-bar、temperature、volume、weight。
工资理财（13）：401k-calculator、compound-interest、credit-card-payoff、currency、hourly-to-salary、overtime-pay、salary-calculator、sales-tax、savings-cd、split-bill、take-home-pay、tip-calculator、us-tax-estimator。
除美国生活中的五个/usa/工具及DMV四件套外，注册路径为/tools/<id>/。以上为注册清单，不代表每项交互均已人工验收。

## 05. 公共外壳及交互
BaseLayout统一Header/Footer、metadata、主题、公共CSS、安装、进度、actions、浮动导航、toast；ToolLayout统一面包屑、收藏、正文、相关攻略、相关工具、生态推荐、返回及分享；GuideLayout生成攻略。同步脚本固定UI cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0），本地同步品牌及八站名单。site.ts仍自行绑定菜单及分享，需核查与公共actions重复绑定。独立生活账本不使用BaseLayout，保留专用移动布局、Header、独立进度/分享及SEO；不可直接覆盖其特殊交互。

## 06. 通用计算器
features/calculator.js按工具ID动态加载lib/calculators/functions/<id>.js的calculate；按钮防重复、Enter计算、异常提示，standard/advanced共用输入、结果及格式。复杂工具独立模块；注册表指定modules/styles。输入、公式、边界、舍入、错误结果与复制需逐工具测试，不以静态构建代替计算正确性。

## 07. 时间计算器
time-calculator.js四模式：时间换算（数字/混合/智能表达式）、时间加减（最多100行，至少两行，可切换正负）、时长计算（跨午夜自动次日、可扣休息）、时间推算（前后天）。智能表达式支持中文/dhms单位、加减乘除优先级、拒绝非法量纲及除零；输出小时分钟秒及多单位值，复制包含原输入、运算符及结果；模式保存在openaa_time_mode。无括号语法；推算要求整数分钟，边界需专项验证。时间计算器目前未见对应tool-guides JSON，不能认定已有攻略。

## 08. 工资、税务及理财
时薪/年薪、加班、工资、到手收入、联邦税估算、401k、复利、存款CD、信用卡还款、消费税、小费、AA、汇率、房贷及租买比较。us-tax-estimator使用2026税年、四报税身份、标准扣除及累进税率、可输入已预扣税，输出估算税额/边际及有效税率；不含州税、抵免、逐项扣除、自雇税等。src/data/rules/tax-2026.js另有规则模块，需核查重复参数一致性。currency为手动汇率换算，不是实时行情。各规则须按适用年份及官方来源审查。

## 09. DMV证件
四个历史地址：/usa/dmv/6-points-calculator.html、document-checker.html、real-id-checker.html、real-id-vs-standard-vs-enhanced.html（同目录）。纽约ID-44(2/26)积分、材料、REAL ID资格及证件比较；lib/dmv-eligibility.js及测试。正式资格由DMV及有关机构确认，不是政府审批。规则标签不代表实时核验。

## 10. 图片、二维码及密码
图片压缩/格式转换、二维码生成/解码、停车联系二维码；本地vendor与浏览器能力，具体格式、容量、权限及兼容性需实际测试。密码生成器使用crypto.getRandomValues及拒绝采样，字符组选项、排除易混字符、熵估计、点击复制；模块及公共历史均不再保存密码，旧敏感历史按精确键清理，密码点击复制如实反馈。选择字符组是允许集合，不保证每组至少出现一个。二维码不再保存内容或恢复历史，二维码解码及挪车码亦禁止通用内容历史；下载、打印及既有联系方式分享保留。

## 11. 美国生活查询
邮编api.zippopotam.us、区号areacode.fyi（README依赖说明，未实测外部服务）；中美时间/zoned-time、节日、农历等。纽约景点模块静态地点、分类、地址、部分官方链接及别名；品牌店独立注册。外部地址、营业、规则及服务可用性需定期核实。地图外链不是本站实时定位服务。

## 12. 收藏、最近及历史
engage.js：openaa_tools_fav_v1最多50、recent_v1最多8、hist_<id>_v1最多5条；普通计算工具记录输入及结果各120字符。密码生成、二维码生成/解码、挪车码禁止内容历史；新版公共页面仅尝试清理该四个历史键，不清空其他用户数据。历史损坏非数组或无效条目安全过滤，普通计算历史保留；收藏写入失败不显示假成功并给出提示。独立账本只调用setupToolFav，仍未统一最近使用流程。保留其他既有键。

## 13. 生活收支账本
/usa/life-ledger/ 独立页面及/guide/，完整、开支、收入、汇款四显示模式共用三本数据，默认完整，openaa_life_ledger_display_mode_v1记忆。完整模式有开支/收入/汇款/汇总；记一笔、查看、导出分享；日期、金额、现金/银行卡、开支分类（购物/餐饮/交通/房屋/账单/其它）、备注；汇款美元、汇率、人民币及冲正。按月、年、全部筛选，显示当前月及汇总；主站登录版链接/profile/ledger，无自动同步。

## 14. 账本数据与统计
ledger.js使用openaa_life_ledger_v1_<expense|income|remittance>，每本最多10000条、JSON备份5MiB；日期严格校验、稳定ID、备注限10000、金额两位小数、汇率校验8位但保存原数值。美元/人民币按分累计；汇款平均汇率为绝对人民币合计/绝对美元合计，冲正也计入绝对权重；余额=收入-开支-净汇款。现金/银行卡分别统计。需确认超大金额累加安全及汇率精度/冲正口径。

## 15. 账本导入导出及恢复
Excel明细、统计、模板、全量/当前范围导出及分享，ledger-workbook、xlsx-read、share-file；明细按日期及逆存储顺序，隐藏ID/版本列、冻结标题、分类验证、金额颜色。Excel可导回，支持合并（同ID跳过、旧生成ID签名匹配）或覆盖文件包含账本，其他账本不动；导入前快照、恢复、清空选择、损坏原文保留、编辑并发检查。多键写入失败尝试回滚，不等于数据库事务；回滚自身失败需测试。备份及分享应由用户确认，保护真实记录。

## 16. 旧开支与汇率工具
保留/usa/expense-record/、/usa/usd-rmb/及旧键openaa_expense_records_v1、openaa_usd_rmb_records_v1；backup.js校验日期、ID、金额、分类、格式及大小，单项5MiB、完整账本约15MiB，支持读取新版账本备份并映射字段；导入前_before_import快照，失败阻止覆盖。旧工具与新版账本不能假定自动同步；兼容迁移、重复导入及恢复需验证。

## 17. 攻略内容
seo-guides.json DMV攻略；tool-guides目录现有52份JSON文件（按树目录核查），实际篇数未逐文件统计，README的42份/424篇不可当作当前准确数量。guide-dates.json有614个日期键，不能直接当作现行文章数。guides.ts统一读取、toolIds[0]决定主路径/tools/<id>/<slug>/，DMV为/usa/dmv/<slug>/；支持中文/en/es、intro、sections HTML、FAQ、reviewed、publishedAt、sources、scope。日期来源与复核分开，禁止伪造更新日期。保留已有URL。

## 18. 分享、隐私及SEO
通用分享canonical，首页保留category/q，Web Share取消不复制，失败clipboard再prompt；生活账本独立分享本页标题及URL。通用复制结果、打印、反馈；密码与通用复制结果复用 copyText，检查失败并明确提示。BaseLayout统一title/description/canonical/OG/Twitter/JSON-LD、主站统计tracker；账本独立metadata且未见加载该统计脚本。首页OCR描述与注册表不符，英文/西文攻略OG locale固定zh_CN需核查。隐私说明应覆盖真实外部请求和本地历史。

### 关于本站与 OpenAA 品牌（2026-12-26）

/about/ 说明美国华人生活工具主站定位、Box 通用工具辅助分工、免登录和本地记录；明确 Tools 本地账本与主站云端账本独立、不自动同步，部分联网查询工具依赖第三方。Astro 构建时复用公共静态片段，保留隐私及反馈。

本批代码：7eaca649cd0b3a72842fb0018f092957b6ea02d4（[PR #49](https://github.com/alititi-jackie/openaa-tools/pull/49)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 19. PWA与缓存
BaseLayout注册根/sw.js，根首页与图标预缓存，导航 network-first，带版本哈希静态资源及图片 cache-first，其他同源GET stale-while-revalidate；根缓存按发布版本更新，仅清理自身旧缓存。三个现行独立PWA（expense-record、usd-rmb、life-ledger）由postbuild生成版本化worker及预缓存（含动态JS/CSS，保留离线启动所需资产）；各scope仅查询当前自己的cache，导航优先网络、断网回本scope缓存，其他资源按类型缓存或优先更新。纽约景点原PWA迁往Nav，旧scope保留兼容worker、离线提示及联网后迁移引导；旧缓存仅清理其自身。缓存升级不修改账本、收藏等localStorage。已在合成网络中断测试、旧缓存隔离及迁移测试中通过，真实设备安装与升级未人工复验。

## 20. 构建与部署
Node24、npm ci、Astro check、Node测试、prebuild同步UI、astro build+postbuild、Python静态校验；postbuild生成四个.html、sitemap、release.json（commit、攻略数、规则标签、构建时间）、三个在用scope worker及纽约迁移兼容worker。GitHub Actions main/PR/手动，validate、Chromium e2e，PR额外基线截图门禁，main部署Pages后production-acceptance核对release和真实页面。最近三次成功，基线：https://github.com/alititi-jackie/openaa-tools/actions/runs/48422055870 。本次已独立复跑并通过正式线上release核对，见下。

### TOOLS-001/002 第一阶段验收（2027-01-02）

2027-01-02：TOOLS-001/002 已实施并发布。密码、二维码生成/解码及挪车码禁止通用内容历史；删除二维码自有内容保存及恢复代码，加载新版公共页面时仅清除该四个精确历史键，保留收藏、最近工具、普通计算历史、账本和其他存储；拒绝损坏历史条目，收藏写入失败不显示假成功，复用复制组件并移除密码重复复制按钮。根导航 network-first、根缓存按发布版本生成且图片只识别图片；三现行独立PWA限制当前缓存查找并保留离线预缓存，纽约地址迁移旧入口继续保留恢复联网指向 Nav 的兼容 worker。保留已有注册62工具、URL、功能和账本数据；未新增登录、数据库。PR #51 首次216项浏览器测试通过、两项新增缓存测试失败；修正测试服务器模拟网络实际中断后，第二轮218项通过，8页×2宽度截图门禁通过。合并 9ce8f1406fa18260c2a1b9f7fda2204be2aae60c；PR CI 53341720681、正式发布及生产验收 53342113327 通过。Astro 0错误0警告2提示，38项Node、659 Astro页面构建及682静态页面校验通过；生产版本与44条DMV入口/攻略在390/1280px通过。隐私及离线专项为合成数据自动回归，未人工真机验收或逐项联网生产交互复验。

[PR #51](https://github.com/alititi-jackie/openaa-tools/pull/51) · [PR CI](https://github.com/alititi-jackie/openaa-tools/actions/runs/53341720681) · [正式发布与生产验收](https://github.com/alititi-jackie/openaa-tools/actions/runs/53342113327)。

## 21. 测试及维护
Node测试覆盖计算、时间、DMV、备份、账本、汇率、SEO、反馈及文件分享；浏览器测试覆盖目录、收藏、最近、导航、DMV、景点、停车二维码、账本显示模式、修复及记录工具。新增工具维护注册、模块、样式、攻略、测试及SEO；保护既有URL、用户数据、专用布局及缓存升级。实际计算、官方规则、外部服务和真实设备另验。后续账本与计算器专项按任务分别实施和验收，不因本次通过而视为已完成。
