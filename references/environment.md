# wf-vibecode 环境清单

> 由 wf-maker 生成，请勿手改；要改就改 `sources.json` 后重跑 `wf.py env`。

更新时间：2026-12-06

## 开工前自检

第一次用，先跑一次全量探测；以后不用每次扫，真正用到时再按需补：

- 首次使用：`py -3 scripts/check_deps.py --bootstrap`；缺的会提醒，确认后安装（要直接自动装加 `--yes`）。
- 后续使用：不主动全量检查；某个步骤真正用到某依赖却发现没有时，跑 `py -3 scripts/check_deps.py --need 依赖名`。
- 只有 wf-maker 时，把上面的 `check_deps.py` 换成 `wf.py deps <工作流>`。
- 分享给其他人前跑一次 `deps --portable`，确保没有「来源缺失」。

## 技能依赖

| 技能 | 版本 | 关系 | 来源 | 安装方式 | 用途 |
| --- | --- | --- | --- | --- | --- |
| arch-grower | 3c8ab06bb286 | 引用 | GitHub Tobi1chi/arch-grower | npx --yes skills add Tobi1chi/arch-grower | 面改/大改:结构推演、契约、最小闭环、任务卡与架构看板 |
| development-reference-library | 0.1.0 | 引用 | GitHub hayou2002/development-reference-library | npx --yes skills add hayou2002/development-reference-library | 步骤 4 与 T2：项目内无答案时按开发问题检索官方文档、聚合入口、Skill、MCP/CLI/API；不默认安装或配置服务 |
| git-ship | 1.1.0 | 引用 | GitHub oil-oil/git-ship | npx --yes skills add oil-oil/git-ship | 车道 5:用户明确要走分支加 PR 再合并时(git-ship 1.1.0:限时等待 + MERGED 强校验) |
| oil-bug-fix | 0.1.5 | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-bug-fix | npx --yes skills add oil-oil/oil-dev-skills --skill oil-bug-fix | 车道 4 故障修复:复现、找根因、判个例/普遍、修源头、防再犯、汇报因果链 |
| oil-code-review | 0.4.1 | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-code-review | npx --yes skills add oil-oil/oil-dev-skills --skill oil-code-review | 车道 3 改完按风险评审;车道 4 复核修复;车道 5 合并前把关 |
| oil-delegate | 0.6.0 | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-delegate | npx --yes skills add oil-oil/oil-dev-skills --skill oil-delegate | 可选:跨 CLI 委派;Codex 内优先原生子 Agent |
| oil-explore | 0.4.0 | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-explore | npx --yes skills add oil-oil/oil-dev-skills --skill oil-explore | 底座 2 摸现场;车道 2/3/4 的只读盘点与可复用组件清单 |
| oil-frontend | — | 引用 | GitHub oil-oil/oil-frontend | npx --yes skills add oil-oil/oil-frontend | 底座 4、车道 ②③：界面、交互与前端状态实现 |
| oil-govern | 0.6.0 | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-govern | npx --yes skills add oil-oil/oil-dev-skills --skill oil-govern | 车道 6:文档、测试分层、worktree 与分支看板治理;可定时巡检 |
| oil-plan | 0.4.0 | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-plan | npx --yes skills add oil-oil/oil-dev-skills --skill oil-plan | 底座 3 定档与边界;车道 2/3 的验收点、分步计划与合并门禁 |
| project-map | 0.2.0 | 引用 | GitHub hayou2002/project-map | npx --yes skills add hayou2002/project-map | 大改开头/收口:按内容选配方和皮肤,把项目结构、进度、问题画给用户看 |
| vibehub | — | 引用 | GitHub oil-oil/vibe-hub-skill › skills/vibehub | npx --yes skills add oil-oil/vibe-hub-skill --skill vibehub | 步骤 1：表述模糊时把需求翻准；术语给一句人话解释并使用解析器返回的链接 |
| webapp-testing | c82f95bc9d46 | 引用 | GitHub anthropics/skills › skills/webapp-testing | npx --yes skills add anthropics/skills --skill webapp-testing | 步骤 6：web 界面真浏览器验证（可选） |
| wf-agent-team | 0.0.1 | 引用 | GitHub hayou2002/wf-agent-team | npx --yes skills add hayou2002/wf-agent-team | 显式启用：当前 Agent 原生固定队伍、中文阶段沟通、设计执行交接、项目档案与逐片审查；计划一次授权 |
| wf-design | 0.0.1 | 引用 | GitHub hayou2002/wf-design | npx --yes skills add hayou2002/wf-design | 车道 2/3：提供真实业务、内容和状态，接收视觉与交互契约；真实功能与数据回本流程 |
| wf-github-ops | 0.0.2 | 引用 | GitHub hayou2002/wf-github-ops | npx --yes skills add hayou2002/wf-github-ops | 车道 5：本地 git 整理、上传仓库与 Release；用户明确授权后执行 |

## 自定义配置

第一次用到下面这些技能或工作流时,先问用户一次,再把结果记到对应位置;不改技能文件,不记密钥值。

| 技能 | 需要你定的事 | 记在哪 | 状态 |
| --- | --- | --- | --- |
| oil-delegate | 委派给哪个 CLI、各用途交给谁 | ~/.oil-dev/preferences.md | 待配置 |

## 凭据与配置

本清单不记录任何密钥值。需要你自行准备的项目：

- 暂无登记；如果用到了需要密钥的步骤，用 `wf.py link <工作流> <技能> --credentials "需要什么、放在哪"` 补上。

## 恢复步骤

1. 先跑自检：`py -3 scripts/check_deps.py`（若存在）或 `wf.py deps <工作流>`。
2. 缺的按上表安装；可自动补装的用 `wf.py deps <工作流> --fix`，逐项确认后执行。
3. 用 `wf.py check <工作流>` 核对每个技能的版本是否和登记时一致。
4. 按「自定义配置」逐项确认；待配置的先问用户，不要替用户选。
5. 凭据按「凭据与配置」一节自行准备，不要写进本目录。
