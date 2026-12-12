# Oxford 3000 精读 · Oxford 3000 Intensive Reading for Junior High

面向中国初中生的 CEFR 分级英语词汇精读课程：以牛津 Oxford 3000 核心词表为纲，把全部 **2,999 个词头（A1–B2）** 编成 **101 课**，学词汇的同时学知识——日常、科学、经济、社会、生物、历史等题材，对话与阅读短文两种课型交替。

An intensive-reading course for Chinese junior-high students, built on the Oxford 3000 core word list: all 2,999 headwords (CEFR A1–B2) in 101 lessons.

## 规模 / Scale

| 等级 | 词头 | 课数 |
|---|---|---|
| A1 | 900 | 30 |
| A2 | 800 | 27 |
| B1 | 699 | 24 |
| B2 | 600 | 20 |
| **合计** | **2,999** | **101** |

（按词头在词表中的首次出现等级切片；同词头在更高级的新词性/新义条目并入首课词卡备注。）

## 每课结构 / Lesson structure（九个模块）

导读 → 课文（对话或短文，目标词加粗）→ 全文翻译 → 长难句解析 → 重点短语 → 词汇卡（音标/词性/释义/例句）→ 理解题（四选一）→ 挖空练习 → 小结。每课 30 个目标词、1 张主题插图（扁平矢量风）。

## 编排规范 / Editorial rules

- 全套美式英语；非目标词严格不超本课等级（每课最多 1 个脚注标明的拓展词）
- 词卡词性与词库条目逐项镜像，由程序自动校验
- 全部目标词覆盖经机器核验：恰好用一次、不增不漏

详见 [docs/评审汇总与编排规范v1.md](docs/评审汇总与编排规范v1.md) 与 [docs/需求分析与实施方案.md](docs/需求分析与实施方案.md)。

## 制作流水线 / Production

统筹与终审 Ziggy（Muse）→ 初稿 ChatGPT → 复核 Gemini → 汇总定稿 → HTML 生成 Claude Code（Ember）→ 本仓库交付。每课成品为单文件 HTML（图片内嵌）。

## 进度 / Progress

- [x] 词库建成并核验（3,311 条目 / 2,999 词头，与官方 3000 勾稽一致）
- [x] 样课 3 课定稿（A1 对话 / A2 短文 / B1 短文）＋编排规范 v1 锁定
- [ ] 课程地图（101 课主题分组）— 进行中
- [ ] A1 量产（30 课）
- [ ] A2 / B1 / B2 量产

## 词表来源 / Source

Oxford 3000™ word lists by CEFR level (Oxford University Press). 本仓库为个人学习用途的原创练习材料，课文、译文与练习均为原创。
