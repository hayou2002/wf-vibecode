# wf-vibecode 体系图

这条工作流不是一个大而全的技能，而是「一层壳 + 一组零件 + 一份项目契约」。升级零件或换宿主时，先看这张图，知道该动哪一层。

## 四层

| 层 | 放什么 | 谁维护 |
| --- | --- | --- |
| 0 路由 | 全局 `AGENTS.md` 里的 `wf-router` 段：命中场景就先读对应工作流 | wf-maker 生成，人工确认 |
| 1 工作流 | `wf-vibecode`、`wf-design`、`wf-github-ops`、`wf-maker` 等 | 每个 wf- 自己 |
| 2 零件 | `oil-explore`、`oil-plan`、`oil-frontend`、`oil-code-review`、`oil-bug-fix`、`oil-govern`、`vibehub`、`webapp-testing`、`git-ship`、`project-map`、`arch-grower` | 上游仓库 + magpie |
| 3 项目契约 | 项目 `AGENTS.md` 的 `oil-dev` 小节、`docs/术语表.md`、`docs/决策.md`、`docs/` 方案 | 项目自己 |
| 4 宿主能力 | 当前 Agent 原生子 Agent、shell、真实浏览器 | 宿主/本机提供 |

## 一次改动怎么流

```text
需求
  → 路由层选工作流
  → 听懂 / 看住 / 定好 / 做小 / 验真 / 交付
  → 需要时用 project-map 选配方展示（不是固定模板）
  → 零件层按需取用（不全走）
  → 项目契约提供快测、门禁、高风险与禁改目录
  → 分层验证（秒级 → 关联快测 → 合并门禁）
  → 收口：说清能用什么、改了什么、验了什么、没做什么
```

## 谁负责什么

| 事情 | 交给谁 | 不交给谁 |
| --- | --- | --- |
| 把口语需求翻准、术语讲清 | `vibehub` | 让用户自己猜技术词 |
| 只读摸清调用链、找可复用组件 | `oil-explore` | 未启用小队时主 Agent 从头读十几个大文件 |
| 写人看得懂的方案、定验收点 | `oil-plan` | 直接开写 |
| 界面、交互与前端状态实现 | `oil-frontend` | 纯后端也硬套前端流程 |
| 视觉方向、好不好看 | `wf-design` | 用设计样板代替产品验收 |
| 结构推演、契约、切任务卡（内部） | `arch-grower`（只在复杂面改/大改时用） | 点改、改法已清楚的小活、把图直接给用户 |
| 把项目结构、进度、问题画给用户看 | `project-map`（先选配方） | 固定模板硬套、把 graph.json 直接给用户 |
| 审代码、查越界与高风险 | `oil-code-review` | 让写代码的同一上下文自审 |
| 原因不明的缺陷 | `oil-bug-fix` | 在报错处加兜底 |
| 文档、测试、worktree、分支治理 | `oil-govern` | 凭印象手动整理 |
| 签名、打包、发版 | 项目自己的脚本 | 这套技能 |

## 委派与子 Agent

- 只有用户明确点名才经过 `wf-agent-team`；未点名、没有它或计划未获准时，主 Agent 按本工作流独立完成，单模型也可运行。
- 一次确认覆盖计划内各阶段和约定返工；扩大范围或使用计划外资源才重新确认。
- 写代码的任务：工作区干净或独立 worktree；审查、会诊只读，回来核对 `git status`。
- 跨 CLI 不属于默认小队；只有用户明确要求时才用 `oil-delegate`，并先在它那里 onboarding 选 runner。
- 任务描述会发给外部模型，可能计费；不放密钥和隐私数据。

## 升级后的接线清单

1. 用 magpie 更新技能，或把上游 `skills/<name>` 覆盖到 `~/.config/magpie/library/skills/<name>`。
2. 跑技能自带测试：`python -m unittest discover -s <skill>/tests -p "test_*.py"`。
3. 重新登记依赖，让 `sources.json` 的摘要更新：`python wf.py link wf-vibecode <skill> --mode reference --uses "..."`。
4. 刷新环境清单：`python wf.py env wf-vibecode`。
5. 校验工作流：`python wf.py check wf-vibecode` 和 `python wf.py validate wf-vibecode`。
6. 用一个真实小任务走一遍，确认路由、档位和验证都接得上。

## 已知缺口

- `wf-agent-team` 只在当前 Agent 中使用原生 `wf-*` 自定义角色，不使用外部 Harness。
- `oil-delegate` 的单元测试在 Windows 上因 POSIX 测试桩失败；扫描和调用逻辑可用，但升级后要手动确认一次。
- 定时治理还没装成自动化；`oil-govern` 支持每日巡检，但默认只报告，不自动删改。
- `arch-grower` 的 `.arch/` 是本地状态，默认不进 git；只有 `docs/架构看板.html` 作为交付物可选提交。
- 本机 PATH 里可能只有 `dsh`，没有 `codex`/`claude`；跨 CLI 前先确认 runner。

## 维护备注

- 依赖技能的来源、版本与安装方式以 `sources.json` 和 `environment.md` 为准；不要在本文件重复抄版本号。
- `arch-grower` 是从 GitHub `Tobi1chi/arch-grower` 手动复制进 magpie 库的，没有 `.git`；升级时重新拉一份覆盖，再跑 `wf.py link` 刷新哈希。
- 本工作流的硬约束在 [constraints.md](constraints.md)；新增规则前先看它是否已被某条覆盖，避免越加越多。
