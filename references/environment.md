# wf-vibecode 环境清单

> 由 wf-maker 生成，请勿手改；要改就改 `sources.json` 后重跑 `wf.py env`。

更新时间：2026-12-23

## 开工前自检

第一次用，先跑一次全量探测；以后不用每次扫，真正用到时再按需补：

- 首次使用：`py -3 scripts/check_deps.py --bootstrap`；缺的会提醒，确认后安装（要直接自动装加 `--yes`）。
- 后续使用：不主动全量检查；某个步骤真正用到某依赖却发现没有时，跑 `py -3 scripts/check_deps.py --need 依赖名`。
- 只有 wf-maker 时，把上面的 `check_deps.py` 换成 `wf.py deps <工作流>`。
- 分享给其他人前跑一次 `deps --portable`，确保没有「来源缺失」。
- 依赖级别：`core` 缺失阻塞完整工作流，`conditional` 只在命中路径时阻塞，`optional` 允许降级，`host` 由宿主配置，`private` 不进入公共包。
- 状态要分开确认：已安装、已配置、已验证。文件存在或来源已登记，都不等于真实能力已经就绪。

## 技能依赖

| 技能 | 级别 | 版本 | 关系 | 来源 | 安装方式 | 用途 |
| --- | --- | --- | --- | --- | --- | --- |
| blast-radius | optional | 37a77f767cd0 / 上游 bf0c7cd80abd (2026-12-20) | 引用 | GitHub cursor/plugins › pstack/skills/blast-radius | npx --yes skills add cursor/plugins --skill blast-radius | 跨模块或升级时核对受影响的真实调用者 |
| codebase-design | optional | 6634aff3416b6cd9cc6ac825ab68349096ff35eb / 上游 6634aff3416b (2026-12-20) | 引用 | GitHub mattpocock/skills › skills/engineering/codebase-design | npx --yes skills add mattpocock/skills --skill codebase-design | 按问题由 references/expert-routing.md 调用原版 |
| create-verification-skill | optional | 37a77f767cd0 / 上游 c49b37a2c0e7 (2026-12-20) | 引用 | GitHub cursor/plugins › pstack/skills/create-verification-skill | npx --yes skills add cursor/plugins --skill create-verification-skill | 重复验收时参考项目级验证方法 |
| domain-modeling | optional | 6634aff3416b6cd9cc6ac825ab68349096ff35eb / 上游 6634aff3416b (2026-12-20) | 引用 | GitHub mattpocock/skills › skills/engineering/domain-modeling | npx --yes skills add mattpocock/skills --skill domain-modeling | 按问题由 references/expert-routing.md 调用原版 |
| improve-codebase-architecture | optional | 6634aff3416b6cd9cc6ac825ab68349096ff35eb / 上游 6634aff3416b (2026-12-20) | 引用 | GitHub mattpocock/skills › skills/engineering/improve-codebase-architecture | npx --yes skills add mattpocock/skills --skill improve-codebase-architecture | 按问题由 references/expert-routing.md 调用原版 |
| oil-bug-fix | conditional | 0.1.6 / 上游 d911ea9ef26b (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-bug-fix | npx --yes skills add oil-oil/oil-dev-skills --skill oil-bug-fix | 专线 1：原因不明的缺陷先复现、查根因、修源头、回归 |
| oil-code-review | core | 0.6.0 / 上游 f27d042afea5 (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-code-review | npx --yes skills add oil-oil/oil-dev-skills --skill oil-code-review | 阶段 5：非 trivial 改动、跨模块、高风险或禁改目录的独立审查，输出 PASS / NEEDS_CHANGES |
| oil-delegate | optional | 0.8.1 / 上游 c0fb1021dc4b (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-delegate | npx --yes skills add oil-oil/oil-dev-skills --skill oil-delegate | 可选：仅在用户明确要求跨 CLI 时委派；当前宿主优先原生子 Agent |
| oil-explore | core | 0.6.0 / 上游 d911ea9ef26b (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-explore | npx --yes skills add oil-oil/oil-dev-skills --skill oil-explore | 阶段 2：只读盘点仓库、调用链、可复用组件和真实测试命令 |
| oil-frontend | optional | 5dfe51eacc47 / 上游 5dfe51eacc47 (2026-12-20) | 引用 | GitHub oil-oil/oil-frontend | npx --yes skills add oil-oil/oil-frontend | 阶段 3/4：前端实现、状态、交互和真实数据对接 |
| oil-govern | optional | 0.8.0 / 上游 d911ea9ef26b (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-govern | npx --yes skills add oil-oil/oil-dev-skills --skill oil-govern | 阶段 6 后或治理信号出现时：文档、测试分层、worktree 和分支治理；默认只报告 |
| oil-plan | core | 0.6.0 / 上游 f27d042afea5 (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-plan | npx --yes skills add oil-oil/oil-dev-skills --skill oil-plan | 阶段 2：把现场事实做成方案、验收、非目标、风险和回滚；T1/T2 使用 |
| oil-refactor | conditional | 0.1.0 / 上游 d911ea9ef26b (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-refactor | npx --yes skills add oil-oil/oil-dev-skills --skill oil-refactor | 专线：只改内部结构、外部行为不变的零行为重构 |
| oil-research | optional | 0.1.0 / 上游 0cdd4814f45f (2026-12-20) | 引用 | GitHub oil-oil/oil-dev-skills › skills/oil-research | npx --yes skills add oil-oil/oil-dev-skills --skill oil-research | 阶段 2：仅当结论依赖仓外事实时查官方文档、版本记录、源码和一手资料 |
| oil-tone | optional | d40d7eaffcf6 / 上游 d40d7eaffcf6 (2026-12-20) | 引用 | GitHub oil-oil/oil-tone › skills/oil-tone | npx --yes skills add oil-oil/oil-tone --skill oil-tone | 用户文案和项目文章 |
| oil-write | optional | 0.1.0 / 上游 dab563eff367 (2026-12-20) | 引用 | GitHub oil-oil/oil-write › skills/oil-write | npx --yes skills add oil-oil/oil-write --skill oil-write | 需要作者经历时采访 |
| pathfinder | optional | 14da9de11aa5 / 上游 14da9de11aa5 (2026-12-23) | 引用 | GitHub liliMozi/pathfinder | npx --yes skills add liliMozi/pathfinder | 陌生业务领域查关键区分和常见误区 |
| project-architect | optional | 1.1.0 / 上游 220653ca9a0c (2026-12-20) | 引用 | GitHub ersinkoc/project-architect | npx --yes skills add ersinkoc/project-architect | 按问题由 references/expert-routing.md 调用原版 |
| reframe | optional | 37a77f767cd0 / 上游 9e278fe4d4ec (2026-12-23) | 引用 | GitHub cursor/plugins › pstack/skills/reframe | npx --yes skills add cursor/plugins --skill reframe | 需求与做法冲突时重新定义问题 |
| tech-stack-evaluator | optional | 40b19f35dbeb989f87fae219f700cbc7af635a61 / 上游 40b19f35dbeb (2026-12-20) | 引用 | GitHub alirezarezvani/claude-skills › engineering-team/skills/tech-stack-evaluator | npx --yes skills add alirezarezvani/claude-skills --skill tech-stack-evaluator | 按问题由 references/expert-routing.md 调用原版 |
| to-spec | optional | 6634aff3416b6cd9cc6ac825ab68349096ff35eb / 上游 6634aff3416b (2026-12-20) | 引用 | GitHub mattpocock/skills › skills/engineering/to-spec | npx --yes skills add mattpocock/skills --skill to-spec | 按问题由 references/expert-routing.md 调用原版 |
| to-tickets | optional | 6634aff3416b6cd9cc6ac825ab68349096ff35eb / 上游 6634aff3416b (2026-12-20) | 引用 | GitHub mattpocock/skills › skills/engineering/to-tickets | npx --yes skills add mattpocock/skills --skill to-tickets | 按问题由 references/expert-routing.md 调用原版 |
| vibehub | core | 260e74549ab2d0415d727a2668de61bf730530ae / 上游 260e74549ab2 (2026-12-20) | 引用 | GitHub oil-oil/vibe-hub-skill › skills/vibehub | npx --yes skills add oil-oil/vibe-hub-skill --skill vibehub | 阶段 1：把口语需求翻准，给术语一句人话解释；不硬加教学 |
| webapp-testing | conditional | c82f95bc9d46 / 上游 b9e19e6f4477 (2026-12-20) | 引用 | GitHub anthropics/skills › skills/webapp-testing | npx --yes skills add anthropics/skills --skill webapp-testing | 阶段 5：web 界面真浏览器验证（可选） |
| wf-agent-team | conditional | 0.0.3 / 本机 0.0.5 / 上游 42896bce7bab (2026-12-23) | 引用 | GitHub hayou2002/wf-agent-team | npx --yes skills add hayou2002/wf-agent-team | 复杂项目按需协作，版本与文件按本机副本核对 |
| wf-design | conditional | 0.2.3 / 本机 0.2.14 / 上游 177a197df75f (2026-12-23) | 引用 | GitHub hayou2002/wf-design | npx --yes skills add hayou2002/wf-design | 按需交接产品、视觉、交互、文案和动效，工程交付与验收回本流程 |
| wf-github-ops | optional | 0.0.3 / 本机 0.0.4 / 上游 ae8f09ab0a48 (2026-12-23) | 引用 | GitHub hayou2002/wf-github-ops | npx --yes skills add hayou2002/wf-github-ops | 已授权的版本管理和分发 |

## 自定义配置

第一次用到下面这些技能或工作流时,先问用户一次,再把结果记到对应位置;不改技能文件,不记密钥值。

| 技能 | 需要你定的事 | 记在哪 | 状态 |
| --- | --- | --- | --- |
| oil-delegate | 用户明确要求跨 CLI 时才使用，按当前宿主核实 runner 与权限 | ~/.oil-dev/preferences.md | 待配置 |

## 凭据与配置

本清单不记录任何密钥值。需要你自行准备的项目：

- 暂无登记；如果用到了需要密钥的步骤，用 `wf.py link <工作流> <技能> --credentials "需要什么、放在哪"` 补上。

## 恢复步骤

1. 先跑自检：`py -3 scripts/check_deps.py`（若存在）或 `wf.py deps <工作流>`。
2. 缺的按上表安装；可自动补装的用 `wf.py deps <工作流> --fix`，逐项确认后执行。
3. 用 `wf.py check <工作流>` 核对每个技能的版本是否和登记时一致。
4. 按「自定义配置」逐项确认；待配置的先问用户，不要替用户选。
5. 凭据按「凭据与配置」一节自行准备，不要写进本目录。
