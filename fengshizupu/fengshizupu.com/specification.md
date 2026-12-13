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
