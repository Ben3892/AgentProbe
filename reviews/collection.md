# 每日社区评论采集

[工作流](../.github/workflows/community-reviews.yml) · [手动运行与日志](https://github.com/Ben3892/AgentProbe/actions/workflows/community-reviews.yml) · [候选池](https://github.com/Ben3892/AgentProbe/tree/review-inbox) · [滚动周报](https://github.com/Ben3892/AgentProbe/blob/review-inbox/weekly.md)

北京时间每天 06:17（UTC 22:17）计划运行。修改主分支的采集工作流、reviews 下的 Python 或 JSON 文件也会触发。手动运行请选择 main。GitHub 调度可能延迟。

## 采了哪些内容

[watchlist.json](watchlist.json) 与 [catalog.json](catalog.json) 的版本 ID 一一对应。GitHub Issues 与 Hacker News 先逐个搜索规范名，再轮流搜索各版本的其余别名。Hacker News 把连字符换成空格，再按大小写无关的完整查询去重。正文和标题仍需匹配具体版本，裸写 K3.2、Qwen4、Gemini 4 或 DeepSeek V4.1 Flash 不会自动归到重点版本。新增版本需同步两处并补测相近版本。

| 来源 | 检索范围 | 处理 |
|---|---|---|
| GitHub Issues | 指定公开仓库（含 Aider、Cline），每个检索词取最近更新的 8 个问题，每个问题取末两页回复，每页最多 100 条 | 只作工程线索 |
| GitHub Discussions | 指定仓库各取最近更新的 10 个讨论，每帖最后 16 条评论和各自最后 8 条回复 | 只作工程线索 |
| Hacker News | [Algolia](https://hn.algolia.com/api) 按别名查故事和评论，每次最多 80 条，按编号去重后展开至多 12 个标题明确的讨论串 | 逐条链接到原帖 |
| Hugging Face | 无密钥读取 12 个精确版本绑定的官方模型仓库 Discussions（跳过 PR、举报与隐藏事件），执行原版 vs 量化（GGUF/AWQ/GPTQ 等）、衍生（LoRA/微调/蒸馏/合并）、纯部署报错与跨代/兄弟版本四维消歧 | 仅原版第一人称任务体验进入待审候选，链接到讨论帖或 `#event_id` |
| V2EX | 可选。配置仓库 Actions secret `V2EX_TOKEN` 后通过官方 API 2.0 轮询 7 个中文技术与 AI 节点（含主帖附言、回复分页水位线与跨运行 `ResumeCursor` 断点续采，兼容中英文精确版本别名） | 使用 [个人令牌](https://www.v2ex.com/help/personal-access-token)，未配置时优雅跳过并记录 `skipped_missing_token` 诊断 |

GitHub 自动提供本仓库的令牌。采集任务只读，单独的发布任务将四个数据文件快进推送到 review-inbox，主分支的评论、评分和网页不会自动发生变化。首次运行回看 30 个 UTC 自然日，后续每个来源回到上次成功日期前两天。GitHub Issues 与 Hacker News 在检索词变更后各回查至少 30 天，GitHub Issues 的仓库范围变化也会触发。只有成功后才记住此次配置，检索上限仍生效。按原帖创建日期过滤，可能漏掉较早的编辑、未写版本号的楼层和搜索未返回的原帖。这些计数无法代表全站用户。

[LINUX DO 条款](https://linux.do/tos) 和 [Reddit 访问政策](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) 相关来源暂保留人工核验入口。没有自动登录、付费模型调用或向 AI 服务转发原文。

## 五维证据与口碑

候选池中“重点版本补样”列出每版还缺多少条明确评价、多少组待核、当前已标注多少条任务，以及手动检索 Reddit 回复的入口。先补到 50 条明确评价，再争取 100 条。自动检索不会直接修改能力等级和好评率。比较帖有时会把另一个模型的差评扣到目标版本上，分类器会将提及部分未收录对照模型的帖子转入待核区。

在 `catalog.json` 的模型下维护 `assessments`，用同一版本的 `author` 和 `url` 关联评论。每条只标一次。先阅读完整上下文，再写 `basis` 概括任务结果与人的介入。不要把渠道成本、生成速度、单纯的赞美或演示跑分当作完成证据。版本待核的评论不能标。已有案例可直接参考。

- `facets` 仅填原帖有具体表现的维度。编程看实现与修改，推理看定位与论证，指令遵循看约束与授权，长程执行看跨轮推进和恢复，可靠性看验收、回归与纠偏。分别用 `coding`、`reasoning`、`instructions`、`endurance`、`reliability`，取值为 `strength`、`mixed` 或 `limit`。同一条可有多个维度，每维只记一次。
- `tier` 可省略。失败观察、结果未明或分工无法拆开的案例只记维度。C 表示明确子任务，B 要有完整功能或独立成果。A 要有少量监督下承担主要开发并交付的证据，S 要有独立完成复杂长任务且外部验收的证据。A、S 必填 `validation` 说明验收和监督情况。只有反复纠正仍无法交付简单任务才可标 D，须记录可靠性问题。
- 构建时由 [ability.py](ability.py) 从 S 向下找至少两位作者在不同主题中达到的最高共同档位。同帖不同回复不能单独撑起一级。HN 案例还需填整数 `story` 标明父主题。无 S–C 成果时才检查 D，D 也要求两位作者、两个主题。缺少佐证显示证据不足。维度计数不作加权，不能用来推算成功率。
- 2026-12-31 从 [候选快照](https://github.com/Ben3892/AgentProbe/tree/review-inbox) 排除了 7 条与任务体验无关的硬件、版本比较、公告、转述、评测讨论、改名或服务反馈，决定绑定到 [原始提交](https://github.com/Ben3892/AgentProbe/commit/750f1354632298a5c14ca599d3a077583f45c345) 的快照。另从公开 Reddit 讨论逐帖阅读后补入 24 条按版本记录的反馈，含同一位作者在同帖中的跨模型对照。初评由 AI 标注，未在统一环境复现。

## 阅读候选池

- 优先审核表按每组最近一条的任务和正负倾向筛选，最多展示 50 组。每次通过 [Hacker News 官方 API](https://github.com/HackerNews/API) 对其中最新的最多 50 条 HN 原帖核对编号、作者、UTC 日期和清洗后的正文，连续三次请求异常即暂缓复查。正文差异可能来自编辑或格式变化。复查一致只说明索引和原始数据吻合，仍要阅读上下文，其他候选也应抽查。
- 阅读 README 中各来源的状态和上限次数。部分失败时保存结果并保留失败源的旧进度。全部失败时工作流报错，旧分支不动，诊断文件随运行保留 14 天。零命中也会生成报告。
- 按原帖链接更新，合并相同来源、版本和清洗后正文的重复项。同一平台、账号、版本组合及类别的追评放在一组。已收录账号对同一版本的追评不再作为新票。跨平台账号没有合并。
- 只保留公开链接、日期、账号和内容的散列、版本与规则标签等元数据。快照保留最近 90 天，Git 历史仍可访问旧快照。链接可以定位作者，散列不保证匿名。
- 第一人称、倾向、任务与行为标签都是启发式判断。服务故障、版本不明、多模型比较和 GitHub 反馈会分开显示。周报按原帖日期滚动更新，正式好评率仍按单版本至少 30 条明确正负评价计算。
- `probes.json` 给出反复修改、漏做、未验证等行为的原帖线索。复核后再设计成对任务，例如用 oscillation 检查代理在错误反馈下是否推翻正确修改。任何线索都不等于已复现。

## 人工审核

打开候选原帖，核对作者、具体版本、任务、使用渠道、倾向和后续更正。区分亲测、转述、反讽和平台故障。只转述必要信息，不复制整段正文。先在仓库根目录取一份原样快照。记下 `git rev-parse FETCH_HEAD` 的结果，便于以后找回该版本的 `state.json`。

```bash
git fetch origin review-inbox
mkdir -p build
git show FETCH_HEAD:state.json > build/review-inbox.json
git rev-parse FETCH_HEAD
```

审核命令只在本地读写。将以下环境变量换成候选编号、公开账号、任务和中文转述。命令按编号读取同一快照内的 `checks`，核对来源、原帖链接、账号散列和日期，只接收明确提到单一版本的 Hacker News、Hugging Face 和 V2EX 第一人称体验。即使倾向初筛为好评、复查一致，也必须由审核者明确给出 `--verdict`。选择 `positive`、`negative`、`mixed` 或 `unverified`，后两种只展示，适用相同审核要求。

| 来源与复查结果 | 可执行的审核操作 |
|---|---|
| HN / HF `matched` | 官方接口复查一致，阅读上下文后用常规命令，不加例外参数 |
| HN / HF `missing` 或 `mismatch` | 原帖缺失或身份不符，拒绝收录。可忽略，或待后续快照重新核验 |
| HN / HF `changed`、`unavailable` 或 HN 没有该编号的检查（`unchecked`） | 直接核对原帖并确认差异或补查结果后，同时提供 `--manual-review` 和 `--reason` |
| Hugging Face / V2EX（`not_applicable`） | 快照未附在线复查记录时走同一人工核验路径，核对原帖与版本归属后提供 `--manual-review` 和 `--reason` |
| 未知状态、畸形快照、重复编号、非支持来源或无对应候选的检查 | 拒绝处理，检查快照来源和格式，不能用人工参数绕过 |

常规命令示例（仅 HN `matched`）如下。

```bash
python3 -m reviews.triage build/review-inbox.json "$ID" \
  --author "$AUTHOR" --task "$TASK" --verdict mixed --summary "$SUMMARY"
```

人工复核时说明核对了什么、为何可收录。理由必须是 1 至 240 字的单行说明，包含文字，不能有首尾空白。按实际情况填写，无法核实就暂缓。下面仅示范正文有差异时的用法。

```bash
python3 -m reviews.triage build/review-inbox.json "$ID" \
  --author "$AUTHOR" --task "$TASK" --verdict mixed --summary "$SUMMARY" \
  --manual-review --reason '已逐段核对原帖，仅换行有差异，版本和使用结论一致'
```

仅跳过线索用 `python3 -m reviews.triage build/review-inbox.json "$ID" --ignore`（可选附 `--reason '...'` 记录公开排除理由，不能与 `--manual-review` 联用）。已忽略的候选不能再收录，已收录的也不能再忽略。GitHub 工程线索只能忽略。

遇到暂缺上下文或作者尚未汇报结果的候选，用 `--defer --reason '...'` 记入 `reviews/deferred.json` 暂缓待核（区别于永久 `--ignore`，后续补足证据后再转入收录或忽略时会自动移出暂缓表）。同一平台、同一账号对同一版本的追评，先将补充事实合并到该作者的主条目，再用 `--merge --into "$CANONICAL_URL" --reason '...'` 在 `reviews/deferred.json` 中留痕，构建时会校验 `merged_into` 指向真实已收录评论且未重复计票。

对正文未重复写版本号但父帖/主帖语境严格指向单一版本且无多模型混谈的第一人称体验（`lane="attribution"` 且 `explicit=false`），须先回溯完整父帖链路人工核验，再使用 `--verdict ... --manual-review --context-verified --reason '...'` 留痕；只要存在任何多版本或对照模型歧义即保守拦截，严禁猜测版本。其他人工来源见[更新方法](README.md#更新方法)。同平台同一账号对同版本的追评应合并，不能另投一票。

## 追溯、漏斗核算与构建

- 运行 `python3 -m reviews.funnel`（或附 `--snapshot build/review-inbox.json` 联合候选池快照）可离线复现按模型版本、平台来源（LINUX DO / Hacker News / Reddit / Hugging Face / V2EX / GitHub）、日期区间、语言与任务类别五维统计的全漏斗核算报告、主要排除原因、显式不可观测环节及按边际价值排序的优先审核队列。
- 收录时将 `audit` 与评价一起原子写入 `catalog.json`。忽略时原子写入 `ignored.json`；暂缓与同作者合并原子写入 `deferred.json`。旧版编号列表仍可读取，首次新增忽略时旧编号映射到 `null`。历史评价可没有 `audit`，不补造核验记录。
- 构建产物（`README.md`、`reviews/README.md` 与 `web/reviews.html`）在保持社区口碑与五维 S–D 任务能力证据严格分离的基础上，显式展示各版本的样本量、来源分布与集中度提示、中英文占比、核心任务覆盖与距离门槛缺口。
- `candidate_id` 由来源与原帖链接计算。`snapshot_sha256` 对原始快照文件逐字节计算，可用 `shasum -a 256 build/review-inbox.json` 对照，再按编号查找 `rows` 和 `checks`。记录还包含来源、快照日期、UTC 决策时间、核验方式、检查状态、候选清洗后正文的 `fingerprint`、决定及必要的理由。正文发生变化时指纹仍指向快照中的版本。摘要能检测改动，不能证明外部来源真实，快照应来自可信的采集提交。
- 目录和忽略文件随提交公开。审核信息不另存正文、账号散列、审核人或本机路径。理由不要写账号、个人信息、令牌或原文。生成网页和说明不包含 `audit`。构建时校验审核策略、收录与忽略冲突及绑定模型、评价和审核字段的 `decision_sha256`。更正已审核评价时应保留旧提交，重新核验并用审核命令生成新记录，避免直接改写审核字段。

在同一工作区逐条处理，完成后运行以下离线检查并审查差异。下次采集会读取已提交的决定。

```bash
python3 build.py
python3 -m unittest
git diff
```

## 本地排查

```bash
python3 -m unittest tests.test_review_triage tests.test_collection tests.test_reviews tests.test_review_funnel tests.test_v2ex tests.test_huggingface
python3 -m reviews.funnel
python3 -m reviews.collect --out build/inbox
python3 -m reviews.collect --previous build/inbox/state.json --out build/next
```

测试使用离线样例。后两条命令实际访问公开 API。未设置 `GH_TOKEN` 时跳过 Discussions，Issues 采用匿名限速。不要提交令牌。需要停用时在 Actions 的 Community reviews 页面选择 Disable workflow。
