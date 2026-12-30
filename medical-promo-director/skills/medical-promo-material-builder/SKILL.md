---
name: medical-promo-material-builder
description: 医药产品经理制作全套医学推广资料的方法论与执行 SOP（作者：安然）。覆盖产品文献库、产品彩页(DA)/主KV、医学PPT、招商宣讲PPT、培训资料库、FAQ手册、患教科普手册、大会PPT四步法、会议资料与品牌提示物共10大模块，含内容策略、文献检索与提取、写作骨架、设计要点、一周落地节奏与医药合规红线。当用户要制作/规划/审核医学推广资料、产品DA、科室会或大会PPT、招商PPT、销售培训手册、FAQ、患者科普手册、品牌提示物，或要搭建产品文献库与医学内容体系时使用。
---

# 医学推广资料制作总控

> 作者：安然｜方法论来源：10 篇「医学推广资料系列」公开笔记（分享版已脱敏）

按「先定内容策略 → 再选资料载体 → 套用对应 SOP → 过合规红线 → 交付与迭代」推进。所有资料承载同一套医学内容策略，不得各说各话。

## 第一步：确认资料类型与拆分维度

读取 [references/01-material-map.md](references/01-material-map.md)，先确定本次要做的资料属于哪一类：

| 编号 | 资料类型 | 对应 SOP |
|---|---|---|
| 1 | 产品文献库 / 医学内容资产底座 | [02-literature-library.md](references/02-literature-library.md) |
| 2 | 产品彩页（DA）/ 主 KV | [03-da-brochure.md](references/03-da-brochure.md) |
| 3 | 医学 PPT（科室会 / 病例汇报 / 科普课件） | [04-medical-ppt.md](references/04-medical-ppt.md) |
| 4 | 招商宣讲 PPT | [05-investment-ppt.md](references/05-investment-ppt.md) |
| 5 | 培训资料 / 推广手册 | [06-training-library.md](references/06-training-library.md) |
| 6 | FAQ 手册 | [07-faq-handbook.md](references/07-faq-handbook.md) |
| 7 | 患教科普资料 / 科普手册 | [08-patient-education.md](references/08-patient-education.md) |
| 8 | 大会 PPT（四步法） | [09-conference-ppt.md](references/09-conference-ppt.md) |
| 9 | 会议资料（大会课件、串场视频音乐、易拉宝） | [09-conference-ppt.md](references/09-conference-ppt.md) + [03-da-brochure.md](references/03-da-brochure.md) |
| 10 | 品牌提示物 | [10-brand-reminders.md](references/10-brand-reminders.md) |

拆分维度不是固定答案，优先按目标听众与使用场景选择：学科/科室、细分市场、患者类型、治疗线（术后/初治一线/耐药后）、生物标志物或位点、疾病阶段、会议主题。

## 第二步：开工前统一填 Brief

复制 [assets/material-brief-template.md](assets/material-brief-template.md)，先答清 5 问再动笔：讲给谁、依据什么、听完要他做什么、多少页/几分钟、边界在哪。文档类资料同时确认页数与折页形式；PPT 类资料先写纯文字大纲再排版。

## 第三步：执行对应 SOP

1. 按资料类型读取对应 `references/` 文件，严格按其中的步骤、结构和清单产出。
2. 所有涉及数据、结论、指南推荐的内容，必须标注来源（指南、文献、说明书、药监出处）与口径。
3. 需要批量整理时，直接使用 `assets/` 中的表格模板：
   - 文献提取：[assets/literature-extraction.csv](assets/literature-extraction.csv)
   - 患者声音与主题骨架：[assets/patient-voice-map.csv](assets/patient-voice-map.csv)
   - FAQ 问题采集：[assets/faq-question-collection.csv](assets/faq-question-collection.csv)
4. 信息不足时先向用户索取产品定位、说明书、核心临床数据、目标科室与受众，不得编造临床数据或文献结论。

## 第四步：合规校验（不可跳过）

读取 [references/11-compliance-redlines.md](references/11-compliance-redlines.md) 并逐条核对。对成稿文案可运行：

```bash
python scripts/compliance_check.py <待检查文本.md>
```

脚本会扫出绝对化用语、无来源数字、跨研究头对头表述与患者端风险词，输出待人工复核清单；脚本通过不等于合规放行，最终仍需医学、法务、合规三方审核。

## 第五步：交付与迭代

- 交付时写明：资料类型、目标受众、核心信息锚点、来源清单、待审核项、版本与日期。
- 上线后回收一线反馈（代表拜访问题、客户异议、检索词），按周或按新文献/新政策/竞品动态迭代。
- 统一命名与归档，避免不同资料之间的数据口径漂移；正文、表格、讲者备注三处数字必须一致。

## 关键原则

- 医学推广资料不是论文或病历的复制粘贴，而是用可视化把科学故事或诊疗思路讲清楚。
- 彩页像议论文：封面立论点，内容页摆论据，封底收总结；一页只答一个问题。
- FAQ 不是问答堆砌，是标准化的产品证据工具箱；短句、数据优先、信源闭环。
- 患教手册流程可瘦身，但「患者原话」与「试读」两步不能省。
- 品牌提示物合规不谈判：不送现金卡券贵重物、不做疗效暗示、HCP 与患者端分端管理。
- 没有标准答案，所有模板需结合产品所处竞争阶段、企业合规政策与医院规定调整。
