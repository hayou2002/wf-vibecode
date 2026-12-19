# wf-vibecode

> 当前版本 `0.0.12`（2026-12-20）

![wf-vibecode 工作流示意:先采访,再对齐方向,最后切片交付](assets/readme/hero.svg)

把「我想做个东西」变成在你自己机器上真的能跑、能验收的改动。

一句话原则:**先把事做对,再让用户看见方向,最后用最小切片和独立证据交付。**

## 从一句想法开始

说“想做个断网也能记账的小工具”就能开始。先看现成方案，再试记一笔、离线重开、升级后核账。你决定是否同步、愿意承担的费用和数据去向。技术选型、验证、交付与维护由助手推进。

[全程引导](references/lifecycle.md) · [组合指南](references/guides/index.md) · [技术栈选型](references/guides/technology-selection.md) · [原版专家路由](references/expert-routing.md) · [开发助手提示词](references/templates/AGENTS.md) · [验收样例](evals/behavior.md)

接手旧项目可运行 `python scripts/project.py <目录> --json`。报告只提供线索，不执行项目代码。

## 六步主线

| 步骤 | 做什么 | 做到才算过 |
| --- | --- | --- |
| 1 采访 | 用你的话问清谁用、场景、痛点、底线和怎样算好 | 你能认出开工卡;未知项有归宿 |
| 2 对齐 | 看现场、查事实、定边界和验收 | 路径和命令已核实;取舍已拍板 |
| 3 看见 | 先用单页 HTML、可点击原型或最小真实样例对齐方向 | 你选了方向,或明确说「你定」 |
| 4 做小 | 先做一条端到端能用的纵向切片 | 这一片能跑、能演示 |
| 5 验真 | 分层检查、真实操作、独立评审 | 每条结论都有证据 |
| 6 收口 | 看最终 diff,说清能用什么、没做什么 | 你知道怎么用、哪里有风险 |

T0 小改走 1→4→5→6;T1/T2 六步全走。裁剪不跳过安全、数据和回归检查。路径决定做法,阶段判据不可跳过。

## 三种档位 + 两条专线

**三种档位**

| 档位 | 什么时候走 | 做到什么程度 |
| --- | --- | --- |
| 1 小改(T0) | 文案、样式、改法明确的小缺陷,不动数据/接口/权限 | 改完 + 相关检查 + 一句回报 |
| 2 单点功能(T1) | 一个你能感觉到的功能,边界清楚 | 一条能用的纵向切片 + 3~5 条验收证据 |
| 3 新建/大改(T2) | 新产品、多层、登录、支付、权限、迁移、外部集成 | 可测规格 + 独立方案审查 + 真实环境验收 |

**两条专线**

- 修故障:先复现,再找根因,在源头修,最后回归。
- 零行为重构:只改内部结构,A/B/C 隔离,先锁定行为再等价验收。

发布和治理在第 6 步收口,不另开平行流程。

## 关键变化

- **先采访,不先写代码**:模糊需求先变成开工卡,技术选择由 AI 负责。
- **先试再扩展**。沿用已有组件做最小体验，方向分歧明显时再比较多个样板。
- **先切片,不一次做全**:每一片都能运行、能演示、能验收。
- **验真换视角**:非 trivial 改动用干净上下文做独立审查,不让写代码的同一上下文自证。
- **子 Agent 按需调度**:只读探索、调研、大日志和独立评审由主 Agent 自主派发;T2 多工作流或上下文失控时可自主升级 `wf-agent-team`,同文件强耦合不扩队。
- **真实环境前置**:Windows 签名、UAC、WebView2、代理、DNS、设备、安装包等问题在方案阶段就检查。

## 三条刹车

- **主动讨论重要分歧**。明确请求可直接执行，不重复索要开工确认。
- **高风险先停**:删数据、改权限、动钱、改线上配置、覆盖别人的改动,先说影响和回滚。
- **对外动作先停**:改代码不等于允许 push、部署、发布、花钱;你明确点名了才做。

完整六条见 `references/constraints.md`。

## 交付看证据

按任务挑选必要内容，小改一句话即可。

```text
现在能用了：
你可以这样确认：<1~3 步：点哪里 → 应看到什么>
改了什么：
验证了什么：
没做 / 没验证：
下一步（可选）：
```

「验证了什么」必须带命令、操作或观察结果;没有就写「未验证」。

## 验证不靠嘴说

```bash
py -3 scripts/run_checks.py list <项目>       # 只列出项目该跑什么检查
py -3 scripts/run_checks.py run <项目> --yes  # 确认后执行,逐项记录命令、退出码、耗时
```

从工程清单识别测试、lint、类型检查和构建。核实项目脚本后再执行，可用 `--only` 选一项。文档里的命令仅供阅读。请求执行时退出码 0 表示检查成功，1 表示失败，2 表示无法验证或参数错误。

web 界面可挂 `webapp-testing`;桌面端或安装包项目用最终签名包验收。

## 长期项目

已有入口先复用。长期项目缺交接入口时再补 `AGENTS.md`，写清运行与验证方式、风险、禁改范围和当前权威记录。

Spec 写日期、状态、「本期不做」和可执行验收;技术决策沿用现有记录，缺少时写 `docs/adr/`，见[技术栈搭配](references/guides/technology-selection.md);版本写 `CHANGELOG.md`;跨天摘要写 `docs/开发日志.md`。文档过期比没有文档更危险,定期交 `oil-govern` 巡检。

## 依赖取舍

主链路（默认登记）:

- `vibehub`:把口语需求翻准;
- `oil-explore`:只读看仓库;
- `oil-research`:只在需要外部事实时查一手资料;
- `oil-plan`:方案、验收、内审和派发;
- `wf-design` + `oil-frontend`:方向与前端实现;
- `oil-code-review`:非 trivial 改动的独立审查;
- `oil-refactor`:零行为结构重构;
- `oil-bug-fix`:原因不明的缺陷;
- `wf-agent-team`:T2 多工作流、跨天交接或单 Agent 上下文失控时自主升级。

条件使用:

- `oil-govern`:长期治理、测试分层和 worktree;
- `oil-delegate`:只有用户明确要求跨 CLI 时;
- `webapp-testing`:web 界面真浏览器验证。

陌生领域与问题转译按需参考 `pathfinder`、`reframe`，跨模块用 `blast-radius`，重复验收参考 `create-verification-skill`。项目写作按需用 `oil-tone` 和 `oil-write`。

版本管理按授权交接。

- `git-ship` / `wf-github-ops`:分支 PR、Git 整理和 Release。

已移除:

- `development-reference-library`:与 `oil-research` 职责重叠，外部事实统一走 `oil-research`。
- `project-map` / `arch-grower`:只有用户明确要求画结构或做架构推演时临时调用。

## 安装

```bash
npx skills add hayou2002/wf-vibecode
```

## 同系列

- [wf-maker](https://github.com/hayou2002/wf-maker):把流程做成工作流 Skill
- [wf-design](https://github.com/hayou2002/wf-design):网页、界面、交互与视觉设计
- [wf-github-ops](https://github.com/hayou2002/wf-github-ops):本地 Git 整理与 GitHub 上传
- [wf-office](https://github.com/hayou2002/wf-office):办公文档排版与验收

## 许可

MIT
