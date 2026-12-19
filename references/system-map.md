# wf-vibecode 体系图

这条工作流不是一个大而全的技能，而是「一层壳 + 一组零件 + 一份项目契约」。升级零件或换宿主时，先看这张图，知道该动哪一层；按 0～4 共五层看。

## 五层（0–4）

| 层 | 放什么 | 谁维护 |
| --- | --- | --- |
| 0 路由 | 全局 `AGENTS.md` 里的 `wf-router` 段：命中场景就先读对应工作流 | wf-maker 生成，人工确认 |
| 1 工作流 | `wf-vibecode`、`wf-design`、`wf-github-ops`、`wf-maker` 等 | 每个 wf- 自己 |
| 2 零件 | `vibehub`、`oil-explore`、`oil-research`、`oil-plan`、`oil-frontend`、`oil-code-review`、`oil-refactor`、`oil-bug-fix`、`oil-govern`、`oil-delegate`、`webapp-testing` | Oil 上游仓库 + 本机宿主；发布工作流另走 `git-ship` / `wf-github-ops` |
| 3 项目契约 | 项目 `AGENTS.md` 的 `oil-dev` 小节、`docs/术语表.md`、`docs/决策.md`、Spec、`DESIGN.md` | 项目自己 |
| 4 宿主能力 | 当前 Agent 原生子 Agent、shell、真实浏览器、安装包测试环境 | 宿主/本机提供 |

## 一次改动怎么流

```text
需求
  → 采访成开工卡（1）
  → 看仓库 / 查外部事实 / 定方案（2）
  → 用可体验物对齐方向（3）
  → 做一条能用的纵向切片（4）
  → 真实检查 + 独立评审（5）
  → 交付、记录、治理（6）
  → 需要时进入故障修复、零行为重构或发布专线
```

## 谁负责什么

| 事情 | 交给谁 | 不交给谁 |
| --- | --- | --- |
| 把口语需求问清、术语讲明白 | `vibehub` + 主 Agent 采访 | 让用户自己猜技术词 |
| 只读摸清调用链、找可复用组件 | `oil-explore` | 主 Agent 从头读十几个大文件 |
| 查官方文档、竞品、版本和定价 | `oil-research`（只在需要外部事实时） | 用搜索摘要凑结论 |
| 写人看得懂的方案、验收和边界 | `oil-plan` | 直接开写 |
| 视觉方向、交互和设计规范 | `wf-design` / 项目 `DESIGN.md` | 用设计样板代替功能验收 |
| 前端实现、状态与真实数据对接 | `oil-frontend` + 本流程 | 只做假数据就说完成 |
| 非 trivial 改动的独立审查 | `oil-code-review` + 干净上下文 | 写代码的同一上下文自审 |
| 零行为结构重构 | `oil-refactor` | 把修 bug 或加功能混进重构 |
| 原因不明的缺陷 | `oil-bug-fix` | 在报错处加兜底 |
| 长期治理、测试分层、worktree 清理 | `oil-govern` | 凭印象手动整理 |
| 跨 CLI 委派 | `oil-delegate`（用户明确要求时） | 默认把执行和验收外包 |
| 签名、打包、发版 | 本工作流统筹，项目脚本和渠道工具执行 | 未经授权的外发 |

## 子 Agent

- 子 Agent 是主 Agent 的调度能力，不等于 `wf-agent-team`；只读探索、外部调研、大日志分析、独立方案/设计/代码审查都可以由主 Agent 自主派发。
- 写任务必须划清文件归属；同一工作树只给一个写 Agent；并行任务不重叠。
- 只读探索优先轻量快速模型；独立审查用干净上下文；不要把密钥、客户数据或完整隐私日志发给外部模型。
- `wf-agent-team` 在 T2 且有多条互不重叠工作流、跨天固定角色交接、或单 Agent 上下文失控时，可由主 Agent 自主升级；T0、同文件强耦合和严格串行不升级。
- `oil-delegate` 只在用户明确要求跨 CLI 或本机已配置好 runner 时使用；调用前后核对 `git status`。

## 升级后的接线清单

1. 用 magpie 更新技能，或把上游 `skills/<name>` 覆盖到 `~/.config/magpie/library/skills/<name>`。
2. 跑技能自带测试：`py -3 -m unittest discover -s <skill>/tests -p "test_*.py"`。
3. 重新登记依赖，让 `sources.json` 的摘要更新：`py -3 wf.py link wf-vibecode <skill> --mode reference --uses "..."`。
4. 刷新环境清单：`py -3 wf.py env wf-vibecode`。
5. 校验工作流：`py -3 wf.py check wf-vibecode --strict` 与 `py -3 wf.py validate wf-vibecode`。
6. 用一个真实小任务走一遍，确认采访、方向、验证和停点都接得上。

## 已知缺口

- 上游 Oil 技能主要在 macOS 验证，Windows/Linux 需要实机复核。
- 本机 PATH 里可能只有 `dsh`，没有 `codex`/`claude`；跨 CLI 前先确认 runner。
- `oil-refactor` 的行级搬移识别需要 Git 2.19+；它目前以路径引用登记，若宿主技能列表未显示，按 `environment.md` 的路径直接读它的 `SKILL.md`。
- 定时治理还没装成自动化；`oil-govern` 支持巡检，但默认只报告，不自动删改。
- 没有真实设备或外部账号时，L3 只能标「未验证」，不能写成功。

## 维护备注

- 依赖技能的来源、版本与安装方式以 `sources.json` 和 `environment.md` 为准；不要在本文件重复抄版本号。
- 本工作流的硬约束在 [constraints.md](constraints.md)；新增规则前先看它是否已被某条覆盖，避免越加越多。
- `project-map` 和 `arch-grower` 不再是主流程依赖；只有用户明确要求画结构或做架构推演时，才临时调用，不再默认生成项目图。
