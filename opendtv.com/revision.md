# OpenDTV · 完整功能表 V1.0

建档日期：2026-12-12
正式域名：https://opendtv.com/
业务仓库：alititi-jackie/opendtv-site（main）
源码基线：09b7b819c945be0174d1268967fd2e0193836d40
状态：源码核查及正式首页核查，未独立验播或构建。
独立历史存档 opendtv-2000（2000.opendtv.com）不属于本项目。

## 01. 定位
中文全球精选视频与电视门户，提供合法官方嵌入、内容整理、直播官网入口、影视平台导航及观看指南。无自建视频流、视频存储、付费播放、业务数据库或用户账号。不得提供绕过订阅、地域限制或版权保护的方法。

## 02. 技术架构
Python 3.12标准库构建、原生HTML/CSS/JS、GitHub Pages部署dist。scripts/build.py统一生成页面；portal/site.css、style-v2.css及portal/site.js负责当前展示。根目录旧HTML和guides旧HTML为构建输入，不可直接发布根目录。vercel.json为历史配置，不是当前Pages安全头或重定向保证。

## 03. 首页及导航
首页、视频、直播、影视、导航、指南六主栏目。首屏精选第一条视频，编辑精选后4条，最新8条按原片发布日期排序；直播入口、科技与纪录片、中国风光、世界风光、影视预告、指南及平台入口。首页指定直播缺失时当前用首个可用频道替代，可能重复。保留独立品牌及现有视觉。

## 04. 视频数据
data/videos/下34条JSON源记录，非实时公开数量。stableId长期不变，platform、videoId、title、originalTitle、description、sourceName、channelId、sourceUrl、thumbnail、category、tags、duration（秒）、publishedAt、addedAt、embeddable、featured、featuredOrder、status、lastCheckedAt、playbackCheckedAt。status为review/approved/archived。平台与视频ID组合唯一；来源登记7条。公开列表仅有效approved记录。

## 05. 分类及列表
十类：中国风光、世界风光、科技探索、自然纪录片、工业制造、美食文化、历史人文、海外生活、国际资讯、影视预告。永久英文键china/world/science/nature/industry/food/history/life/news/trailers。/videos/及分类页每页24条，分类按原片发布日期排序；空分类保留提示页并noindex。

## 06. 视频详情及播放
/videos/watch/{stableId}/，显示官方封面、中文介绍、原片署名、时长、来源、相关视频及指南。点击加载官方iframe，限制YouTube/Vimeo/NPS三个origin；不自动下载媒体、不覆盖官方控件广告品牌。YouTube启用JS API，Vimeo使用本地2.30.1 SDK，NPS官方embed。不可嵌入时提供原片入口；失效或归档保留提示页并移出索引与Sitemap。实际地区可用性不保证。

## 07. 直播
data/live/channels.json 21条源记录，固定id、标题、类别、官方URL、匹配标识、核验日期、说明。/live/按类别展示，详情提供官网观看入口、相关频道、指南及收藏。每日检查官方页面；不虚构正在直播状态，不自行转播。

## 08. 影视
/movies/提供官方预告、预告导读、正版免费影视、华语平台、短剧应用及指南。正片由对应正版平台提供，不承诺免费或跨地区可用。

## 09. 平台导航
data/directory.json 42条，id、type、icon、name、desc、tags、url。/directory/及独立详情，涵盖流媒体、电视服务、播放器、投屏工具、设备；编辑资料来自data/editorial/文本。显示平台说明、价格/使用提示、比较及相关资源。旧catalog.html?type=支持客户端筛选。目录外链失效报告交编辑复核，当前不会自动隐藏全部目录项。

## 10. 观看指南
7个旧guides HTML加2条data/guides.json结构化指南，共9篇源指南。涵盖设备选择、家庭共享、卡顿、中文应用、安装安全、合法华语影视、免费电视、投屏等。旧正文仍为构建输入，修改后重新生成。

## 11. 搜索
/search/使用search-index.json，查询参数q；空白分词、小写化、全部词匹配标题、描述、关键词、类型；按视频/直播/导航/指南分组。无查询提示及无结果/加载失败提示。搜索页noindex。无服务器搜索、无完整视频内容搜索。

## 12. 收藏与历史
/favorites/；localStorage键opendtv.saved.v1、opendtv.opened.v1、opendtv.watched.v1。收藏可取消；最近打开和最近观看分别最多80条，可分别清除；跨标签storage事件同步。点击加载即记打开，YouTube/Vimeo确认播放事件才记观看，NPS只记打开。失效条目不在当前索引时不展示，但原本机键未自动清除。无跨设备云同步。

## 13. 页首及公共交互
正式首页七站四方格已存在；portal/site.js内嵌标注OpenAA UI 0.17.0菜单及共享动作，实际分享另有本地处理，取消不复制，失败提示手动复制。返回顶部按钮滚动超过500显示，支持减少动态效果偏好。保留独立品牌，不强制套核心站外壳。

## 14. 编辑与发布
来源先核实版权方、原片ID、频道、发布日期、时长、封面及实际嵌入播放。catalog_ops.py import写review，approve要求已导入、相同videoId、中文标题简介及验播日期；写入后调用videos()校验，失败恢复原文件。当前review记录会提前跳过部分字段校验，approve只比较videoId未比较platform/channelId，需加强身份及证据校验。禁止搬运频道及抓取媒体流。

## 15. 自动候选发现
每日06:21 UTC Actions，YOUTUBE_API_KEY仅Secrets，HTTP header传递；无密钥明确SKIPPED。最多10个白名单YouTube频道，每频道至多channels/playlistItems/videos各一次，uploads列表最多10项，不使用search.list或分页；最多10条候选，按平台ID对照现有源记录去重。候选工件保留7天，人工补充中文、编号及验播后发布；不自动翻译或发布。未核实密钥实际配置。

## 16. 链接健康检查
health.py每日检查直播，普通视频及目录通常7天，异常提前重查；6线程、12秒请求超时。状态ok/review/missing/unavailable/external；404/410跨不同日期累计两次隐藏，成功重置；403/网络错误保留复核。YouTube官方API更新元数据，明确不可用隐藏，禁止嵌入改外链；lastCheckedAt达到30天退出公开列表。无密钥时review。状态保存在health-output/state.json及Actions缓存。API异常未逐批捕获，可能中断构建。

## 17. 实际验播
check_players.py通过Chromium打开本地生成详情并点击官方播放器，检测video.currentTime>0.3、readyState>=2、videoWidth>0。每天最多32条、并发4；成功通常7天复查，失败次日重试，两次失败暂停公开推荐；同平台至少3条全部失败降为provider-review、failures=1，避免运行器整体故障误判。测试模式可重新检查因播放失败隐藏的视频，但健康检查hidden仍排除。测试不代表全球可播；本次未读取验播工件。

## 18. SEO及旧地址
页面独立title、description、canonical、OG、Twitter、结构化数据；搜索、收藏、归档、空分类及404不收录。旧.html及目录URL分别生成实体页面，非服务端重定向。sitemap_dates.py按title/description/main/JSON-LD内容指纹保留lastmod，main构建从线上page-dates.json恢复历史，404回退基线，其他HTTP状态失败停止。需防异常响应阻断部署。旧根sitemap不是最终产物。

## 19. PWA及缓存
manifest、sw.js，构建按产物哈希替换BUILD_ID。预缓存首页、旧页、部分指南、样式、搜索索引、图标；导航和搜索索引网络优先，其他同源资源stale-while-revalidate；只清理opendtv-命名空间旧缓存，不缓存跨域视频。当前搜索索引离线无缓存时可能回退HTML首页，后台刷新缺少明确waitUntil及拒绝处理。离线不能保证官方视频或直播可播。

## 20. 安全与版权
仅使用授权官方嵌入和来源封面，第三方播放请求及隐私按平台政策；本站本机收藏历史无账号。版权反馈及隐私声明入口保留。密钥不得进入仓库、浏览器或日志；API候选不提交公开仓库。删除请求需清理相关平台元数据。外链HTTPS验证不等于版权或可用性证明。

## 21. 构建及验收
build.py生成dist；check.py验证所有HTML单H1、canonical、本地链接及锚点、旧URL存在、Sitemap集合、搜索索引路径。CI检查portal/site.js语法；PR构建，main部署；schedule/manual及无历史缓存的push运行健康和验播；候选获取允许失败，工件7天，build超时9分钟、deploy8分钟。最近三次Actions成功，基线 https://github.com/alititi-jackie/opendtv-site/actions/runs/48942680110 。未独立运行构建、验播、外链或手机浏览器测试。

## 22. 维护要求
README为编辑和部署规范。保留永久ID及URL，单片失效优先归档，回滚用git revert。历史Vercel及旧CSS/JS/HTML须先核对构建依赖，不直接删除。待开发建议须站长批准，未实施不计入现有功能。

<div style="color:red">2026-12-12：初次建档V1.0，核查源码及正式首页，新增11项待讨论建议；未修改业务代码。</div>
