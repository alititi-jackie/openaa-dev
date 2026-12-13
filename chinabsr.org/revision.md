# 中国蓝天视界 · 完整功能表 V1.0

建档：2026-12-12
正式域名：https://chinabsr.org/
业务仓库：alititi-jackie/chinabsr-site（main）
源码基线：f73b54ba1f6811a131d8469848b7acdb964c027b
性质：源码及网页检索核查，未独立运行构建或逐页验收。

## 01. 网站定位
China BSR 是独立公益科普信息平台，介绍蓝天救援发展、故事、训练与公益精神。不是蓝天救援队官方站点或官方账号，不代表地方队伍或全国组织，不提供救援调度。地方资料不得推算为全国统计。

## 02. 技术架构
Python标准库 build.py、video_pages.py生成静态HTML、CSS及XML，JSON内容源、原生JS。生成文件与源码一同提交，GitHub Pages从main发布，CNAME及.nojekyll。无业务数据库、账号或自建视频服务。

## 03. 内容源
content/articles.json 10篇科普，content/news.json 10篇新闻，data/videos.json 19条（published 13、pending 6），data/image-credits.json 6条署名记录。文章slug和视频ID为永久地址。内容数量为当前仓库快照。

## 04. 首页
templates/home.html共用header/footer，六张资料图轮播，5秒自动切换，鼠标悬停、页面隐藏、减少动效时暂停，点击圆点或图片切换，跳过未加载图片。署名随图切换，第一张显示CC BY 4.0许可链接。首页介绍非官方定位及YouTube入口；新闻回顾取带original的首条，最新新闻3条；视频精选优先featured最多6条；科普前6条。网页检索返回旧三栏目首页，最新源码有蓝天视频，需独立确认线上版本。

## 05. 页首页脚
templates/header.html、footer.html统一生成，主导航首页、蓝天资讯、蓝天视频、关于本站，当前栏目高亮。七站四方格及分享按钮，assets/navigation.js内嵌OpenAA UI 0.17.0动作和toast，旧页面缺按钮时动态补齐。分享取消不复制，失败提示。返回顶部超过900px显示，尊重减少动效。保持独立品牌。

## 06. 蓝天资讯
/news/聚合新闻与科普，分类按钮全部、新闻动态、认识蓝天、救援纪实、训练与装备、公益与公众，横向滚动，客户端按类别隐藏卡片。新闻按事件when倒序，科普按JSON顺序，无服务端分页或全文搜索。

## 07. 科普详情
/news/{slug}/，字段slug/category/title/description/date/image/sources/sections/related及可选inline。章节标题正文、资料图及署名、可点击参考资料、非官方声明、相关视频最多3条、上一篇下一篇、相关阅读。inline首次匹配转内部链接；构建验证关联存在且不重复。部分标题、分类、路径未统一HTML转义。

## 08. 新闻详情
同一永久URL空间，when事件日期与date整理发布日期分开，跨年标为新闻回顾。字段paragraphs、sources、related、cover、cover_alt、original等。原创制图标识或原图署名；当前新闻正文来源只显示名称，URL在结构化citation，未生成可点击链接。上一篇下一篇按事件日期排序。文章与新闻slug重复时构建报错。

## 09. 图片展示
navigation.js将非视频卡片图片与文章链接分开，使用原生dialog放大图片，显示说明，关闭按钮、背景点击及浏览器Escape；首页当前图亦可放大。资料图品牌标识为CSS覆盖，部分新闻制图为实际图片。字体许可文件随仓库保留。

## 10. 视频数据
固定ChinaBSR YouTube频道，11字符videoId唯一；字段id/platform/videoId/title/originalTitle/description/sourceName/channelId/sourceUrl/thumbnail/category/tags/duration/publishedAt/addedAt/aspectRatio/isShort/featured/embeddable/relatedArticles/status/lastCheckedAt及可选updatedAt。pending不公开；published须确认embeddable、标题简介分类、关联文章及官方缩略图路径；retired保留详情。

## 11. 视频列表
/videos/，按发布时间倒序，搜索标题原题简介标签，空白分词全部匹配；分类、最新/最早排序、初始12条及每次加载12条、无结果提示。无JS仍可浏览生成卡片。

## 12. 视频详情
/videos/watch/{videoId}/，点击官方播放器入口才创建iframe，autoplay=0、playsinline=1、enablejsapi=1，校验postMessage来源及窗口；12秒连接慢提示、onError提示及YouTube原片入口。相关视频及文章，版权及非官方声明。视频分享旧处理调用getElementById('share')，与新data-share按钮不一致，待修。retired保留提示并排除Sitemap，禁止直接删除已发布ID。

## 13. YouTube入口
/youtube/提供频道介绍、浏览蓝天视频及官方频道链接。首页及页脚也有频道入口。无自建播放流或下载功能。

## 14. 自动发现
.github/workflows/youtube-catalog.yml每日13:43 UTC sync、每周一14:18 UTC check，也支持手动。scripts/youtube_catalog.py无密钥使用官方RSS及oEmbed核对频道，有YOUTUBE_API_KEY则分页获取完整uploads及Data API详情；新增记录pending，编辑字段留空待人工审核。密钥通过Actions Secrets，不输出完整网络异常URL。未核实密钥配置。

## 15. 自动健康检查
仅检查published，4线程，15秒请求超时；检查oEmbed、封面、原片链接，有API时检查公开性、嵌入权限及地区限制。两次不同日期确认不公开或关闭嵌入才建议retired；区域限制及不确定状态写data/video-health.json供复核，网络异常保留旧状态。oEmbed不是实际验播；成功检查未统一刷新lastCheckedAt。

## 16. 人工审核与发布
自动任务有变化时生成youtube-review/{run_id}分支，运行摘要提供比较链接，编辑者审核并开PR合并main；不自动发布。build.py生成页面，git diff --check。人工确认频道、公开性、画面隐私、版权、分类、简介、Shorts比例、关联文章。自动审核分支使用git add -u，新增未跟踪生成文件需留意。文章及新闻目前无统一审核状态。

## 17. 图片版权及内容规范
六条署名记录中一条Wikimedia Commons CC BY 4.0，五条Kenya Red Cross/Flickr标记All rights reserved。MAINTENANCE明确下载不代表授权，须确认权利或替换。资料图不得冒充事件现场，标注修改及来源；救援画面须保护受助者及未成年人隐私。应急科普不替代专业培训或紧急求助。

## 18. SEO
页面title、description、canonical、OG、Article/NewsArticle/VideoObject及面包屑结构化数据；sitemap.xml及video-sitemap.xml，robots允许抓取并列两Sitemap。pending及retired视频不进入Sitemap。部分lastmod使用2026-11-26固定下限，首页主要取视频日期，资讯固定日期；普通页面OG类型统一article，分享图覆盖不一致。未发现独立404或隐私页。

## 19. 维护与验收
README仅简短说明，MAINTENANCE记录内容及视频操作。更新JSON后运行python3 build.py并提交生成页面。最新Pages部署成功：https://github.com/alititi-jackie/chinabsr-site/actions/runs/48465646803 ，最近三次YouTube catalog任务成功，最新 https://github.com/alititi-jackie/chinabsr-site/actions/runs/48981501881 。成功不代表每条视频可播或所有图片获授权。未发现普通PR构建一致性及全站链接测试工作流。未独立执行构建、验播、外链、手机端测试。

## 20. 开发边界
保持独立公益品牌及静态架构；不自动发布未审核内容，不冒充官方，不删除永久URL。待开发任务须站长确认后实施，业务代码本次不修改。

<div style="color:red">2026-12-12：初次建档V1.0，核查源码及网页检索，新增11项待讨论建议；未修改业务代码。</div>
