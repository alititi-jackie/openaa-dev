# OpenAA Box 百宝箱 · 完整功能表 V1.2

核查日期：2026-12-12
仓库：alititi-jackie/openaa-box（main）
代码基线：c66de8dbba795da18a9585613935292fb5450854
正式域名：https://box.openaa.com/
性质：源码核查版；未逐工具执行或独立构建。

本次补充：2027-01-01（纽约；访问统计专项，其他功能保留此前核查基线）。

## 01. 定位与授权
全球多语言免费在线工具箱，侧重文件、媒体、文本、数据及计算；与美国华人生活工具库 Tools 分开维护，互相推荐。基于 OmniTools MIT 项目，上游基线3bbca2fdc076d972ff21144e58dd6ef0480655f0；保留 LICENSE、public/LICENSE.txt及原版权。项目版本0.6.0。

## 02. 技术架构
React18、Vite5、TypeScript5、MUI5、React Router6、i18next、浏览器端处理；Node22构建，GitHub Pages静态托管。无本站业务数据库或登录后端。外部嵌入及资源请求不能等同于完全离线。App.tsx统一路由、主题、通知、用户类型过滤、Suspense、页首页脚及SEO。

## 03. 注册与路由
src/tools/index.ts汇总12组模块，配置14分类；defineTool及各meta定义工具，动态组件与分类列表共用注册表。首页/、/categories/:categoryName、/about、/privacy、工具路径及独立404。工具清单以下按源码meta目录及已核查的通用计算器展开列出；未独立运行注册表统计，不能将目录数直接当作生产工具总数。

## 04. 图片与PNG
image/generic：change-colors、change-opacity、compress、create-transparent、crop、editor、image-to-text、qr-code、remove-background、resize、rotate、split、watermark。image/png：compress-png、convert-jgp-to-png（源码拼写，保留既有路由）。依赖包括浏览器压缩、Jimp、Tesseract、ONNX、背景移除及图像编辑库。格式、模型下载、内存、透明度及输出质量须实际验收。

## 05. PDF
compress-pdf、convert-to-pdf、editor、extract-images-from-pdf、merge-pdf、pdf-to-epub、pdf-to-png、protect-pdf、rotate-pdf、split-pdf。pdf-lib、pdfjs-dist、jsPDF等依赖；editor使用SimplePDF EmbedPDF，内嵌高度80vh，不应未经网络审计宣称所有文件完全本地。保护PDF的实际加密能力、压缩效果及复杂文档兼容须专项验证。

## 06. 音频、视频、GIF与转换
audio：change-speed、extract-audio、loop-audio、merge-audio、trim。
video：add-audio、change-speed、compress、crop-video、flip、loop、merge-video、resize、rotate、trim。
GIF：change-speed、images-to-gif。
converters：audio-converter、convert-to-jpg、convert-to-webp、video-to-gif。
FFmpeg核心0.12.6从unpkg加载，package依赖core ^0.12.10；lib/ffmpeg.ts复用实例、共享加载Promise、串行任务队列、UUID临时文件及finally删除，resetFFmpeg用于崩溃或释放内存。需验证加载失败、取消、重置与排队任务交接、格式及大文件。

## 07. 文本工具
base64、bcrypt、censor、create-palindrome、email-extractor、extract-substring、hidden-character-detector、join、palindrome、password-generator、quote、randomize-case、remove-duplicate-lines、repeat、reverse、rot13、rotate、slug-generator、split、statistic、table-text-converter、text-compare、text-replacer、to-morse、truncate、unicode、uppercase、url-decode、url-editor、url-encode。密码生成器界面4–256字符，服务使用crypto.getRandomValues，保证每个选择字符组至少出现一次、可排除易混字符、随机洗牌；取模有微小偏差，服务允许1–3字符且parseInt接受部分非法字符串，需统一验证并使用拒绝采样。示例文本部分硬编码英文。

## 08. 数字与计算
arithmetic-sequence、byte-converter、generate、number-to-words、random-number-generator、random-port-generator、sum；generic-calc展开欧姆定律、导线压降、球面积、球体积、扁带计算五项。公式及单位、精度、异常输入须测试。

## 09. 时间
check-leap-years、convert-days-to-hours、convert-hours-to-days、convert-seconds-to-time、convert-time-to-decimal、convert-time-to-seconds、convert-unix-to-date、crontab-guru、date-weekday-calculator、discord-timestamp、time-between-dates、truncate-clock-time。时区、夏令时、日期边界及负数需验证。

## 10. 数据与列表
JSON：escape-json、json-comparison、json-to-csv、json-to-xml、minify、prettify、sort、stringify、validateJson。
CSV：change-csv-separator、csv-rows-to-columns、csv-to-json、csv-to-tsv、csv-to-xml、csv-to-yaml、find-incomplete-csv-records、insert-csv-columns、swap-csv-columns、transpose-csv、tsv-to-json。
列表：duplicate、find-most-popular、find-unique、group、reverse、rotate、shuffle、sort、truncate、unwrap、wrap。
XML：xml-beautifier、xml-validator。
需验证转义、编码、多行、空值、复杂输入及错误提示。

## 11. 首页与查找
Hero搜索、分类目录、用户类型筛选；14分类顺序为image-generic、pdf、converters、time、video、audio、string、number、png、gif、list、json、csv、xml。注册表支持名称/描述及模糊匹配，Levenshtein、NFKD、去音标；splitWords仅ASCII字母数字，中文及非拉丁语言匹配需专项验证。开发者与普通用户分类映射，未选类型显示全部。收藏与偏好本地保存（隐私页说明），具体键及失效行为尚未逐项核对。

## 12. 工具公共结构
ToolLayout统一标题、描述、分类相关工具；ToolContent、ToolInputAndResult、输入/输出组件、选项、示例、反馈及下载。四个指定工具有Tools推荐链接，关于页也互链。保留独立媒体及编辑器交互；不强行统一所有工具内部布局。

## 13. 公共组件及响应式
prebuild固定UI提交cf8b88f5d239e1bea18afd741db2f33c71b789d1（0.25.0），同步站点名单、tokens、layout、header、footer、controls、content、navigation、feedback、toast、actions、install、浮动导航及图标。当前实际已采用--oa-page宽度、双边线、flex短页页脚贴底、oa-wrap，不能沿用旧档案“全宽独立外壳”描述。MUI适配保留；480px以下按钮36px，350px以下32×36，与公共44px不同，需评估窄屏例外。Navbar顺序语言/主题/四方格/分享，Box当前项加粗。分享优先公共UI，回退原生/剪贴板/prompt；页脚关于、隐私、反馈、安装、八站及版权。404不渲染外壳。

## 14. 语言与主题
11语言en/zh/es/fr/de/pt/ja/hi/nl/ru/uk，13命名空间，本地JSON、英文回退、lang缓存及html lang更新。页脚和信息页仅中英，示例亦有英文。主题light/dark/system循环，theme本地存储，监听系统主题；Box自有暗色变量，不直接等同公共主题。localStorage读取未捕获异常，受限环境需验证。

## 15. 首屏、安装与可访问性
index.html root初始opacity0，MutationObserver检测内容后等待、4秒兜底显示、5秒断开；静态SEO正文也插入root，脚本失败可能影响显示。manifest、公共install.js、standalone隐藏安装入口；未核实Service Worker离线能力，不承诺离线安装。检查慢网、JS失败、键盘、焦点、触控及窄屏。

## 16. SEO
build-pages.mjs遍历真实注册导入及meta，展开generic-calc，生成各工具/分类/关于/隐私静态入口、404、sitemap、release.json及.nojekyll。英语metadata必须存在，中文回退英语；静态正文包含中英文描述及相关链接，React客户端PageSeo更新。seo.mjs统一canonical尾斜杠、OG/Twitter、WebSite/CollectionPage/WebApplication/WebPage、BreadcrumbList；首页品牌词Box百宝箱/工具箱/实用工具库。静态默认英语与中文正文并存，语言切换不产生独立语言URL。verify-seo构建校验；不保证搜索排名。

### 关于本站与 OpenAA 品牌（2026-12-26）

/about/ 保留中英文、自有 React/MUI 布局、OmniTools MIT 许可与浏览器/外部处理披露，使用固定版本共享品牌和八站双语数据。build-pages.mjs 同步提供静态可抓取中文与英文关于正文，反馈 site=box；与 Tools 主、副分工明确。

本批代码：f7d32219ba825a2f15a3204ac2f9b13cdb226200（[PR #10](https://github.com/alititi-jackie/openaa-box/pull/10)）。固定共享源：OpenAA UI 0.25.0（cf8b88f5d239e1bea18afd741db2f33c71b789d1）。PR 与正式部署检查通过； [八站正式页面 HTTP 验收](https://github.com/alititi-jackie/openaa-dev/actions/runs/51991041475) 通过：新版品牌文案、正文完整八站链接、无新窗口 target。人工视觉复验原记录为 UI-ABOUT-20261226（2027-01-01 转常规维护，未冒称已实测）；不等同于所有业务功能全面验收。

## 17. 隐私与第三方
关于及隐私页2026-12-09说明浏览器处理、第三方资源、SimplePDF、用户提供URL、偏好存储、GitHub Pages及反馈。应按实际工具网络行为细化，尤其嵌入PDF、OCR/背景移除模型、FFmpeg、图标及编辑器资源；不记录敏感输入，不在反馈提交密码或文件。第三方处理范围尚未网络实测。

### 统一流量统计接入（2027-01-01）

Vite index.html 单次加载脚本，生成工具及分类页面；构建校验 sitemap 全路由及双语隐私。工具输入与文件内容不上传统计接口。 共用 https://openaa.com/analytics/tracker.js 与 https://openaa.com/api/analytics/page-view，站点 ID box，显式生产域名校验。只采集符合条件的实际前台页面访问，不新增登录、数据库、心跳、轮询或实时连接，不读取输入、查询参数、文件或账号身份。访问统计与隐私说明同步，固定公共文案提交 4b3e63fcea580cd19aa519b025e6a854a591e895，原组件版本不强制升级。各站 PV/UV 在主站后台查看，新接入前历史不回填。[PR #12](https://github.com/alititi-jackie/openaa-box/pull/12) 合并 0d8fe38d5e0a135fd2b1c94b5d896ef5fdfa1b0e，[正式 Pages 发布](https://github.com/alititi-jackie/openaa-box/actions/runs/53227462401) 成功；线上首页确认脚本仅加载一次，无采集错误，真实页面访问在主站生产数据库出现记录。 本专项不代表全站业务及手机视觉全部重测。

## 18. 构建、部署与测试
npm ci；prebuild同步UI；tsc && vite build；postbuild生成静态入口并verify-seo。main部署Pages，PR构建不部署；smoke重试release.json匹配提交并核对首页、图片resize、PDF split、favicon、中文翻译、sitemap HTTP响应。最近三次Actions成功，基线 https://github.com/alititi-jackie/openaa-box/actions/runs/48460072090 。Vitest、Playwright已配置但当前工作流未执行，不能称全部功能已测试。保留URL、授权、品牌、用户偏好；业务改动先批准。
