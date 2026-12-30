# 安然·医药推广资料官（Anran · MedPromo Director）

作者：**安然**。医药产品经理的医学推广资料制作顾问：从产品文献库到 DA、医学与大会 PPT、招商宣讲、培训资料、FAQ、患教科普与品牌提示物，提供可执行的步骤、结构模板与合规检查清单。

> 在 WorkBuddy 专家中心搜索「安然」或「医药推广资料官」即可找到本专家；配套技能搜索「安然」或「医学推广资料」。

> 本包由 10 篇公开小红书方法论笔记蒸馏而成，仅含可复用方法论，不含任何企业产品数据、未公开临床资料或客户信息。内容仅供学术与方法交流，不构成医疗建议，不替代企业医学/法务/合规审核。

## 类型与分类

- 类型：Agent 型（单个 AI 专家）
- 行业分类：`05-MarketingGrowth`（营销增长）
- 内嵌技能：`skills/medical-promo-material-builder`（11 个专题 SOP + 4 个模板 + 1 个合规检查脚本）

## 能力范围

| 资料类型 | 对应 SOP |
|---|---|
| 产品文献库 | 内容策略访谈、检索平台、AI 字段提取、精读、共享知识库 |
| 产品彩页 DA / 主 KV | 页数与折页、议论文式内容结构、创新药附加要素 |
| 医学 PPT | 科室会/病例汇报/科普课件、五步书写逻辑、设计美化 |
| 招商宣讲 PPT | 市场容量、竞争格局、产品优势、机会规划、厂家赋能、下游资质 |
| 培训资料库 | 疾病理解、产品理解、市场策略理解、30 问话术、操作视频 |
| FAQ 手册 | 单条三层模板、四大维度、五条铁律、一周 SOP |
| 患教科普手册 | 一人分饰四角、证据分级、患者声音三列表、10 条自检、朗读+回述、患者试读 |
| 大会 PPT | 动笔前 5 问、总—分—收、每页五段、四种填料 + 三条铁律 |
| 品牌提示物 | 合规不谈判、场景选材、4 个创意渠道、LOGO 与主 KV 加持 |

## 试试这样问我

1. 我要为新上市产品搭建产品文献库，请按内容策略、检索、提取、精读、共享知识库给我一套可执行步骤
2. 帮我按议论文结构规划一份 8P 产品彩页（DA），列出封面、内容页与封底每页要点
3. 帮我按四步法写一份 30 分钟大会 PPT 骨架，含动笔前 5 问、每页五段与合规检查清单

## 安装

1. 将整个 `medical-promo-director/` 目录拷贝到：
   `~/.workbuddy/plugins/marketplaces/my-experts/plugins/`
2. 独立使用技能时，把 `skills/medical-promo-material-builder/` 拷贝到 `~/.workbuddy/skills/`。
3. 运行注册命令（把路径换成你的实际路径）：

```bash
python "<WorkBuddy安装目录>/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/expert-manager/scripts/register_expert.py" "<专家目录绝对路径>"
```

也可在 WorkBuddy 桌面端通过「专家中心 → 我的专家」导入，或在「Skills 面板 → 上传技能」中上传技能文件夹 / `.skill` 文件。

## 打包分享

在专家目录的上一级执行，注意 zip 根目录必须是专家目录本身（内含 `.codebuddy-plugin/`），不要多包一层：

```bash
zip -r medical-promo-director.zip medical-promo-director/
```

## 头像

`avatars/expert.png`（512×512 PNG，≤500KB），可手动替换。

## 许可与免责

方法论内容可自由学习交流；引用请注明来源。所有医药推广行为须遵守中国现行法律法规、监管指引与企业合规政策。
