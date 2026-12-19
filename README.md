# wf-vibecode

![wf-vibecode 从离线记账的需求出发，用断网保存和重启核账来验收](assets/readme/hero.svg)

**用日常语言说出你想做的软件。** `wf-vibecode` 帮开发助手判断该复用什么、怎样选技术栈、先做哪一部分，以及用什么结果证明它能用。新项目、已有代码、故障修复和后续升级都能从当前阶段开始。

**v0.0.13** · [安装](#安装) · [试一个需求](#试一个需求) · [开发助手](#开发助手) · [专家技能路由](references/expert-routing.md) · [验收样例](evals/behavior.md)

## 安装

```bash
npx skills add hayou2002/wf-vibecode
```

也可以从 GitHub Releases 下载 `wf-vibecode-0.0.13.zip`，解压后把 `wf-vibecode/` 放入宿主的技能目录。工作流按任务读取其他技能，来源与安装条件见[环境清单](references/environment.md)。

## 试一个需求

> 做个断网也能记账的小工具。月底想知道花了多少，自己两个账户之间转钱别算收入。先给方案，别写代码。

这一轮应该停在方案。下面是一种可以拿来验收的设计。

| 先弄清的问题 | 建议 | 怎么验证 |
| --- | --- | --- |
| 断网时记录放在哪里？ | 先写入本地，成功后再显示已保存 | 断网记一笔 28 元，关闭并重开，仍只有一笔 |
| 两边都有转账流水怎么办？ | 关联本人账户间的两条流水，手续费单独记支出 | 从银行卡转 500 元到钱包，收入不增加，消费仍为 28 元 |
| 下个月收到退款怎么办？ | 看现金流可按到账月冲减，看原月实际消费可追溯原月 | 退款 8 元后，前者当月冲减 8 元，后者原月消费变为 20 元 |

当你决定开始制作，先做通「断网保存 → 关闭重开 → 核账」这条路径。需要跨设备同步时，再比较冲突处理、数据归属和长期费用。

## 开发助手

可以在已有助手中调用工作流，也可以用[角色提示词模板](references/templates/AGENTS.md)配置专门的「开发」助手。安装技能不会自动创建角色。

- **直接使用**时，助手按你的要求规划、统筹、实现和验证。只要建议就停在建议，明确要交付才动手。
- **协作使用**时，子 Agent 默认提供方案、任务拆分与验收条件。遇到阻塞，在授权范围内定点解决，交回证据，由主助手整合。只读委派不改文件。

业务规则还没定时，先和 [wf-design](https://github.com/hayou2002/wf-design) 共用一份术语、决策和验收案例。纯后台功能也要明确权限、状态与失败恢复。

## 按任务选路线

| 任务 | 从哪里开始 | 完成依据 |
| --- | --- | --- |
| 明确的小改 T0 | 定位受影响的位置 | 相关检查通过，说明改了什么 |
| 单点功能 T1 | 定义结果，方向明确就直接实现 | 一条完整操作和关键异常有证据 |
| 新建、跨层或高风险 T2 | 比较技术方案，写可测规格，独立审查 | 在目标环境验证，说明迁移与回退办法 |
| 原因未知的故障 | 保护数据，复现并定位根因 | 原失败样例通过，相关行为未退化 |
| 保持行为的重构 | 先记录当前输入与输出 | 改动前后行为一致 |

完整流程依次覆盖需求、方案、样例、实现、验证和交付。已有决定直接沿用，只有方向存在实质分歧才补样例。详见[全程引导](references/lifecycle.md)、[项目指南](references/guides/index.md)和[执行手册](references/playbook.md)。

### 什么时候读原版技能

| 当前问题 | 按需读取 |
| --- | --- |
| 业务术语有歧义 | `domain-modeling` |
| 立项或关键约束变化 | [技术选型指南](references/guides/technology-selection.md)、`tech-stack-evaluator` |
| 多层项目需要架构蓝图 | `project-architect` |
| 已有决定要写成规格或拆成任务 | `to-spec`、`to-tickets` |
| 模块边界模糊、重复出现维护问题 | `codebase-design`、`improve-codebase-architecture` |

[路由表](references/expert-routing.md)说明每项技能何时介入。普通小改无需加载全部资料。

## 接手续建与验证

在工作流目录运行下面的只读命令，将 `<项目目录>` 换成实际路径。Windows 可将 `python3` 换成 `py -3`。

```bash
python3 scripts/project.py "<项目目录>" --json
python3 scripts/run_checks.py list "<项目目录>"
```

第一条识别项目线索，第二条列出可用检查。核实命令来源和影响后再执行。先跑相关静态检查和快速测试，合并前按风险执行完整构建，交付时核对真实设备、安装或升级结果。跳过的检查要标为未验证。

交付时分清已实现、能运行、已打包、已安装和已发布。涉及真实数据、费用、部署或外发时，按[授权约束](references/constraints.md)执行。

[项目交接模板](references/templates/project.md) · [长期维护](references/project-governance.md) · [wf-maker](https://github.com/hayou2002/wf-maker) · [wf-github-ops](https://github.com/hayou2002/wf-github-ops) · [MIT 许可](LICENSE)
