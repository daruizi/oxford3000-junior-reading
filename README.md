# Oxford 3000 精读 · Oxford 3000 Intensive Reading for Junior High

面向中国初中生的 CEFR 分级英语词汇精读课程：以牛津 Oxford 3000 核心词表为纲，把全部 **2,999 个词头（A1–B2）** 编成 **101 课**，学词汇的同时学知识——日常、科学、经济、社会、生物、历史等题材，对话与阅读短文两种课型交替。

An intensive-reading course for Chinese junior-high students, built on the Oxford 3000 core word list: all 2,999 headwords (CEFR A1–B2) in 101 lessons.

**续编 Oxford 5000（面向高中）**：在 3000 之上续编 Oxford 5000 的增量词头——B2+ 卷 698 个新词头（24 课）、C1 卷 1,280 个新词头（43 课，另含 32 个熟词生义条目），两卷各自独立编号。两套合计 **168 课**，已全部上线。

The Oxford 5000 extension adds the incremental headwords beyond the 3000: 698 at B2+ (24 lessons) and 1,280 at C1 (43 lessons, plus 32 familiar words with new senses), numbered independently within each volume — 168 lessons in total.

## 规模 / Scale

| 等级 | 词头 | 课数 |
|---|---|---|
| A1 | 900 | 30 |
| A2 | 800 | 27 |
| B1 | 699 | 24 |
| B2 | 600 | 20 |
| **合计** | **2,999** | **101** |

Oxford 5000 增量（新词头，不与 3000 重复）：

| 等级 | 新词头 | 课数 |
|---|---|---|
| B2+ | 698 | 24 |
| C1 | 1,280（＋32 熟词生义） | 43 |
| **合计** | **1,978** | **67** |

（按词头在词表中的首次出现等级切片；同词头在更高级的新词性/新义条目并入首课词卡备注。）

## 每课结构 / Lesson structure（九个模块）

导读 → 课文（对话或短文，目标词加粗）→ 全文翻译 → 长难句解析 → 重点短语 → 词汇卡（音标/词性/释义/例句）→ 理解题（四选一）→ 挖空练习 → 小结。每课约 30 个目标词、1 张主题插图（扁平矢量风）。

## 编排规范 / Editorial rules

- 全套美式英语；非目标词严格不超本课等级（每课最多 2 个脚注标明的拓展词）
- 词卡词性与词库条目逐项镜像，由程序自动校验
- 全部目标词覆盖经机器核验：恰好用一次、不增不漏

详见 [docs/评审汇总与编排规范v1.md](docs/评审汇总与编排规范v1.md) 与 [docs/需求分析与实施方案.md](docs/需求分析与实施方案.md)。

## 制作流水线 / Production

统筹与终审 Ziggy（Muse）→ 初稿 ChatGPT → 复核 Gemini → 汇总定稿 → HTML 生成 Claude Code→ 本仓库交付。每课成品为单文件 HTML（图片内嵌）。

## 进度 / Progress

- [x] 词库建成并核验（3,311 条目 / 2,999 词头，与官方 3000 勾稽一致）
- [x] 样课 3 课定稿（A1 对话 / A2 短文 / B1 短文）＋编排规范 v1 锁定
- [x] 课程地图（101 课主题分组）
- [x] A1 量产（30 课）
- [x] A2 / B1 / B2 量产（27 / 24 / 20 课）— Oxford 3000 全 101 课定稿上线
- [x] Oxford 5000 续编：B2+ 24 课 / C1 43 课定稿上线 — 全六卷共 168 课

## 词表来源 / Source

Oxford 3000™ / Oxford 5000™ word lists by CEFR level (Oxford University Press). 本仓库为个人学习用途的原创练习材料，课文、译文与练习均为原创。

## Lessons 索引 / Lesson index


### A1（Lesson 01–30）

- [Lesson 01](lessons/a1/lesson01.html)
- [Lesson 02](lessons/a1/lesson02.html)
- [Lesson 03](lessons/a1/lesson03.html)
- [Lesson 04](lessons/a1/lesson04.html)
- [Lesson 05](lessons/a1/lesson05.html)
- [Lesson 06](lessons/a1/lesson06.html)
- [Lesson 07](lessons/a1/lesson07.html)
- [Lesson 08](lessons/a1/lesson08.html)
- [Lesson 09](lessons/a1/lesson09.html)
- [Lesson 10](lessons/a1/lesson10.html)
- [Lesson 11](lessons/a1/lesson11.html)
- [Lesson 12](lessons/a1/lesson12.html)
- [Lesson 13](lessons/a1/lesson13.html)
- [Lesson 14](lessons/a1/lesson14.html)
- [Lesson 15](lessons/a1/lesson15.html)
- [Lesson 16](lessons/a1/lesson16.html)
- [Lesson 17](lessons/a1/lesson17.html)
- [Lesson 18](lessons/a1/lesson18.html)
- [Lesson 19](lessons/a1/lesson19.html)
- [Lesson 20](lessons/a1/lesson20.html)
- [Lesson 21](lessons/a1/lesson21.html)
- [Lesson 22](lessons/a1/lesson22.html)
- [Lesson 23](lessons/a1/lesson23.html)
- [Lesson 24](lessons/a1/lesson24.html)
- [Lesson 25](lessons/a1/lesson25.html)
- [Lesson 26](lessons/a1/lesson26.html)
- [Lesson 27](lessons/a1/lesson27.html)
- [Lesson 28](lessons/a1/lesson28.html)
- [Lesson 29](lessons/a1/lesson29.html)
- [Lesson 30](lessons/a1/lesson30.html)

### A2（Lesson 31–57）

- [Lesson 31](lessons/a2/lesson31.html)
- [Lesson 32](lessons/a2/lesson32.html)
- [Lesson 33](lessons/a2/lesson33.html)
- [Lesson 34](lessons/a2/lesson34.html)
- [Lesson 35](lessons/a2/lesson35.html)
- [Lesson 36](lessons/a2/lesson36.html)
- [Lesson 37](lessons/a2/lesson37.html)
- [Lesson 38](lessons/a2/lesson38.html)
- [Lesson 39](lessons/a2/lesson39.html)
- [Lesson 40](lessons/a2/lesson40.html)
- [Lesson 41](lessons/a2/lesson41.html)
- [Lesson 42](lessons/a2/lesson42.html)
- [Lesson 43](lessons/a2/lesson43.html)
- [Lesson 44](lessons/a2/lesson44.html)
- [Lesson 45](lessons/a2/lesson45.html)
- [Lesson 46](lessons/a2/lesson46.html)
- [Lesson 47](lessons/a2/lesson47.html)
- [Lesson 48](lessons/a2/lesson48.html)
- [Lesson 49](lessons/a2/lesson49.html)
- [Lesson 50](lessons/a2/lesson50.html)
- [Lesson 51](lessons/a2/lesson51.html)
- [Lesson 52](lessons/a2/lesson52.html)
- [Lesson 53](lessons/a2/lesson53.html)
- [Lesson 54](lessons/a2/lesson54.html)
- [Lesson 55](lessons/a2/lesson55.html)
- [Lesson 56](lessons/a2/lesson56.html)
- [Lesson 57](lessons/a2/lesson57.html)

### B1（Lesson 58–81）

- [Lesson 58](lessons/b1/lesson58.html)
- [Lesson 59](lessons/b1/lesson59.html)
- [Lesson 60](lessons/b1/lesson60.html)
- [Lesson 61](lessons/b1/lesson61.html)
- [Lesson 62](lessons/b1/lesson62.html)
- [Lesson 63](lessons/b1/lesson63.html)
- [Lesson 64](lessons/b1/lesson64.html)
- [Lesson 65](lessons/b1/lesson65.html)
- [Lesson 66](lessons/b1/lesson66.html)
- [Lesson 67](lessons/b1/lesson67.html)
- [Lesson 68](lessons/b1/lesson68.html)
- [Lesson 69](lessons/b1/lesson69.html)
- [Lesson 70](lessons/b1/lesson70.html)
- [Lesson 71](lessons/b1/lesson71.html)
- [Lesson 72](lessons/b1/lesson72.html)
- [Lesson 73](lessons/b1/lesson73.html)
- [Lesson 74](lessons/b1/lesson74.html)
- [Lesson 75](lessons/b1/lesson75.html)
- [Lesson 76](lessons/b1/lesson76.html)
- [Lesson 77](lessons/b1/lesson77.html)
- [Lesson 78](lessons/b1/lesson78.html)
- [Lesson 79](lessons/b1/lesson79.html)
- [Lesson 80](lessons/b1/lesson80.html)
- [Lesson 81](lessons/b1/lesson81.html)

### B2（Lesson 82–101）

- [Lesson 82](lessons/b2/lesson82.html)
- [Lesson 83](lessons/b2/lesson83.html)
- [Lesson 84](lessons/b2/lesson84.html)
- [Lesson 85](lessons/b2/lesson85.html)
- [Lesson 86](lessons/b2/lesson86.html)
- [Lesson 87](lessons/b2/lesson87.html)
- [Lesson 88](lessons/b2/lesson88.html)
- [Lesson 89](lessons/b2/lesson89.html)
- [Lesson 90](lessons/b2/lesson90.html)
- [Lesson 91](lessons/b2/lesson91.html)
- [Lesson 92](lessons/b2/lesson92.html)
- [Lesson 93](lessons/b2/lesson93.html)
- [Lesson 94](lessons/b2/lesson94.html)
- [Lesson 95](lessons/b2/lesson95.html)
- [Lesson 96](lessons/b2/lesson96.html)
- [Lesson 97](lessons/b2/lesson97.html)
- [Lesson 98](lessons/b2/lesson98.html)
- [Lesson 99](lessons/b2/lesson99.html)
- [Lesson 100](lessons/b2/lesson100.html)
- [Lesson 101](lessons/b2/lesson101.html)

## Oxford 5000 增量 · Lessons 索引（续）

### B2+（Lesson 01–24）

- [Lesson 01](lessons/b2plus/lesson01.html)
- [Lesson 02](lessons/b2plus/lesson02.html)
- [Lesson 03](lessons/b2plus/lesson03.html)
- [Lesson 04](lessons/b2plus/lesson04.html)
- [Lesson 05](lessons/b2plus/lesson05.html)
- [Lesson 06](lessons/b2plus/lesson06.html)
- [Lesson 07](lessons/b2plus/lesson07.html)
- [Lesson 08](lessons/b2plus/lesson08.html)
- [Lesson 09](lessons/b2plus/lesson09.html)
- [Lesson 10](lessons/b2plus/lesson10.html)
- [Lesson 11](lessons/b2plus/lesson11.html)
- [Lesson 12](lessons/b2plus/lesson12.html)
- [Lesson 13](lessons/b2plus/lesson13.html)
- [Lesson 14](lessons/b2plus/lesson14.html)
- [Lesson 15](lessons/b2plus/lesson15.html)
- [Lesson 16](lessons/b2plus/lesson16.html)
- [Lesson 17](lessons/b2plus/lesson17.html)
- [Lesson 18](lessons/b2plus/lesson18.html)
- [Lesson 19](lessons/b2plus/lesson19.html)
- [Lesson 20](lessons/b2plus/lesson20.html)
- [Lesson 21](lessons/b2plus/lesson21.html)
- [Lesson 22](lessons/b2plus/lesson22.html)
- [Lesson 23](lessons/b2plus/lesson23.html)
- [Lesson 24](lessons/b2plus/lesson24.html)

### C1（Lesson 01–43）

- [Lesson 01](lessons/c1/lesson01.html)
- [Lesson 02](lessons/c1/lesson02.html)
- [Lesson 03](lessons/c1/lesson03.html)
- [Lesson 04](lessons/c1/lesson04.html)
- [Lesson 05](lessons/c1/lesson05.html)
- [Lesson 06](lessons/c1/lesson06.html)
- [Lesson 07](lessons/c1/lesson07.html)
- [Lesson 08](lessons/c1/lesson08.html)
- [Lesson 09](lessons/c1/lesson09.html)
- [Lesson 10](lessons/c1/lesson10.html)
- [Lesson 11](lessons/c1/lesson11.html)
- [Lesson 12](lessons/c1/lesson12.html)
- [Lesson 13](lessons/c1/lesson13.html)
- [Lesson 14](lessons/c1/lesson14.html)
- [Lesson 15](lessons/c1/lesson15.html)
- [Lesson 16](lessons/c1/lesson16.html)
- [Lesson 17](lessons/c1/lesson17.html)
- [Lesson 18](lessons/c1/lesson18.html)
- [Lesson 19](lessons/c1/lesson19.html)
- [Lesson 20](lessons/c1/lesson20.html)
- [Lesson 21](lessons/c1/lesson21.html)
- [Lesson 22](lessons/c1/lesson22.html)
- [Lesson 23](lessons/c1/lesson23.html)
- [Lesson 24](lessons/c1/lesson24.html)
- [Lesson 25](lessons/c1/lesson25.html)
- [Lesson 26](lessons/c1/lesson26.html)
- [Lesson 27](lessons/c1/lesson27.html)
- [Lesson 28](lessons/c1/lesson28.html)
- [Lesson 29](lessons/c1/lesson29.html)
- [Lesson 30](lessons/c1/lesson30.html)
- [Lesson 31](lessons/c1/lesson31.html)
- [Lesson 32](lessons/c1/lesson32.html)
- [Lesson 33](lessons/c1/lesson33.html)
- [Lesson 34](lessons/c1/lesson34.html)
- [Lesson 35](lessons/c1/lesson35.html)
- [Lesson 36](lessons/c1/lesson36.html)
- [Lesson 37](lessons/c1/lesson37.html)
- [Lesson 38](lessons/c1/lesson38.html)
- [Lesson 39](lessons/c1/lesson39.html)
- [Lesson 40](lessons/c1/lesson40.html)
- [Lesson 41](lessons/c1/lesson41.html)
- [Lesson 42](lessons/c1/lesson42.html)
- [Lesson 43](lessons/c1/lesson43.html)
