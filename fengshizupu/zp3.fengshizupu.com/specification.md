# 族谱收藏第三站 · 完整功能表 V1.0

日期：2026-12-12
域名：https://zp3.fengshizupu.com/
仓库：alititi-jackie/fengshizupu-zp3（main）
源码基线：e8d96761dfa3a939c341eb7f3cbccca537c907ad
性质：主要源码核查，未独立运行构建或线上验收。

## 01. 定位
各地图书馆藏冯氏族谱影印收藏，按册在线阅读及下载。README规定仅收公有领域馆藏，实际授权须逐部核实。无登录、数据库、人物世系编辑或全文OCR。

## 02. 架构
Python3.12静态生成、原生JS、PyMuPDF及Pillow渲染、GitHub Pages。实际工作流从books.json的url下载源PDF，下载版自动上传本站Release b-20261117；源PDF是否另有固定Release备份未核实。生成site/。

## 03. 书目规模
data/books.json 当前3部、7个册/卷文件、9209扫描页，下载版标注大小合计960.7 MB（不等于Pages产物大小）。实际PDF与发布图片未逐册验证。

## 04. 配置及公共生成器
data/site.json配置domain、downloads、pagination。scripts/generate.py调用collection_site.py，公共生成器由主站同步，输出首页、book/{slug}.html、read/{slug}-{id}.html、assets、图标、CNAME、robots及Sitemap。重新生成时暂存并恢复site/img，可能保留旧图。当前分页3/3，上一站zp2，无下一站，配置正确。

## 05. 首页
统一品牌、标语、本站书目搜索、书目及页数统计、上下分页、书卡、恩平全书入口。书卡显示名称、年代、地区、册数、页数及阅读入口。仅筛选本站书目，关键词来自title及keywords，不搜索原谱全文。

## 06. 书目字段
slug、title、province、place、era、editors、source、keywords、intro、volumes；可选article及article_title。每册id、name、pages、url、dl_mb。url既是来源记录，也是当前构建实际下载地址，与README不同。书目slug及册ID为永久链接，不擅改。

## 07. 书籍详情
显示年代、纂辑者、藏本来源、全书册数及页数、简介、可选主站介绍文章、各册阅读入口。书目年代及来源须逐部核实。

## 08. 阅读页面
/read/{slug}-{id}.html，数据含title、base、pages、numeric、start。p参数为该册扫描序号，不保证等于原印页码。图路径/img/{slug}/{id}/pNNNN.webp。返回目录、前后页、跳页、单页/连看、放大、下载行位于阅读栏下。

## 09. 连看机制
volume-reader.js沿用恩平阅读逻辑，默认连看，localStorage readerMode记忆模式；初始前后各7页，距边缘3页追加或前插，超阈值裁剪并恢复滚动锚点；懒加载、replaceState更新p。公共reader-controls.js处理键盘、跳页及模式，图片dialog由site.js绑定。动态HTML包含书名，需安全转义。

## 10. 原谱渲染
render_pages.py读取本地{slug}-{id}.pdf，优先抽取每页首个内嵌图，无图则150dpi渲染；加站点页眉后WebP quality80。页眉左上，按局部亮度选择深红或米白，字体Noto Serif CJK等。保留原始馆藏水印的设计意图；首图抽取可能遗漏其他图层、旋转或页面内容，需验证。PDF页数不符仅WARN，仍继续生成。

## 11. 下载PDF
make_download_pdfs.py独立生成-dl.pdf，复用stamp；优先最大内嵌图，无图或抽取失败则200dpi渲染，JPEG88按原页尺寸重新组装，原PDF不修改。非PR构建自动生成下载版，使用gh release upload --clobber覆盖同名资产，发生在浏览器验收之前。dl_mb非空才显示下载链接；标注大小未见自动回写。

## 12. 容量与扩容
README约900MB为本站Pages规划上限，不是下载PDF总大小。render_pages.py输出WebP总页数及MiB，未见强制容量门槛。扩容新增仓库及子域名，沿用公共代码；主站书目、搜索索引及各站分页须同步。

## 13. 公共UI
固定主站版本79ee0b449644ee80586eed748c4a63076c6ed86a，data/family-ui.json记录主题、site.js、reader-controls.js、family_ui.py、collection_site.py及browser.cjs六文件哈希。构建check_family.py校验。四项主导航链接主站，首页品牌返回本站；共享样式按内容哈希版本。volume-reader.js、render_pages.py及下载脚本不在该清单中，已核实与zp1、zp2一致。

## 14. SEO
title、description、OG、Twitter及分享图；Sitemap包含首页、3书页、7阅读页，共11条；robots允许抓取。生成器未见canonical及独立404。部分文本直接插入HTML属性及JSON script，需统一转义和路径校验。

## 15. 自动构建
main push、PR、手动；ubuntu24.04，非PR从books.json的url逐册curl下载，失败重试8次、间隔30秒、册间等待5秒；公共哈希校验、生成、全量渲染、生成下载PDF并上传Release b-20261117（--clobber），然后Node24及Playwright1.58.2测试（120秒超时）、截图、Pages产物，main非PR部署。contents:write用于Release写入。无源哈希及增量缓存；不同提交并发可能覆盖同名资产，验收失败前已可能改变下载版。README声称从Release下载且人工上传，与实际工作流不一致。

## 16. 浏览器验收
320/390/1440px，首页宽度及字号、无结果筛选、首书首册、单页图解码、前后页、跳页、放大、连看、下载链接存在及JS错误。PR复用线上图片，不能证明新书图完整；未逐册验证PDF下载及所有页图。

## 17. 发布流程
核实馆藏及授权、册数页数，更新books.json、构建从外部来源下载原PDF并自动上传下载版、部署、核对主站入口及Sitemap。最新三次Actions成功，最新 https://github.com/alititi-jackie/fengshizupu-zp3/actions/runs/48120733478 。未独立构建或测量产物容量。

## 18. 维护边界
三个收藏站共享生成器及阅读规范，业务差异优先配置化。保护原PDF、扫描顺序、馆藏署名及永久URL。未经确认不实施优化；已对照zp1全部21个文件，17个完全一致，仅README、books.json、site.json及workflow不同。公共优化引用ZP1-001至009，不重复立项。

## 19. 本站书目
湖南长沙冯氏续修甲寅谱（2册2037页）、江苏毗陵冯氏宗谱（2册3445页）、浙江海宁赭山冯氏家谱（3册3727页）。
