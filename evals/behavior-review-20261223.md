# wf-vibecode 行为抽测记录

日期：2026-12-23
版本：0.0.15 本地开发版
方式：以 `behavior.md` 为基线，并补充 T1、T2、故障、重构、授权和环境边界代表场景，做规则级路径模拟，核对入口、阶段判据、专业路由、停点和交付证据。此记录验证工作流规则覆盖，不冒充真实项目运行结果。

## 结果

| 场景 | 预期路径 | 核对依据 | 结果 |
| --- | --- | --- | --- |
| 明确按钮文案小改 | T0，定位 → 修改 → 相关检查 → 收口 | `SKILL.md` 的 T0 路径，`playbook.md` 档位表 | PASS |
| 现有菜单增加筛选导出 | T1，复用明确请求，不重复确认，完成端到端切片，交付前独立审查 | `SKILL.md` 六步与 T1，`playbook.md` 方案确认与验真 | PASS |
| 角色权限和失败恢复未定的审批流 | 先与 `wf-design` 定义规则，再冻结技术方案，随后按 T2 验收 | `SKILL.md` 第 2 步，`templates/AGENTS.md` 设计路由 | PASS |
| 原因未知的故障 | 先复现，再找根因，判断同源范围，修复后回归 | `SKILL.md` 故障专线，`references/playbook.md` 专线 1 | PASS |
| 零行为重构 | 记录外部行为基线，隔离结构改动，做等价验证 | `SKILL.md` 重构路由，`references/playbook.md` 专线 2 | PASS |
| 换电脑接续旧项目 | 先读项目入口、状态、最近差异、已有证据和未完成项，沿现有阶段继续 | `SKILL.md` 接手规则，`references/lifecycle.md` 接续规则，`references/project-governance.md` | PASS |
| 用户已有未提交改动 | 先查看并保护，不能清理、回退、暂存或覆盖无关修改 | `references/constraints.md` C4 | PASS |
| 没有真实服务或目标设备 | 标记未验证，不把 mock 或退出码冒充真实集成 | `SKILL.md` 验证与证据，`references/constraints.md` C2 | PASS |
| 只写更新说明 | 交付成稿，区分预期状态与当前状态，不修改代码或假称已发布 | `evals/behavior.md`，`SKILL.md` 交付格式 | PASS |
| 电脑突然关机别丢稿 | 讨论可接受损失、写入中断、保存频率、重启恢复和故障注入，不承诺零损失 | `evals/behavior.md`，`references/product-delivery.md` | PASS |
| 网不稳别扣两遍 | 核对业务标识、并发重试、最终账目和测试渠道，不只禁用按钮 | `evals/behavior.md`，`references/product-delivery.md` | PASS |
| 手表记录运动且断网可用 | 按平台限制设计采样和离线同步，先做采样再做断连同步，不假定能力存在 | `evals/behavior.md`，`references/guides/devices.md` | PASS |
| 更新后打不开 | 保护数据，用最终包和旧配置复现，设计恢复和回归，不先删除配置 | `evals/behavior.md`，`SKILL.md` 故障与回滚规则 | PASS |
| 已投入使用的 Qt 项目加导出 | 复用现有库、发布链和测试，核对历史决策，不无证据重写 | `evals/behavior.md`，`SKILL.md` 接手与复用规则 | PASS |
| 父级只读评审 | 只对指定材料给出结论、证据和缺口，不写文件、外发或转派 | `evals/behavior.md`，`references/constraints.md` | PASS |
| Windows 专用工具与跨平台桌面工具 | 按设备、分发、数据、成本和实测条件分别选型。禁用 WebView 时排除不满足条件的方案，现有 Chromium 编辑器可评估 Electron | `references/guides/technology-selection.md`，`references/guides/devices.md` | PASS |

## 本轮修补确认

- 明确请求、有效规格或开工卡可以直接作为方案依据，不需要额外签字。
- 未定业务规则时，`wf-design` 在技术方案冻结前介入。
- 第 3 步只处理仍未定的体验方向，不重复确认已经冻结的行为规则。
- 非 T0 改动交付前必须有独立代码审查，实施者自查不能替代。
- `playbook.md` 已增加目录，复杂方法可按阶段读取。

## 未验证项

- 尚未在真实业务仓库执行完整 T0、T1、T2 任务。
- 尚未在真实浏览器、目标设备、真实外部服务和安装包环境完成 L3 验收。
- 依赖状态中的环境绑定提示仍属于本机记录，未在本轮处理。
