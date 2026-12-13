# 族谱收藏第二站 · 完整功能表 V1.0

日期：2026-12-12
域名：https://zp2.fengshizupu.com/
仓库：alititi-jackie/fengshizupu-zp2（main）
源码基线：6914b9cbe342d63503218a1bf402ea6c43d166c6
性质：主要源码核查，未独立运行构建或线上验收。

## 01. 定位
各地图书馆藏冯氏族谱影印收藏，按册在线阅读及下载。README规定仅收公有领域馆藏，实际授权须逐部核实。无登录、数据库、人物世系编辑或全文OCR。

## 02. 架构
Python3.12静态生成、原生JS、PyMuPDF及Pillow渲染、GitHub Pages。源PDF及下载版在本站Release b-20261116，不入Git；生成site/。

## 03. 书目规模
data/books.json 当前13部、27个册/卷文件、6601扫描页，下载版标注大小合计1170.7 MB（不等于Pages产物大小）。实际PDF与发布图片未逐册验证。

## 04. 配置及公共生成器
data/site.json配置domain、downloads、pagination。scripts/generate.py调用collection_site.py，公共生成器由主站同步，输出首页、book/{slug}.html、read/{slug}-{id}.html、assets、图标、CNAME、robots及Sitemap。重新生成时暂存并恢复site/img，可能保留旧图。当前分页2/3，上一站zp1、下一站zp3，配置正确。

## 05. 首页
统一品牌、标语、本站书目搜索、书目及页数统计、上下分页、书卡、恩平全书入口。书卡显示名称、年代、地区、册数、页数及阅读入口。仅筛选本站书目，关键词来自title及keywords，不搜索原谱全文。

## 06. 书目字段
slug、title、province、place、era、editors、source、keywords、intro、volumes；可选article及article_title。每册id、name、pages、url、dl_mb。url为原始来源记录，构建从Release取文件。书目slug及册ID为永久链接，不擅改。

## 07. 书籍详情
显示年代、纂辑者、藏本来源、全书册数及页数、简介、可选主站介绍文章、各册阅读入口。书目年代及来源须逐部对照原谱及馆藏记录，不自行修正。

## 08. 阅读页面
/read/{slug}-{id}.html，数据含title、base、pages、numeric、start。p参数为该册扫描序号，不保证等于原印页码。图路径/img/{slug}/{id}/pNNNN.webp。返回目录、前后页、跳页、单页/连看、放大、下载行位于阅读栏下。

## 09. 连看机制
volume-reader.js沿用恩平阅读逻辑，默认连看，localStorage readerMode记忆模式；初始前后各7页，距边缘3页追加或前插，超阈值裁剪并恢复滚动锚点；懒加载、replaceState更新p。公共reader-controls.js处理键盘、跳页及模式，图片dialog由site.js绑定。动态HTML包含书名，需安全转义。

## 10. 原谱渲染
render_pages.py读取本地{slug}-{id}.pdf，优先抽取每页首个内嵌图，无图则150dpi渲染；加站点页眉后WebP quality80。页眉左上，按局部亮度选择深红或米白，字体Noto Serif CJK等。保留原始馆藏水印的设计意图；首图抽取可能遗漏其他图层、旋转或页面内容，需验证。PDF页数不符仅WARN，仍继续生成。

## 11. 下载PDF
make_download_pdfs.py独立生成-dl.pdf，复用stamp；优先最大内嵌图，无图或抽取失败则200dpi渲染，JPEG88按原页尺寸重新组装，原PDF不修改。下载版不在CI自动生成，人工上传Release，dl_mb非空才显示下载链接。标注大小由维护者记录。

## 12. 容量与扩容
README约900MB为本站Pages规划上限，不是下载PDF总大小。render_pages.py输出WebP总页数及MiB，未见强制容量门槛。扩容新增仓库及子域名，沿用公共代码；主站书目、搜索索引及各站分页须同步。

## 13. 公共UI
固定主站版本79ee0b449644ee80586eed748c4a63076c6ed86a，data/family-ui.json记录主题、site.js、reader-controls.js、family_ui.py、collection_site.py及browser.cjs六文件哈希。构建check_family.py校验。四项主导航链接主站，首页品牌返回本站；共享样式按内容哈希版本。volume-reader.js、render_pages.py及下载脚本不在该清单中，已通过Git blob SHA核实与zp1完全一致，zp3待核查。

## 14. SEO
title、description、OG、Twitter及分享图；Sitemap包含首页、13书页、27阅读页，共41条；robots允许抓取。生成器未见canonical及独立404。部分文本直接插入HTML属性及JSON script，需统一转义和路径校验。

## 15. 自动构建
main push、PR、手动；ubuntu24.04，非PR安装渲染依赖并从固定Release下载全部PDF（每册600秒超时），公共哈希校验、生成、全量渲染、Node24及Playwright1.58.2测试、截图、Pages产物（第二站测试额外启用DEBUG=pw:api及120秒timeout），main非PR部署。下载地址在workflow硬编码，与site.json重复；未见源PDF哈希校验及增量缓存。concurrency包含sha，不能保证不同提交串行部署。

## 16. 浏览器验收
320/390/1440px，首页宽度及字号、无结果筛选、首书首册、单页图解码、前后页、跳页、放大、连看、下载链接存在及JS错误。PR复用线上图片，不能证明新书图完整；未逐册验证PDF下载及所有页图。

## 17. 发布流程
核实馆藏及授权、册数页数，上传原PDF和下载版、更新books.json、构建部署、核对主站入口及Sitemap。最新三次Actions成功，最新 https://github.com/alititi-jackie/fengshizupu-zp2/actions/runs/48120690668 。未独立构建或测量产物容量。

## 18. 维护边界
三个收藏站共享生成器及阅读规范，业务差异优先配置化。保护原PDF、扫描顺序、馆藏署名及永久URL。未经确认不实施优化；已对照zp1全部21个文件，17个完全一致，仅README、books.json、site.json及workflow不同。公共优化统一引用zp1的ZP1-001至009，不重复立项。第二站README仍写装满后开zp2，应按实际扩容规则修订。

## 19. 本站书目
浙江鄞县浣溪、后仓浣锦、诸暨燕山、安徽祁门中井河东、湖南湘潭石潭、裕家湾、花溪上党、浙江义乌孝、慈谿、江苏宜兴祝堂、湖南湘乡山田、岳阳、江西遂川，共13部。具体册数及来源以books.json为准。
