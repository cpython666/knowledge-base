# 星梦系列网站 SEO 与 GEO 上线核对

核对公开页面能否被发现、读取和正确归属，适用于各产品首次上线、域名迁移与前端发布。

## 结论

星梦系列所有网站都要兼顾 SEO 与 GEO。检查时把用户最终打开的网址、页面声明的规范网址（canonical）、站内链接和站点地图放在一起看。分类处理 Search Console 排除项，优先关注应公开收录的产品、文档和原创文章。 [2026-12-14 | Codex | GPT-6]

## 适用与限制

- 只检查公开入口。登录区、业务接口和会员全文保持原有访问控制。遇到 robots.txt 屏蔽提示，先核对受影响网址的用途。
- Search Console 上次读取的站点地图和当前线上响应可能不同。以下为核对当日的样例，不能据此判断修复后的收录效果或 AI 引用情况。

## 诊断方法与 2026-12-14 发布前样例

1. 分域请求 `/robots.txt`、`/sitemap.xml` 和已提供的 `/llms.txt`，核对响应类型与实际内容，解析 XML。星门和星哨的这三个路径当日均返回 HTTP 200 和 HTML 页面。
2. 核对旧网址的跳转目标及落地页 canonical、hreflang。星笺旧址 `stardreamfly.com/projects/starclip/` 301 跳到 `tech.stardreamfly.com/projects/starclip/`，落地页又把规范网址指回旧址。星哨项目页同样如此。
3. 对比原始 HTML 和浏览器渲染结果，核对标题、正文、详情链接和 canonical。主站地图里的 5 个 `/more/` 页面与首页原始 HTML 一致。星锁 `/guide` 渲染后有专属标题，canonical 仍为星锁首页。
4. 按域名和页面类型汇总站点地图。主站当日 XML 只有 7 条，tech 地图 57 条均指向主域，含 50 条 `/blog/p/`。抽查主站 `/blog/p/24/` 有独立正文和自指 canonical。博客列表中的文章链接依赖 JS 生成。
5. 在 Search Console 按原因查看样例，对代表页面分别核对用户声明、Google 选择的规范网址和上次抓取时间。发布后复查同一组页面，并单独记录搜索点击和真实 AI 回答引用的来源网址。

## 首次诊断来源与验证

- 线上 [主站地图](https://stardreamfly.com/sitemap.xml)、[产品站地图](https://tech.stardreamfly.com/sitemap.xml)、[星锁指南](https://lock.stardreamfly.com/guide)、星门与星哨公开响应，EgoLite 渲染结果及 Search Console 网页索引报告、网址检查。
- 验证日期为 2026-12-14，验证状态为**已实测**。本次验证覆盖公开页面与收录诊断，未做发布或 AI 引用率测试。 [2026-12-14 | Codex | GPT-6]

## 2026-12-15 发布验收

按域维护站点地图。主站 76 条含 50 篇公开文章，tech 官网 24 条中英文页面，星门和星锁各 3 条，星哨和 LearnSpider 各 1 条。Google Search Console 本次已成功读取主站、tech、星门、星哨四份提交。其余两份沿用原记录。地图读取、网页索引、搜索流量及 AI 回答引用分开核对。 [2026-12-15 | Codex | GPT-6]

- 从公网请求所有 108 个网址，核对自指 canonical、标题、描述、H1、JSON-LD、访问规则及来自其他页面的 HTML 入链。单页应用再用浏览器验证切页和后退。主站、星门、星锁的抽样切页及后退已通过。检查旧文章编号 301 和未知详情路径 404。 [2026-12-15 | Codex | GPT-6]
- tech 官网发布提交为 `68b371a`，博客生成脚本单独输出地图。RackNerd 的 `ai-server-ops/deploy/racknerd/search/audit.py` 在本机与服务器均返回 108 条、0 错误。服务器每 6 小时执行一次，结果记入 systemd 日志。未运行付费模型采样。 [2026-12-15 | Codex | GPT-6]

## 产品导航上线核对

- 同步核对主站、官网、星锁、星门、LearnSpider 和星哨。修改博客生成模板后验证现有静态文章。官网的 `scripts/check-search.mjs` 检查中英文页顶栏，`ai-server-ops/deploy/racknerd/search/audit.py` 检查地图内服务端输出的顶栏链接。星门和星哨由客户端渲染产品栏，另做浏览器验收。 [2026-12-15 | Codex | GPT-6]
- 产品项与图标在 `stardream-api/web/start/nav/sdt-theme.js` 维护，样式在同目录 `sdt-nav.css`。主站、官网、星门、星哨、星锁、LearnSpider 和 API 管理后台共用。静态页保留可抓取的基础链接，运行时由 `.sdt-links` 接入。动态组件使用 `window.StarDreamNav.mount`，星门与星哨保留各自框架的加载逻辑。 [2026-12-16 | Codex | GPT-6]
- 主站导航及账号脚本、样式使用 `no-cache, must-revalidate` 配合 ETag。更新主站公共资源后普通刷新即可验证，已打开的页面需刷新。新增产品时还要核对无脚本回退、静态文章和搜索模板。后台从主站加载账号菜单，头像加载失败时回退到昵称首字。 [2026-12-16 | Codex | GPT-6]
- 星哨在横向滚动容器内将当前站点排在首位。移动端使用 `safe center` 防止首项被裁切。已在 320、375、412、768、1280 像素验证星哨和后台的入口与头像，登录状态下桌面与手机均可打开全部 14 个管理模块。 [2026-12-16 | Codex | GPT-6]
- 用 EgoLite 在电脑和 375 像素视口核对每个链接的文字、顺序、目标地址和中心点是否可点击。星门窄屏换行时，固定偏移会使站内导航遮住星哨。0.08 版将站内导航放在产品栏之后并跟随滚动吸顶。已从手机视口下的星门首页和主站 TG 页实际点击进入星哨。 [2026-12-15 | Codex | GPT-6]
