# Xiaotong Xu 的个人主页维护指南

网站使用 Jekyll 和 Markdown。默认打开 About Me，每次只显示当前标签的内容。点击顶部标签，或在标签上按左右方向键切换。

复制地址栏链接可以直接分享当前栏目。六个主标签的路径分别为 `/#about`、`/#news`、`/#research`、`/#experience`、`/#teaching` 和 `/#blog`。博客文章各有独立网址。

Research 在同一页先列出 Publications，再列出 Conferences。打开 `/#research` 默认选中 All，显示全部成果。年份筛选栏固定在左侧，窄屏时移至顶部。选择年份后，只显示当年的成果，空分组自动隐藏。分享 `/#research-2026` 可直接查看 2026 年的成果。`/#publications` 和 `/#conferences` 分别定位到本页的论文和会议部分。

## 本机预览

在这台 Mac 上，双击 `preview.command` 或在项目根目录运行以下命令。

```sh
./preview.command
```

浏览器打开 <http://127.0.0.1:4000/>。修改 Markdown 后保存，等待终端显示生成完毕，再刷新浏览器。修改 `_config.yml` 后需要重新启动。按 Control+C 停止服务。预览只监听本机地址，不会上传内容。

如需在其他电脑预览，请先安装 Ruby 和 Bundler，在项目根目录运行以下命令。本机专用的 `vendor/` 依赖不需要提交到 Git。

```sh
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll serve --safe --host 127.0.0.1
```

## 更新内容

| 需要更新 | 修改位置 |
| --- | --- |
| 英文简介 | [about.md](_includes/content/about.md) |
| 新闻 | [news.md](_includes/content/news.md)，最新一条放在最上方 |
| 期刊论文 | [_publications/](_publications/)，每篇一个 Markdown 文件 |
| 会议 | [_conferences/](_conferences/)，每次会议报告一个 Markdown 文件 |
| 教育和工作经历 | [education.md](_includes/content/education.md) 和 [work.md](_includes/content/work.md) |
| 助教课程 | [teaching.md](_includes/content/teaching.md) |
| 新博客 | [_posts/](_posts/)，按日期倒序显示 |
| 邮箱、Google Scholar、CV | [_config.yml](_config.yml) |

### 更新 Experience

Academia 和 Industry 分别在 `education.md` 和 `work.md` 中维护。每段经历先写年份，下一行用 `: ` 开头，学位或岗位用双星号加粗。不同经历之间留一行空白。机构标志放在 [assets/logos/](assets/logos/)，用 `![](/assets/logos/文件名)` 引用。

单校经历在学位前放校徽，学位后加 `<br>`，下一行缩进两个空格，写 `学校名称, *院系名称*`。如有导师，在院系下方另起一行写 `: {:.supervisor} Supervisor: [导师姓名](网址)`。访学或交换经历紧接对应学位，用 `: ` 另起一条。联合培养只写一次学位，每所学校各用一行 `: {:.school} ![](/assets/logos/文件名) 学校名称, *院系名称*`，最后列一次导师。

工作经历在岗位前放公司标志，下一行缩进两个空格写公司名称。任职期间的项目紧接在公司介绍下方，用 `: {:.project} **Featured Project (年份)**` 开头，下一行缩进两个空格写项目内容。

院系英文名沿用就读或交换时的校方写法。纽约大学的学院和研究中心各用一对星号包裹，便于窄屏换行。

| 学校 | 页面显示的院系 | 校方资料 |
| --- | --- | --- |
| The Hong Kong Polytechnic University | Department of Civil and Environmental Engineering | [系主页](https://www.polyu.edu.hk/cee/) |
| New York University | Tandon School of Engineering, Center for Urban Science + Progress (CUSP) | [CUSP 主页](https://engineering.nyu.edu/research/centers/cusp)、[2025 年校方新闻](https://engineering.nyu.edu/news/norcia-montevideo-cusp-fosters-global-collaboration-urban-technology) |
| Imperial College London | Department of Civil and Environmental Engineering | [交通研究中心课程介绍](https://www.imperial.ac.uk/transport-engineering/courses/)、[2016 年导师所属院系](https://www.imperial.ac.uk/energy-futures-lab/study/annual-conference/sef2016/research-themes/buildings-and-storage/) |
| University College London | Department of Civil, Environmental and Geomatic Engineering | [交通研究中心](https://www.ucl.ac.uk/engineering/civil-environmental-geomatic-engineering/groups-centres-and-sections/centre-transport-studies-cts)、[历史院系表，第 15 页](https://www.ucl.ac.uk/equality-diversity-inclusion/sites/equality_diversity_inclusion/files/2015_ucl_athena_swan_silver_application.pdf#page=15) |
| Southeast University | School of Transportation | [学院英文介绍](https://tc.seu.edu.cn/jt_en/2013/1203/c7958a71013/page.htm)、[2014 年本科专业目录](https://jwc.seu.edu.cn/2014/1218/c3814a113199/page.htm) |
| National Chiao Tung University | Department of Computer Science | [2014 年课程大纲中的校系名称](https://mapl.cs.nycu.edu.tw/course/Pro_2014/files/schma.pdf#page=1)、[校方系史](https://www.cs.nycu.edu.tw/intro/history?locale=en) |

### 更新 Teaching

在 [teaching.md](_includes/content/teaching.md) 中按最近的学期倒序列出课程。标题只写助教岗位。同一门课的学期写在一行，下一行用 `: ` 开头并加粗课名，第三行缩进两个空格，依次写课程编号链接、课程层次、授课教师和学校。授课教师用 `*Instructor: [Prof. Wei Ma][wei-ma]*` 的格式。教师主页链接和学校缩写的全称在文件末尾统一维护。

课程编号链接到 [PolyU 的课程大纲](https://www.polyu.edu.hk/cee/current-students/teaching-and-learning/syllabus/)。链接中的年份对应大纲版本，实际担任助教的学期单独列出。

### 更新 News

在 `news.md` 顶部插入一行。日期用单星号，重点用双星号，链接用 Markdown 普通写法。

```md
- *Jul 2026* I received the **Best Poster Award** at [APTE 2026](https://www.pavement.org.sg/event-details-registration/15th-apte-2026-in-jeju-si-korea-1) for our study of community vibrancy in the era of hybrid work.
```

### 增加论文或会议

- 年份选项由 `_publications/` 和 `_conferences/` 中每篇 Markdown 文件的 `year` 字段自动生成。新增成果时填写四位年份即可，例如 `year: 2026`。
- 合作论文可以复制 [已有条目](_publications/2026-electric-vehicles.md)，改文件名后填写标题、年份、完整署名、期刊引文和 DOI。DOI 只填从 `10.` 开始的标识。
- [代表作](_publications/2024-traffic.md) 使用 `featured: true`，另有图片、数据、代码和简介。换图时同步更新 `figure`、`figure_alt`、`figure_source` 和 `figure_license`。
- 会议可以复制 [已有条目](_conferences/2025-netmob.md)。`presentation` 填 `Poster` 或 `Oral`，显示在作者行末。正文先写会议全名和链接，把地点和日期放在同一个 `<span>…</span>` 里，方便窄屏一起换行。如有奖项，用 `award` 填写奖项名称，网页会将它放在题目旁。
- 在期刊和会议的 `authors` 字段中，给每位通讯作者的姓名末尾加 `*`。例如 `Zhenjie Zheng*, Zijian Hu, Kairui Feng, and Wei Ma*` 中的两位通讯作者都会显示上标星号。
- 论文和会议按年份倒序排列，模板自动加粗 Xiaotong Xu。标题中含英文冒号时请用双引号包住整行的值。只添加可公开的成果。

### 添加博客

在 `_posts/` 下新建 `YYYY-MM-DD-short-title.md`。使用实际发表日期，未来日期的文章默认隐藏。英文示例如下。

```md
---
title: "Notes on commuting data"
lang: en
---

Write the article here.
```

中文文章使用 `lang: zh-CN`。发布后首页 Blog 自动列出文章并标注语言。2018 年的 ArcPy 教程保持在原来的 `2018/10/26/` 目录中，入口由 [legacy-posts.md](_includes/content/legacy-posts.md) 维护。旧页面使用 `css/legacy.css`、原图 `img/4.jpg` 和网站图标。

### 启用 CV

把公开版文件放在 `assets/xiaotong-xu-cv.pdf`，将 `_config.yml` 中的 `cv` 改为 `"/assets/xiaotong-xu-cv.pdf"` 并重启预览。保留空字符串时，CV 仅作为文字展示。

## 预览检查和发布

1. 运行 `bundle exec jekyll build --safe` 可单独生成静态网站。生成目录 `_site/` 由 Jekyll 管理，请在上表中的源文件编辑内容。
2. 在桌面和手机检查标签切换、年份筛选与 All、直接访问会议链接、浏览器前进和后退、导师链接、代表作全图、通讯作者上标以及 Blog 返回路径。
3. 将发布和本地预览分开。准备上线时核对 GitHub Pages 发布分支、目录与构建方式，确保发布流程执行 Jekyll。不要提交本机依赖、简历原稿或其他私人文件。

## 插图

Experience 的标志随站点一起加载。校方素材来自 [PolyU](https://www.polyu.edu.hk/about-polyu/university-identity/)、[NYU Tandon](https://engineering.nyu.edu/faculty/takahiro-yabe)、[Imperial](https://www.imperial.ac.uk/assets/website/images/logo/imperial-600.png)、[UCL](https://cdn.ucl.ac.uk/logos/ucl/ucl-logo--primary.svg) 和 [东南大学](https://www.seu.edu.cn/2023/0527/c47321a446813/page.htm)。2014 年交换经历使用[国立交通大学合校前的校徽](https://museum.lib.nycu.edu.tw/?page_id=77)，图片取自[交大论文模板](https://github.com/davidyslu/NCTU-Thesis-Template/blob/master/Figures/nctu.png)。Industry 使用站主提供的 [T.Y. Lin International 双行标志](assets/logos/tylin.png)。

代表作配图为 [Xu et al., Scientific Data 11, 325 (2024), Figure 4](https://www.nature.com/articles/s41597-024-03149-8/figures/4)，使用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。正方形图框按原比例显示全部 20 座城市和图例，图片来源和许可保留在页面元数据中。

[重庆主城路网与水域底图](assets/images/chongqing-roads.svg) 正北朝上、正东朝右，覆盖主城及绕城高速周边，北至北碚一带，南含鱼洞，西含大学城和西彭，东含江北机场和龙兴。About Me 全屏显示底图，其他标签仅在顶部导航栏透出同一幅地图，各标签均在页脚保留地图署名。地图随窗口等比缩放和裁切，切换标签或滚动正文时导航栏中的地图保持原位。可在 [site.css](assets/site.css) 的 `.masthead::before, #about::before` 调整地图位置和渐隐效果。

数据来自 [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，使用 [OpenFreeMap](https://openfreemap.org/) 提供的 [© OpenMapTiles](https://openmaptiles.org/) 矢量瓦片。底图采用 Web Mercator 投影，范围为东经 105.604°–107.576°、北纬 29.076°–30.144°。`transportation` 图层的主要道路按五个等级设置线宽与深浅，桥梁和隧道沿用所属道路的样式。`water` 图层的河流、湖泊和池塘在拼合后填充浅蓝色，保留江心岛。网页直接加载静态底图，无需在线地图服务或 API 密钥。沿用此图时请保留地图署名和链接。

仅重新生成底图时需要 Python。使用 [生成脚本](_tools/build_chongqing.py) 和本地的 OpenFreeMap 瓦片快照 `20261220_080001_pt`，目录结构为 `11/{x}/{y}.pbf`，其中 x 为 1624–1635，y 为 844–850。安装 NumPy、GeoPandas、Pyogrio、Shapely 2 和 PyProj 后，在项目根目录运行 `python _tools/build_chongqing.py 瓦片根目录`。脚本中的 `ROADS` 控制各等级的线宽和不透明度。日常更新 Markdown 或预览网站无需运行此脚本。
