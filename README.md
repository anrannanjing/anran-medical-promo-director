# 安然·医药推广资料官 · Anran · MedPromo Director

作者：**安然（Anran）**。把 10 篇医药产品经理的实战方法论笔记，蒸馏成一个可直接安装使用的 WorkBuddy 专家 + 技能包。

面向医药产品经理、医学事务、市场部与一线推广团队，覆盖从产品文献库到全套推广资料的制作路径，并内置医药合规自检。

> **如何找到安然**：在 WorkBuddy 专家中心搜索「安然」或「医药推广资料官」；在 Skills 面板搜索「安然」或「医学推广资料」；在 GitHub 搜索「anran medical-promo」。本仓库不含任何具体产品、企业或客户信息。

## 包含内容

```
medical-promo-director/
├── .codebuddy-plugin/plugin.json      # 专家元数据（v2.0）
├── agents/medical-promo-director.md   # 专家人设、能力、工作流程与合规要求
├── avatars/expert.png                 # 512×512 头像
├── skills/medical-promo-material-builder/
│   ├── SKILL.md                       # 总控入口与 10 类资料路由
│   ├── references/                    # 11 个专题 SOP（含合规红线）
│   ├── assets/                        # 4 个可填写模板（CSV/MD）
│   └── scripts/compliance_check.py    # 文案风险词与信源自检脚本
└── README.md
```

另附独立可分发的 `medical-promo-material-builder.skill`（WorkBuddy Skills 面板可直接上传）。

## 10 大模块

1. 产品文献库搭建：内容策略访谈 → 检索平台 → AI 字段提取 → 精读 → 共享知识库
2. 产品彩页（DA）/ 主 KV：议句式结构、页数与折页、创新药附加要素
3. 医学 PPT：科室会 / 病例汇报 / 科普课件，先搭逻辑再填内容 + 设计美化
4. 招商宣讲 PPT：市场容量、竞争格局、产品优势、机会规划、厂家赋能、下游资质
5. 培训资料库：疾病理解、产品理解、市场策略理解、30 问话术、操作视频
6. FAQ 手册：单条三层模板、四大维度、五条铁律、一周产出 SOP
7. 患教科普手册：一人分饰四角、证据分级、患者声音三列表、10 条自检、朗读+回述、患者试读
8. 大会 PPT 四步法：动笔前 5 问、总—分—收、每页五段、四种填料 + 三条铁律
9. 会议资料：大会课件、串场视频音乐、易拉宝
10. 品牌提示物：合规不谈判、场景选材、4 个创意渠道、LOGO 与主 KV 加持

## 安装方式

### 方式 A：WorkBuddy 面板（最简单，Windows / macOS 通用）

1. Skills 面板 →「上传技能」→ 选择 `medical-promo-material-builder.skill` 或技能文件夹
2. 专家中心 →「我的专家」→ 导入 `medical-promo-director/` 目录（或粘贴 `agents/medical-promo-director.md` 正文并分配技能）

### 方式 B：命令行安装（macOS / Linux）

```bash
bash install.sh
```

脚本会把专家拷到 `~/.workbuddy/plugins/marketplaces/my-experts/plugins/`，把技能拷到 `~/.workbuddy/skills/`。若侧栏未立即显示专家，运行注册命令：

```bash
python3 "<WorkBuddy安装目录>/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/expert-manager/scripts/register_expert.py" "$HOME/.workbuddy/plugins/marketplaces/my-experts/plugins/medical-promo-director"
```

### 方式 C：Windows 手动安装

把 `medical-promo-director/` 整个目录复制到：

```
C:\Users\<你的用户名>\.workbuddy\plugins\marketplaces\my-experts\plugins\
```

再运行注册脚本（路径按实际安装位置调整）：

```bash
python "<WorkBuddy安装目录>\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\expert-manager\scripts\register_expert.py" "C:\Users\<你的用户名>\.workbuddy\plugins\marketplaces\my-experts\plugins\medical-promo-director"
```

## 合规声明

本仓库仅分享可复用的方法论与模板，不包含任何具体产品资料、未公开临床数据、企业内部门禁信息或客户/HCP 信息。所有医药推广行为须遵守中国现行法律法规、监管指引、企业合规政策与医院规定；内容不构成医疗建议，也不替代医学、法务、合规部门的正式审核。

## License

MIT
