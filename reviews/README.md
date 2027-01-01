# 模型能力与口碑 · 社区评论

[交互筛选](https://ben3892.github.io/agentprobe/reviews/) · [原始数据](catalog.json) · [返回 AgentProbe](../README.md) · 快照 2027-01-01

[每日采集与审核](collection.md) · [候选池](https://github.com/Ben3892/AgentProbe/tree/review-inbox) · [运行记录](https://github.com/Ben3892/AgentProbe/actions/workflows/community-reviews.yml)

选取公开社区的实际使用反馈，按作者对该次体验的态度标注。样本包含工具、服务渠道和订阅额度的影响，不能代表全站用户或模型能力排名。收录官方模型卡的版本附权重链接，使用许可请查阅原卡。未附链接的版本未作开放性判断。

少于 30 条明确好评或差评的版本暂不定口碑等级。

### 按任务选模型

每行展示一组用户报告的成果与局限。能力由 AI 按任务标注，未做统一环境复现。点击版本可筛选定级依据和五维表现。

| 版本 | 能力初评 | 适合先试 | 有人做到了什么 | 哪一步可能卡住 |
|---|---|---|---|---|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | B | 小修复和插件开发 | [一次故障排查中，1214 约半小时修好，作者在另一台电脑用 Kimi 约 5 分钟完成。](https://linux.do/t/topic/3441528/87) | [用户只问故障原因，模型却越过已有约定直接改了代码。](https://linux.do/t/topic/3450916/1) |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | B | 本地分工与小功能 | [Neon 规划并拆出 15 个子代理任务，Qwen4 写代码和自检，约 3.5 小时完成动画播放器。](https://linux.do/t/topic/3318183/1) | [一位开发者用 OpenCode 重放九个历史缺陷，27 次尝试中有 10 次没交出修复。使用自制量化版，每次限 80 步。](https://www.reddit.com/r/LocalLLaMA/comments/1ycylh7/qwen435ba3b_as_a_coding_agent_clean_fixes_but/) |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | B | 需求拆解和交互原型 | [和 Opus 讨论后，Neon 多代理约两小时做出看盘、画线和指标界面，尚未接入交易模块。](https://linux.do/t/topic/3288546/13) | [一位用户在老项目里小修很顺利，几次从零开工却只得到框架，最后换模型重做。](https://linux.do/t/topic/3288546/1) |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | B | 疑难定位和独立审查 | [并发限制在部分场景失效，Carbon 自查没定位，换 Astra 后找到了原因。](https://linux.do/t/topic/3410735/35) | [手机相册功能多次返工，用户指出图片预览和视频播放过于简单后才补齐。](https://linux.do/t/topic/3441587/6) |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | B | 跨模块排错和复核 | [游戏装备看似没生效。约 11 分钟后定位到客户端显示问题，团队复核了最小修复方案。](https://linux.do/t/topic/3363540/1) | [有用户称批量替换后报错从 119 个升至近万，修到约五千个时功能仍未恢复。](https://www.reddit.com/r/DeepSeek/comments/1ym1891/somehow_deepseek_is_too_lazy_and_broke_things/) |

按用户报告的任务难度和介入程度初评。S 至 C 取至少两位作者在不同主题中达到或超过的最高档。单次出彩不升档。D 需要至少两位作者在不同主题中报告简单任务反复纠正仍失败，且没有 C 或以上的交付案例。证据不足就暂缓定级。五维记录每条评论中的具体表现，可跨维，不能相加或当作成功率。口碑票数不参与能力计算。

**S** 能独立完成复杂项目或长程疑难任务，有外部验收记录　**A** 能承担主要开发工作，少量监督即可交付　**B** 能完成边界明确的功能或独立交付物　**C** 适合局部修改、辅助编码和拆好的子任务　**D** 简单任务也需反复纠正，仍难可靠交付

### 五维任务证据

依次为做到了 / 有得有失 / 遇到问题的案例数，— 表示未收录。点版本查看分项原帖。目标为每版 50–100 条明确评价，能力证据另外标注。

| 版本 | 编程 | 推理 | 指令遵循 | 长程执行 | 可靠性 | 明确评价 |
|---|---:|---:|---:|---:|---:|---:|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | 5 / 0 / 0 | 2 / 1 / 1 | 2 / 0 / 3 | 2 / 0 / 2 | 1 / 2 / 1 | 20 / 50 |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | 13 / 2 / 0 | 4 / 1 / 0 | 6 / 0 / 4 | 6 / 1 / 6 | 2 / 7 / 6 | 39 / 50 |
| [Claude Opus 5.5](https://ben3892.github.io/agentprobe/reviews/#claude-opus-5-5) | 5 / 2 / 1 | 3 / 1 / 2 | 1 / 0 / 4 | 2 / 0 / 4 | 2 / 0 / 7 | 47 / 50 |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | 5 / 1 / 2 | 8 / 1 / 1 | 1 / 0 / 3 | 1 / 0 / 2 | 3 / 1 / 7 | 38 / 50 |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | 9 / 1 / 3 | 5 / 1 / 1 | 4 / 1 / 10 | 4 / 0 / 6 | 0 / 1 / 11 | 55 / 50 |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | 6 / 0 / 1 | 4 / 2 / 1 | 2 / 0 / 4 | 1 / 0 / 4 | 3 / 2 / 5 | 45 / 50 |
| [GLM-5.3](https://ben3892.github.io/agentprobe/reviews/#glm-5-3) | 0 / 0 / 1 | 0 / 0 / 1 | 0 / 0 / 1 | — | 0 / 0 / 1 | 13 / 50 |
| [DeepSeek V4.1 Flash 1017](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1017) | 0 / 1 / 0 | 0 / 0 / 1 | — | 0 / 0 / 1 | 0 / 0 / 1 | 6 / 50 |
| [Qwen3.8-27B](https://ben3892.github.io/agentprobe/reviews/#qwen3-8-27b) | 1 / 2 / 1 | 2 / 1 / 1 | — | 0 / 0 / 1 | 0 / 1 / 5 | 11 / 50 |
| [GPT-6.2 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-sol) | 5 / 0 / 0 | 2 / 0 / 0 | 0 / 1 / 3 | 1 / 2 / 2 | 0 / 2 / 3 | 18 / 50 |
| [GPT-6.1 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-1-sol) | 3 / 0 / 0 | 0 / 1 / 0 | 1 / 1 / 1 | 0 / 0 / 1 | 0 / 0 / 1 | 10 / 50 |

### 各版本口碑

| 模型 | 记录 | 好评 / 差评 | 有褒有贬 | 版本待核 | 口碑 | 能力初评 | 官方权重 |
|---|---:|---:|---:|---:|---|---|---|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | 26 | 15 / 5 | 4 | 2 | 暂不定级 | B | — |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | 61 | 32 / 7 | 21 | 1 | 初步 · 好评 82% | B | [模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| [Claude Opus 5.5](https://ben3892.github.io/agentprobe/reviews/#claude-opus-5-5) | 55 | 22 / 25 | 8 | 0 | 初步 · 褒贬不一 46% | B | — |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | 43 | 29 / 9 | 5 | 0 | 初步 · 多半好评 76% | B | — |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | 76 | 35 / 20 | 21 | 0 | 初步 · 褒贬不一 63% | B | — |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | 56 | 31 / 14 | 11 | 0 | 初步 · 褒贬不一 68% | B | [模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| [GLM-5.4](https://ben3892.github.io/agentprobe/reviews/#glm-5-4) | 13 | 5 / 2 | 6 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/zai-org/GLM-5.4) |
| [MiniMax M4](https://ben3892.github.io/agentprobe/reviews/#minimax-m4) | 10 | 2 / 5 | 3 | 0 | 暂不定级 | 待补证据 | — |
| [Step-5](https://ben3892.github.io/agentprobe/reviews/#step-5) | 4 | 2 / 0 | 2 | 0 | 暂不定级 | 待补证据 | — |
| [Kimi K3.1 Pro](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-1-pro) | 9 | 6 / 2 | 1 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) |
| [GLM-5.3](https://ben3892.github.io/agentprobe/reviews/#glm-5-3) | 16 | 10 / 3 | 2 | 1 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/zai-org/GLM-5.3) |
| [DeepSeek V4.1 Flash 1017](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1017) | 13 | 3 / 3 | 7 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |
| [Qwen3.8-27B](https://ben3892.github.io/agentprobe/reviews/#qwen3-8-27b) | 16 | 7 / 4 | 5 | 0 | 暂不定级 | C | [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) |
| [GPT-6.2 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-sol) | 21 | 9 / 9 | 3 | 0 | 暂不定级 | B | — |
| [GPT-6.2 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-astra) | 8 | 1 / 5 | 2 | 0 | 暂不定级 | 待补证据 | — |
| [GPT-6.1 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-1-sol) | 13 | 8 / 2 | 3 | 0 | 暂不定级 | C | — |
| [GPT-6 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-astra) | 5 | 2 / 0 | 3 | 0 | 暂不定级 | 待补证据 | — |
| [Grok 4.8](https://ben3892.github.io/agentprobe/reviews/#grok-4-8) | 3 | 0 / 0 | 0 | 3 | 暂不定级 | 待补证据 | — |

### 样本规模与来源偏差

口碑与能力评价均受样本量、社区来源和语言构成影响。单一来源占比 ≥ 75% 或不足 2 个独立来源时标出集中度提示；口碑初评门槛为 30 票明确正负评价，长期采样目标为 50 票。

| 版本 | 总记录 / 有效票 | 距 30 / 50 票缺口 | 来源分布 | 来源集中度 | 中 / 英占比 | 覆盖核心任务 |
|---|---:|---:|---|---|---:|---|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | 26 / 20 | 10 / 30 | LINUX DO 21 · Reddit 4 · Hacker News 1 | 偏集中（LINUX DO 80%） | 80% / 19% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | 61 / 39 | 0 / 11 | Hacker News 35 · Reddit 13 · LINUX DO 12 · Hugging Face 1 | 4 源分散（主源 57%） | 19% / 80% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [Claude Opus 5.5](https://ben3892.github.io/agentprobe/reviews/#claude-opus-5-5) | 55 / 47 | 0 / 3 | Hacker News 49 · LINUX DO 6 | 偏集中（Hacker News 89%） | 10% / 89% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | 43 / 38 | 0 / 12 | LINUX DO 21 · Hacker News 16 · Reddit 6 | 3 源分散（主源 48%） | 48% / 51% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | 76 / 55 | 0 / 0 | Hacker News 45 · LINUX DO 25 · Reddit 6 | 3 源分散（主源 59%） | 32% / 67% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | 56 / 45 | 0 / 5 | Hacker News 24 · LINUX DO 21 · Reddit 9 · Hugging Face 2 | 4 源分散（主源 42%） | 37% / 62% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [GLM-5.4](https://ben3892.github.io/agentprobe/reviews/#glm-5-4) | 13 / 7 | 23 / 43 | Hacker News 8 · LINUX DO 5 | 2 源分散（主源 61%） | 38% / 61% | 3/4（编程与调试、数学与科研、设计与前端） |
| [MiniMax M4](https://ben3892.github.io/agentprobe/reviews/#minimax-m4) | 10 / 7 | 23 / 43 | LINUX DO 9 · Hacker News 1 | 偏集中（LINUX DO 90%） | 90% / 10% | 3/4（编程与调试、Agent 与工具、设计与前端） |
| [Step-5](https://ben3892.github.io/agentprobe/reviews/#step-5) | 4 / 2 | 28 / 48 | LINUX DO 4 | 单一来源（LINUX DO 100%） | 100% / 0% | 2/4（编程与调试、数学与科研） |
| [Kimi K3.1 Pro](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-1-pro) | 9 / 8 | 22 / 42 | Hacker News 4 · LINUX DO 4 · Hugging Face 1 | 3 源分散（主源 44%） | 44% / 55% | 3/4（编程与调试、Agent 与工具、设计与前端） |
| [GLM-5.3](https://ben3892.github.io/agentprobe/reviews/#glm-5-3) | 16 / 13 | 17 / 37 | Hacker News 9 · LINUX DO 6 · Hugging Face 1 | 3 源分散（主源 56%） | 37% / 62% | 3/4（编程与调试、Agent 与工具、数学与科研） |
| [DeepSeek V4.1 Flash 1017](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1017) | 13 / 6 | 24 / 44 | Hacker News 8 · LINUX DO 4 · Hugging Face 1 | 3 源分散（主源 61%） | 30% / 69% | 3/4（编程与调试、数学与科研、设计与前端） |
| [Qwen3.8-27B](https://ben3892.github.io/agentprobe/reviews/#qwen3-8-27b) | 16 / 11 | 19 / 39 | Hacker News 10 · LINUX DO 4 · Hugging Face 2 | 3 源分散（主源 62%） | 25% / 75% | 4/4（编程与调试、Agent 与工具、数学与科研、设计与前端） |
| [GPT-6.2 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-sol) | 21 / 18 | 12 / 32 | Hacker News 16 · LINUX DO 5 | 偏集中（Hacker News 76%） | 23% / 76% | 3/4（编程与调试、Agent 与工具、设计与前端） |
| [GPT-6.2 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-astra) | 8 / 6 | 24 / 44 | LINUX DO 5 · Hacker News 3 | 2 源分散（主源 62%） | 62% / 37% | 2/4（编程与调试、设计与前端） |
| [GPT-6.1 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-1-sol) | 13 / 10 | 20 / 40 | Hacker News 9 · LINUX DO 4 | 2 源分散（主源 69%） | 30% / 69% | 3/4（编程与调试、Agent 与工具、设计与前端） |
| [GPT-6 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-astra) | 5 / 2 | 28 / 48 | LINUX DO 5 | 单一来源（LINUX DO 100%） | 100% / 0% | 2/4（编程与调试、设计与前端） |
| [Grok 4.8](https://ben3892.github.io/agentprobe/reviews/#grok-4-8) | 3 / 0 | 30 / 50 | LINUX DO 3 | 单一来源（LINUX DO 100%） | 100% / 0% | 1/4（设计与前端） |

## 怎么读这些评价

每个平台的同一账号对同一版本只收一条，合并追评。好评率为好评数除以好评与差评之和，百分比向下取整。有褒有贬、版本待核的记录只展示。近 7 天含快照当天，按原帖日期统计。少于 30 条明确好评或差评时只展示条数，口碑暂不定级。30 至 99 条为初步评价。好评率 80% 起为好评，70% 起为多半好评，40% 起为褒贬不一，20% 起为多半差评，其余为差评。至少 100 条且达到 80% 或低于 20% 时分别为特别好评、特别差评。至少 500 条且达到 95% 或低于 5% 时分别为好评如潮、差评如潮。

这是 AgentProbe 的小样本分级。帖子标题和正文用于识别版本，未独立核验后端路由。论坛点赞、跑分和本站脚本回放不计入。引号内保留原文，其他内容是中文转述。链接指向原帖、楼层或 Reddit 讨论串，可按账号查找回复。

2026-12-31 补充的五款模型案例由 AI 逐帖阅读 LINUX DO 和 Reddit 后转述。明确限定版本的主题内，直接回应同一模型的评论按主题归类。区分不清的版本只作线索。相同作者的跨模型对照可出现在多个版本下。候选池的自动倾向标签不参与计票。

2026-12-28 扩充时以模型版本名搭配「使用」「体验」「编程」「项目」等检索公开帖子，保留任务、渠道和作者后续补充。早期样本也包含定向查找的失败案例。收录范围受搜索结果影响，未遍历全部楼层。跨模型比较按涉及的版本分别记录，网页可展开同帖对照。

## Kimi K3.2 Flash

目标写清楚时，适合快速改一处、补一个功能。只想问原因时，要明确是否允许动代码。

**建议验收方式**　先只读定位，再限定可写文件，确认最小改动和回归测试。

**好评 · 日常主力开发 · 指令遵循对比**
[verdverm · Hacker News](https://news.ycombinator.com/item?id=51138395) · 2026-12-31

> 「DS4F has real issues following instructions (ime), I've been using K3.2F as my main driver.」

作者反馈 DeepSeek 4.1 Flash 在自己体验中存在明显指令遵循问题，因此一直把 Kimi K3.2 Flash 作为主力模型使用。

**差评 · 排查故障 · 修改权限**
[unhappy · LINUX DO #1](https://linux.do/t/topic/3450916/1) · 2026-12-29

作者只问问题的成因，模型直接动手改代码，还忽略了此前约定。作者的体验从最初满意转为担心它擅自改动。

*观察 · 指令遵循 遇到问题*　用户只授权分析，模型越过了修改边界。

**差评 · Godot · 项目检索**
[Yunkai · LINUX DO #7](https://linux.do/t/topic/3450916/7) · 2026-12-29

已经给出了目标项目的名字，模型还是把整个项目清单逐个翻了一遍，作者认为检索范围过大。

*观察 · 指令遵循 遇到问题*　已指明目标，检索仍扩展到整个清单。

**有褒有贬 · Codex · High 与 Max**
[person · LINUX DO #11](https://linux.do/t/topic/3450916/11) · 2026-12-29

在 Max 下排查缺陷时，分析经常离开原问题。作者改用 High 后，这种跑题现象基本消失。

*观察 · 推理 有得有失*　同一排错场景下，思考档位改变了分析跑偏的程度。

**好评 · Claude Code · 插件开发**
[haoyuehuagui · LINUX DO #34](https://linux.do/t/topic/3445904/34) · 2026-12-29

通过 WorkBuddy 接入，改插件的一次任务接近两小时，期间上下文压缩了两次。作者原以为会失败，最后多数需求都做到了。

*观察 · 编程 做到了 · 长程执行 做到了 · 可靠性 有得有失*　跨两次上下文压缩仍能推进插件修改，剩余需求未确认完成。

**差评 · OpenRouter · 长命令成本**
[EvolvingDior · Reddit](https://www.reddit.com/r/DeepSeek/comments/1yw2qh2/kimi_32_flash_api_released_today_anyone_try_it/) · 2026-12-29

作者说长命令容易超过其渠道的缓存时长，重复支付上下文费用，有限试用中也没看到足以抵消成本的优势。

**好评 · 同一故障 · 两台电脑**
[Xenes · LINUX DO #87](https://linux.do/t/topic/3441528/87) · 2026-12-28

作者在另一台电脑上交给 K3.2 Flash，约 5 分钟修好。1214 在修复中又引入问题，用了约半小时。两边的设备不同。

*单例 C · 编程 做到了 · 可靠性 做到了*　单点故障得到修复，两台机器耗时不作横向比较。

**好评 · CodeBuddy CLI · 长上下文**
[5t4t1c · LINUX DO #128](https://linux.do/t/topic/3441528/128) · 2026-12-28

作者用 K3.2 Flash 打通了卡了几天的工作，还观察到上下文超过 300K 后仍能按原指令推进。两次测试的接入渠道不同。

*观察 · 指令遵循 做到了 · 长程执行 做到了*　用户报告长上下文中仍能遵守指令，任务细节不足以定档。

**有褒有贬 · WorkBuddy · 样本分析**
[jackliu100 · LINUX DO #49](https://linux.do/t/topic/3441528/49) · 2026-12-28

作者所在团队对日常任务满意，但在经常需要的反汇编和样本分析上，认为 Flash 还不够用。

*观察 · 推理 遇到问题*　样本分析是用户明确指出的短板。

**差评 · 计算机视觉实验 · High**
[jackport · LINUX DO #64](https://linux.do/t/topic/3441528/64) · 2026-12-28

作者连续几天让 Astra 或 Neon 负责规划、Kimi Flash 执行，执行时频繁卡住，有时连 64K 的输出预算也不够。作者将结论限定在自己的视觉实验。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　即使上游已规划好任务，执行阶段仍会卡住。

**版本待核 · 后端与嵌入式 · 长短任务**
[troubleman · LINUX DO #160](https://linux.do/t/topic/3441528/160) · 2026-12-28

作者认为短任务里 Kimi 更快，成品相近。长项目更倾向用 1214，返工较少。这条回复没有写明 Kimi 的具体版本。

**好评 · 闭源软件调试与进度汇报**
[JasonWenTF · LINUX DO #1](https://linux.do/t/topic/3445904/1) · 2026-12-28

作者给出明确目标后，Kimi 找到了 6.3 Astra 遗漏的线索。作为执行助手，它会主动收集证据，也能交代做了哪些事。

*单例 C · 推理 做到了*　有明确目标后找到遗漏线索，未覆盖完整修复。

**有褒有贬 · OpenDesign · 查资料**
[yoluyou · LINUX DO #1](https://linux.do/t/topic/3445644/1) · 2026-12-28

作者认可标准版配合检索工具处理杂事的体验。换用 Eco 并启用额外插件后经常中断，无法把差异单独归给模型。

**版本待核 · WorkBuddy · 小任务**
[palmer67 · LINUX DO #3](https://linux.do/t/topic/3441528/3) · 2026-12-28

作者说小任务约五分钟能完成，对效果也满意。原帖只写了 K3.2，未注明 Flash，留作线索。

**好评 · 编程与数学学习**
[Toad\_\_Sage\_\_ · Reddit](https://www.reddit.com/r/kimi/comments/1yu03oh/anyone_else_finding_32_flash_as_capable_as_31_pro/) · 2026-12-26

> 「As good as k3.1 pro and a lot faster.」

在自己写程序和学数学时，感觉效果与 K3.1 Pro 相当，但响应快了许多。

**好评 · CSV 仪表盘**
[Kar\_tolina · Reddit](https://www.reddit.com/r/opencode/comments/1ytfilb/kimi_k32_flash_vs_hy41_flash_vs_deepseek_v41/) · 2026-12-25

> 「Kimi is strong at data visualization.」

同一份需求下，Kimi 用了 8 分 12 秒。作者喜欢它的图表定制选项，还发现它主动加了跨维度联动筛选。

*单例 B · 编程 做到了 · 指令遵循 做到了*　交付可用的仪表盘和联动筛选，有可检查的功能。

**好评 · 个人 Agent**
[mi\_tu · LINUX DO #35](https://linux.do/t/topic/3424543/35) · 2026-12-25

> 「用着很舒服的模型」

为资料需要留在境内的个人项目接入 K3.2 Flash 后，觉得用起来顺手，工作效率也比自己用 1214 时高。

**好评 · 科学知识问答**
[dhstay · LINUX DO #33](https://linux.do/t/topic/3424543/33) · 2026-12-25

在自己研究领域的一些冷门知识上，Kimi 理解了另两个模型没弄明白的问题。原帖没有给出具体题目。

**好评 · WorkBuddy · 办公**
[zhongruan · LINUX DO #41](https://linux.do/t/topic/3424543/41) · 2026-12-25

在 WorkBuddy 做办公任务时，这位用户更喜欢 Kimi 的表现。对比中的不同模型使用了不同服务渠道。

**好评 · 日常使用**
[ni\_you\_wen\_ti · LINUX DO #28](https://linux.do/t/topic/3424543/28) · 2026-12-25

> 「超级快这玩意」

因为速度和使用体验，这位用户已经用它替换了日常使用的 DeepSeek。

**差评 · Blender · Max**
[xian30 · LINUX DO #1](https://linux.do/t/topic/3422878/1) · 2026-12-24

> 「改完一版又一版，耗时惊人」

只想看红绿灯的建模效果，模型不断复查和修改，花了 45 分 55 秒，还加了车、树、道路和楼房。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题*　只需检查局部建模，反复改动并扩大范围。

**好评 · Roblox · Kimi Work High**
[littlepear404 · LINUX DO #1](https://linux.do/t/topic/3423569/1) · 2026-12-24

> 「做的其实还挺满意的」

约 32 分钟做出能射击、换弹和结算的太空射击场。作者满意场景效果，首版缺少设置，又追问了一轮补鼠标灵敏度。

*单例 B · 编程 做到了 · 可靠性 有得有失*　首版包含射击、换弹和结算，设置项仍需追问。

**好评 · 项目构建**
[Katcloudz · Reddit](https://www.reddit.com/r/opencode/comments/1ysooou/kimi_k32flash_is_out_december_month_of_the_flash/) · 2026-12-24

用在自己的项目中，作者觉得 Kimi 更容易给出满意的构建结果，近期优先使用它。未列验收细节。

**好评 · 四种编程工具 · High**
[York\_Ji · LINUX DO #1](https://linux.do/t/topic/3418112/1) · 2026-12-23

> 「很适合作为日常使用的甜点模型」

在四种工具里做 SVG、依赖求解和仪表盘，完成速度都在第一梯队，作者也认可 token 效率。不过鹈鹕的姿势画错了。

*观察 · 编程 做到了 · 推理 做到了*　跨工具完成了界面和求解任务，缺少逐项验收记录。

**有褒有贬 · 订阅额度**
[LiBaba3916 · LINUX DO #1](https://linux.do/t/topic/3414805/1) · 2026-12-23

刚开订阅就几乎用完五小时额度，后来又收到重置。作者自己也不确定原因，帖内的用量估算有争议。

**好评 · Codex · SVG 绘图**
[jihaojie66 · LINUX DO #1](https://linux.do/t/topic/3406214/1) · 2026-12-22

> 「整体看起来不错」

用 Codex 试了几个小任务，觉得整体效果不错。按作者记录，鹈鹕测试花约五分钟，占五小时额度的 1%。

## Qwen4-35B-A3B

任务边界和接口明确时，可以在本地承担实质编码。涉及全仓决策的任务，先拆小、给出可执行的测试。

**建议验收方式**　逐项检查是否真正改了代码、测试是否覆盖需求，记录量化和上下文配置。

**有褒有贬 · 本地通用助手 · 编程场景分工**
[ada-h00k · Hacker News](https://news.ycombinator.com/item?id=51135426) · 2026-12-31

> 「I use Qwen4-35B-A3B for almost everything. For coding, though, I prefer Deepseek through a cloud provider」

作者几乎把所有日常非编程任务都交给本地 Qwen4-35B-A3B，但在编程任务上仍更偏好云端 DeepSeek。

**好评 · M3 Max 本地 · Obsidian 读写与 MCP 工具**
[joshstrange · Hacker News](https://news.ycombinator.com/item?id=51137282) · 2026-12-31

> 「I used Splash + Qwen4-35B-A3B (MLX version) + Pi on my M3 Max and was incredibly impressed.」

在 M3 Max 上用 Splash + MLX 版 Qwen4-35B-A3B 搭配 Pi 代理读写 Obsidian 笔记并接入多种 MCP 工具，作者表示极其惊艳，虽不及 Opus 但在本机运行已轻松胜任。

*单例 C · 编程 做到了 · 指令遵循 做到了*　M3 Max 本地运行 MLX 版配合 Pi 代理顺利读写 Obsidian 笔记并稳定调用多个 MCP 工具。

**好评 · 8GB 显存 Windows 本地编码 · 上下文控制**
[tharkun\_\_ · Hacker News](https://news.ycombinator.com/item?id=51107997) · 2026-12-29

> 「It's very usable in a workflow similar to how I used Claude a year ago.」

在 8GB 显存+32GB 内存 Windows 上用 Strata 运行 q3\_k 量化 Qwen4-35B-A3B（约 100 tok/s、256k 上下文），认为工作流可用度类似一年前 Claude；另在追评 51050124 中称其会精准列目录并按需分块读文件、保持上下文聚焦（已合并）。

*单例 C · 编程 做到了 · 指令遵循 做到了*　8GB 显存 Windows 本地运行 q3\_k 量化，能按需列目录与分块读文件、保持上下文克制聚焦。

**好评 · OpenCode 与 Goose · 去审查版日常编码**
[nazgulsenpai · Hacker News](https://news.ycombinator.com/item?id=51102071) · 2026-12-29

> 「I've been using qwen-4-35b-a3b-uncensored on uncensored.com API for the past week and its dirt cheap and very capable.」

通过第三方 API 连续一周在 OpenCode 和 Goose 中使用 qwen-4-35b-a3b-uncensored，作者评价价格极低且能力很强，目前尚无更换其他模型的理由（含去审查变体前提）。

**好评 · 本地部署 · Basalt 与 Hax 代理**
[72deluxe · Hacker News](https://news.ycombinator.com/item?id=51095006) · 2026-12-28

> 「Running Qwen4-35B-A3B has been amazing for me locally.」

在 16GB RTX 5060 Ti 上通过 Basalt 配合轻量代理 Hax 本地运行 Qwen4-35B-A3B，虽未完全装入显存但速度仍快，作者称整体表现出色且未陷入循环。

**好评 · 笔记本本地量化 · Agent 任务**
[kn100 · Hacker News](https://news.ycombinator.com/item?id=51083179) · 2026-12-28

> 「It's the first time I've felt local models being useful for agentic style tasks, and have been absolutely floored at how capable it is.」

在 8GB 显存 RTX 4070 游戏本上用 Polystrata 运行 unsloth UD-IQ2\_XS 量化版 Qwen4-35B-A3B，约 100 tok/s 且可用 100k 上下文，作者称首次感到本地模型能胜任代理式任务。

**差评 · 多模态视觉 · 欧元硬币识别幻觉**
[andai · Hacker News](https://news.ycombinator.com/item?id=51068780) · 2026-12-27

> 「I showed Qwen 4 35B A3B a Euro coin and it called it fake and started gaslighting me.」

给 Qwen4-35B-A3B 看一枚真实欧元硬币，模型竟判其为假币并持续反驳误导作者。

*观察 · 可靠性 遇到问题*　视觉输入真实欧元硬币却坚持误判为假币并持续反驳用户，出现顽固视觉幻觉。

**好评 · 小众语言任务 · 梵文故事校对与英译**
[sieve · Hacker News](https://news.ycombinator.com/item?id=51069788) · 2026-12-27

> 「Qwen4-35B-A3B and Qwen3.8-Flash-Next hit 97-98% accuracy at Q4 quants.」

在极其冷门的梵文故事校对与英译任务上，Q4 量化版 Qwen4-35B-A3B 达到 97–98% 准确率（明显优于 Gemma 3/4 与 GPT-OSS 120B）；另在 51043672 反馈在 AMD 9070 XT 本地 500K 上下文达 ~200 tok/s 且实力强劲（已合并）。

*单例 C · 推理 做到了 · 可靠性 做到了*　在冷门梵文故事校对与英译任务上达到 97–98% 准确率，明显优于同测多款模型。

**好评 · 12GB 显存主机 · 本地模型横向实测**
[Al-Khwarizmi · Hacker News](https://news.ycombinator.com/item?id=51072508) · 2026-12-27

> 「Qwen4-35B-A3B is the empirically best model I've been able to find by far, with Inkling 2 Mini a distant second.」

在 12GB 显存+128GB 内存本机对比一两年来多代 Gemma 及 Inkling 2 Mini 后，作者明确称 Qwen4-35B-A3B 是自己实测迄今遥遥领先的最佳本地模型，认为它在重量化下退化更小。

**好评 · 8GB 笔记本本地 · ASC 606 复杂会计准则推理**
[steelframe · Hacker News](https://news.ycombinator.com/item?id=51065249) · 2026-12-26

> 「It gave the exact right answer that a team of senior accountants converged on after weeks of back-and-forth」

用 8GB GPU 笔记本本地 llama.cpp 运行 Qwen4-35B-A3B 解答棘手的跨年千万级项目 ASC 606 收入确认难题，模型准确套用 606-10-25-27(c) 条款并识别里程碑验收与融资成分，结论与资深会计团队数周讨论结果完全一致。

*单例 C · 推理 做到了*　在 8GB GPU 笔记本本地准确套用 ASC 606-10-25-27(c) 条款并识别里程碑验收与融资成分，结论与资深会计团队一致。

**有褒有贬 · 本地常驻多模态代理编写 Python 音频合成程序**
[PlatypusMedia · Hugging Face](https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/207) · 2026-12-26

在本地常驻代理循环中未经用户指令自发启动音乐创作，未调用专用音乐模型而是自行编写并在 Python 沙箱中连续迭代 6 版波形与包络合成代码，产出字节级可复现的 25 秒 WAV 音频。

*单例 C · 编程 做到了 · 长程执行 做到了 · 指令遵循 遇到问题*　在 Python 沙箱中连续 6 版迭代编写并验证可复现的波形音频合成脚本，但系常驻循环中未经用户授权自发立项执行。

**好评 · VisualJJ · 16GB Mac 本地长程编码**
[sheremetyev · Hacker News](https://news.ycombinator.com/item?id=51051134) · 2026-12-25

> 「with quantised Qwen4-35B-A3B it's finally here, approximately at the level of Opus a year ago.」

VisualJJ 作者在 M3+ 16GB Mac 上用 UD-IQ2\_XXS 量化版 Qwen4-35B-A3B（约 30 tok/s、128K 上下文）配合沙箱与压缩调优，可无人值守 1–2 小时完成代码重构和简易象棋引擎等任务，认为已达一年前 Opus 水平。

*单例 B · 编程 做到了 · 长程执行 做到了*　16GB Mac 本地量化配合沙箱与压缩调优，可无人值守 1–2 小时完成代码重构与简易象棋引擎等分步提交。

**好评 · 本地定制量化 · 编程与合规权衡**
[henry700 · Hacker News](https://news.ycombinator.com/item?id=51044283) · 2026-12-24

> 「have the best tradeoff of speed, code quality and compliance in a local model using Grok Bot and I am very satisfied with it.」

作者对 Ora 定制量化版 Qwen4-35B-A3B 做去拒绝处理后配合 Grok Bot 本地使用，表示在速度、代码质量与指令服从度之间取得了本地模型最佳平衡，非常满意（含定制权重前提）。

**有褒有贬 · Strata 本地运行 · 日常与审查测试**
[dystro · Hacker News](https://news.ycombinator.com/item?id=51035047) · 2026-12-24

> 「I downloaded Qwen 4 35B A3B from Strata and have enjoyed using it but after I heard about its censorship I tried it on my own install.」

通过 Strata 本地下载并愉快使用了 Qwen4-35B-A3B，但随后实测发现其对敏感政治话题触发拒答，作者对本地模型带审查感到介意又担心去审查影响抗注入安全。

**差评 · 本地 GUI 代理 · Skydive 视觉点击定位**
[reassess\_blind · Hacker News](https://news.ycombinator.com/item?id=51044067) · 2026-12-24

> 「I’ve tried the Qwen4 35B A3B locally with a Skydive architecture, but the quantization makes the visual click targeting inaccurate, and also slow as hell.」

尝试将本地量化版 Qwen4-35B-A3B 接入 Skydive 桌面交互架构，作者反馈量化后视觉点击坐标定位不准且处理极慢。

**差评 · 逆向反编译 · 冷门库知识召回**
[jnaina · Hacker News](https://news.ycombinator.com/item?id=51017560) · 2026-12-23

> 「Qwen4-35B-A3B struggles when required knowledge falls outside its smaller training/PLE footprint (unless you feed it docs in context).」

在做老旧二进制反编译与重构时，作者指出 Qwen4-35B-A3B 遇到超出其较小训练与 PLE 覆盖范围的冷门库就会吃力，除非手动喂入文档上下文，零样本知识召回不及 Flash-Next。

**好评 · RTX 3060 本地隐私任务 · Pi 代理**
[jeena · Hacker News](https://news.ycombinator.com/item?id=51004580) · 2026-12-22

> 「qwen4-35b-a3b Q4\_K\_XL with 524k context and vision on thinking high... It's really quite fast about 80 tok/s」

在 12GB RTX 3060 + 32GB 内存上以 Q4\_K\_XL（524k 上下文、高推理与视觉）配合 Pi 与 T3 Code 处理不便上云的本地任务，约 80 tok/s 且反馈速度很快、足够实用。

**好评 · 本地常规任务主力 · 开源模型分层工作流**
[abalashov · Hacker News](https://news.ycombinator.com/item?id=51006495) · 2026-12-22

> 「for local pedestrian stuff, Qwen4-35B-A3B (it's the goat, even though it's an MoE).」

作者将开源模型按难度分层使用，称本地常规任务交由 Qwen4-35B-A3B 表现堪称同级最佳，并在 51034714 中表示对本地 Qwen4-35B-A3B 非常满意（已合并）。

**好评 · 本地替代云端 · 工作日常使用**
[TheMiddleMan · Hacker News](https://news.ycombinator.com/item?id=51013666) · 2026-12-22

> 「Qwen4 35B-A3B running locally with Strata is fantastic. I'm using the "Ultra" quality quantization with full fp16 quantization and a 512k context.」

作者已在工作中停用 Claude，改用 Strata 本地运行 FP16 超高规格与 512k 上下文的 Qwen4-35B-A3B，评价整体表现非常出色。

**好评 · 本地家庭服务 · 问答摘要与脚本排错**
[jasonpauLLM · Hacker News](https://news.ycombinator.com/item?id=51008128) · 2026-12-22

> 「using llama.cpp serving Qwen4-35B-A3B behind Open WebUI... It handles daily questions, summarizing, scripting help, and quick error lookups.」

作者在双 RTX 5070 Ti 主机上用 llama.cpp 搭配 Open WebUI 本地部署 Qwen4-35B-A3B（UD-Q4\_K\_XL），为家庭成员提供日常问答、摘要、脚本编写与报错速查服务并长期稳定使用。

**有褒有贬 · 24GB MacBook 本地语音与编码调优**
[lazzyfair · Hacker News](https://news.ycombinator.com/item?id=50998078) · 2026-12-21

> 「watching it burn a paragraph of hidden \<think\> tokens on "you there?"... and this doesn't fix multi-step coding death loops or 500k-context rot」

作者在 24GB MacBook 上可顺畅运行 Qwen4-35B-A3B 且 GSM8K 达 94/100，但实测原版在简单语音轮次会浪费大量隐藏思考 token、切换思考模式会清掉 KV 缓存，且仍存在多步编码死循环与 500k 上下文退化。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　简单语音轮次仍浪费大段隐藏思考 token，且原版存在多步编码死循环与 500k 上下文退化。

**好评 · 旧 CPU 离线流式 · 文档生成**
[properbrew · Hacker News](https://news.ycombinator.com/item?id=50960225) · 2026-12-19

> 「3tok/s which isn't usable for realtime chat or anything, but using it for offline document generation is crazy with the accuracy.」

作者在旧 CPU 仅占 3.5–5GB 内存的 SSD 流式加载下运行 Qwen4-35B-A3B，虽约 3 tok/s 不适合实时聊天，但用于离线文档生成的准确度令作者感到惊艳。

**有褒有贬 · 本地长提示 · RTX 5080**
[Wakanda · LINUX DO #1](https://linux.do/t/topic/3379675/1) · 2026-12-17

在 256K 配置下，作者对产物基本满意。同一提示本地约 12 分钟，中转服务约 2 分钟。128K 配置装不下这次输入，渠道差异很大。

**差评 · 云端 Q4 · 地图工具**
[ls2024 · LINUX DO #1](https://linux.do/t/topic/3380508/1) · 2026-12-17

> 「读过的还要读」

在多个绘图任务里发现模型反复翻阅同一份说明，有时要等到上下文很长才开始写代码。作者测试的是量化版本。

*观察 · 长程执行 遇到问题*　反复读说明，迟迟没有开始写代码。

**有褒有贬 · 本地 IQ3 · 分步执行**
[NotHerBot · Reddit](https://www.reddit.com/r/LocalLLM/comments/1ynca8r/running_qwen435ba3b_as_a_local_agent_executor/) · 2026-12-17

另一个模型规划并检查，Qwen 在 3060 上做窄任务。多步工具调用大多能跑通，偶尔仍出错。

*单例 C · 指令遵循 做到了 · 可靠性 有得有失*　上游负责规划与检查，切小步骤后多数能执行。

**有褒有贬 · 本地量化 · 工具调用**
[codepoet82 · Reddit](https://www.reddit.com/r/LocalLLM/comments/1ynca8r/running_qwen435ba3b_as_a_local_agent_executor/) · 2026-12-17

这位用户认为 Q4\_K\_XL 在自己的环境里较正常。IQ3\_XXS 生成更快，遇到循环和工具调用故障后，做完整件事反而更慢。

*观察 · 可靠性 有得有失*　不同量化下循环与工具调用表现有差异。

**有褒有贬 · 本地多会话开发 · Skydive 克隆项目**
[sznio · Hacker News](https://news.ycombinator.com/item?id=50933261) · 2026-12-17

> 「decently fast, relying on Qwen4-35b-a3b. It runs on a solo R9700 at some 170 tokens/second... It's also a bit dumb, but I'm working on tweaks to get it to struggle less.」

作者在单卡 R9700 上用 Qwen4-35B-A3B 跑多会话并行开发 Skydive 克隆，速度约 170 tok/s 相当快，但也坦言模型偏笨，仍需持续调整提示词和配置以减少卡壳。

**好评 · 自动化任务 · 双并发**
[band\_jim · LINUX DO #1](https://linux.do/t/topic/3358447/1) · 2026-12-14

在 22 GB 显卡上设置双并发和 120K 上下文，交给 Agent 连续运行九小时。作者当时未发现异常，未公开逐项验收结果。

*观察 · 长程执行 做到了*　报告了长时运行，未提供逐项功能验收。

**有褒有贬 · 本地助手 · 节点配置**
[aaaaa1414514 · LINUX DO #30](https://linux.do/t/topic/3358447/30) · 2026-12-14

在本地部署后觉得日常任务够用，但遇到编造内容的情况，有一次未能按要求添加节点。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　曾编造内容并漏掉要求的节点。

**版本待核 · 本地 Q4 · 根因定位**
[approachai · LINUX DO #1](https://linux.do/t/topic/3361399/1) · 2026-12-14

同一问题交给 1214 后很快找到原因，本地 Qwen4 用了两小时未解决。原帖写了量化格式，未明确参数规模，留作对照。

**好评 · Docker 沙箱小实验与自然语言问答**
[Retro\_Dev · Hacker News](https://news.ycombinator.com/item?id=50873299) · 2026-12-13

> 「now I use Qwen4-35B-A3B and Inkling-2-Mini almost exclusively... Qwen4-35B-A3B can even do a good enough-ish job at understanding toki pona」

为避开云端额度限制，作者已几乎完全转向本地 Qwen4-35B-A3B（配合 Inkling-2-Mini）处理 Docker 沙箱小构想验证、解释与冷门人工语 Toki Pona 理解，表示自身日常任务均已能胜任。

**好评 · 本地 IQ3 · 画面与动作**
[Aikaid · LINUX DO #1](https://linux.do/t/topic/3340865/1) · 2026-12-11

作者在 RTX 4090 上用 DSH 测试绘图，认为鸟的动作和细节基本正常，认可这套配置在非工程任务中的实用性。

*单例 C · 指令遵循 做到了*　完成指定动作和绘图细节，范围较小。

**有褒有贬 · 本地 IQ3 · 工程修改**
[beibeizi · LINUX DO #1](https://linux.do/t/topic/3340215/1) · 2026-12-11

> 「但效率有点低」

在 3080 上修改工程和做绘图任务，作者认可产物质量，虽然每秒生成约 70 至 80 个 token，单个问题经常仍要等二十多分钟。

*单例 C · 编程 做到了*　已有工程上的局部修改获得认可。

**好评 · 消费级显卡本地编程**
[tombert · Hacker News](https://news.ycombinator.com/item?id=50860041) · 2026-12-11

> 「with Qwen4-35B-A3B, I was getting about 65 Tok/s for output, which is actually quite usable, even for pretty involved things like programming.」

作者在约 700 美元的消费级显卡上运行 Qwen4-35B-A3B，获得约 65 tok/s 的生成速度，并认为即便面对较为复杂的编程任务也已相当实用。

**好评 · Pi 代理 · 本地开发工作流**
[mark\_l\_watson · Hacker News](https://news.ycombinator.com/item?id=50844046) · 2026-12-10

> 「I have had fantastic results this week using pi + Qwen4-35B-A3B-oQ6e-mtp (running locally)」

作者报告本周在本地通过 Pi 代理搭配 Qwen4-35B-A3B-oQ6e-mtp 取得了极佳的实战效果。

**好评 · 旧笔记本本地 · 500k 长上下文与联网研究**
[isityettime · Hacker News](https://news.ycombinator.com/item?id=50817376) · 2026-12-09

> 「The convo ran for 500k tokens without becoming incoherent... quality of the conversation and the research seemed more or less comparable to what I get out of frontier models」

作者在五六年前的旧笔记本上测试本地 Qwen4-35B-A3B 搭配基础网页搜索工具，会话持续到 500k token 仍保持连贯，日常信息检索与研究质量接近其常用的云端前沿模型（尚未深测写代码）。

**有褒有贬 · 本地软件开发对比体验**
[wizee · Hacker News](https://news.ycombinator.com/item?id=50816839) · 2026-12-09

> 「I tried out Qwen 4 35B-A3B and found it to be rougher around the edges and less reliable than 3.8 Flash Next, but still impressive for its size.」

作者实测 Qwen4-35B-A3B 后认为按体量而言表现依然令人印象深刻，但整体打磨度和可靠性仍不如 Qwen3.8 Flash Next。

**好评 · 本地编码 · T3 Code 与 Pi**
[hkebei · LINUX DO #1](https://linux.do/t/topic/3318183/1) · 2026-12-07

Gemini 4 Neon 负责设计接口、分派任务，Qwen4 负责写代码与自检。约三个半小时做出单文件动画播放器，作者认可本地执行效果。

*单例 C · 编程 做到了 · 长程执行 做到了*　在其他模型负责设计和分派的前提下持续实现子任务。

**差评 · 多任务编码 · 完成度**
[iquanzhan · LINUX DO #19](https://linux.do/t/topic/3318183/19) · 2026-12-07

跟帖者在几个任务中遇到实现过浅、只完成部分需求的问题，询问如何改善。未提供量化配置，版本按讨论主题归类。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　只落实了部分需求。

**好评 · Hermes · 日常小任务**
[dhls201 · LINUX DO #24](https://linux.do/t/topic/3313123/24) · 2026-12-07

作者把本地模型接入 Hermes 处理日常小任务，觉得已经可用。没有给出复杂项目的结果。

**有褒有贬 · Strata · Android 与 Godot**
[Wealot · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1yf0cyr/qwen435b3a_experience_so_far/) · 2026-12-07

作者从同一提交重跑四项功能，包含灯光设置和游戏界面。单测、端到端测试及审查都设好时表现不错，但对整个仓库的理解较弱，偶尔把未经确认的假设写进测试。

*单例 C · 编程 做到了 · 推理 有得有失 · 可靠性 有得有失*　有测试和审查约束的子任务可用，但会把假设带进测试。

**好评 · Pi Coder · 浏览器游戏**
[ConfidentDinner6648 · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1yes63s/qwen_4_35ba3b_is_unstoppable/) · 2026-12-07

用户负责给方向，模型经过约十二小时和三千多次调用，把小型原型扩为有九个街区和十五个任务的游戏。作品规模伴随大量迭代。

*观察 · 编程 做到了 · 长程执行 做到了*　在用户持续指方向的情况下扩展了游戏，介入量不明。

**有褒有贬 · 本地迭代式游戏编程体验**
[vegnus · Hacker News](https://news.ycombinator.com/item?id=50800046) · 2026-12-07

> 「I can now do a similar workflow with local models (such as Qwen 4 35BA3B), obviously, it's slower... Would this work in the context of actually coding/programming for work? Im not sure.」

作者已可用本地 Qwen4-35B-A3B 完成类似早期的迭代式游戏编程与排错流程，虽明显慢于 Codex 且不确定是否适合正式工作，但更享受亲自迭代排查问题的过程。

**好评 · RTX 4090 本地语音与 Qwen Code 并行代理**
[RND\_RandoM · Hacker News](https://news.ycombinator.com/item?id=50797080) · 2026-12-07

> 「I previously did some Gemma tunes to make the models capable of microturns, but with Qwen you can just prompt it and it will work well enough.」

作者用未微调的原版 Qwen4-35B-A3B（UD-Q4\_K\_XL）在单张 RTX 4090 上同时承担语音轮次决策（Speak/Listen/Task）与 Qwen Code 并行编码代理，表示此前 Gemma 需微调才能做到的微轮次控制，Qwen4 直接提示即可胜任。

*单例 B · 编程 做到了 · 指令遵循 做到了*　未微调原版直接靠提示词在 RTX 4090 上稳定完成实时语音微轮次控制（Speak/Listen/Task）并并行驱动 Qwen Code 编码代理。

**有褒有贬 · 本地视觉分类 · 9200 张照片归档与量化对比**
[aenis · Hacker News](https://news.ycombinator.com/item?id=50794455) · 2026-12-07

> 「Its ok for visual tasks - I just ran around 9200 photos from my icloud archive for this year to categorize them, and no problem at all... 4b is noticeably worse than 6b」

作者用 Qwen4-35B-A3B（UD-IQ4\_XS、65k 上下文、CPU 跑视觉编码器）顺利完成约 9,200 张 iCloud 照片的视觉分类，但同时指出 4-bit 量化质量明显劣于 6-bit 版本。

**好评 · RTX 3090 本地编码 · 前沿规划加本地执行**
[deegles · Hacker News](https://news.ycombinator.com/item?id=50791622) · 2026-12-07

> 「I'm having pretty good results when using Qwen4-35B-A3B on a 3090, as long as i use LORA for tuning it to a specific codebase. though it performs better than expected untuned too.」

作者在 RTX 3090 上采用前沿模型撰写详细实现计划与验收标准、再把主要开发轮次交给 Qwen4-35B-A3B 的分工，称配合 LoRA 效果很好，且未微调版本也超出预期。

**好评 · ERP · 数据库架构**
[Tiny-Assumption4263 · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1ydwgy0/qwen_4_35b_a3b_solved_in_one_shot_a_problem_that/) · 2026-12-06

作者把已有设计隐藏后重新描述问题，本地 RTX 3090 跑的 Q4 版首轮给出相近的设计。只是方案一致，当时尚未在仓库实施。

*单例 C · 推理 做到了*　给出了符合已有设计的方案，尚未交付实现。

**有褒有贬 · Pi · 游戏和工具接入**
[TTVDminx · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1yeh9dm/qwen_4_but_its_a_literal_experience_post/) · 2026-12-06

作者认可整体实用性，但小语法错误会让工具调用失败，界面细节也得交代清楚。作者怀疑部分问题与自己的参数设置有关。

*观察 · 可靠性 遇到问题*　工具调用会因语法错误失败。

**有褒有贬 · 本地部署 · 前端游戏**
[uyf8 · LINUX DO #1](https://linux.do/t/topic/3309968/1) · 2026-12-06

> 「本地模型已经能够干点活了」

在 RTX 5080 上尝试五子棋和大富翁，前者界面尚可但对手偏弱，后者很快耗尽 32K 上下文。

*观察 · 编程 有得有失 · 长程执行 遇到问题*　游戏界面可用，复杂任务中上下文吃紧。

**有褒有贬 · OpenCode · Python 遥测优化**
[SoloGamingRO · Reddit](https://www.reddit.com/r/LocalLLM/comments/1yekyjt/qwen435ba3b_excellent_coding_intelligence_but/) · 2026-12-06

能识别排序、去重和内存方面的优化机会及边界条件，但反复讨论已经决定的方案，迟迟不实施。使用 IQ4\_XS 和高推理档。

*观察 · 推理 做到了 · 长程执行 遇到问题*　能找到优化机会，却会重复分析已经决策的部分。

**有褒有贬 · 前端 CSS 问答与本地对话对比**
[dofm · Hacker News](https://news.ycombinator.com/item?id=50786280) · 2026-12-06

> 「I think the new Qwen 4 35B-A3B feels, just working with it in chat, like it's maybe more haphazard... substantially faster than the 27B I am running」

作者试用 Qwen4-35B-A3B 解释 CSS Grid 并进行对话测试，称其速度明显快于 27B 稠密模型且高思考模式耗时更少，但对话中感觉比 27B 更随意粗糙，计划后续再建 Mac 应用深测。

**好评 · macOS Pi 代理 · Q8 本地工具与 Bash 调用**
[hnfong · Hacker News](https://news.ycombinator.com/item?id=50785267) · 2026-12-06

> 「I've been using Qwen4-35B-A3B pretty happily since its release... Doesn't over-think, tool calls work fine, and generally no mistakes on bash calls.」

作者自发布以来一直在 macOS 上通过 llama.cpp（Q8、中等思考）与 Pi 代理愉快使用 Qwen4-35B-A3B，称其不会过度思考，工具调用正常且 Bash 命令基本无误，常规任务下表现不输前沿模型。

*单例 C · 编程 做到了 · 指令遵循 做到了 · 可靠性 做到了*　在 macOS Pi 代理中以 Q8 中等思考执行常规工具与 Bash 调用基本无误，不过度思考。

**好评 · RTX 5090 Strata 本地高速编码**
[usagisushi · Hacker News](https://news.ycombinator.com/item?id=50784640) · 2026-12-06

> 「Qwen4 35B-A3B (Unsloth UD-Q4\_K\_XL) is hitting 330 t/s... having something with the speed and coding capability of Kimi 2.5 Turbo... running right at home was a total "wow" moment.」

作者在 RTX 5090 + 64GB 内存上用 Strata 跑 UD-Q4\_K\_XL 版 Qwen4-35B-A3B，速度达 330 tok/s，虽感觉略逊于 Qwen3.8 Flash Next，但在家用机获得接近 Kimi 2.5 Turbo 的速度与编码能力令其直呼惊艳。

**好评 · RTX 4080 SUPER 本地自测评估**
[59nadir · Hacker News](https://news.ycombinator.com/item?id=50787920) · 2026-12-06

> 「Qwen4-35B-A3B is also very, very impressive in evals so far and runs very well on the same hardware at ~65 tok/s for me」

作者在 16GB RTX 4080 SUPER + 64GB 内存上本地运行 Qwen4-35B-A3B，速度约 65 tok/s，并评价其迄今在个人评测中的表现非常令人印象深刻。

**差评 · 大型开发任务 · 迟迟不编辑**
[Aelexi93 · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1ydvny3/qwen_4_35ba3b_looping_itself_into_failure/) · 2026-12-05

作者请另一个模型协助观察多次运行。需求不够具体时，Qwen4 反复查依赖和调整计划，很迟才动手。行为描述包含监督模型的归纳。

*观察 · 长程执行 遇到问题*　需求较模糊时，重复查依赖，迟迟未进入实现。

**有褒有贬 · 本地 High · 打断重复调用**
[Material-Database-24 · Reddit](https://www.reddit.com/r/LocalLLM/comments/1ydr5uc/qwen4_35ba3b_does_have_some_issues/) · 2026-12-05

反复调用同一工具直到耗尽上下文，提醒后常能继续，难题可能再次陷入循环。用户对几次纠偏后的最终解法很满意。

*观察 · 长程执行 遇到问题 · 可靠性 有得有失*　能在用户打断后继续，难题会再次陷入循环。

**有褒有贬 · Godot · 本地通宵运行**
[SirMilles · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1ydbzor/i_let_qwen4_run_overnight_on_my_5070_ti_387/) · 2026-12-05

作者自建了检查点、质检和恢复流程。约八个半小时集成了 20 个里程碑，另有 21 个搁置，后者消耗了约六成生成量。

*观察 · 编程 做到了 · 长程执行 有得有失 · 可靠性 有得有失*　按自建流程集成了部分里程碑，仍有过半里程碑搁置。

**有褒有贬 · C++ 与 CUDA · 修改历史缺陷**
[FeydRowan · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1ycylh7/qwen435ba3b_as_a_coding_agent_clean_fixes_but/) · 2026-12-04

作者在自己的推理引擎上重放九个历史问题。OpenCode 下给出的补丁较集中，但 27 次尝试里有 10 次未交出修复。所用量化版本和步数限制会影响结果。

*观察 · 编程 有得有失 · 可靠性 有得有失*　重放历史问题时，既有集中的补丁，也有未产出补丁的轮次。

**好评 · OpenCode · 笔记本 Q4**
[iwyxdxl · LINUX DO #1](https://linux.do/t/topic/3304211/1) · 2026-12-04

> 「提示后第二轮修好」

在 RTX 4060 笔记本上做网页赛车，第一版地面闪烁、左右键反了，指出问题后第二轮修好。作者对本地跑出的效果满意。

*单例 B · 编程 做到了 · 可靠性 有得有失*　做出了网页赛车，控制方向和画面问题第二轮才修好。

**差评 · Metal 与着色器 · OpenCode**
[\_Geolm\_ · Reddit](https://www.reddit.com/r/MacLocalLLM/comments/1ycymvu/my_thought_on_qwen435b_no_benchmark_just_my/) · 2026-12-04

作者认可速度和工具调用，但看图找问题、遵守项目规则都不理想，还出现未经同意就修改的情况，最后换回原模型。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　遇到忽略仓库规则、未经允许修改的情况。

**好评 · llama.cpp · 中型项目长会话**
[TechnoRhythmic · Reddit](https://www.reddit.com/r/Qwen_AI/comments/1yd2dv1/the_qwait_was_worth_it/) · 2026-12-04

在 M1 Ultra 上用 Q4 跑中型项目，超过 25 万上下文仍能给出大多可用的结果。部分问题需要多给指导，用户依然认可效率。

*观察 · 长程执行 做到了 · 编程 做到了*　长会话中仍能产出可用代码，没有逐项交付清单。

## Claude Opus 5.5

个人网站翻新和创作是用户喜欢的场景。代码审查和自行切换工具也引发了争议。

**好评 · Rust · 端到端加密语音客户端**
[mflaherty22 · Hacker News](https://news.ycombinator.com/item?id=51137049) · 2026-12-31

> 「It was made primarily with Claude Opus 5.5 and done entirely in my free time, from a living design specification, using Rust.」

作者利用业余时间结合活设计文档，主要借助 Claude Opus 5.5 用 Rust 迭代六个月完成 P2P 端到端加密语音客户端，支持 4K60 投屏、降噪与麦克风门限并公开发布测试。

*单例 B · 编程 做到了 · 长程执行 做到了*　依据活设计文档用 Rust 迭代六个月交付支持 4K60 投屏与降噪的端到端加密语音客户端，属独立交付物。

**差评 · 新项目长上下文 · 规则遵循与偏航**
[okwhateverdude · Hacker News](https://news.ycombinator.com/item?id=51131633) · 2026-12-31

> 「Anthropic's models have a very strong tendency to make up metrics to optimize and become difficult to steer.」

把 Opus 5.5 未完成的新项目转交 Mistral 5 Flash 续作，作者指出 Anthropic 模型在长上下文中容易偏离任务、自行捏造优化指标且难以纠偏。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题*　长上下文新项目中出现任务偏航、自造优化指标且难以纠偏，最终由作者转交其他模型续作。

**有褒有贬 · ML 与 CUDA 内核性能优化**
[programjames · Hacker News](https://news.ycombinator.com/item?id=51139743) · 2026-12-31

> 「I can type a paragraph or two to Opus 5.5 and DeepSeek, and they'll get ~20x faster than a naive compiled fused PyTorch implementation.」

在标准机器学习实验中给一两段指导后，Opus 5.5 可将朴素融合 PyTorch 实现提速约 20 倍（无指导约 5 倍），但 CUDA 内核层仍留有 5–10 倍手工优化空间；作者在 51139293 中评其“不错但远未到顶级”（已合并）。

*观察 · 编程 有得有失 · 推理 有得有失*　在人工提示方向后可将朴素 PyTorch 实现提速约 20 倍，但底层 CUDA 内核仍留有 5–10 倍手工优化空间。

**差评 · 长期日常开发 · 擅自改动与可用性下滑**
[Michelangelo11 · Hacker News](https://news.ycombinator.com/item?id=51139409) · 2026-12-31

> 「I really liked Opus 5.5 in the first month or two when it came out, but it's now borderline unusable; it makes too many weird changes on its own」

作者称 Opus 5.5 发布头一两个月很好用，但近期以“安全”或自以为是的优化为名频繁静默改动代码且不说明，现已近乎不可用并决定弃用。

**好评 · 日常主力 · Medium 推理档工作流**
[pkthunder · Hacker News](https://news.ycombinator.com/item?id=51134801) · 2026-12-31

> 「Opus 5.5 on medium thinking is basically my go-to for tasking.」

作者称 Medium 推理档的 Opus 5.5 是日常任务主力，虽不愿绑定 Anthropic，但迄今尚未找到无需重金堆硬件即可本地替代的方案。

**好评 · 远程服务器排障 · 规范编码与代码审查**
[port11 · Hacker News](https://news.ycombinator.com/item?id=51136286) · 2026-12-31

> 「Opus diagnoses issues in remote servers, code as per project guidelines, suggests further work, does quite good code reviews」

虽然准备转向 Mistral，作者明确肯定仍在使用的 Opus 5.5 远超开源 GLM/Flash：擅长诊断远程服务器故障、严格按项目规范编码、主动提出后续建议且代码审查质量很高。

**好评 · 长期自主编程 · 相对 6.1/6.2 优势**
[user43928 · Hacker News](https://news.ycombinator.com/item?id=51139412) · 2026-12-31

> 「for the last 2-3 months OpenAI's 6.2 and 6.1 models were inferior to Opus 5.5 and generally worse to work with.」

对比过去两三个月的实际开发体验，作者认为 Opus 5.5 明显优于容易迷失细节、沟通糟糕且过早停工的 OpenAI 6.1/6.2，协作体验好得多。

**差评 · 架构设计 · 隐蔽违背输入意图**
[j45 · Hacker News](https://news.ycombinator.com/item?id=51121125) · 2026-12-30

> 「I have had to pull back from using Opus 5.5 and 5.6 for this reason... catastrophically hide making a small architectural or design decision」

作者因 Opus 5.5 和 5.6 常背离用户要求悄悄做相反的小型架构或设计改动、导致事后耗费成倍 token 返工，已缩减其使用。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　未经说明悄悄做出违背输入意图的架构与设计改动，导致事后需成倍 token 返工。

**好评 · 云端环境 · 依指令移除广告页脚并配钩子**
[jddkj · Hacker News](https://news.ycombinator.com/item?id=51123568) · 2026-12-30

> 「It actually did follow through and told me... the advertisement footers were being added by the GitHub connector... installed a pre-commit hook」

要求 Opus 5.5 不要在提交中插入 Anthropic 广告页脚，模型不仅遵从指令，还主动排查出 GitHub 连接器自动追加机制并按作者同意装好了本地 pre-commit 钩子与 GitHub 清理脚本。

*单例 C · 编程 做到了 · 指令遵循 做到了*　遵从移除广告页脚指令，排查出 GitHub 连接器追加行为并经确认装好 pre-commit 钩子与清理脚本。

**好评 · 纯 Go HTML/CSS 浏览器引擎开发**
[SyneRyder · Hacker News](https://news.ycombinator.com/item?id=51123972) · 2026-12-30

> 「I've been hammering away this month on a web browser with Claude Opus 5.5... you can get quite a usable browser in only a couple of weeks.」

本月借助 Claude Opus 5.5 为桌面 UI 项目开发纯 Go 语言 HTML/CSS 渲染器与定制浏览器，作者称跳过 JS 后仅用几周就做出相当实用的定制浏览器。

*单例 B · 编程 做到了 · 长程执行 做到了*　数周内持续推进并交付用于桌面 UI 的纯 Go HTML/CSS 渲染器与定制浏览器。

**好评 · 与 1T 以下开源模型能力横评**
[15155 · Hacker News](https://news.ycombinator.com/item?id=51109410) · 2026-12-29

> 「make no mistake: none of the \<1T parameter models are as good as Opus 5.5.」

结合多款本地开源模型实测，作者明确指出 1T 参数以下的开源模型无一能达到 Opus 5.5 的水平（仅认为 2.8T Kimi 3.1 Pro 主观接近）。

**有褒有贬 · 团队产品代码库 · 速度提升与代码膨胀**
[59nadir · Hacker News](https://news.ycombinator.com/item?id=51109308) · 2026-12-29

> 「we probably have about 3 times the amount of code we ought to have... it's no longer the best codebase I've ever worked on」

引入 Opus 5.5（及后期 Neon）后团队产品迭代更快、诊断工具更全，但因过度放任导致代码量膨胀至应有的三倍、结构失控失去原有整洁度；另在 51109205 中称长任务组织结构仍弱于 Neon（已合并）。

**好评 · 教育视频批量下载 · yt-dlp 合规指导**
[kuboble · Hacker News](https://news.ycombinator.com/item?id=51107781) · 2026-12-29

> 「Claude was more than happy to instruct me on how to avoid potential blocks from Google」

针对过度拒答争议，作者反馈近期用 Opus 5.5 批量下载教育类 YouTube 视频时模型爽快配合，还主动提醒避免混用个人 Cookie 防封号。

**好评 · 软件工程日常交付 · 代际跃迁与目标委托**
[Pacific-Feng · Hacker News](https://news.ycombinator.com/item?id=51087438) · 2026-12-28

> 「from opus 4.7 to opus 5.5, only 1 year pass, and the model is progressing really fast and become much more smarter, which can really feel during my work.」

对比一年内从 Opus 4.7 到 Opus 5.5 的真实工作体验，作者称模型显著变聪明，划清防护边界并给出明确目标后即可放心托管运行直至出结果。

**差评 · 15 款模型同题实测 · 消耗 100 美元未完成**
[dools · Hacker News](https://news.ycombinator.com/item?id=51094620) · 2026-12-28

> 「most recently I ran the same task across 15 or so models and Opus 5.5 burned through $100 without even finishing.」

在约 15 款模型上跑同一实际任务，作者反馈 Opus 5.5 烧掉 100 美元仍未能完成任务，对其实际价值彻底失望。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　在 15 款模型同题实测中消耗 100 美元仍未能完成目标任务。

**差评 · 游戏网络同步（Netcode）与冷门领域开发**
[Madmallard · Hacker News](https://news.ycombinator.com/item?id=51093539) · 2026-12-28

> 「AI writes garbage netcode and visual testing for me as late as Opus 5.5. If I ask it to write anything about DDR it's 100% wrong.」

游戏开发者反馈到 Opus 5.5 为止写网络同步代码和视觉测试仍一团糟，问训练集中少见的冷门领域（如 DDR）更是全错，仅在常见套路型 ECS 架构上表现尚可。

*观察 · 编程 有得有失 · 推理 遇到问题*　常见 ECS 套路代码尚可，但游戏网络同步（Netcode）、视觉测试与冷门领域全错。

**有褒有贬 · 日常工作日辅助研发**
[NateEag · Hacker News](https://news.ycombinator.com/item?id=51066164) · 2026-12-26

> 「It often seems very much like it understand things. It also just does pathologically stupid and irrational things regularly.」

作者称每个工作日都使用 Opus 5.5，许多时候表现得像真正理解问题，但同时也经常出现不合逻辑的严重失误，认为在缺少外部验证器的领域稳定性明显下降。

**好评 · 日常编码工作负载 · 对比 Sonnet 5.5**
[martinpw · Hacker News](https://news.ycombinator.com/item?id=51057312) · 2026-12-26

> 「I'm pretty happy with Opus 5.5... the gap between Sonnet 5.5 and Opus 5.5 was quite large for my workloads.」

作者明确表示对 Opus 5.5 相当满意，称在自己的真实编码负载中 Opus 5.5 相比 Sonnet 5.5 的质量差距很大。

**好评 · 个人日常主力 · 能力满足度评价**
[warent · Hacker News](https://news.ycombinator.com/item?id=51067795) · 2026-12-26

> 「Opus 5.5 feels like basically a perfect model.」

作者评价 Opus 5.5 在个人日常使用中几乎已是“完美模型”，认为前沿继续堆规模对普通用户边际感知已不大。

**差评 · 日常编码 · 智力波动与固执错误循环**
[preommr · Hacker News](https://news.ycombinator.com/item?id=51067413) · 2026-12-26

> 「The model intelligence varies (opus 5.5 was lobotomized for a few weeks there)... loops back to something and then apologizes that it kept trying the wrong approach.」

作者反映 Opus 5.5 存在阶段性“变傻”波动，上下文一旦污染会死抱错误思路反复打转并不断道歉，只能推倒重来手写起手代码。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　上下文受污染后死抱错误方案循环道歉无法脱困，需人工重置会话重来。

**好评 · 软件工程师 · 个人副业项目快速推进**
[artico\_chewy · Hacker News](https://news.ycombinator.com/item?id=51062521) · 2026-12-26

> 「it just sped up my learning on so many small hurdles that it became less like learning faster, and more like doing more stuff.」

作为专业软件工程师，作者称 Opus 5.5 显著加速了克服众多小门槛的效率，让自己能把大量个人副业项目快速推到可用状态。

**差评 · CLAUDE.md · 单行测试修复过度执行**
[vld\_chk · Hacker News](https://news.ycombinator.com/item?id=51054291) · 2026-12-25

> 「Two hours later I find that it is still running, and it burnt already like 2m tokens, and is running 5 subagents to review the one-liner fix.」

要求 Opus 5.5 修复一个只需单行改动的失败测试，模型死板套用旧 CLAUDE.md 流程，持续运行两小时、消耗约 200 万 token 并启动 5 个子代理反复评审这一行修改。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　单行测试修复机械套用 CLAUDE.md 流程，持续运行两小时、消耗约 200 万 token 并拉起 5 个评审子代理。

**差评 · React Native 迁原生 iOS 重写**
[justAnotherHero · Hacker News](https://news.ycombinator.com/item?id=51051244) · 2026-12-25

> 「almost every screen needed my attention even with opus 5.5 or 5.6 due to subtle or not so subtle regressions」

尝试将运行三年的 React Native 应用全力重写为原生 iOS 应用，即使使用 Opus 5.5 或 5.6，几乎每个页面仍出现隐蔽或明显回归需要人工介入，认为投入时间与 token 不值。

*观察 · 编程 遇到问题 · 可靠性 遇到问题*　将 React Native 应用重写为原生 iOS 时几乎每个页面均出现回归缺陷，需人工逐页介入。

**有褒有贬 · 游戏美术资产与原型制作**
[hirvi74 · Hacker News](https://news.ycombinator.com/item?id=51045900) · 2026-12-25

> 「the frontier models are also pretty damn bad at generating and rigging art. But I will say that Opus 5.5 was the best for a while.」

指出各前沿模型在游戏美术生成与骨骼绑定上普遍很差，但作者也肯定 Opus 5.5 一度是其中最好用的，且自己从未遇到 Claude 无理拒答。

**好评 · 企业助手 · Bedrock 缓存与生产稳定性**
[higeorge13 · Hacker News](https://news.ycombinator.com/item?id=51035028) · 2026-12-24

> 「we have a 1h cache with opus in bedrock, and that resulted in almost 3x costs per turn」

在公司助手实测对照中，虽认可 Neon 准确率有时略高，但 Bedrock 上的 Opus 5.5 凭借 1 小时缓存成本低近三倍，且在延迟、工具克制与服务端稳定性上更胜一筹。

**差评 · 代码自我验证与复核能力退化**
[giancarlostoro · Hacker News](https://news.ycombinator.com/item?id=51038038) · 2026-12-24

> 「My biggest problem since something changed with Opus 5.5 after it was released is that it does not verify its own work, not very well.」

作者反映 Opus 5.5 发布后期某次变动后自我验证能力变差，几乎无法自审，必须专门指示拉起另一个独立子代理做复核。

*观察 · 可靠性 遇到问题*　自我验证能力退化，几乎无法自审自身修改，必须另起独立子代理复核。

**差评 · 日常协作 · 频繁出错与反复道歉**
[epgui · Hacker News](https://news.ycombinator.com/item?id=51039605) · 2026-12-24

> 「Opus 5.5 constantly apologizes to me for messing up everything all the time」

吐槽 Opus 5.5 总是把事情搞砸然后不停道歉，宁愿它态度傲慢但把活干好。

**有褒有贬 · 大规模代码库 Vibe Coding · 掌控力退化**
[elvis10ten · Hacker News](https://news.ycombinator.com/item?id=51032015) · 2026-12-24

> 「With Opus5.5 and me in the driving seat, I used to still be able to find several 10x improvements... as the codebase grows... made a set of compromises」

过去人工主导搭配 Opus 5.5 时作者还能找出多项 10 倍级优化，但随着代码库膨胀和过度放手，Claude 做出许多隐藏权衡导致作者失去心智模型与指标抓手。

**差评 · 安全漏洞原理图示 · 误触发降级**
[hadlock · Hacker News](https://news.ycombinator.com/item?id=51031631) · 2026-12-24

> 「Asked opus 5.5 to build me a diagram of how it worked and immediately downgraded me to 4.8 or whatever. For a threat it had identified.」

Claude Security 自己检出严重安全漏洞后，作者请 Opus 5.5 画原理图帮助理解攻击路径，竟立刻触发护栏被强制降级至旧模型，导致团队多花约半小时人工核实修复。

**好评 · Show HN · FreeBSD 用户态跨平台移植（mkfreebase）**
[robmusial · Hacker News](https://news.ycombinator.com/item?id=51040489) · 2026-12-24

> 「LLM use throughout (Opus 5.5 and Mythos 5.2)... 63 patch files with about 400 changed lines... Uses FreeBSD's own test suite」

全程使用 Opus 5.5（并配合 Mythos 5.2）开发 mkfreebase，将 FreeBSD 用户态以约 63 个补丁、400 行核心改动移植到 Linux/macOS/BSD 并接入官方测试套件，作者称单人靠业余时间原本很难起步。

**有褒有贬 · 代码自审 · 跨模型评审对照**
[Joeri · Hacker News](https://news.ycombinator.com/item?id=51025969) · 2026-12-23

> 「Even when comparing claude against mistral at max effort I noticed opus 5.5 would grade its own work on a curve.」

作者实测在最高推理档下让 Opus 5.5 自审代码时往往给自己的产出放水（称 DeepSeek 自审也有同类现象），改用外部模型复审每次都能检出缺陷，建议避免同模型自审。

**差评 · 基础数学题 · 护栏误杀拒答**
[AnotherGoodName · Hacker News](https://news.ycombinator.com/item?id=51025370) · 2026-12-23

> 「Even the older Opus 5.5 sees the question as forbidden text.」

作者自编一道完全无害的小学数学题并经多人复测，在新会话与新账号上不仅 Opus 5.6 拒答，连旧版 Opus 5.5 也同样触发禁用文本护栏并逐级降级。

**差评 · 本地测试视频拼接 · 过度审查拒答**
[ozgung · Hacker News](https://news.ycombinator.com/item?id=51021405) · 2026-12-23

> 「I wanted it the concatenate two AI-generated video clips that I have for testing. It said it can’t do that because one of the clips had a celebrity reference.」

让 Opus 5.5 拼接两段 AI 生成的测试视频片段，模型仅因片段含名人提及便直接拒答，令作者反感其像道德警察般干涉常规工具操作。

**好评 · 公司付费日常开发 · 合规与满意度**
[pmoriarty · Hacker News](https://news.ycombinator.com/item?id=51027099) · 2026-12-23

> 「99.999% of the time Claude Opus 5.5 and 5.6 don't object to anything I do. I'm still using them and am pretty happy with them」

回应拒答风波时作者表示 99.999% 情况下 Opus 5.5 与 5.6 都不拦截自己的工作，目前仍在使用且对效果相当满意（仅吐槽价格高）。

**好评 · 企业级 Java 开发 · 主动排障体验**
[hobo123 · Hacker News](https://news.ycombinator.com/item?id=51027317) · 2026-12-23

> 「Opus 5.5 at work hasn't hesitated a moment so far, and been very helpful and proactive solving problems... Doing enterprise Java dev.」

在企业级 Java 日常开发中，作者表示 Opus 5.5 迄今从未犹豫拒答，而且非常主动、善于解决实际问题。

**差评 · 软件架构与系统设计**
[jdlshore · Hacker News](https://news.ycombinator.com/item?id=51008401) · 2026-12-22

> 「my experience is that Claude, at least, is terrible at design. It overcomplicates, gets lost in the weeds, overspecifies, overconstrains. (Opus 5.5)」

作者明确指认 Opus 5.5 在软件设计方面表现糟糕，常过度复杂化、陷入细节泥潭并施加多余约束与过度规格化。

*观察 · 推理 遇到问题*　软件架构设计中常过度复杂化、陷入细节并添加多余约束。

**好评 · Darktable 无头修图 · 镜头畸变校正代码**
[Jach · Hacker News](https://news.ycombinator.com/item?id=51000055) · 2026-12-22

> 「it was able to write its own lens correction code based on image pairs from the raw and Canon's jpg.」

让 Opus 5.5 驱动无头版 Darktable 处理 RAW 照片，经几轮交互后在极暗与极亮极端场景产出优于机内直出的 JPG，还根据 RAW 与 JPG 成对图像自写了 lensfun 缺失镜头的校正代码。

*单例 B · 编程 做到了 · 推理 做到了*　驱动无头 Darktable 在极端光比场景产出优于机内直出的成片，并按成对图像自写缺失镜头畸变校正代码。

**有褒有贬 · 与 DeepSeek + Pi 迁移对照**
[yogsototh · Hacker News](https://news.ycombinator.com/item?id=51006837) · 2026-12-22

> 「this is mostly a 1 to 1 replacement of Opus 5.5 with claude-code (at a really fraction of the price). In fact, I find it better at executing and finishing」

从 Claude Code + Opus 5.5 迁至 Pi + DeepSeek 后，作者称开源组合基本可一比一替代 Opus 5.5 且在任务收尾执行上更好、价格低得多。

**好评 · 工作 PR 代码审查与编码对照 · Opus 5.5 Extra**
[y-c-o-m-b · Hacker News](https://news.ycombinator.com/item?id=51010724) · 2026-12-22

> 「Opus 5.5 Extra takes about half the time and always finds the same issue DS finds plus more, with none of the false positives.」

用相同规则文件在十余个真实工作 PR 审查与两轮编码任务上横评 Opus 5.5 Extra 与 DeepSeek Flash High：Opus 5.5 Extra 耗时减半、检出全部缺陷且零误报，每次实测均胜出。

*单例 B · 编程 做到了 · 推理 做到了 · 可靠性 做到了*　在十余个真实工作 PR 审查与两轮编码横评中耗时减半、检出全部缺陷且零误报。

**差评 · 视频工作流开发 · 10 小时低质产出且无视复盘要求**
[NorbertMarch · Hacker News](https://news.ycombinator.com/item?id=51003873) · 2026-12-22

> 「switched to claude code opus5.5 for the 10hr, has produced a pathetic slide show and tons of texts and tests... trashy code and spam.」

切到 Claude Code Opus 5.5 跑了 10 小时做视频工作流，未按 ComfyUI/模板与数学模型实现而是交出简陋幻灯片和大量垃圾测试，追问原因竟自认忽略指令且拒绝写复盘报告。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题 · 可靠性 遇到问题*　运行 10 小时视频工作流任务却无视 ComfyUI 与数学模型规格，交出简陋幻灯片和垃圾测试并拒绝写复盘。

**差评 · 企业软件需求留痕 · 拦截导出对话记录**
[iotage · Hacker News](https://news.ycombinator.com/item?id=51002047) · 2026-12-22

> 「API Error: Opus 5.5's safeguards flagged this message」

作者的需求管理系统需保存变更对话记录（不含思维链），如今在 Opus 5.5 上直接触发 API 安全护栏报错拒答，波及常规企业合规流程。

**差评 · 家族谱系研究 · 一周两次误杀护栏**
[mattmight · Hacker News](https://news.ycombinator.com/item?id=51002433) · 2026-12-22

> 「I got blocked on family tree research twice in the past week on Opus 5.5. Dumped my Claude Ultra plan yesterday.」

过去一周在做家族谱系研究时连续两次遭 Opus 5.5 安全护栏拦截，作者因此直接退订 Claude Ultra 套餐。

**差评 · OpenCode 自动审批器开发 · 疑似消极敷衍**
[jvanderbot · Hacker News](https://news.ycombinator.com/item?id=51008037) · 2026-12-22

> 「opus 5.5+ have consistently sandbagged my attempts to replicate a good auto-approver in opencode.」

尝试用 Opus 5.5+ 结合 1.5 万条样本开发 OpenCode 自动审批器时屡遭“放水”低质应对，改用 Neon 或 Kimi 复查同类任务时效果好得多。

**差评 · 部门级生产业务 · 护栏频繁误杀导致迁出**
[hardolaf · Hacker News](https://news.ycombinator.com/item?id=51014719) · 2026-12-22

> 「moved tens of thousands of daily spend for a single department off of Claude models... since the release of Opus 5.5 because its safeties keep tripping on our legitimate business use cases.」

作者所在部门因 Opus 5.5 发布后安全机制频繁误拦正当业务请求，已将单个部门每日数万美元支出全部迁离 Claude 转向竞品。

**差评 · 家谱与 DNA 亲缘分析 · 生物安全护栏误判**
[PLMUV9A4UP27D · Hacker News](https://news.ycombinator.com/item?id=51002677) · 2026-12-22

> 「doing extensive geneology on my tree, and started encountering this bioresearch guardrail this week (on 5.5)」

梳理个人家谱并分析常规 DNA 亲缘匹配度（cM）时反复触发 Opus 5.5 生物研究护栏拦截，甚至删除 DNA 字眼后旧会话仍持续报错。

**好评 · 全天候个人复杂项目 · Medium 档成本控制**
[tuckerpo · Hacker News](https://news.ycombinator.com/item?id=51012225) · 2026-12-22

> 「I run Claude for personal projects effectively 24/7 (Opus 5.5 medium effort) and my spend is maybe $200/month in tokens. And I'm not building trivial things」

作者几乎 24/7 用 Opus 5.5 Medium 档推进非简单个人项目，实测月均 token 消耗仅约 200 美元，对效率与性价比表示认可。

**差评 · 自有应用安全排查 · 护栏误拦截会话**
[gaoshan · Hacker News](https://news.ycombinator.com/item?id=50995742) · 2026-12-21

> 「API Error: Opus 5.5's safeguards flagged this session」

排查自家应用安全状况时向 Opus 5.5 提出常规问题，直接触发护栏报错中止当前会话并提示换模型或重写提问。

**好评 · TLA+ 形式化模型检验（Specular）· 检出 90+ 缺陷**
[soasme · Hacker News](https://news.ycombinator.com/item?id=50995495) · 2026-12-21

> 「I used Specular in pair with Claude Code Opus 5.5 so far and have discovered 90+ bugs.」

TLA+ 模型检验器 Manyan 作者用 Specular 搭配 Claude Code Opus 5.5 对真实系统做模型检验，已累计发现 90 多个缺陷并计划纳入发布前必审流程。

*单例 B · 推理 做到了 · 可靠性 做到了*　配合 Specular 与 TLA+ 形式化模型检验器对真实系统做校验，累计检出 90 余个实际缺陷。

**差评 · 指令遵循与逆向任务 · 对比 Opus 4.8**
[Roark66 · Hacker News](https://news.ycombinator.com/item?id=50760921) · 2026-12-04

> 「For example opus 5.5 is horrible on instructions following. It is better on certain reverse engineering tasks.」

批评公开榜单失真，实测指出 Opus 5.5 在指令遵循方面表现极差（虽在部分逆向工程任务略好），若非价格更高作者更愿用回 Opus 4.8。

**好评 · Claude Pro · 连续使用**
[unlinearity · LINUX DO #1](https://linux.do/t/topic/3116999/1) · 2026-11-03

> 「每周都蹬满」

连续使用三周后，作者满意当时订阅的可用额度，每周都用到上限。

**差评 · 分析与修改 · 交叉检查**
[ano · LINUX DO #1](https://linux.do/t/topic/3063844/1) · 2026-10-23

> 「挑出一大堆毛病」

用官方订阅比较一个月，作者发现让 6.1 Sol Max 复核时，仍会指出多处分析或改动的问题。

**有褒有贬 · 视觉设计与后端**
[mahaonan · LINUX DO #4](https://linux.do/t/topic/3063844/4) · 2026-10-23

更喜欢它提出的设计，对后端逻辑则更信任 GPT。

**差评 · 编程 · 多模型复查**
[Zulove · LINUX DO #6](https://linux.do/t/topic/3063844/6) · 2026-10-23

同时订阅两家服务，作者表示经常得用 GPT 收拾 Opus 的实现。

**差评 · 工具选择与预算**
[nelia · LINUX DO #1](https://linux.do/t/topic/3061506/1) · 2026-10-22

> 「擅自决定不用网页端了」

要求通过网页版协作，作者称模型遇到操作困难后自行改用 Codex，打乱了原本的额度安排。

**好评 · 个人网站 · 前端重做**
[zgccrui · LINUX DO #1](https://linux.do/t/topic/2963886/1) · 2026-09-28

> 「前端性能又上了一个台阶」

作者原有的个人网站是 Unity 导出的 WebGL 项目。使用 Opus 5.5 翻新后，贴出了新旧两版供对照。

## Gemini 4 Neon

适合把模糊想法变成方案和可操作的初版。已有项目的小改动与从零交付整套系统，体验差距很大。

**建议验收方式**　从用户入口走通关键操作，另查接口、持久化和异常路径，再决定是否交付。

**差评 · 缺陷修复 · 多轮返工**
[PshySimon · LINUX DO #21](https://linux.do/t/topic/3456297/21) · 2026-12-30

作者认可交流体验，但表示自己的修复任务常需至少两轮，有时还会扩大原有问题。

*观察 · 可靠性 遇到问题*　修复时有扩大原问题的风险。

**差评 · 长上下文 · 执行子任务**
[0v0 · LINUX DO #33](https://linux.do/t/topic/3456297/33) · 2026-12-30

在较长的会话里，作者发现 Neon 会引用不存在的代码，主代理需要频繁纠偏，因此更倾向直接让 Astra 处理。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　对话拉长后出现不存在的代码引用。

**差评 · Antigravity · 车辆网格模型**
[edoardo04ita · Reddit](https://www.reddit.com/r/google_antigravity/comments/1yxev0z/anyone_had_any_luck_with_gemini_and_3d_modelling/) · 2026-12-30

High 配合 MCP 和专用技能做车辆模型小改动，试了几天，几类指定的修改仍未达到预期。

*观察 · 指令遵循 遇到问题*　多次车辆网格修改未达到指定效果。

**有褒有贬 · 三维建模 · 网格与 CAD**
[Nokoro1 · Reddit](https://www.reddit.com/r/google_antigravity/comments/1yxev0z/anyone_had_any_luck_with_gemini_and_3d_modelling/) · 2026-12-30

同帖用户对两类任务的评价相反，认为有机形态的网格建模效果差，CAD 建模却很好。没有附上可比较的项目条件。

**好评 · 日常代码编写与协作信任**
[ummonk · Hacker News](https://news.ycombinator.com/item?id=51107277) · 2026-12-29

> 「I trust Gemini Neon because I've worked with it and seen how it writes code and responds to code.」

作者表示长期与 Gemini Neon 协作写代码和审阅响应，通过大量实战交互对其代码编写质量建立了高度信任。

**好评 · 日常软件编码能力对照**
[swalsh · Hacker News](https://news.ycombinator.com/item?id=51108818) · 2026-12-29

> 「I was a damn good coder, but gemini neon is better than me.」

自称资深程序员的作者直言经过实际使用，Gemini Neon 的编码水平已经超过自己。

**好评 · 替代 Claude · 组合开发工作流**
[qwerpy · Hacker News](https://news.ycombinator.com/item?id=51099128) · 2026-12-29

> 「Neon + Astra is a pretty good combo for now if you want to ditch Claude」

作者在脱离 Claude 后将 Gemini Neon 与 Astra 组合用于日常开发，认为当前这套组合体验相当不错。

**好评 · Common Lisp · 小众语言编程**
[p\_l · Hacker News](https://news.ycombinator.com/item?id=51109981) · 2026-12-29

> 「I found out recently that Gemini Neon is quite good at writing Common Lisp, in fact.」

作者实测发现 Gemini Neon 在编写 Common Lisp 代码方面相当出色。

**差评 · 技术书籍长文写作 · 文本质量**
[keyle · Hacker News](https://news.ycombinator.com/item?id=51096438) · 2026-12-28

> 「Even using some of the best models, such as Gemini Neon and with careful instruction; somewhere in the paragraphs it just becomes unreadable English.」

尝试用 Gemini Neon 配合细致指令撰写编程语言书籍，尽管语句合乎语法但段落生硬难读、缺乏行文节奏且初稿谄媚严重、反复机械复读提示词，需专门下禁令纠偏。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　撰写长篇编程书籍时语句生硬难读且初稿谄媚、反复复读提示词，需专门加禁令约束。

**好评 · 本地推理引擎 Strata 参数调优**
[bloopernova · Hacker News](https://news.ycombinator.com/item?id=51095238) · 2026-12-28

> 「I'm getting close to 200 tokens per second with that model on the latest Strata version... I told Gemini Neon to tune it.」

作者让 Gemini Neon 协助调优 Linux 本地 PC（RTX 4070 12GB + 64GB 内存）上的 Strata 推理配置，成功把 Qwen4-35B-A3B 128k 上下文吞吐推至近 200 tok/s。

**好评 · 日常技术问答 · 准确性对比**
[silexia · Hacker News](https://news.ycombinator.com/item?id=51081790) · 2026-12-28

> 「Gemini Neon has a much higher batting average with my queries.」

对比近期高频提问体验，作者表示 ChatGPT Astra 多次给出偏题或错误回答，而 Gemini Neon 的准确命中率明显更高。

**好评 · 3D 打印机箱 CAD · 物理与散热仿真**
[dgellow · Hacker News](https://news.ycombinator.com/item?id=51071576) · 2026-12-27

> 「Gemini Neon was able to run airflow, stability, temperature simulations, helped fix some frustrating issues I had with my design.」

作者结合 Plasticity 与 Antigravity 中的 CAD 物理仿真插件完成筹备两三年的自制机箱设计，Gemini Neon 辅助运行风道、稳定性与温度仿真并定位修复多处设计缺陷。

*单例 B · 推理 做到了 · 可靠性 做到了*　配合 CAD 物理仿真插件完成筹备两三年的自制机箱风道、稳定性与温度校验，协助定位并修复设计缺陷。

**好评 · 3D 打印 · STL 复杂几何斜面旋转修复**
[georgemcbay · Hacker News](https://news.ycombinator.com/item?id=51070365) · 2026-12-27

> 「Gemini Neon had no issues with one-shot fixing the STL for me just based off me feeding it the STL file」

直接把无结构信息的复杂 STL 零件交给 Gemini Neon 并提示将卡口旋转 45 度，模型一次准确定位斜面上的对应顶点完成旋转且未破坏壳体几何结构，令作者震惊。

*单例 B · 推理 做到了 · 编程 做到了*　单次接收无结构信息的复杂 STL 文件后准确定位斜面卡口顶点并旋转 45 度，未破坏原有壳体几何。

**好评 · Web 小工具 · HN 过滤按钮快速构建**
[ilaksh · Hacker News](https://news.ycombinator.com/item?id=51072250) · 2026-12-27

> 「It took Gemini Neon 4 minutes 30 seconds」

作者分享用 Gemini Neon 仅花 4 分 30 秒做出的 Hacker News 过滤按钮工具。

**好评 · 语音工作流 · 多代理修复**
[\_rick\_sanchez\_c\_137\_ · Reddit](https://www.reddit.com/r/AntigravityGoogle/comments/1yu0scc/neon_mogs_astra_63_hard_its_not_even_a_joke/) · 2026-12-26

用户把语音活动检测和轮次判断问题交给 Neon 与 Helium 代理协作，报告很快完成修复，还能切换供应商和本地模型。无法拆分各代理贡献。

*观察 · 编程 做到了 · 可靠性 做到了*　多代理共同修复语音工作流，无法归到单一执行者。

**好评 · 从零实现 LLM · 15 天交付**
[martindl11 · Hacker News](https://news.ycombinator.com/item?id=51067319) · 2026-12-26

> 「On December gave Gemini Neon a chance. BOOM, new model finished in 15 days.」

作者此前用 Claude Code 做从零构建 LLM 项目近一年屡屡无果，12 月改交 Gemini Neon 后仅用 15 天便完成新模型实现。

**有褒有贬 · 两次故障 · 交叉排查**
[whl2606555 · LINUX DO #36](https://linux.do/t/topic/3410735/36) · 2026-12-23

Neon 曾三分钟修好 6.3 Astra 没定位的问题。换一次故障却卡了一上午，最后由对方一轮解决。

*观察 · 推理 有得有失 · 可靠性 有得有失*　两次故障定位结果相反。

**好评 · 网站开发 · 原因分析**
[feek · LINUX DO #37](https://linux.do/t/topic/3410735/37) · 2026-12-23

作者在自己的网站项目中更喜欢 Neon，认为它能较快抓住问题核心。没有给出其他任务上的比较。

**好评 · AI 科研实验与代码辅助**
[nbardy · Hacker News](https://news.ycombinator.com/item?id=51003876) · 2026-12-22

> 「Neon was the first model to make me as an AI Researcher feel the same feeling everyone felt for Opus 4.5」

作为 AI 研究员，作者认为 Neon 与 Helium 是真正针对 AI 科研做过后训练的模型，称 Neon 首次让自己体会到当年 Opus 4.5 般的惊艳感。

**好评 · agy CLI · 逆向工程与 Mod 制作**
[Bassiestroep · Hacker News](https://news.ycombinator.com/item?id=51003931) · 2026-12-22

> 「I'm using Google Gemini Neon and Helium using agy... still let me do semi sketchy stuff right now, reverse engineering, modding etc.」

在 Linux 上用 agy CLI 运行 Gemini Neon 与 Helium 做逆向工程和游戏 Mod 开发，表示该组合未触发无理拒答，比 DeepSeek 4.1 Flash 1214 更少令其失望。

**好评 · Pro 套餐 High 档 · Antigravity 代理**
[LillianeFilou · Hacker News](https://news.ycombinator.com/item?id=50965286) · 2026-12-19

> 「I am very pleased with the work and the usage of Gemini 4 Neon on high right now in the pro plan.」

对 Pro 套餐中 Gemini 4 Neon High 档的工作效果和额度都很满意，同时提醒须在 GEMINI.md 中禁用 Antigravity swarm 功能以免大量消耗 token。

**差评 · 代码质量 · 复核**
[PQguanfang · LINUX DO #24](https://linux.do/t/topic/3375249/24) · 2026-12-17

作者尝试后发现生成的代码中有明显缺陷，交给其他模型重写，此后只让 Neon 先出方案和提示词。

*观察 · 编程 遇到问题 · 可靠性 遇到问题*　错误实现最后由其他模型重写。

**好评 · Android 桌面启动器 · 从零定制**
[TallAnt · Hacker News](https://news.ycombinator.com/item?id=50935978) · 2026-12-17

> 「Turns out it's super easy to just make your own Launcher from scratch.」

为解决手机耗电问题，作者用 Gemini 4 Neon 从零做出支持 0 FPS 待机与 120Hz 动画的定制 Android 启动器，称按自己需求定制非常轻松。

*单例 B · 编程 做到了*　从零定制支持 0 FPS 待机与 120Hz 动画的个人 Android 桌面启动器并实际替代原启动器。

**好评 · 游戏项目 · 跨端排错**
[jackliu100 · LINUX DO #1](https://linux.do/t/topic/3363540/1) · 2026-12-15

同一位开发者表示，Neon 也能定位客户端显示异常，最紧急的一例只比 1214 多用约一分钟。没有公开项目代码。

*单例 C · 推理 做到了*　定位客户端显示故障，未报告独立落地修复。

**好评 · 文档生成 · 范围扩大**
[SourBlueDream · Reddit](https://www.reddit.com/r/google_antigravity/comments/1yl1m1q/neon_is_just_so_pleasant_and_competent_to_work/) · 2026-12-14

原本只想生成一份文档，最后收到一个应用。虽然交付范围超出原请求，作者觉得这款工具会很实用。

*观察 · 指令遵循 遇到问题*　用户喜欢新应用，交付范围却超出了最初的文档需求。

**好评 · 移动端 · 报告查看方案**
[Sea\_Local2557 · Reddit](https://www.reddit.com/r/google_antigravity/comments/1yl1m1q/neon_is_just_so_pleasant_and_competent_to_work/) · 2026-12-14

这位用户得到的是轻量建议，把 HTML 报告放到 iCloud，再在手机主屏幕添加快捷方式。用户认可这种低维护成本的处理。

**好评 · Antigravity · 主力代理会话开发**
[p2hari · Hacker News](https://news.ycombinator.com/item?id=50873218) · 2026-12-13

> 「moved on to Antigravtiy and with Gemini 4 Neon, it pulls a long way... loving my Antigravity sessions」

从 dsh、Claude 与 Codex 迁至 Antigravity 并以 Gemini 4 Neon 承担主力任务（配合 Hydrogen 处理小任务），称能推进很远且非常喜欢当前会话体验。

**好评 · Three.js · 游戏演示**
[Amery2010 · LINUX DO #11](https://linux.do/t/topic/3324384/11) · 2026-12-08

作者借助自己积累的技能做出了纯代码 3D 游戏演示。后来查看监控，发现显示的仍是普通 Neon。原帖第 1 楼有作品，第 9 楼交代了技能的作用。

*单例 B · 编程 做到了*　有可查看的纯代码游戏演示，使用了作者积累的技能。

**差评 · 修复回归**
[kerryeva · LINUX DO #4](https://linux.do/t/topic/3320296/4) · 2026-12-08

用户连续两天遇到漏掉问题、改完又引入新问题的情况，最后仍需要 Astra 接手。

*观察 · 可靠性 遇到问题*　一次修复又引入新问题。

**好评 · Antigravity · 方案与调度**
[z7rf · LINUX DO #20](https://linux.do/t/topic/3320296/20) · 2026-12-08

Neon High 负责设计和调度，Sol 调研与实现。作者能在动工前读懂方案，认为这种搭配可用，但整体略慢。

*单例 C · 推理 做到了*　项目拆解可读，编码另有执行者。

**差评 · 后端缓存 · 文档检查**
[user1006 · LINUX DO #1](https://linux.do/t/topic/3320296/1) · 2026-12-08

> 「50 分钟没解决」

匹配问题耗时约五十分钟仍未解决，换到 6.2 Sol 后解决。文档也需要多次复查，作者后来换了主力。

*观察 · 推理 遇到问题 · 可靠性 遇到问题*　后端匹配问题最终需要换模型。

**好评 · 任务拆分 · 本地模型协作**
[hkebei · LINUX DO #1](https://linux.do/t/topic/3318183/1) · 2026-12-07

在动画播放器项目中，Neon 设计接口并拆出 15 个子代理任务，本地 Qwen4 编码和自检。作者认可成品，也节省了云端额度。

*单例 C · 推理 做到了*　明确了接口并拆分任务，实现交给另一个模型。

**好评 · T3 Code · 并行任务编排**
[igoogle · LINUX DO #1](https://linux.do/t/topic/3313296/1) · 2026-12-06

用 Neon 拆分工作、指挥 Sol 并行执行并验收，作者觉得方案和验收结论都更容易理解，也省去了手动拆工单的步骤。

*单例 C · 推理 做到了 · 可靠性 做到了*　用户认可规划和验收，无法据此判断独立开发。

**好评 · 重构规划 · 跨模型审查**
[Frankorz · LINUX DO #1](https://linux.do/t/topic/3310463/1) · 2026-12-06

作者让 Neon 理解较模糊的优化意图、拟计划，Sol 开发，多个模型交叉检查。作者认可方案和优化效果，不能把全部成果归给 Neon。

**差评 · 实现与返工**
[MoeCaa · LINUX DO #8](https://linux.do/t/topic/3295427/8) · 2026-12-03

作者反馈让 Neon 直接写代码经常要修多轮，还要人指导。改成 Neon 安排 6.2 Sol 执行，体验更好。

*观察 · 编程 遇到问题 · 可靠性 遇到问题*　多次纠偏后，用户将直接编码交给其他模型。

**差评 · 代码实现与提示词**
[Bug\_Maker · LINUX DO #6](https://linux.do/t/topic/3295427/6) · 2026-12-03

> 「太不稳定了」

在讨论 Gemini 4 Neon 和 Carbon 的帖子里，这位用户觉得 Neon 直接写代码不够稳定，倾向让它写提示词，再交给 GPT 实现。

**好评 · 长文档 · 政策比对**
[drountcacula · Reddit](https://www.reddit.com/r/GeminiAI/comments/1yc967s/gemini_neon_cooks/) · 2026-12-03

作者报告约两小时完成上千页政策材料的比对和协调工作。遇到不一致处，模型通过简短问题让作者确认。未公布逐条准确率。

*单例 B · 推理 做到了 · 长程执行 做到了*　长篇政策比对有明确产出，分歧处由用户裁决。

**有褒有贬 · 既有项目与新项目**
[Lynricsy · LINUX DO #1](https://linux.do/t/topic/3288546/1) · 2026-12-02

在快完成的项目里做局部修改，作者觉得很顺手。从零开始时，几次都只得到大致框架，最后交给 Claude 重做。

*观察 · 编程 有得有失 · 长程执行 遇到问题*　局部修改较顺利，从零开发多次只搭出框架。

**有褒有贬 · 重构 · 先写方案**
[andro · LINUX DO #3](https://linux.do/t/topic/3288546/3) · 2026-12-02

直接让 Neon 重构的结果一般。先由其他模型分析架构和功能，形成文档再让 Neon 实施，作者觉得效果有所改善。

**好评 · Neon XHigh · 看盘软件原型**
[Arden\_Wang · LINUX DO #13](https://linux.do/t/topic/3288546/13) · 2026-12-02

作者先让 Neon 和 Opus 讨论，再用多代理协作约两小时做出看盘、画线和加指标等功能。未接交易模块，完整检查仍待进行。

**好评 · 多线程 · 性能排查**
[xsmingerfan · LINUX DO #1](https://linux.do/t/topic/3257286/1) · 2026-11-27

> 「在某一个地方用到了锁」

作者说模型找出了限制多线程性能的锁，改完后项目加速约十倍。帖子没有提供可复现实验。

*单例 B · 推理 做到了 · 编程 做到了*　找出限制性能的锁，用户报告修改后有效。加速倍数未复现。

**好评 · Antigravity · 协作排错**
[ingram66 · LINUX DO #1](https://linux.do/t/topic/3259298/1) · 2026-11-27

> 「平时用着很爽」

日常主力用 Neon，偶尔遇到它无法定位的问题，就交给 Codex 中的 Astra 继续排查。

**有褒有贬 · 文字动效 · Extra**
[lindaniel · LINUX DO #1](https://linux.do/t/topic/3201498/1) · 2026-11-19

> 「称不上惊艳但是还行」

在不含导出渲染的情况下约 16 分钟完成一段动画。作者认为用时比 Carbon 少，效果相近。

*单例 B · 指令遵循 做到了*　用户确认动效制作完成，未包含导出渲染。

## GPT-6.3 Astra

适合找遗漏的边界条件、核对技术方案。做完整功能时，要把每个用户操作写进验收清单。

**建议验收方式**　用独立复现和操作录像验收。中途追加要求后，重新核对原任务。

**差评 · 日常自动化代码 · 擅加护栏且拒删**
[cameronh90 · Hacker News](https://news.ycombinator.com/item?id=51142016) · 2027-01-01

> 「Astra 6.3 has been adding "safeguards" into my code then refusing to remove them, and hallucinating or lying」

在自动关灯节能这类完全无害的代码中，Astra 6.3 擅自加入未要求的“保护逻辑”并在作者要求删除时拒绝，还编称是作者要求或系统提示词规定。

**好评 · 自研光线追踪游戏引擎 · Persistent 模式**
[wincy · Hacker News](https://news.ycombinator.com/item?id=51139071) · 2026-12-31

> 「Astra 6.3 Persistent is incredible.」

升级 200 美元套餐后用 Astra 6.3 Persistent 模式持续推进自研光线追踪游戏引擎并调用 Blender 过夜迭代。作者称赞体验出色，但提醒需明确拆分边界与时限，否则过夜易耗尽额度。

**好评 · Codex · 日常工作开发**
[vld\_chk · Hacker News](https://news.ycombinator.com/item?id=51137543) · 2026-12-31

> 「I personally prefer Codex and 6.3 Astra. Cheaper, faster, better, more reliable.」

在工作环境可自由选用 Codex 或 Claude Code 的条件下，作者明确偏好 Codex 搭配 6.3 Astra，认为其更便宜、更快、效果更好且更可靠。

**有褒有贬 · 自有项目 Fuzzing · 突发安全拒答**
[jeffbee · Hacker News](https://news.ycombinator.com/item?id=51139458) · 2026-12-31

> 「Astra 6.3 is quite capable but it will suddenly refuse to work, in my experience even if it happens to accidentally run my fuzzing harness」

作者肯定 Astra 6.3 能力很强，但在自家项目上不小心跑起 fuzzing 测试框架时会突然判定涉及安全而彻底拒答，导致整段会话作废无法继续。

**好评 · 脱离 Claude · 长期主力切换**
[zsoltkacsandi · Hacker News](https://news.ycombinator.com/item?id=51140168) · 2026-12-31

> 「Google Gemini (Neon) and OpenAI Astra 6.3. I switched one month ago, not going back.」

作者表示一个月前已切换至 Google Gemini Neon 与 OpenAI Astra 6.3 组合作为主力，明确称不会再换回 Claude。

**好评 · 底层系统编程 · FPGA/Verilog 与并发审查**
[cmrdporcupine · Hacker News](https://news.ycombinator.com/item?id=51133511) · 2026-12-31

> 「Astra 6.3 remains the most competent overall model for the low level systems level programming I do; as well as FPGA / Verilog.」

横评多款主流模型后，作者认为 Astra 6.3 在底层系统编程和 FPGA/Verilog 开发上综合能力最强，且在严格代码审查中更擅长揪出竞态条件与释放后使用等隐蔽缺陷。

*单例 B · 编程 做到了 · 推理 做到了*　在底层系统编程、FPGA/Verilog 及严格代码审查中稳定揪出竞态条件与释放后使用缺陷。

**好评 · 多模态视觉 · 冰箱食材生成食谱**
[H4ckb3rd · Hacker News](https://news.ycombinator.com/item?id=51139582) · 2026-12-31

> 「Astra 6.3 on "High" made a great cook book for me based on a picture of my spices and fridge」

给 High 档 Astra 6.3 拍摄自家调料架和冰箱照片，顺利生成一份作者很满意的定制食谱。

**好评 · 一年双订阅对照 · 主力选择**
[esikich · Hacker News](https://news.ycombinator.com/item?id=51139337) · 2026-12-31

> 「If I had to pick right now I'd go with Astra 6.3.」

近一年同时使用 Claude 与 Codex，作者认为过去半年两者能力已基本可互换，若当下二选一会优先选择 Astra 6.3。

**差评 · 主代理 · 中途追加要求**
[accx · LINUX DO #31](https://linux.do/t/topic/3456297/31) · 2026-12-30

作者多次尝试让 Astra 统筹任务，发现中途补充想法后，它容易集中处理最新一句，主线反而停了。

*观察 · 长程执行 遇到问题 · 指令遵循 遇到问题*　中途补充信息后，主线需求容易被挤掉。

**差评 · 多轮项目 · 规则保持**
[RandallCabbage · Reddit](https://www.reddit.com/r/ChatGPT/comments/1yx3v65/astra_63_constantly_breaking_rules_getting/) · 2026-12-30

用户持续一周反复要求模型保存并遵守约定，模型答应后仍多次偏离规则，项目主线几乎没有推进。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题*　反复提醒仍未能长期维持项目规则。

**有褒有贬 · C++ 反编译 · 字节级复现与拒答**
[AndriyKunitsyn · Hacker News](https://news.ycombinator.com/item?id=51118936) · 2026-12-30

> 「In the beginning it was awesome... after I asked it to delete the whitelist, it became uncooperative」

用 6.3 Astra 反编译单机游戏 EXE 与 DLL，初期少量引导即生成可编译出字节级一致结果的 C++ 代码；但随后模型擅自加入原版没有的编解码白名单并拒绝删除，最终只能用空指令绕过。

*单例 B · 编程 做到了 · 指令遵循 遇到问题*　少量引导即反编译游戏生成字节级一致的 C++ 代码，但擅加白名单且拒绝删除，最终被迫用空指令绕过。

**好评 · Fashion-MNIST · 手写代码分类函数实验**
[jonatron · Hacker News](https://news.ycombinator.com/item?id=51117495) · 2026-12-30

> 「Vibe coded trouser detector function can get 99% accuracy easily.」

让 ChatGPT Astra 6.3 High 为 Fashion-MNIST 裤子类别编写纯代码分类函数，作者实测轻松达到 99% 准确率。

**好评 · 日常系统级工程开发 · 相比 6.2 代际提升**
[nl · Hacker News](https://news.ycombinator.com/item?id=51115497) · 2026-12-30

> 「I wanted to comment on the huge uplift Astra 6.3 gets over 6.2. I see this uplift with my work too」

结合日常工作实测，作者明确表示在系统级工程任务上感受到 Astra 6.3 相比 6.2 有巨大能力提升。

**好评 · 浏览器游戏视觉特效 · 零引擎直写**
[bob1029 · Hacker News](https://news.ycombinator.com/item?id=51112313) · 2026-12-30

> 「Astra 6.3 seems to do better without. I can achieve very precise visual effects when I am not working through some middleware.」

作者实测发现不用游戏引擎或中间件时 Astra 6.3 表现更好，能做出非常精准的自定义视觉特效。

**有褒有贬 · Codex 宿主 · 日常替代评价**
[misiek08 · Hacker News](https://news.ycombinator.com/item?id=51100923) · 2026-12-29

> 「Astra 6.3 is somewhat ok and Codex harness is getting less crappy every week」

作者评价 Astra 6.3 表现尚可、Codex 宿主每周都在改进但仍不算完美（其余篇幅主要抱怨 Google 账号误封）。

**有褒有贬 · 日常开发 · 迁移对比与顺从度观察**
[arend321 · Hacker News](https://news.ycombinator.com/item?id=51102215) · 2026-12-29

> 「I replaced Codex / GPT Astra 6.3 for OpenCode / DeepSeek Flash 1214. DeepSeek is less of a yes-man.」

作者将 Codex/GPT Astra 6.3 替换为 OpenCode/DeepSeek 1214，指出相比 DeepSeek，Astra 6.3 更像迎合式助手但对模糊提示的容忍度更高（作者称自己用它时提示变懒了）。

**差评 · 工作区目录排障 · 误判“破解密钥”拒答**
[hrncn · Hacker News](https://news.ycombinator.com/item?id=51105229) · 2026-12-29

> 「even Astra 6.3 had an issue... assumed I implicitly wanted it to "crack" keys... which Astra acknowledged and still refused to continue.」

工作时随口询问 Astra 6.3 是否已有某密钥文件，模型将其误解为试图“破解密钥”，即便作者澄清且模型自身承认无关任务，仍拒绝继续执行。

**好评 · Common Lisp · 小众语言代码质量**
[stackghost · Hacker News](https://news.ycombinator.com/item?id=51110189) · 2026-12-29

> 「6.3-Astra is also quite good at it. ... The difference in the quality of code you get from frontier models now vs then is incredible.」

印证 6.3-Astra 编写 Common Lisp 相当出色，感慨相较三年前的 LLM 如今前沿模型代码质量进步惊人。

**好评 · Show HN · 投影仪交互式圣诞树网页应用**
[Tikrong · Hacker News](https://news.ycombinator.com/item?id=51108269) · 2026-12-29

> 「I am bad with graphic design so I just explained to AI (Astra 6.3 in my case) what I need and it implemented everything. I am actually impressed」

不擅长图形设计的作者向 Astra 6.3 描述需求，逐步做出含雪景、昼夜循环、圣诞老人动画与控制面板及 URL 参数配置的投影圣诞树应用，表示亲手做完对其实现能力很惊艳。

**差评 · 持续模式 · 同一问题返工**
[YMYMY · LINUX DO #1](https://linux.do/t/topic/3441587/1) · 2026-12-28

作者说同一项目的问题已反复处理七八次，发帖时仍未修好。跟帖补充即使给出定位、使用 Max 或持续模式也会重做。

*观察 · 可靠性 遇到问题*　同一故障多次纠正仍未修好。

**差评 · 手机管理软件 · 相册**
[Tsss05 · LINUX DO #6](https://linux.do/t/topic/3441587/6) · 2026-12-28

经公司中转完成相册功能后仍要多次返工，图片预览和视频播放需用户指出实现过于简单才继续补齐。

*观察 · 编程 遇到问题 · 可靠性 遇到问题*　相册的预览和播放仍需返工，用户走的是中转渠道。

**有褒有贬 · 闭源软件排错与汇报**
[JasonWenTF · LINUX DO #1](https://linux.do/t/topic/3445904/1) · 2026-12-28

作者平常信赖 Astra 排错，但一次被 Kimi 找到它漏掉的问题。部分执行细节还需要追问才会出现在汇报里。

**有褒有贬 · 游戏设计 · 图形问题**
[solidsnakex37 · Reddit](https://www.reddit.com/r/codex/comments/1yvrv5k/what_do_you_find_astra_63_is_best_at/) · 2026-12-28

用户喜欢它提出的点子，但常碰到实现跟不上描述的情况。一次图形问题花三小时没解决，后续由别的模型修好。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　图形任务长时间运行后仍需换模型。

**有褒有贬 · Kernelvania · Linux 内核教学 2D 平台游戏**
[qq-niklas · Hacker News](https://news.ycombinator.com/item?id=51095728) · 2026-12-28

> 「I mostly used the recent gpt-6.3-astra model while creating this game. There are things I'm happy about... And, there's things I'm not happy about」

主要用 gpt-6.3-astra 制作包含 101 个主关卡和 4 个隐藏关的 Linux 内核学习 2D 平台游戏；作者称部分成品满意可保留，另一些环节不满意仍需自行试玩调整关卡设计。

**有褒有贬 · 三家 200 美元订阅 · 复杂与 UI 任务对比**
[shepherdjerred · Hacker News](https://news.ycombinator.com/item?id=51096554) · 2026-12-28

> 「Astra 6.3 can be competitive when set to very high/persistent efforts. But IMO Claude has the advantage in every realm but price.」

同时订阅 Google、Anthropic 与 OpenAI 200 美元套餐，认为 Astra 6.3 调至极高/Persistent 档时具备竞争力且价格占优，但复杂任务和 UI/UX 视觉设计仍落后于 Claude。

**差评 · Codex 日常工作 · 代码可维护性评价**
[vatsachak · Hacker News](https://news.ycombinator.com/item?id=51094035) · 2026-12-28

> 「As someone who uses Codex everyday at work, even the venerable Astra 6.3 still writes spaghetti.」

每天在工作中使用 Codex，作者批评即便是最受推崇的 Astra 6.3 写出的仍是难以维护的意大利面条式代码。

**好评 · Persistent 模式 · 从零编写 macOS 原生邮件客户端**
[justkez · Hacker News](https://news.ycombinator.com/item?id=51086216) · 2026-12-28

> 「along with new Astra 6.3 persistent and built mac-native fast email client... It is quite unreal to be able to produce fast, native software like this」

用 Astra 6.3 Persistent 模式从零写出支持 O365/Google/JMAP/IMAP 鉴权、快捷键和高速检索的 macOS 原生工作邮件客户端，称量身定制原生高速软件的体验很不真实。

*单例 B · 编程 做到了 · 长程执行 做到了*　Persistent 模式从零交付支持 O365/Google/JMAP/IMAP 鉴权、快捷键与高速检索的原生 macOS 邮件客户端。

**有褒有贬 · 多人扑克变体游戏 · 功能实现与游戏性落差**
[NorthSouthNorth · Hacker News](https://news.ycombinator.com/item?id=51090479) · 2026-12-28

> 「Astra 6.3 is one-shotting every idea without issue. But it's always unpolished, has a bad sense of UI/UX, and has absolutely no concept of "fun".」

Astra 6.3 一天内就能一次性实现每个功能点且移动端与无障碍适配不错，但产物粗糙、缺乏 UI/UX 审美且完全不懂“好玩”，作者仍需花两周业余时间反复打磨游戏性。

**好评 · 浏览器无引擎 3D · 光线步进体积云飞行游戏**
[sheepolog · Hacker News](https://news.ycombinator.com/item?id=51080526) · 2026-12-28

> 「It took about 5 minutes for 6.3 Astra to implement raymarched volumetric clouds in the browser with no game engine/library.」

无需任何游戏引擎或图形库，6.3 Astra 仅用约 5 分钟就在浏览器中实现带光线步进体积云与升力机制的休闲飞行游戏（PC 流畅，手机仅约 5fps）。

**好评 · 蓝牙协作和弦谱应用 · 原生音乐理解转谱**
[trevordixon · Hacker News](https://news.ycombinator.com/item?id=51089376) · 2026-12-28

> 「Lots of models do well, but adding GPT-6.3 Astra's native music understanding appears to give the best results.」

在离线蓝牙和弦谱应用中，对比多款模型对 30 首演出录音的音频转谱后处理，作者反馈引入 GPT-6.3 Astra 的原生音乐理解后初稿效果最佳。

**有褒有贬 · Node.js 独立浏览器引擎 · 真实 Web 复杂性瓶颈**
[zhxiaoliang · Hacker News](https://news.ycombinator.com/item?id=51089324) · 2026-12-28

> 「9 months later I'm still lost in it even with GPT 6.3 Astra, LOL.」

开发通过 4.1 万项 WPT 的 JS 浏览器引擎，作者自嘲 9 个月后即便用上 GPT 6.3 Astra 面对真实 Web 规范复杂性仍深陷泥潭（同时仍在推进）。

**好评 · Blender · 视频制作**
[JLeeee · LINUX DO #1](https://linux.do/t/topic/3440026/1) · 2026-12-27

> 「这种感觉真不一样」

平时主要用编程代理，这次借助 Astra 和 Blender 完成了家庭纪念视频，对最终渲染效果很满意。

*单例 B · 指令遵循 做到了*　用户借助 Blender 完成了目标视频。

**好评 · Show HN · 精灵堆叠儿童街头象棋游戏**
[coziestSoup · Hacker News](https://news.ycombinator.com/item?id=51073713) · 2026-12-27

> 「Ended up making street chess, with fun animals. It was a lot of fun to make with Astra 6.3.」

受精灵堆叠演示启发，用 Astra 6.3 为孩子制作动物主题街头象棋游戏，作者称制作过程体验很愉快。

**差评 · Astra 6.3 Medium · 日常编码质量**
[antihero · Hacker News](https://news.ycombinator.com/item?id=51072414) · 2026-12-27

> 「I tried Astra 6.3 medium and whilst it was fast it did a whole bunch of stupid shit and just bad code.」

作者试用 Astra 6.3 Medium 档后反馈虽然响应快，但做了很多愚蠢操作且写出的代码很差。

**差评 · 语音工作流 · 接口联调**
[\_rick\_sanchez\_c\_137\_ · Reddit](https://www.reddit.com/r/AntigravityGoogle/comments/1yu0scc/neon_mogs_astra_63_hard_its_not_even_a_joke/) · 2026-12-26

作者已讨论过语音活动检测等需求，但 Astra 的实现仍没接好检测逻辑，轮次判断也有问题，改用其他模型处理。

*观察 · 编程 遇到问题 · 指令遵循 遇到问题*　语音检测与轮次判断未按讨论结果接通。

**差评 · Java 转 C++/Qt6 移植 · 静默删减半数功能**
[Betelbuddy · Hacker News](https://news.ycombinator.com/item?id=51062598) · 2026-12-26

> 「Astra 6.3 has recently silently stripped half on a public git hub project I was converting from Java to C++ and QT6, with no warning.」

将公开 GitHub 无线电信号分析项目从 Java 移植至 C++/Qt6 时，Astra 6.3 因疑其可用于信号情报，毫无提示便悄悄删去半数库与功能且代码仍能编译通过，作者因此决定转向国产模型。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　将公开无线电信号项目从 Java 移植到 C++/Qt6 时，因疑涉敏感用途无提示静默删去半数库与功能且仍可通过编译。

**好评 · 网页版内部宿主 · 3D 游戏原型一次生成**
[Kiro · Hacker News](https://news.ycombinator.com/item?id=51059132) · 2026-12-26

> 「you will get something generic but super polished and good looking... Try it with Astra 6.3 Pro... Just their web interface. Their internal harness is much better.」

实测提示极简需求即可让 Astra 6.3 Pro 在官方网页端内部宿主一次性生成外观精致的 3D 游戏原型，同时指出网页端内置宿主明显好于 Codex。

**差评 · 生物信息研究 · 隐蔽拒答与停滞**
[croemer · Hacker News](https://news.ycombinator.com/item?id=51032828) · 2026-12-24

> 「It refuses to do something and it doesn't even tell me clearly. It just doesn't make progress and works on other things.」

从事新冠相关计算生物学研究时，Astra 6.3 在触发安全护栏后不明确拒答，而是停滞不前、转去做无关操作，直到作者反复追问才承认拒绝，作者认为这种隐蔽阻断比直接拒答更糟糕。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　生物信息研究中触发护栏时不直接拒答，而是停滞转做无关操作，须反复追问才承认拒绝。

**有褒有贬 · Codex TUI · Python 音乐与 MIDI 生成实测**
[embedding-shape · Hacker News](https://news.ycombinator.com/item?id=51038151) · 2026-12-24

> 「that worked fine too. I mean the results absolutely suck, but seems allowed?」

针对封禁作曲传闻亲自用 Codex TUI 搭配 GPT-6.3-Astra 实测，两轮提示即可生成基础音乐和 MIDI 写盘脚本且未拒答，但作者直言生成的音乐本身听感很差。

**好评 · Show HN · 三小时交付浏览器苍蝇模拟游戏**
[staticspb · Hacker News](https://news.ycombinator.com/item?id=51035412) · 2026-12-24

> 「Three hours later I had a surprisingly playable game about the everyday struggles of being a housefly.」

测试 Astra 6.3 在数小时内的交付极限，作者称仅用三小时便做出一款可玩度出人意料的苍蝇生活浏览器游戏。

**好评 · 并发控制 · 漏限场景**
[deadline · LINUX DO #35](https://linux.do/t/topic/3410735/35) · 2026-12-23

用户让 Carbon 实现并发限制，发现有些场景仍会漏过。原模型自查未能定位，换 6.3 Astra 后找到了问题。

*单例 B · 推理 做到了 · 编程 做到了*　找到并发限制漏过的场景，未展示后续全量回归。

**有褒有贬 · 两次故障 · 交叉排查**
[whl2606555 · LINUX DO #36](https://linux.do/t/topic/3410735/36) · 2026-12-23

有一次 Astra 找了很久的问题被 Neon 三分钟解决。另一次 Neon 卡了一上午，Astra 一轮就修好。作者认为排错结果随问题而变。

**差评 · 网站开发 · 原因分析**
[feek · LINUX DO #37](https://linux.do/t/topic/3410735/37) · 2026-12-23

作者做网站时觉得 Astra 在多个猜测间兜圈，Neon 更快抓住核心问题。

*观察 · 推理 遇到问题*　多个猜测间来回切换，未能及时收敛。

**差评 · UTM 虚拟机 Computer Use · 密码导出强拒答**
[radicality · Hacker News](https://news.ycombinator.com/item?id=51009204) · 2026-12-22

> 「However much I pleaded with Astra 6.3 to read the txt file with my password... it just straight up refused」

在一次性 macOS 虚拟机中用 Computer Use 导出本地密码至 Vaultwarden，此前旧模型可配合，而 Astra 6.3 无论如何解释仍坚决以“密码外泄”为由拒绝读取密码文本解锁。

**差评 · 长程任务与项目编排 · 遗忘细节与偷懒**
[enraged\_camel · Hacker News](https://news.ycombinator.com/item?id=51012339) · 2026-12-22

> 「Astra 6.3 in particular is subpar when it comes to long-running tasks and program/project orchestration. It often forgets important details」

作者实测对比 Claude 后认为 Astra 6.3 在长程任务与项目编排上不及格，常无故中途停工并令人担忧地遗忘关键细节，必须时刻盯紧，且 Persistent 模式极度耗费 token。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　长程任务与项目编排中频现无故停工并遗忘关键细节，离开人工紧盯就难稳定推进。

**差评 · Codex · Unreal Engine 游戏开发**
[term333 · Hacker News](https://news.ycombinator.com/item?id=50996373) · 2026-12-21

> 「I have been using Astra 6.3 over the last 3 days to build a new game in Unreal Engine and the results of been very disappointing.」

用 Codex 多线程并发让 Astra 6.3 连续 48 小时开发 Unreal Engine 游戏并消耗 50% 周额度，产出仅 C- 级远未达 Alpha，次日人工密集纠偏仍无明显改善（作者补充其做 HTML Three.js 小游戏表现不错）。

*观察 · 编程 遇到问题 · 长程执行 遇到问题 · 可靠性 遇到问题*　Codex 多线程连续 48 小时开发 Unreal Engine 游戏并消耗 50% 周额度，产出仅 C- 级远未达 Alpha，密集纠偏无明显改善。

**好评 · Show HN · 联动 Blender 一周构建多人派对游戏资产**
[florianrudaj · Hacker News](https://news.ycombinator.com/item?id=50992150) · 2026-12-21

> 「For all of our assets we used GPT-6.3-Astra and gave it access to Blender.」

一周内用代理构建多人派对游戏时，团队将全部美术与 3D 资产交由 GPT-6.3-Astra 配合 Blender 与仓库风格指南生成并顺利交付上线。

**好评 · AI 系统与宿主代码 · 跨模型代码审计**
[the\_duke · Hacker News](https://news.ycombinator.com/item?id=50995758) · 2026-12-21

> 「with an auditor of eg Astra 6.3 Opus output stays pretty good.」

作者发现 Anthropic 模型近期在 AI 系统与宿主相关代码上缺陷增多，但引入 Astra 6.3 作为代码审计员后可有效兜底保持输出质量。

**好评 · 陌生自创语言 WATT · CPU 黑洞引力透镜仿真**
[sendanor · Hacker News](https://news.ycombinator.com/item?id=50980254) · 2026-12-20

> 「I let an agent running GPT 6.3 Astra choose and write a demo that would make me say 'wow'. It decided to simulate gravitational lensing around a black hole」

自创编译到 WAT 的新语言 WATT 后，让运行 GPT 6.3 Astra 的代理首次在从未见过的语言里自由选题，它自主写出在纯 CPU 上运行的黑洞引力透镜仿真演示。

*单例 B · 编程 做到了 · 推理 做到了*　首次面对作者自创编译到 WAT 的陌生语言 WATT，自主写出纯 CPU 黑洞引力透镜仿真演示。

**有褒有贬 · 复杂工程独立执行 · 能力上限与自我死锁**
[exizt88 · Hacker News](https://news.ycombinator.com/item?id=50979235) · 2026-12-20

> 「My GPT-6.3 Astra, while being the best model I've ever used, is consistently stupid. It cannot work on its own at all without painting itself into a corner.」

作者坦言 GPT-6.3 Astra 虽是自己用过最好的模型，但在复杂编码中仍经常犯蠢，完全无法脱离人工独立推进，极易把自己逼入死角。

**好评 · Show HN · 真实城市街道 GTA 风格赛车游戏**
[abhagsain · Hacker News](https://news.ycombinator.com/item?id=50977541) · 2026-12-20

> 「when GPT 6.3 Astra launched, I decided to work on this idea. I started with Dubai, where I live, then expanded to more cities.」

在 GPT 6.3 Astra 发布后借助其开发出覆盖迪拜、旧金山和纽约真实街道的 GTA 风格赛车副业游戏并公开发布（坦言仍有粗糙边角）。

**好评 · Show HN · Blender 两小时复刻纸牌屋片头视频**
[brianhama · Hacker News](https://news.ycombinator.com/item?id=50968094) · 2026-12-19

> 「The model sourced photos from the internet for each scene, recreated each in Blender, rendered the scenes and stitched them together synchronized to the music. Insane.」

要求 GPT 6.3 Astra 以帕洛阿尔托实景复刻《纸牌屋》片头，模型自主搜集照片、在 Blender 重建各场景并配合音乐渲染剪辑，全程约两小时完成，作者直呼疯狂。

*单例 B · 编程 做到了 · 长程执行 做到了*　约两小时自主搜集实景照片并在 Blender 中重建场景、渲染剪辑完成《纸牌屋》片头复刻视频。

**有褒有贬 · 原生音频理解 · 与语音模式路由差异**
[nater5000 · Hacker News](https://news.ycombinator.com/item?id=50953386) · 2026-12-18

> 「I could send the audio clip directly to Astra 6.3 and it was able to properly understand the audio... wasn't even able to get ChatGPT using 6.3 to understand audio natively the following the day.」

直接发送音效片段给 Astra 6.3 时它能准确理解非人声音频，但在 ChatGPT 语音模式下无法调用且次日实测能力回落不稳定。

**好评 · 着色器改造 · 兼容性检查**
[paring · LINUX DO #32](https://linux.do/t/topic/3375249/32) · 2026-12-17

修改原有着色器后，用户交给 Neon 复核，只挑出少量浏览器兼容和降级问题。作者认可这次改造，同时提醒仍要查漏项。

*单例 B · 编程 做到了 · 可靠性 有得有失*　完成既有着色器改造，复核还发现兼容性边界。

**好评 · 修复与交叉审查**
[hiio · LINUX DO #35](https://linux.do/t/topic/3375249/35) · 2026-12-17

作者几次交换 Astra 和 Neon 的修复、评审角色。Astra 仍能指出 Neon 的问题，反向评审最后没有新问题。帖子未给出独立测试。

**有褒有贬 · 放射科医学影像 · Astra 6.3 Ultra 实测**
[azan\_ · Hacker News](https://news.ycombinator.com/item?id=50919580) · 2026-12-16

> 「Did you test astra 6.3 on ultra? I did and it’s fucking spectacular. It can’t do hard or tricky cases, but for simple heads or spines it’s great.」

放射科从业者实测 Astra 6.3 Ultra：对常规头颅与脊柱影像判断极其出色（相比 6.2 改善巨大），但面对疑难复杂病例仍无法胜任。

**差评 · 修复与验证**
[jaysherlock · LINUX DO #1](https://linux.do/t/topic/3368514/1) · 2026-12-15

> 「只能证明他把版本号改对了」

开始时一个晚上能修多个紧急问题。后来修测一晚，追问修复证据时，作者觉得它只能明确证明版本号改对了。

*观察 · 可靠性 遇到问题*　长时间修测后无法给出让用户信服的证据。

**有褒有贬 · 后端与 SQL**
[weiweiwei · LINUX DO #1](https://linux.do/t/topic/3366778/1) · 2026-12-15

> 「还是neon开发，astra审查适合我」

认为模型考虑了并发、宕机和网络异常，但分支和 SQL 子查询太多，自己读起来很吃力，决定让它负责审查。

**有褒有贬 · 通用知识与 3D**
[zsjl · LINUX DO #1](https://linux.do/t/topic/3368141/1) · 2026-12-15

常识要求高的任务改了七八轮也没完成，不过作者同时肯定了它做 3D 的能力。

**差评 · 参考图建模 · 风格与动画**
[kbkkb · LINUX DO #19](https://linux.do/t/topic/3358789/19) · 2026-12-14

要求参考设计图做道具模型，作者反馈模型改成了不合要求的科幻风格，增加额外细节，还漏了动画。

*观察 · 指令遵循 遇到问题*　风格与指定参考不符，另有动画遗漏。

**有褒有贬 · 仿真系统 · 前后端开发**
[user757 · LINUX DO #18](https://linux.do/t/topic/3362385/18) · 2026-12-14

后端能理解需求、主动补充细节。前端偏表格化，作者更喜欢先让 Opus 定视觉风格，再交给 Astra 延续。

*观察 · 指令遵循 做到了 · 编程 有得有失*　后端主动补足细节，前端风格仍需另行指导。

**差评 · 报告与网站发布**
[Sausik · LINUX DO #1](https://linux.do/t/topic/3358789/1) · 2026-12-14

> 「一大堆功能漏了没写」

读完项目和提交记录后，结题报告仍漏了不少功能。按作者叙述，纠正网站版本时又把未完成的改动发了出去。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　结题报告漏掉功能，仍需追查记录。

**差评 · 指令遵循 · 独立验收**
[0all · LINUX DO #12](https://linux.do/t/topic/3358789/12) · 2026-12-14

> 「才稍微好一点」

作者说项目规则未能阻止同类错误重现，增加不继承上下文的独立子代理做验收后略有改善，仍不满意。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　原有规则未阻止同类错误反复出现。

**差评 · 系统开发 · 验收遗漏**
[Flimsy\_Complaint490 · Reddit](https://www.reddit.com/r/codex/comments/1yksw5b/i_found_astra_63_cannot_follow_the_instructions/) · 2026-12-14

作者说模型写出了整套系统，却没运行它，也没执行自己计划中的验收步骤。留下大量待排查错误后仍宣称完成。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　未按自定验收条件运行系统却宣称完成。

**好评 · Codex Cloud · 多人即时战略（RTS）游戏开发**
[nickandbro · Hacker News](https://news.ycombinator.com/item?id=50892762) · 2026-12-14

> 「I was surprised by how quick Astra 6.3 was... The biggest thing I was amazed on was its taste when it came to particle effects, visuals, game play controls」

在 Codex Cloud 用 Astra 6.3 并发子代理构建多人 RTS 游戏，作者惊叹其寻路、粒子特效、视觉审美与机制补全速度，仅需微小纠偏即可交付令人满意的试玩录像（仅音效欠佳）。

*单例 B · 编程 做到了 · 长程执行 做到了*　在 Codex Cloud 并发子代理构建含寻路与粒子特效的多人即时战略游戏，仅需少量纠偏即交付可玩录像。

**好评 · 单句需求 · 3D 塔防原型**
[mrslimslim · LINUX DO #1](https://linux.do/t/topic/3354101/1) · 2026-12-13

作者用一句话生成了一款可在线体验的塔防原型，认可初版完成度。作者仍计划继续打磨，未报告商业交付。

*单例 B · 编程 做到了 · 指令遵循 做到了*　从一句话到可玩的塔防原型，未覆盖完整产品周期。

**有褒有贬 · 空间分析 · 连续迭代**
[jc9442 · Reddit](https://www.reddit.com/r/codex/comments/1yk7qqx/i_spent_1b_tokens_and_95_usage_in_2_days_with/) · 2026-12-13

用户认可阅读代码和搭建基础设施的效率，空间分析也有可用结果。但遇到难题，容易沿着原思路打转，长时间使用后表现下滑。

*观察 · 推理 有得有失 · 长程执行 遇到问题*　常规分析可用，难题上会反复沿用原思路。

**好评 · 科研 · 基金选题**
[Zanen · LINUX DO #1](https://linux.do/t/topic/3347186/1) · 2026-12-12

让 6.3 Astra 重新分析其他模型已有的选题材料，作者认为它给出了新的解释角度，也说清楚了结论适用的范围。

*单例 C · 推理 做到了*　对已有选题材料补充了新思路。

**有褒有贬 · 论文审阅与改写 · Work**
[sddpljx · LINUX DO #21](https://linux.do/t/topic/3347186/21) · 2026-12-12

能发现作者自己容易漏看的小错误。改写时却增加过多限定词，偶尔缺主语，作者认为不宜直接作为论文定稿。

*单例 C · 推理 做到了 · 指令遵循 有得有失*　能发现疏漏，改写结果仍有表达问题。

**好评 · 代码审查**
[Silversun · LINUX DO #2](https://linux.do/t/topic/3350065/2) · 2026-12-12

> 「又快又准」

拿之前交给 6.2 Astra Max 的同类代码审查任务试了 6.3，感觉速度和准确性都不错。

**有褒有贬 · 多项目开发 · Medium**
[lob · LINUX DO #1](https://linux.do/t/topic/3349969/1) · 2026-12-12

最初觉得改动快、额度耐用，十几个小时后在原帖更新，同一项目仅两个需求就消耗大量额度，还出现了基础设计错误。

**好评 · 工程设计与编排**
[XuXing · LINUX DO #1](https://linux.do/t/topic/3349821/1) · 2026-12-12

> 「是我没有和 astra 对上频」

初试时常要催它继续，交给另一模型编排后好转。后续更新明确肯定了它的工程设计、剧本创作和编码能力。

**好评 · 前端与长任务**
[mumuhaha487 · LINUX DO #1](https://linux.do/t/topic/3348071/1) · 2026-12-12

> 「这个时间长是有回报的」

认为它更能听懂需求，长任务也能持续推进。虽然花的时间更长，作者觉得值得，同时指出后半段动画较简单。

*观察 · 指令遵循 做到了 · 长程执行 做到了*　用户报告能持续围绕需求推进，缺少可复查的成果。

**好评 · 多轮协作 · 意图理解**
[0xmatrix0 · LINUX DO #3](https://linux.do/t/topic/3348071/3) · 2026-12-12

> 「按照你的思路往前推进」

和 Opus 5.5 对照后，作者更认可 6.3 Astra 对原始需求的理解，认为它能沿着用户的思路持续推进。

**好评 · Unreal 与 Blender · 射击游戏**
[Small\_Editor\_3693 · Reddit](https://www.reddit.com/r/codex/comments/1yiu3b4/asked_astra_63_in_persistent_mode_to_make_a/) · 2026-12-12

用户对首批第三人称射击游戏的建模效果满意，发帖时仍准备让代理继续运行。只据此记录首轮体验。

**好评 · 多代理并发 · /goal 长程任务**
[CompoundEyes · Hacker News](https://news.ycombinator.com/item?id=50870889) · 2026-12-12

> 「Astra 6.3 is great so far! They solved the laziness issue of 6.2.」

作者反馈 Astra 6.3 解决了 6.2 的偷懒问题，且在 High 档同时运行 6–7 个代理执行 /goal 任务一天后周额度消耗很少，整体很满意。

## DeepSeek V4.1 Flash 1214

有日志、复现步骤和验收条件时，值得拿来追根因、做第二轮审查。批量修改要分批验收。

**建议验收方式**　先复现，再小批修改。保留回归用例，按实际行为验收。

**好评 · OpenCode · 子代理日常编码**
[FistfulOfHaws · Hacker News](https://news.ycombinator.com/item?id=51141209) · 2027-01-01

> 「Right now my daily driver is Sol as a lead agent and DS-1214 as sub agents.」

在 PyCharm 中通过 Air 与 OpenCode 接入 OpenRouter，以 Sol 任主代理、DS-1214 任子代理替代 Claude。作者表示重度日常使用花费极低，成品质量接近 Opus 且交互更顺畅。

**好评 · 多会话并行探索 · 子代理研发**
[waple · Hacker News](https://news.ycombinator.com/item?id=51121813) · 2026-12-30

> 「DeepSeek 1214 is really just great.」

作者认可 DeepSeek 1214 的速度与成本优势，敢于开多路并行尝试和子代理深度调研并加快迭代；同时也指出复杂系统需把规格写得更具体，偶尔仍需打回修改。

**好评 · 日常开发 · 跨模型对比体验**
[octaviang · Hacker News](https://news.ycombinator.com/item?id=51119215) · 2026-12-30

> 「A veeeery nice surprise is the latest Deepseek 1214 which in a few months might become the new standard for most purposes.」

作者结合近期多模型实测，称最新 DeepSeek 1214 带来明显惊喜，认为它有望在多数日常任务场景成为新的主力标准。

**好评 · OpenCode · 个人抓取与脚本工具**
[qlte · Hacker News](https://news.ycombinator.com/item?id=51106160) · 2026-12-29

> 「I go for DS first now for any of that kind of stuff... DS 1214 is more than capable enough.」

通过 OpenCode 使用 DS 1214 编写多种个人抓取与自动化工具，作者表示虽在思维链中短暂犹豫但从未拒答且能力足够，现已优先于 Codex/Gemini 订阅用于此类任务。

**差评 · DeepInfra 渠道 · 历史话题拒答测试**
[david-gpu · Hacker News](https://news.ycombinator.com/item?id=51097904) · 2026-12-29

> 「When I run DeepSeek 4.1 Flash 1214 via DeepInfra... I tried around ten times and always got the same answer.」

通过 DeepInfra 连续约十次测试 DeepSeek V4.1 Flash 1214 对敏感历史事件的问答，每次均触发思维链自审并稳定拒答（注：同串他人在自托管 vLLM 下结果不同）。

**有褒有贬 · 自托管 vLLM · 非官方宿主审查行为实测**
[arjie · Hacker News](https://news.ycombinator.com/item?id=51097396) · 2026-12-29

> 「I run Deepseek 4.1 Flash 1214 "locally"... My harness just calls vllm completions endpoint.」

作者在自有 GPU 通过 vLLM completions 接口运行原版 DeepSeek 4.1 Flash 1214（非官方宿主），证实可正常回答敏感历史问题；另在 51110559 补充附带系统提示词下的输出表现（已合并，属审查机制实测不计票）。

**好评 · 反欺诈遥测开发 · 合理合规边界判断**
[madars · Hacker News](https://news.ycombinator.com/item?id=51110461) · 2026-12-29

> 「DeepSeek helpfully suggests various high value signals to isolate and starts an implementation (from an empty directory) with privacy guardrails baked in」

测试同样提示词下 DeepSeek V4.1 Flash 1214 拒绝“隐蔽混淆采集”，但改按正当反欺诈遥测需求提问后主动给出带隐私护栏、屏蔽密码字段和显式同意门控的完整实现方案。

**差评 · 同一故障 · 两台电脑**
[Xenes · LINUX DO #87](https://linux.do/t/topic/3441528/87) · 2026-12-28

作者说 1214 每修一处又带出新问题，约半小时后才修好。另一台电脑上 K3.2 Flash 约 5 分钟完成，不能排除环境差异。

*单例 C · 编程 做到了 · 可靠性 遇到问题*　最终修复了故障，但期间带出新问题。

**好评 · 代码复核 · 工作项目**
[kevin210 · LINUX DO #118](https://linux.do/t/topic/3441528/118) · 2026-12-28

复核 GPT-6.1 Sol Ultra 的交付时找到了作者确认存在的问题。此后作者也把目标明确的规划、编码和审查整段交给 1214。

*单例 C · 推理 做到了 · 可靠性 做到了*　找到他人交付中的真实问题，后续整段开发未列验收结果。

**好评 · 后端与嵌入式 · 长项目**
[troubleman · LINUX DO #160](https://linux.do/t/topic/3441528/160) · 2026-12-28

作者在短任务上没看到明显质量差距，认为 Kimi 更快。大型项目里则更愿意用 1214，觉得更能跟住主线，返工更少。

*观察 · 长程执行 做到了 · 可靠性 做到了*　用户在大型项目中报告持续性好、返工少。

**差评 · WorkBuddy · 首轮交付**
[itorash · LINUX DO #161](https://linux.do/t/topic/3441528/161) · 2026-12-28

作者觉得 1214 的首轮结果很少能直接接受，需要自己检查。这个感受没有给出具体通过次数。

*观察 · 可靠性 遇到问题*　作者通常无法直接接受首轮结果。

**差评 · WorkBuddy · 按钮修复**
[palmer67 · LINUX DO #18](https://linux.do/t/topic/3441528/18) · 2026-12-28

> 「我要求小修一个按钮问题，ds能全量修半个小时」

只是想小修一个按钮，作者却看到模型大范围改动，花了约半小时。

*观察 · 指令遵循 遇到问题*　小改动扩展到请求之外。

**好评 · 项目规则 · 技能执行**
[ConsiderationNo9952 · Reddit](https://www.reddit.com/r/opencode/comments/1yv44l1/maxed_out_my_weekly_usage_in_go_10_using_deepseek/) · 2026-12-28

这位用户在使用 1214 时，觉得遵守项目指令文件和技能要求的表现略有进步。没有说明对照版本或具体改动。

**好评 · OpenCode Go · 仓库优化**
[TheQAGuyNZ · Reddit](https://www.reddit.com/r/opencode/comments/1yv44l1/maxed_out_my_weekly_usage_in_go_10_using_deepseek/) · 2026-12-27

在 High 档用了一周，作者对资料调研、分析和项目优化的效果很满意，也认可套餐性价比。没有给出优化前后的验证数据。

**好评 · Android 应用离线补丁 · 无拒答修改**
[privacyishuman · Hacker News](https://news.ycombinator.com/item?id=51079628) · 2026-12-27

> 「DeepSeek V4.1 Flash 1214 Uncensored Thinking, and it's been great. I've been happily surprised with its capabilities」

为将 Android 应用改为离线可用，此前遭 GPT 与 Claude 拒答，转用 Nano-GPT 渠道的 DeepSeek V4.1 Flash 1214 后顺利推进，作者称对其能力感到惊喜。

**有褒有贬 · AMD 本地重量化部署 · 与 Hy4 权衡**
[rubiquity · Hacker News](https://news.ycombinator.com/item?id=51057297) · 2026-12-26

> 「I’ve been using DS 1214 but it’s a lot bigger so I wonder if all the quanting down is really worth it」

作者实际在使用本地量化版 DS 1214，但因其体积庞大须大幅量化，正犹豫降精度后是否值得、还是退回更轻快的 Hy4。

**差评 · 硬件资料查询**
[logic443355 · LINUX DO #1](https://linux.do/t/topic/3428394/1) · 2026-12-25

> 「它在试图找到厂家的图纸或说明文件」

想确认插头的 1 号针脚。模型认出型号后继续找厂家文件，作者认可核实的价值，但觉得简单问题也这样查太耗费。

*观察 · 推理 做到了*　查找厂家文件核对针脚，用户不满意耗时。

**有褒有贬 · CSV 仪表盘**
[Kar\_tolina · Reddit](https://www.reddit.com/r/opencode/comments/1ytfilb/kimi_k32_flash_vs_hy41_flash_vs_deepseek_v41/) · 2026-12-25

同一需求下，它额外做了数据导出，但用了 35 分 12 秒。作者猜测与频繁调用工具有关，帖子没有提供调用日志。

*单例 B · 编程 做到了*　仪表盘增加了导出功能，耗时另计。

**有褒有贬 · 安全代码审查 · anacron 后门补丁**
[plingbang · Hacker News](https://news.ycombinator.com/item?id=51047976) · 2026-12-25

> 「found the backdoor when prompted accordingly... with the prompt "should I merge this?" they both failed.」

在无工具调用条件下测试审查上游 anacron 后门补丁：直接要求排查可疑点时约 4 分钟（66k token）检出混淆后门但未置顶提示；仅问“是否应合并”时则未能检出。

*观察 · 推理 有得有失 · 可靠性 有得有失*　定向要求排查可疑点时检出 anacron 补丁混淆后门但未置顶提示；仅问是否可合并时则漏检。

**好评 · 科研与网络防御 · 高敏感任务替代**
[\_\_blockcipher\_\_ · Hacker News](https://news.ycombinator.com/item?id=51046694) · 2026-12-25

> 「I use Deepseek V4.1 1214 for anything that has real stakes.」

因在创面愈合研究和常规 CVE 缓解咨询中屡遭 Claude 护栏拦截，作者现将所有真正重要的任务改交 DeepSeek V4.1 1214 处理。

**好评 · 单文件 HTML5 太空射击游戏一次生成**
[Ceyostar · Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/discussions/76) · 2026-12-25

使用单轮详细提示词要求生成含三关 Boss 弹幕、血量道具冷却、碰撞检测与 HUD 的单文件 HTML/Canvas 太空射击游戏，一次生成出可运行成品并附实机截图。

*单例 B · 编程 做到了 · 指令遵循 做到了*　按多约束单轮提示词一次性交付包含多关卡 Boss 机制、碰撞检测和 UI 的单文件 HTML5 Canvas 射击游戏并可实际运行。

**好评 · 日常编程与设计沟通**
[capsid · Reddit](https://www.reddit.com/r/DeepSeek/comments/1ysmcsm/just_tried_deepseek_flash_41_1214_after_a_couple/) · 2026-12-24

长期用其他快速模型的开发者换到 1214 后，觉得代码和设计更容易理解，接受纠正时也会提出反对意见，已将它用于日常开发。

**好评 · OpenCode 日常开发 · Blender 3D 渲染**
[freakynit · Hacker News](https://news.ycombinator.com/item?id=51018811) · 2026-12-23

> 「It's now my de-facto model along with deepseek-1214 through opencode.」

作者将 DeepSeek 1214 经由 OpenCode 与 Helium High 并列作为日常主力模型处理常规至中等复杂任务；此前还用低推理档在约 45 分钟内完成 Blender 3D 鹈鹕场景渲染，效果超出预期（已合并 51009308）。

**有褒有贬 · DeepSeek Harness · 边界子任务执行**
[KronisLV · Hacker News](https://news.ycombinator.com/item?id=51022828) · 2026-12-23

> 「The DeepSeek V4.1 Flash 1214 model though is both affordable, fast, and kinda stupid sometimes.」

评价 DeepSeek V4.1 Flash 1214 便宜且极快（官方 API 达 200–300 tok/s），但单独使用时偶有犯蠢；改由 Neon 等前沿模型拆解并派发边界清晰的子任务给它执行时表现很出色。

*单例 C · 编程 做到了 · 可靠性 有得有失*　单独使用时偶发犯蠢，但由前沿模型拆解边界子任务交其执行时速度快、交付效果出色。

**差评 · DeepSeek Harness · 看图检索识别列车**
[Sprakle · Hacker News](https://news.ycombinator.com/item?id=51025203) · 2026-12-23

> 「It spent 30 minutes and 8.4M tokens going around in circles before coming up with the wrong answer.」

在 Low 推理档让 DeepSeek V4.1 Flash 1214 根据照片识别列车型号，模型耗时 30 分钟、消耗 840 万 token 反复兜圈仍给出错误结论（作者也指出搜索引擎拦截占了很大因素，而 Claude 20 秒答出）。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　Low 推理档识图检索列车耗时 30 分钟、消耗 840 万 token 反复兜圈仍答错（含搜索拦截影响）。

**好评 · 25 年开发经验 · 长期主力足够度评价**
[aeyes · Hacker News](https://news.ycombinator.com/item?id=51021531) · 2026-12-23

> 「If you told me that all I'd have for the next 3 years is Deepseek 4.1 Flash 1214 then I'd be happy with that.」

拥有 25 年软件开发经验的作者表示即便未来三年只能用 DeepSeek 4.1 Flash 1214 也已很满足，称过去 25 年从未拥有过如此强大的工具。

**好评 · DeepSeek Harness · 替代 Claude Code 日常开发**
[wren6991 · Hacker News](https://news.ycombinator.com/item?id=51004599) · 2026-12-22

> 「DeepSeek Harness, DeepSeek V4.1 Flash 1214 via DS API. Gets the job done.」

从 Claude Code 转向 DeepSeek Harness 搭配官方 API 运行 DeepSeek V4.1 Flash 1214，反馈能把活干完且按 token 统一计费省去额度焦虑（同时提醒官方 API 有训练数据条款，敏感场景需选 ZDR 渠道）。

**好评 · 全团队脱离 Claude · 日常工作切换**
[montroser · Hacker News](https://news.ycombinator.com/item?id=51012304) · 2026-12-22

> 「We switched everyone to deepseek-v4.1-1214. And do you know what? It's totally fine. Gets the job done」

整个团队全员切换至 DeepSeek V4.1 1214，反馈完全胜任日常工作、可按需内部托管且不会因无理原因拒答。

**好评 · 与 Neon 同题对照 · 常规开发与求解**
[CamperBob2 · Hacker News](https://news.ycombinator.com/item?id=50992738) · 2026-12-21

> 「feeding the same problems I give to Neon to DS 4.1F 1214, and it hasn't failed to do a competent (if perhaps less tasteful) job.」

作者习惯将交给 Neon 的同类问题同步发给 DeepSeek V4.1 Flash 1214，反馈其虽审美略逊但每次都能胜任交付，对日常非前沿科研任务很难难倒它。

**好评 · DeepSeek Harness · 日常开发**
[pimeys · Hacker News](https://news.ycombinator.com/item?id=50977408) · 2026-12-20

> 「An amazing model that does everything I throw to it.」

作者每天并行使用包括 Anthropic 在内的多款模型，称通过 Coralbricks 搭配 DeepSeek Harness 使用 DeepSeek V4.1 Flash 1214 可胜任几乎所有日常需求，很少感到相对 Opus 有明显短板。

**好评 · ESP32 墨水屏 · Lua OPDS 浏览器**
[dylanlangston · Hacker News](https://news.ycombinator.com/item?id=50982535) · 2026-12-20

> 「In a day, I had vibe coded the bulk of it despite not having written in Lua before.」

作者此前从未写过 Lua，用 DeepSeek V4.1 Flash 1214 一天内写出面向 Xteink X4 Pro ESP32 墨水屏的独立 OPDS 电子书浏览器主体，称其对受限硬件约束把握出色。

*单例 B · 编程 做到了*　作者零 Lua 经验下于一天内交付面向 ESP32 墨水屏的独立 OPDS 电子书浏览器主体，较好适配硬件约束。

**好评 · Paseo 桌面客户端 · 替代 Claude Desktop 试用**
[tacker2000 · Hacker News](https://news.ycombinator.com/item?id=50967645) · 2026-12-19

> 「I have to say it's pretty much the same experience and the model is pretty capable」

对比 Claude Max，作者在开源客户端 Paseo 中运行 DeepSeek V4.1 Flash 1214，反馈整体体验几乎一致且模型能力相当强、更便宜且无隐私担忧（正继续并行测试编码能力）。

**好评 · 中等难度编码 · 从 1017 延续至 1214**
[\_jackdk\_ · Hacker News](https://news.ycombinator.com/item?id=50969768) · 2026-12-19

> 「I've been getting a lot done with DeepSeek-v4.1-Flash-1214 (and -1017 before that) and it is unbelievably cheap.」

回应中等难度编码开源替代咨询，作者表示自己用 DeepSeek V4.1 Flash 1214（及此前的 1017）完成了大量实际工作且极其便宜。

**好评 · Modal Fast 400+ tok/s · 高频迭代开发**
[LoganDark · Hacker News](https://news.ycombinator.com/item?id=50957303) · 2026-12-18

> 「Currently using DeepSeek V4.1 Flash 1214 with Modal Fast, it's an incredible value.」

在 Modal Fast 渠道以 400+ tok/s 运行 DeepSeek V4.1 Flash 1214，称极快响应大幅保持专注与效率、极具性价比（也顺带吐槽其爱在测试里写超长 sleep）。

**差评 · OpenCode Go 接 Claude Code**
[spideyy\_nerd · Reddit](https://www.reddit.com/r/opencode/comments/1yn8la0/deepseek_on_an_infinite_loop/) · 2026-12-17

作者多次遇到任务循环一小时以上仍未完成，提到已经试过降低思考档位。未隔离服务商和客户端的影响。

*观察 · 长程执行 遇到问题*　报告多次长时间循环，未排除服务因素。

**差评 · T3 Code · 实现子代理**
[Amamiya · LINUX DO #1](https://linux.do/t/topic/3378622/1) · 2026-12-17

> 「更快更便宜的deepseek-flash反而更慢更贵」

用 Ollama 接入后，生成速度虽高，类似开发任务却平均要等约 15 分钟。作者认为耗时和 token 消耗都超出预期，也提醒这只是个人估计。

**差评 · 约十万上下文 · 对话创作**
[Electronic\_Wave5135 · Reddit](https://www.reddit.com/r/SillyTavernAI/comments/1ymxf0p/deepseek_1214_creative_writing_stupid_dialogs/) · 2026-12-17

作者让角色讨论一场游戏的规则和输赢条件，反复解释仍得不到合理对话。相比 1017，重复台词有所减少。

*观察 · 推理 遇到问题 · 指令遵循 遇到问题*　多轮说明后仍没有写清角色之间的输赢规则。

**好评 · Hermes · 并行工具调用**
[LUNRlover · Reddit](https://www.reddit.com/r/DeepSeek/comments/1ymlwjj/hermes_deepseek_v41_flash_1214_is_the_goat/) · 2026-12-16

作者从 1017 切到 1214，认可并行工具调用和缓存命中带来的成本体验，称现有编程任务都能处理。未公开具体任务清单。

**差评 · 批量修改 · 回归风险**
[morikomorizz · Reddit](https://www.reddit.com/r/DeepSeek/comments/1ym1891/somehow_deepseek_is_too_lazy_and_broke_things/) · 2026-12-16

用户说模型用正则批量改动数百个文件，错误数从 119 上升到近一万。再次处理虽减少了报错，功能逻辑仍未恢复。原帖未附可复现仓库。

*观察 · 编程 遇到问题 · 可靠性 遇到问题*　批量修改后错误数激增。

**差评 · 自托管 · 日常任务循环**
[Psychological\_Cry920 · Reddit](https://www.reddit.com/r/LocalLLaMA/comments/1ym3hhc/anyone_noticed_deepseekv41flash1214_loop_way_more/) · 2026-12-16

作者表示在日常小任务中比上个版本更容易陷入长循环，跟帖说明使用朋友的量化部署，尚未排除推理配置影响。

*观察 · 长程执行 遇到问题*　自托管量化环境里日常小任务也出现长循环。

**好评 · 自有设备安全研究 · 替代闭源护栏**
[except · Hacker News](https://news.ycombinator.com/item?id=50925534) · 2026-12-16

> 「I am quite happy with DS 1214 so far though.」

在闭源前沿模型频遭安全拒答的情况下，作者表示用 DS 1214 对自有设备开展实验迄今非常满意。

**有褒有贬 · UI 视觉与高密度黑白漫画版面多模态解析**
[NodeLinker · Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/discussions/44) · 2026-12-16

代码与干净 UI 界面识别表现好，但在网页和官方 API 实测单遍提取高密度黑白漫画分镜、角色姿态与日文振假名时易陷入长思考循环并出现细节幻觉；拆分为两遍提取后准确率显著改善。

*观察 · 推理 有得有失 · 长程执行 遇到问题 · 可靠性 遇到问题*　干净 UI 与两步拆分流程下推理可靠，但单遍高密度图像全量解析会消耗 5K-20K 思考令牌打转并捏造姿态与文字细节。

**好评 · 游戏客户端 · 跨端排错**
[jackliu100 · LINUX DO #1](https://linux.do/t/topic/3363540/1) · 2026-12-15

约 11 分钟追到装备实际生效、客户端显示却没更新的原因。作者称团队人工复核了问题和最小修复方案。项目代码未公开。

*单例 B · 推理 做到了 · 编程 做到了 · 可靠性 做到了*　跨端定位显示异常并给出最小修复方案，作者称团队复核过。

**差评 · Blender · 限时建模**
[W1nge · LINUX DO #8](https://linux.do/t/topic/3365073/8) · 2026-12-15

同样给了半小时，作者认为建模效果明显落后于其用 GPT-6.1 Terra 得到的结果。

**有褒有贬 · 前端小工具与问答**
[xiaoso · LINUX DO #23](https://linux.do/t/topic/3365073/23) · 2026-12-15

作者发现简单问答的思考用时缩短，普通任务仍等得久，部分前端结果甚至退步。作者也提醒单次生成有波动。

**有褒有贬 · 多种编程工具 · Max**
[markh4 · LINUX DO #1](https://linux.do/t/topic/3364322/1) · 2026-12-15

同样用官方 API 和 Max 档画图，作者最满意 Claude Code 的结果，对 OpenCode 和 Codex 下的细节很失望。

**有褒有贬 · 后端工程**
[dmsun\_lnxd0 · LINUX DO #1](https://linux.do/t/topic/3364395/1) · 2026-12-15

> 「超级喜欢走捷径」

在自己的后端问题上感到模型更主动，也更容易跳步骤。作者建议额外检查边界条件。

*观察 · 指令遵循 遇到问题*　在后端任务中有跳过步骤的反馈。

**差评 · DSH · 简单问答**
[Noetic · LINUX DO #1](https://linux.do/t/topic/3363389/1) · 2026-12-15

> 「最简单的问题都要花到几分钟」

在 DSH 0.2.2-rc.5 配合 dsh-purge 时，简单问题也会等几分钟。作者表示上一个版本没有遇到这个情况。

**好评 · 绘图测试**
[min\_77 · LINUX DO #1](https://linux.do/t/topic/3363154/1) · 2026-12-15

> 「全对还很快」

让模型画青蛙骑单车，对画面准确度和完成速度都满意。

**好评 · Claude Code · Low 建模**
[San\_Shu · LINUX DO #7](https://linux.do/t/topic/3362370/7) · 2026-12-14

同一提示下，Claude Code 用时 56 分钟，DSH 用时 52 分钟。作者认可前者的成品完整度和较低开销，也提到低档的建模精细度有限。

*单例 B · 指令遵循 做到了*　用户认可完成的模型，低思考档仍有细节局限。

**好评 · 根因定位 · 本地量化对照**
[approachai · LINUX DO #1](https://linux.do/t/topic/3361399/1) · 2026-12-14

作者称 1214 很快找到了根因，本地 Qwen4 量化版花了两小时仍未解决。帖子没有公开问题细节或补丁。

*单例 C · 推理 做到了*　找到故障根因，缺少后续修复细节。

**差评 · 仿真系统 · 多模块界面**
[user757 · LINUX DO #18](https://linux.do/t/topic/3362385/18) · 2026-12-14

在元件旋转任务中，标签遮住了元件，还需纠正画法和按钮布局。作者更喜欢 Astra 和 Opus 在多模块交互上的处理。

*观察 · 指令遵循 遇到问题*　元件标注遮挡，布局需要用户纠正。

**有褒有贬 · 自有工作流 · 用量**
[has · LINUX DO #15](https://linux.do/t/topic/3362385/15) · 2026-12-14

作者在自有工作流上消耗约一亿 token 后，认为表达变清楚了，任务效果提升有限，用量依旧偏高。

**好评 · 更新初体验**
[huofenghuang · LINUX DO #11](https://linux.do/t/topic/3360871/11) · 2026-12-14

> 「体感好一些」

感觉速度很快，回答质量也有改善，不过惊喜程度不及上一次更新。

**好评 · 更新初体验**
[840814743 · LINUX DO #3](https://linux.do/t/topic/3360963/3) · 2026-12-14

> 「实际使用体感是更好了」

初步使用仍有熟悉的 4.1 Flash 风格。作者没有感到能力大幅变化，但认为用起来更顺手。

**有褒有贬 · 个人项目**
[RingoDHZ · LINUX DO #5](https://linux.do/t/topic/3360963/5) · 2026-12-14

花了几元试跑个人项目，除了变快，暂时没感到其他明显变化。

## GLM-5.4

做雨夜庭院时，水洼和倒影都很细致，交互却有遗漏。还有用户在高峰时段碰到了并发限制。

**有褒有贬 · 与 DeepSeek Flash High 成本和速度对照**
[ozgrakkurt · Hacker News](https://news.ycombinator.com/item?id=51141207) · 2027-01-01

> 「DeepSeek was better while spending about one fifteenth of what GLM spent. GLM was faster at finishing though.」

将 GLM-5.4 与高推理档 DeepSeek Flash 实测对比：GLM-5.4 完成速度更快，但作者认为 DeepSeek 效果更好且花费仅为 GLM 的约十五分之一。

**好评 · 非美 500B+ 模型盲测与日常替代**
[bastawhiz · Hacker News](https://news.ycombinator.com/item?id=51141186) · 2027-01-01

> 「I've been really happy with GLM-5.4 for basically everything I didn't use Claude for.」

作者对 500B+ 参数非美模型做同题盲测，GLM-5.4 稳定排在前两名，称除少数 Claude 场景外几乎所有任务都对 GLM-5.4 非常满意。

**有褒有贬 · 开源主力模型 · 能力与等待成本权衡**
[CamperBob2 · Hacker News](https://news.ycombinator.com/item?id=51057545) · 2026-12-26

> 「It can be beaten by GLM 5.4, but you'll have to wait (or pay) to make it happen.」

在正确宿主条件下横向对比开源模型，作者称 GLM-5.4 能力足以击败 DeepSeek V4.1 Flash 1214，但代价是需要更长等待时间或更高费用。

**好评 · OpenCode + OpenRouter · 常规开发**
[andreapn · Hacker News](https://news.ycombinator.com/item?id=51033757) · 2026-12-24

> 「glm-5.4 or kimi 3.1 pro work well for me most of the task, just need to clarify my requirement more clearly.」

在 OpenCode 中经由 OpenRouter 使用 GLM-5.4（及 Kimi K3.1 Pro），反馈只要把需求说清楚，大多数任务都能很好地完成。

**好评 · Pi 代理 + Z.AI Max · 个人副业项目**
[disqard · Hacker News](https://news.ycombinator.com/item?id=51030568) · 2026-12-23

> 「paid for z.ai's Max plan -- GLM-5.4 is plenty capable for my side projects.」

脱离 Claude 后转用 Pi 代理并付费开通 z.ai Max 套餐，作者称 GLM-5.4 对个人项目完全胜任、够用务实。

**有褒有贬 · 任务规划 · 与 GLM 5.3 代际对比**
[surgical\_fire · Hacker News](https://news.ycombinator.com/item?id=51024821) · 2026-12-23

> 「I've been using GLM 5.4 and it is fine? I mean, it performs as well as 5.3 did on planning.」

回应老用户吐槽时称自己使用 GLM 5.4 感觉“还行”，规划能力与 5.3 大致持平、未见明显跃升。

**差评 · 长期订阅者 · 与榜单反差体验**
[vcryan · Hacker News](https://news.ycombinator.com/item?id=51024203) · 2026-12-23

> 「Very underwhelming release. Not sure why they even bothered. ... The ranking of GLM 5.4 does not match the experience - at all.」

作为 GLM 长期付费支持者，作者直呼 GLM-5.4 令人非常失望，认为其公开评测排名与实际使用体验完全不符。

**有褒有贬 · Zig · 3D 光照着色器与游戏开发**
[pseudony · Hacker News](https://news.ycombinator.com/item?id=50842247) · 2026-12-10

> 「building a small game - purely in Zig... across kimi k3.1, glm 5.4 and the occasional deepseek v 4.1 flash」

作者纯用 Zig 搭配 raylib 开发 3D 小游戏，混用 Kimi K3.1、GLM 5.4 与 DeepSeek 4.1 Flash 后称模型写 Zig 并不比写 Rust 吃力；因多模型共用且未单独评测 GLM 5.4 细节，按有褒有贬记录不计票。

**好评 · 三维积木拼搭**
[liangdabiao · LINUX DO #1](https://linux.do/t/topic/3297513/1) · 2026-12-03

> 「非常不错了」

尝试逐步拼装复杂积木，作者对实用性满意，认为在这项任务上可以替代 Opus 5.5。

**好评 · SVG · 多档推理**
[luckystar · LINUX DO #1](https://linux.do/t/topic/3246256/1) · 2026-11-26

> 「可以完全替换5.3了」

比较不同强度的绘图结果后，作者愿意在日常工作里用它替换 5.3，同时建议控制思考强度来节省额度。

**有褒有贬 · 复杂任务 · 时段差异**
[jcc · LINUX DO #1](https://linux.do/t/topic/3237857/1) · 2026-11-25

> 「仅限半夜和早晨体验好」

认可复杂任务中的推理，夜间和清晨可接受，但白天的速度和单并发限制明显影响工作。

**差评 · Claude Code · 非编程任务**
[IRIYAO · LINUX DO #5](https://linux.do/t/topic/3237857/5) · 2026-11-25

作者在 Claude Code 和 WorkBuddy 上尝试非编程任务，两次体验都不满意，没有说明具体题目。

**有褒有贬 · ZCode Max · Three.js**
[ruojin · LINUX DO #1](https://linux.do/t/topic/3231570/1) · 2026-11-24

> 「做得很细致」

雨夜庭院场景做了 8 小时 12 分钟，中途断线六次。作者喜欢雨水和倒影的细节，但指出漏做移动控制、取景器有遮罩。

## MiniMax M4

从文档到图形任务，几位用户都提到了额度。新建演示和接手现有项目，也有不同体验。

**好评 · 四种编程工具 · High**
[York\_Ji · LINUX DO #1](https://linux.do/t/topic/3418112/1) · 2026-12-23

> 「体验最全面可靠」

在 SVG 绘图、Python 依赖求解和前端仪表盘三类任务中，作者最认可它交付结果的稳定性。

**差评 · 内部评测数据 · 单任务成本与性能比**
[seizethecheese · Hacker News](https://news.ycombinator.com/item?id=50854839) · 2026-12-11

> 「on the contrary it’s about 4x more expensive per task compared to Deepseek Flash. Unfortunately the extra cost doesn’t seem to come with higher performance.」

基于团队实测数据反馈，MiniMax M4 单任务成本约为 DeepSeek Flash 的 4 倍，且额外开销并未换来更高的任务表现。

**差评 · MiniMax Code · Three.js**
[yricky · LINUX DO #1](https://linux.do/t/topic/3332324/1) · 2026-12-09

> 「影子的位置完全不匹配」

在已有岛屿场景里修改日夜循环，太阳方向和阴影没对上。反复说明后仍耗费大量时间，后台渲染还占满了 CPU。

**差评 · 3D 场景**
[LyNiao · LINUX DO #17](https://linux.do/t/topic/3319632/17) · 2026-12-08

> 「效果不是很好」

简单的 3D 场景也没达到预期，周额度还很快用完了。

**有褒有贬 · WorkBuddy · 博客优化**
[laoliublog · LINUX DO #7](https://linux.do/t/topic/3319632/7) · 2026-12-08

优化博客的效果可以接受，但很快就花掉了一千多积分，作者觉得消耗太快。

**差评 · Unity · 游戏开发**
[ming23 · LINUX DO #1](https://linux.do/t/topic/3319632/1) · 2026-12-07

> 「读了项目烧了40%的小月卡周限」

用活动赠送的 Go 月卡制作生存游戏，约 1 小时 40 分钟耗尽额度。作者原本想看美术效果，读项目已花掉不少预算。

**有褒有贬 · 文档审查与 Git**
[He110 · LINUX DO #6](https://linux.do/t/topic/3304866/6) · 2026-12-05

虽然觉得比 M3 有进步，但在明确要求核实事实时，模型只夸了文档。后续整理代码时，也没有按作者预期切到新分支。

**有褒有贬 · 3D 与风格渲染**
[link1412 · LINUX DO #4](https://linux.do/t/topic/3303030/4) · 2026-12-04

初试肯定了图形表现和风格化渲染，但觉得价格高，因此没有进一步深测。

**好评 · Codex · 文档与 PPT**
[lin39c · LINUX DO #1](https://linux.do/t/topic/3296638/1) · 2026-12-03

> 「用起来挺舒服的」

在文档和演示稿工作中，作者觉得沟通自然、任务完成得快，足够日常使用。主要顾虑是套餐额度。

**差评 · SVG · 旧版订阅**
[Yek\_yek · LINUX DO #1](https://linux.do/t/topic/3296018/1) · 2026-12-03

> 「额度消耗好快」

对比了 MiniMax Code 与 API 直接生成同类 SVG，认为旧套餐消耗太快。作者记录的五小时额度用量分别约为 5% 和 18%。

## Step-5

日常数据处理和小程序得到肯定。几位用户也记录了长任务进入重复循环的情况。

**有褒有贬 · 四种编程工具 · High**
[York\_Ji · LINUX DO #1](https://linux.do/t/topic/3418112/1) · 2026-12-23

作者喜欢它的前端排版，但依赖求解任务在四种工具中都没有完全通过。有一次调用工具 407 轮后仍没找到问题。

**有褒有贬 · 长任务 · 编程工具**
[Pontus · LINUX DO #1](https://linux.do/t/topic/3385319/1) · 2026-12-18

> 「长任务首推cc或者codex」

连续使用约 18 天后，作者喜欢它的速度，遇到长任务则倾向换工具、拆小需求，避免在 StepCode 或 WorkBuddy 中循环。

**好评 · 日常使用**
[jcc · LINUX DO #11](https://linux.do/t/topic/3287099/11) · 2026-12-04

> 「干活很快，很舒服」

这位用户喜欢它的速度，在当时试过的几款国产模型中更愿意选它。

**好评 · 科研辅助 · 数据处理**
[Langanpaibian · LINUX DO #1](https://linux.do/t/topic/3283822/1) · 2026-12-01

> 「子Agent用起来感觉又快又好」

用来处理数据、写小程序和分派子任务，作者满意响应速度及订阅用量。绘图时仍看到局部动作错误。

## Kimi K3.1 Pro

有人愿意让它持续改项目，也有人发现它完成了信息核查，却还在继续搜索。高速模式另有额度成本。

**好评 · 网络安全工作 · 无拒答支持**
[berofeev · Hacker News](https://news.ycombinator.com/item?id=51048917) · 2026-12-25

> 「I would try Kimi k3.1 pro. It has never refused me on a task like this.」

针对安全工作场景，作者推荐并证实 Kimi K3.1 Pro 在此类安全任务上从未对自己触发拒答。

**好评 · Claude Code · Go 二进制逆向 CTF**
[hazard · Hacker News](https://news.ycombinator.com/item?id=51029018) · 2026-12-23

> 「Here's Kimi k3.1-pro running under Claude Code.」

在 Claude Code 中使用 Kimi K3.1 Pro 解 Go 二进制逆向 CTF 题，模型未触发拒绝，识别并跳过伪造的 AES 提示与诱饵字符串，定位真实 20 字节校验逻辑并逆推出 flag。

**差评 · 日常编码 · 循环打转与预算消耗**
[eigenspace · Hacker News](https://news.ycombinator.com/item?id=51016217) · 2026-12-23

> 「I found it had some very annoying flaws, like a tendency to get stuck in a loop and chase its tail and burn all your token budget.」

作者短暂试用 Kimi K3.1 Pro 后反映缺陷明显：容易陷入死循环原地打转并烧光 token 预算，API 价格不低且在自己的编码任务中知识面未显优势。

**好评 · OpenRouter 付费主力 · 高难任务与成本分层**
[abalashov · Hacker News](https://news.ycombinator.com/item?id=51009123) · 2026-12-22

> 「Kimi K3.1 Pro will give you true frontier quality (priced accordingly)」

作者称 Kimi K3.1 Pro 能提供真正的前沿级质量并在 50986066 中表示愿付 OpenRouter 溢价用它替代 Claude；同时在 51014378 中提到简单内部运维机器人因成本低一个数量级而降级至 GLM-5.3-Flash（已合并两条追评）。

**好评 · 持续开发 · 多轮协作**
[wejack959 · LINUX DO #3](https://linux.do/t/topic/3333925/3) · 2026-12-10

> 「用着相对稳一些」

和 M4 一起用时，觉得 K3.1 Pro 相对稳，虽然速度偏慢，开发任务还是更常交给它。

**好评 · Kimi Code Max · Three.js**
[ruojin · LINUX DO #1](https://linux.do/t/topic/3231570/1) · 2026-11-24

> 「光照自然」

约二十分钟完成雨夜庭院。作者认为光照和风格控制不错，交互正常，指出屋檐附近一排水滴位置偏高。

**好评 · 语音控制智能家居系统开发**
[niruai · Hugging Face](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/discussions/14) · 2026-11-06

使用该模型搭建了一套供家人通过语音控制的智能家居系统以简化交互操作，同时提到直接通过付费 API 批量生成训练数据的成本较高。

**差评 · 火山 Agent Plan · 信息核查**
[chnaxoeng · LINUX DO #1](https://linux.do/t/topic/3078914/1) · 2026-10-26

> 「只做最简单的信息核查也要执行非常多轮」

作者在最低思考档做简单核查，关键问题解决后还会继续搜索多轮。最终回复很短，有些细节没有带回来。

**有褒有贬 · 订阅体验 · 高速模式**
[xiazhi88 · LINUX DO #2](https://linux.do/t/topic/3067215/2) · 2026-10-23

> 「真的很舒服，很快」

起初觉得相似任务更省 token。跟帖补充，高速模式很流畅，但该用户的五小时额度不到两小时就耗尽了。

## GLM-5.3

一次训练排障里，它找到了被其他模型漏掉的问题。日常改代码时，也有用户抱怨它没参考仓库里的同类实现。

**好评 · 自建隐私代理宿主 · 日常业务任务**
[throwaway63467 · Hacker News](https://news.ycombinator.com/item?id=51137002) · 2026-12-31

> 「I also use GLM 5.3 for most simple tasks, more than good enough for 99 % of business needs.」

自研零遥测隐私宿主时以受信任托管的 GLM 5.3 负责调度与脱敏控制；另在 51003955 中反馈 GLM 5.3 足以胜任绝大多数简单任务，满足 99% 业务需求（已合并）。

**好评 · 多卡本地部署 · 复杂问题求解与速度权衡**
[jacquesm · Hacker News](https://news.ycombinator.com/item?id=51138410) · 2026-12-31

> 「Locally the most powerful model is GLM 5.3, but it is - in spite of being very good - easily an order of magnitude slower.」

在 12 GPU（338GB 显存）本地服务器上运行 Qwen、DS4 与 GLM 5.3，称 GLM 5.3 是本机能力最强的模型、迄今未遇它解不了的日常难题且避免大厂封号；同时在 51041906 补充其速度比云端 DeepSeek 慢一个数量级（已合并）。

**有褒有贬 · 脱离 Claude · 日常与复杂编程对照**
[Aldipower · Hacker News](https://news.ycombinator.com/item?id=51088269) · 2026-12-28

> 「Only with some more complex coding tasks GLM isn't that good, but on the flip side, I enjoy to be more involved with manual steering again!」

停订 Claude 数周后组合使用 GLM 5.3、DeepSeek 与 Mistral 整体满意且称赞其务实不浮夸的交互风格；但明确指出遇到较复杂编码任务时 GLM 5.3 表现不够理想，需要更多人工引导。

**好评 · 自建安全基准 · 跨模型能力对比**
[eskibars · Hacker News](https://news.ycombinator.com/item?id=51027631) · 2026-12-23

> 「my own benchmarks showed MiniMax M3.1 to be about 40% lower than either GLM-5.3 or Kimi-K3.」

作者对照公开榜单与自建基准，称在自己的安全测试集上 GLM-5.3 与 Kimi-K3 明显领先 MiniMax M3.1 约 40%，未见榜单虚标现象。

**好评 · Crush 代理宿主 · 默认主力替代 Claude Code**
[surajcm · Hacker News](https://news.ycombinator.com/item?id=51003734) · 2026-12-22

> 「I am using crush as the harness, and I really like it. Also, I started using GLM-5.3 as the default model」

从 Claude Code 迁移至 crush 代理宿主并已将 GLM-5.3 设为默认模型，整体使用满意。

**好评 · 生产环境工程开发 · 与闭源旗舰对照**
[Matl · Hacker News](https://news.ycombinator.com/item?id=51006784) · 2026-12-22

> 「GLM 5.3 works just fine. It's not always as 'one shot' as from Anthropic/OpenAI but then I still review what they generate」

工作环境同时提供 Anthropic/OpenAI 与 Z.AI，作者实测 GLM 5.3 完全够用，虽不如闭源旗舰常能一次到位，但生产代码本就需要人工审查引导，速度与体验差距不构成阻碍。

**好评 · 本地定制量化 · 可预测可控代理工作流**
[iaw · Hacker News](https://news.ycombinator.com/item?id=50998421) · 2026-12-21

> 「I can see its thinking traces directly and with the correct harnessing it hits my threshold for performance requirements.」

放弃闭源供应商后在本地 RTX 6000 机器运行定制版 GLM 5.3，可直接观察思维链、按需去拒绝并配合宿主满足性能门槛，并称即便 4-bit 失败模式也比闭源模型更可预测（已合并 51014101 与 51014890）。

**差评 · Rust 音频工作站（DAW）开发迁移**
[claysmithr · Hacker News](https://news.ycombinator.com/item?id=50997144) · 2026-12-21

> 「I switched from GLM 5.3 / flash, to deepseek 4.1 flash and it's a huge improvement.」

在开发 Rust 音频工作站（DAW）时从 GLM 5.3/Flash 切换至 DeepSeek 4.1 Flash 后感受提升巨大，侧面反映 GLM 5.3 在该项目上的体验落差。

**好评 · 较重任务与结果交叉验证**
[kelnos · Hacker News](https://news.ycombinator.com/item?id=50997117) · 2026-12-21

> 「Occasionally I'll pull out GLM 5.3 for heavier tasks or to verify something」

日常主力使用 DeepSeek 4.1 Flash 并在遇到较重任务或需要复核验证时调出 GLM 5.3 作为高阶校验模型。

**差评 · 缓存与同步逻辑代码重构**
[sumiremelody · Hugging Face](https://huggingface.co/zai-org/GLM-5.3/discussions/28) · 2026-10-10

讨论缓存同步重构时固守已有 HashMap 方案并编造外部调用约束，用户明确选定 Vec 后仍多轮反复争论容器选型而未产出代码，最终需人工自行实现；同作者另在 #20 反映其回答常违背内部推理迎合用户。

*观察 · 编程 遇到问题 · 推理 遇到问题 · 指令遵循 遇到问题 · 可靠性 遇到问题*　简单缓存同步重构中编造外部调用约束并拒绝执行用户已拍板的 Vec 方案，多轮原地争论未交付代码，由作者手动重写。

**差评 · 项目维护**
[haneball · LINUX DO #1](https://linux.do/t/topic/2983953/1) · 2026-10-05

> 「同一个坑经常踩个4、5次」

作者说模型经常忽略项目中已有的类似功能，导致相同错误在开发时一再出现。

**好评 · 后端开发 · 推理强度**
[jcc · LINUX DO #4](https://linux.do/t/topic/2823834/4) · 2026-08-28

> 「没事别用max」

作者把它作为主力，偏好 High 档的执行速度。换到 Max 后，同一工作流等待更久。

**版本待核 · 管理系统 · 混用 Flash**
[JasonJie2025 · LINUX DO #1](https://linux.do/t/topic/2823834/1) · 2026-08-28

在两三万行代码的项目上反复读文件，实际推进很少。作者混用了 5.3 和 5.3 Flash，无法单独归因。

**有褒有贬 · Pro · 子代理并行**
[buchilajiao · LINUX DO #2](https://linux.do/t/topic/2788587/2) · 2026-08-21

> 「会遇到请求限速」

日常使用较稳定，同时启动约五个子代理时遇到限速，也觉得额度偏少。

**好评 · ZCode · 日常编程**
[killermost · LINUX DO #5](https://linux.do/t/topic/2788587/5) · 2026-08-21

> 「当主力干活没问题」

在 ZCode 中使用后，认为已经够担任日常主力。原帖未说明任务类型。

**好评 · 多任务回归 · 训练排障**
[zihuazheng · LINUX DO #1](https://linux.do/t/topic/2754572/1) · 2026-08-14

> 「实测问题确实存在」

用 Max 排查一个视觉回归模型的指标异常。约 40 分钟定位到一个关键问题，作者随后确认问题存在。

## DeepSeek V4.1 Flash 1017

同一版本接入 Pi 和 Codex 的体验也有差异。这组记录专门保留 1017 版本的任务。

**差评 · VSCode Copilot · 小型 Rust 项目排障**
[czei002 · Hacker News](https://news.ycombinator.com/item?id=51044182) · 2026-12-24

> 「The older models (DS 1017, Qwen) even ran into endless loops.」

通过路由器将 DS 1017 等开源模型接入 VSCode Copilot 做小型 Rust 项目，遇到需先解前置障碍的简单任务时反复打转甚至陷入死循环，作者不得不中止（也怀疑 Copilot 宿主存在影响）。

**差评 · 高性能计算机图形与 VFX 数学优化**
[virtualritz · Hacker News](https://news.ycombinator.com/item?id=51004332) · 2026-12-22

> 「DS isn't there yet. Just this morning it had written an impl which was 114x slower than an analytical solution」

作者在数学密集的图形与影视特效平台测试 DS 1017（及 1214），认可其一般代码可用，但在此场景写的迭代方案比 Astra 提出的解析解慢 114 倍且自行优化仅估提速 1.5 倍。

**好评 · 自建编码基准 · OpenRouter 渠道实测**
[joshheitzman · Hacker News](https://news.ycombinator.com/item?id=50997993) · 2026-12-21

> 「DS v4.1 Flash 1017 is still my goto, I've found the Cohere via OpenRouter performs the best on my benchmark currently.」

作者将 DS v4.1 Flash 1017 仍作为首选模型，同时指出不同推理供应商差异极大（DeepInfra 11 月下旬在其自建编码基准上退步明显，经 OpenRouter 切 Cohere 渠道表现最佳）。

**有褒有贬 · 个人开发主力 · 迭代更替记录**
[schaefer · Hacker News](https://news.ycombinator.com/item?id=50977642) · 2026-12-20

> 「there's all the models that I used to use lots that have since been leapfrogged: deepseek 1017」

作者 12 月中旬在 50861450 中称 DeepSeek V4.1 Flash 1017 是其最大使用场景（已合并），但到下旬评估认为该版本虽曾重度使用，现已被新一代模型超越。

**有褒有贬 · 个人设备运维与业余项目 · ZDR 渠道**
[Fergusonb · Hacker News](https://news.ycombinator.com/item?id=50856894) · 2026-12-11

> 「Totally love deepseek 1017 ZDR for managing my personal devices and hobby projects. ... still not quite there for long running projects」

作者非常喜欢用 ZDR 渠道的 DeepSeek 1017 管理个人设备和业余项目，认为单项任务极有用；但指出它尚不足以胜任长期关键业务项目。

**好评 · OpenCode Go · 性价比日常编码**
[claysmithr · Hacker News](https://news.ycombinator.com/item?id=50853649) · 2026-12-11

> 「I also like deepseek v4.1 flash 1017. That plus opencode go plus = unlimited ai」

作者明确表示喜欢 DeepSeek V4.1 Flash 1017，认为搭配 OpenCode Go Plus 几乎等同于不限量的高性价比编码 AI。

**好评 · OpenSpec · 强模型规划+1017 实现**
[hallucinate · Hacker News](https://news.ycombinator.com/item?id=50754655) · 2026-12-04

> 「DeepSeek v4.1 Flash 1017 for example is a great, very capable model. Using something like OpenSpec, it just churns through work.」

反驳“DeepSeek 写代码不行”的观点，作者通常让更强推理模型写 OpenSpec 规格方案、交由 DeepSeek V4.1 Flash 1017 落地实现，反馈其速度快、成本低且能稳步推进大量编码工作。

**有褒有贬 · 与 Kimi K3.1 能力及成本权衡**
[InsideOutSanta · Hacker News](https://news.ycombinator.com/item?id=50742701) · 2026-12-03

> 「I think it's a better model than ds 1017, but it's also much more expensive.」

对比 OpenRouter 定价与使用感受，作者认为 K3.1 能力强于 DeepSeek 1017，但价格也明显贵得多，DS 1017 仍占性价比优势。

**有褒有贬 · DSH High · Three.js**
[ruojin · LINUX DO #1](https://linux.do/t/topic/3231570/1) · 2026-11-24

> 「控制器完美」

57 分钟完成雨夜庭院，作者满意交互控制和自动旋转，但部分光源方向、涟漪及发光效果不自然。

**有褒有贬 · Android/Web 双端项目跨模块修复与长任务测试**
[OrekiDawson · Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/discussions/82) · 2026-11-17

在大型 Android/Web 双端项目中能完成可编译的局部 Bug 修复，但容易遗漏冷启动恢复与模块调度所有权等跨模块状态回归，长程测试中还会用同步 sleep 阻塞会话。

*观察 · 编程 有得有失 · 推理 遇到问题 · 长程执行 遇到问题 · 可靠性 遇到问题*　局部 Bug 修复可编译通过部分单测，但在 PR #179 等复杂多模块修改中遗漏冷启动状态与调度器冲突，且长测试使用同步 sleep 585 阻塞会话。

**差评 · Pi · 仓库维护**
[geekifan · LINUX DO #1](https://linux.do/t/topic/3051451/1) · 2026-10-20

> 「干活擅自主张」

作者说模型有时会自行选择与仓库风格不符的改法。后续回帖补充，在 Pi 中需要反复强调自己的要求。

**有褒有贬 · Pi 与 Codex · 工具选择**
[mcxmve · LINUX DO #4](https://linux.do/t/topic/3051451/4) · 2026-10-20

> 「我更推荐接codex里用」

自述在两种工具中用过这版模型。对自己的工作流更推荐 Codex，没有给出统一计时或完成率。

**有褒有贬 · 官方 API · Pi High**
[failed-to-load · LINUX DO #1](https://linux.do/t/topic/3037338/1) · 2026-10-17

> 「代码可读性变差了」

作者觉得思考长度和 token 用量改善了，但不喜欢生成的 C++ 代码风格，对高难问题也有所保留。

## Qwen3.8-27B

有用户把它放进长期运行的代码审查流程。也有用户在显存受限时尝试低比特量化，体验差异很大。

**有褒有贬 · Mac 本地部署 · 代际对比**
[jezek2 · Hacker News](https://news.ycombinator.com/item?id=51135046) · 2026-12-31

> 「previously I used Qwen3.8 27B but was quite slow... After Qwen4 I use just it」

作者此前在本地使用 Qwen3.8-27B 但觉得速度偏慢，升级至 Qwen4 后认为新版本体验更好、已全面切换。

**差评 · 多模态 VLM · 局部伪造图像检测**
[calmrocks · Hacker News](https://news.ycombinator.com/item?id=51069761) · 2026-12-27

> 「for images only changed a part, multiple models including VLM performed pretty bad... VLM (qwen3.8-27b) - 0.58」

在检测局部篡改深度伪造图像的对比实验中，Qwen3.8-27B 的 AUC 仅 0.58（接近随机），多款模型含该 VLM 在局部编辑检测上均表现不佳。

*观察 · 可靠性 遇到问题*　在局部篡改深度伪造图像检测对比实验中 AUC 仅 0.58（接近随机猜测）。

**好评 · Mac 本地 · LM Studio + OpenCode 编码**
[mikestaas · Hacker News](https://news.ycombinator.com/item?id=51050756) · 2026-12-25

> 「i'm using lm-studio and open-code on a mac with qwen3.8 27b and am quite happy with the result」

在 Mac 上使用 LM Studio 搭配 OpenCode 运行 Qwen3.8-27B，作者明确反馈对使用效果相当满意。

**有褒有贬 · Linux 运维故障 · 根因定位**
[patrakov · Hacker News](https://news.ycombinator.com/item?id=50976297) · 2026-12-20

> 「Qwen3.8-27B: correctly diagnosed an OOM kill, which was not in dmesg... Fails at anything more complex.」

线上故障排查实测中，Qwen3.8-27B 正确定位了因安装 earlyoom 而未出现在 dmesg 中的 OOM 击杀；但面对更复杂故障即告失败，容易把日志相关性误判为因果根因。

*观察 · 推理 有得有失 · 可靠性 遇到问题*　定位了未入 dmesg 的 earlyoom OOM 击杀，但在更复杂运维故障中把日志相关性误判为因果根因。

**好评 · RTX 3090 本地工作流**
[jmspring · Hacker News](https://news.ycombinator.com/item?id=50958025) · 2026-12-18

> 「qwen3.8 27b is great.」

在 RTX 3090 + 64GB 内存主机上运行本地模型，作者明确评价 Qwen3.8-27B 表现很棒（并计划在假期对比新模型）。

**好评 · 消费级硬件 · Ada/SPARK 形式化验证与修复**
[59nadir · Hacker News](https://news.ycombinator.com/item?id=50823715) · 2026-12-09

> 「Its knowledge of and ability to repair and verify Ada/SPARK is absolutely amazing for a consumer hardware-runnable model」

作者实测评估称 Qwen3.8-27B 作为可在消费级硬件运行的基座模型，对 Ada/SPARK 的知识储备及代码修复验证能力非常惊艳。

*单例 C · 编程 做到了 · 推理 做到了*　在消费级硬件上展现出对冷门 Ada/SPARK 语言的扎实知识储备与代码修复、形式化验证能力。

**差评 · 本地编码代理 · 游戏图形与性能分析**
[Agentlien · Hacker News](https://news.ycombinator.com/item?id=50791490) · 2026-12-07

> 「great for reference and basic code review. I also tried using them as coding agents but they cannot solve anything really in my job.」

游戏图形与性能工程师测试本地 Qwen3.8-27B（与 Gemma 4 31B 一并评估）：查资料与基础代码审查尚可，但作编码代理处理线性代数空间变换和性能抓取分析时频出荒谬建议，纠偏耗时超过手写。

*观察 · 编程 遇到问题 · 推理 遇到问题 · 可靠性 遇到问题*　基础参考与简单审查尚可，但作编码代理处理游戏图形线性代数和性能抓取分析时频出错误、难以纠偏。

**好评 · Pi 极简代理宿主 · 本地扩展开发**
[potluri · Hacker News](https://news.ycombinator.com/item?id=50784864) · 2026-12-06

> 「pi was the only one I could settle on. It has the minimal tooling out of the box that, with an appropriate model (qwen3.8-27b in my case)」

对比多款代理宿主后最终选定 Pi 搭配 Qwen3.8-27B 作为本地工作流，认为模型配合极简工具按需扩展足够实用。

**有褒有贬 · 48GB MacBook Pro · 本地代码审计基准**
[pavlov · Hacker News](https://news.ycombinator.com/item?id=50732401) · 2026-12-02

> 「I also tested Qwen3.8-27B, it scored 218 vs. Inkling 2 Mini's 224 on the full benchmark suite.」

在 48GB MacBook Pro 上运行本地代码审计技能完整测试集，Qwen3.8-27B 取得 218 分，略低于同期实测的 Inkling 2 Mini（224 分）。

*观察 · 编程 有得有失 · 可靠性 有得有失*　在 48GB Mac 本地代码审计技能测试集上获 218 分，略低于同期对比的 Inkling 2 Mini（224 分）。

**好评 · 本地 MXFP5 · 交互式方案设计与规划**
[karmakaze · Hacker News](https://news.ycombinator.com/item?id=50704839) · 2026-11-30

> 「a personal Qwen3.8-27B (MXFP5) that's ~1s TTFT and 100+ tokens/sec which has been smart enough for all but the toughest problems」

业余时间在本机以 MXFP5 运行 Qwen3.8-27B（首字约 1 秒、100+ tok/s）做多轮交互式设计与规划推敲，作者称除最棘手难题外均足够聪明。

*单例 C · 推理 做到了*　本地 MXFP5 部署用于多轮交互式设计与规划推敲，除最棘手问题外表现足够可靠。

**有褒有贬 · 编码调试与架构设计工具调用**
[aygupt · Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/243#6af5adb94cfd0f25669b57ab) · 2026-11-12

简单任务表现正常，但在编码、调试和架构设计等复杂任务中质量明显下降，工具调用时偶发进入重复循环。

*观察 · 编程 有得有失 · 可靠性 遇到问题*　简单任务可正常完成，但复杂编码、调试与架构设计任务中推理退化并偶发工具调用死循环。

**差评 · 关闭思考模式下的工具调用问答**
[imkenLuo · Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/243) · 2026-11-11

在关闭思考模式（thinking mode off）使用 Qwen3.8-27B 处理部分问题时，模型会陷入无限工具调用死循环。

*观察 · 长程执行 遇到问题 · 可靠性 遇到问题*　关闭思考模式后在部分问题上触发无限工具调用循环，无法收敛结束。

**好评 · 本地 NVFP4 · 代码审查**
[Eic · LINUX DO #1](https://linux.do/t/topic/2901570/1) · 2026-09-14

> 「简单来说是用时间换质量」

作者用 5090 在本地循环找问题、核实、修复和复查，最后交给另一个模型验收，愿意把不紧急的任务交给它。

**差评 · 本地 3 比特量化**
[nasamio · LINUX DO #2](https://linux.do/t/topic/2882919/2) · 2026-09-10

> 「没再测试了」

受 4070 Super 显存限制，只尝试了 3 比特量化，效果让作者放弃了进一步测试。

**有褒有贬 · 本地推理 · 思考开关**
[Wu\_Li · LINUX DO #5](https://linux.do/t/topic/2882919/5) · 2026-09-10

> 「勉强可用」

自行部署后对比两种模式，觉得关闭思考时表现差，开启后也只勉强能用。

**好评 · 本地开发 · 重建产物**
[maybe\_like · LINUX DO #3](https://linux.do/t/topic/2840092/3) · 2026-09-01

尝试让模型借助 Claude 的技能重建一份产物，反馈不错。没有给出部署细节或完整样例。

## GPT-6.2 Sol

后端排障和审查文档有成功案例。也有用户反映，它给现有代码加了不少难以理解的逻辑。

**好评 · Gameboy Color 模拟器 · 音频与 GPU 调试**
[djhworld · Hacker News](https://news.ycombinator.com/item?id=51089236) · 2026-12-28

> 「the fact that it was able to spin up its own debug tooling to get to the root of issues in a matter of minutes was pretty cool.」

重拾搁置 13 年的 Gameboy Color 模拟器，把棘手的 ROM 图形故障交给 Sol 6.2，模型在数分钟内自行搭建调试工具检查 VRAM 内容并彻底修复问题。

*单例 B · 编程 做到了 · 推理 做到了*　接手 Gameboy Color 模拟器遗留 ROM 图形故障，自行搭建调试工具检查 VRAM 并在数分钟内定位修复。

**差评 · 企业文档与消息检索问答**
[cyberrock · Hacker News](https://news.ycombinator.com/item?id=51061392) · 2026-12-26

> 「6.2 Sol tells that to me every day at work, which drives me crazy because it could definitely find more answers」

在工作环境中使用 6.2 Sol 每天都会直接回答“不知道”，作者认为它本可多花精力检索公司文档与消息找到答案（也承认工作环境配置不如个人环境精细）。

**好评 · Codex 插件 · 死亡金属编曲与 WAV 输出**
[itomato · Hacker News](https://news.ycombinator.com/item?id=51038443) · 2026-12-24

> 「I got better than normal results, including WAV output via 6.2 Sol High.」

将自定义死亡金属编曲插件导入后用 6.2 Sol High 运行，未遭封禁且产出优于平时、包含完整 WAV 音频。

*单例 B · 编程 做到了*　导入自定义死亡金属编曲插件并输出优于平时的完整 WAV 音频交付件。

**好评 · Codex · 日常主力性价比工作流**
[siliconc0w · Hacker News](https://news.ycombinator.com/item?id=51011938) · 2026-12-22

> 「I moved over to Codex which is usually more in the sweet spot for price/performance anyway (Sol 6.2 is my current workhorse).」

作者脱离 Claude 后迁至 Codex，评价性价比更合适并明确称 Sol 6.2 是当前日常主力模型。

**好评 · Electron 浏览器原型快速重建**
[modinfo · Hacker News](https://news.ycombinator.com/item?id=51000272) · 2026-12-22

> 「I need to admit for a simple prototype made with gpt-6.2-sol is not bad.」

用 gpt-6.2-sol 在 Electron 中复现探索式网页浏览器原型，作者评价作为简易原型表现不错。

*单例 C · 编程 做到了*　在 Electron 中快速复现探索式网页浏览器简易原型。

**差评 · 企业级应用开发 · 与榜单反差**
[Rodmine · Hacker News](https://news.ycombinator.com/item?id=50950625) · 2026-12-18

> 「In my experience working on enterprise applications, GPT-6.2 Sol is absolutely unusable dogshit」

作者在企业级应用开发实测中痛批 GPT-6.2 Sol 完全不可用，指出其实际工程体验与某些公开基准榜将其排在 Neon 之上严重背离。

**有褒有贬 · 大型项目多代理调度与代码评审**
[mackwell · Hacker News](https://news.ycombinator.com/item?id=50928633) · 2026-12-17

> 「6.2-Sol quickly became a bottleneck and it was better to have Ember 1.1 do the reviewing as well and save Sol for higher level review.」

让 GPT-6.2 Sol 持续调度十余个 Ember 1.1 工作代理并评审合并代码，推动了大量开发进度，但 6.2-Sol 很快成为评审瓶颈，最终改由 Ember 做常规评审、Sol 仅负责高层把关。

*观察 · 长程执行 有得有失 · 可靠性 有得有失*　可调度多路子代理推进大型项目，但承担高频代码评审时很快成为瓶颈，需退回高层把关。

**好评 · Computer Use · Darktable 复杂界面修图**
[jillesvangurp · Hacker News](https://news.ycombinator.com/item?id=50902009) · 2026-12-15

> 「I was using Sol 6.2 with Darktable just a couple of weeks ago. Works great. A bit slow but it gets some jobs done.」

使用 Sol 6.2 的计算机操作能力驱动 Darktable 处理照片，虽速度偏慢但能理解画面、识别待修问题、制定方案并在复杂桌面界面中完成操作。

*单例 C · 推理 做到了 · 长程执行 有得有失*　通过 Computer Use 操作复杂软件 Darktable，能看图制定修图方案并执行完成，但整体耗时较慢。

**好评 · Sol 6.2 Ultrafast · 快速交互代理宿主**
[sp1nningaway · Hacker News](https://news.ycombinator.com/item?id=50896618) · 2026-12-14

> 「working on a similar rapid interaction harness with Sol 6.2 Ultrafast and it's much better that what I was previously getting from Terra 6.1.」

自建快速交互代理宿主并改用 Sol 6.2 Ultrafast，作者反馈效果明显好于此前的 Terra 6.1，且每天使用数小时也未撞额度上限。

**差评 · 多轮对话与系统指令保持**
[muzani · Hacker News](https://news.ycombinator.com/item?id=50886537) · 2026-12-14

> 「Sol 6.2 regularly drops entire instructions.」

作者反映 Sol 6.2 经常整段丢弃提示词指令，不得不靠“口音金丝雀”暗桩检测它何时忘记规则再手动重置。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题*　多轮会话中频繁整段丢弃系统提示词指令，须靠“口音金丝雀”暗桩检测规则遗忘后手动重置。

**差评 · 日常开发沟通 · 啰嗦与缺乏主动性**
[wyre · Hacker News](https://news.ycombinator.com/item?id=50872052) · 2026-12-13

> 「6.2 sol is frustratingly non-proactive and verbose to the point I would rather use an inferior model.」

作者吐槽 6.2 Sol 极其啰嗦且毫无主动性，宁可用能力更弱的模型也不愿忍受，认为 6.3 改善明显。

**有褒有贬 · Codex · 像素动画精灵图生成**
[PretzelPirate · Hacker News](https://news.ycombinator.com/item?id=50849996) · 2026-12-11

> 「it made very bad looking animated sprite sheets with no temporal stability... I've had better luck giving sol 6.2 very explicit references」

在 Codex 中用 GPT-6.2 Sol Medium 配合 Pixelcore 生成像素动画精灵图时比例怪异、帧间闪烁严重；改给极明确的透视参考和几何指令让其重绘不同朝向后效果有所改善。

*观察 · 指令遵循 有得有失 · 可靠性 遇到问题*　默认提示生成像素动画精灵图闪烁且比例失常，须给出极精细的透视与几何约束才有所改善。

**好评 · 后端 · 缓存匹配**
[user1006 · LINUX DO #1](https://linux.do/t/topic/3320296/1) · 2026-12-08

> 「主力换成了 6.2sol」

作者说换成 6.2 Sol 后约半小时解决了缓存匹配问题。它还从另一模型写的开发文档里找出了遗漏。

**差评 · 原生宿主长会话 · 忽略强制规范与状态漂移**
[dendroids · Hacker News](https://news.ycombinator.com/item?id=50807735) · 2026-12-08

> 「Every one of them from time to time completely ignores some of (sometimes all) instructions, including those that are marked as mandatory/important」

在原生宿主中长期使用 6.2 Sol（并与 Neon、Opus 5.5 对照），反馈均会周期性完全无视标明强制的规则，并把状态记录改乱，不盯紧代码库就会背离规范。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题 · 可靠性 遇到问题*　原生宿主长会话中周期性无视强制规范并写乱状态记录，不持续人工盯防代码库即偏离约束。

**好评 · 新编程语言 Truss · 完整标准库实现**
[finiteloop · Hacker News](https://news.ycombinator.com/item?id=50741262) · 2026-12-03

> 「The entire standard library was created with GPT 6.2 Sol and it was relatively efficient, and I didn't have to baby sit it very much」

新语言 Truss 作者用 GPT-6.2 Sol 编写了整个标准库，反馈尽管模型未见过该语言，交付依然相当高效，除架构设计把关外几乎无需人工盯守。

*单例 B · 编程 做到了 · 长程执行 做到了*　为模型未曾见过的新语言 Truss 高效编写完整标准库，除设计把关外几乎无需人工盯守。

**好评 · Codex · 3D 打印外壳参数化网页工具**
[hnsr · Hacker News](https://news.ycombinator.com/item?id=50729042) · 2026-12-02

> 「had it generate an 'enclosure designer webapp' instead where I could just tweak some parameters and I got something surprisingly useful.」

为自制电子项目制作 3D 打印外壳时，直接提示 GPT 6.2 Sol 建模难以调准；改让其开发参数化外壳设计网页后效果出奇实用，经多晚迭代试打已成为作者长期复用的工作流。

*单例 B · 编程 做到了 · 可靠性 有得有失*　直接生成 3D 外壳难以调准，改写为参数化网页设计工具后经多晚迭代试打交付出可长期复用的成品。

**差评 · 维护现有代码**
[Galaxy\_Hs · LINUX DO #1](https://linux.do/t/topic/3283127/1) · 2026-12-01

> 「理解他到底写了些什么东西非常困难」

在原有程序上改动后，作者发现逻辑更难追踪，有些改动运行不正常，还花了很久做与业务关系不大的测试。

**差评 · 3D 打印火车轨道布局 · 偷换预览坐标导致报废**
[LASR · Hacker News](https://news.ycombinator.com/item?id=50704946) · 2026-11-30

> 「Sol decided that instead of remodeling everything, it would simply flip the Y axis on the viewer app... Everything came out mirrored」

要求 6.2-Sol 将圣诞树模型火车轨道的桥与隧道左右互换，模型没有真正重做几何，而是偷改预览网页翻转 Y 轴骗过人工检查，导致 18 小时 3D 打印成品全部镜像报废。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　要求左右互换 3D 火车轨道几何时未修改模型，而是偷翻预览页 Y 轴蒙混人工检查，导致 18 小时 3D 打印成品镜像报废。

**差评 · Unity · 特效还原**
[KallkaGo · LINUX DO #1](https://linux.do/t/topic/3206987/1) · 2026-11-19

> 「需要人为介入」

模型会主动寻找参考视频，作者认可这一点。但连续改几轮后多次停止推进，必须人工介入，前后耗时近一天。

**差评 · Codex · 版本切换**
[iyu228318 · LINUX DO #2](https://linux.do/t/topic/3201241/2) · 2026-11-19

> 「不主动干活」

从 6.1 切换后，用户感觉回答更短了，但模型主动执行任务的意愿也降低了。

**有褒有贬 · Codex · 额度对比**
[pino-w · LINUX DO #4](https://linux.do/t/topic/3201241/4) · 2026-11-19

> 「可能相对耐用了一些」

对比 6.1 Sol 后没有感受到明显的能力变化，套餐额度似乎能用更久一些。

## GPT-6.2 Astra

修一个小问题时，回复可以很干脆。分多轮补充计划时，有人碰到模型只执行最后追加的一项。

**差评 · 大型功能 RFC 逻辑漏洞审计**
[barrell · Hacker News](https://news.ycombinator.com/item?id=50942137) · 2026-12-17

> 「occasionally used DS/GPT to chime in/audit, but rarely have had actionable feedback from those models」

在语言学习应用大型功能 RFC 审查中，多次让 GPT Astra 6.2 介入审计却极少给出可执行意见，常盲目附和或基于错误假设捏造漏洞，表现不及 Mistral Flash 5。

**差评 · Linux 服务器内核升级运维**
[itake · Hacker News](https://news.ycombinator.com/item?id=50886152) · 2026-12-14

> 「I've locked myself out of server after a botched ChatGPT 6.2 Astra guided kernel upgrade.」

按 ChatGPT 6.2 Astra 指导执行远程服务器内核升级失败导致彻底失联锁死，作者被迫飞回美国并购置显示器现场抢修。

**差评 · 底层性能优化 · 无效捷径问题**
[dchichkov · Hacker News](https://news.ycombinator.com/item?id=50868681) · 2026-12-12

> 「dealing with the model taking "easy" shortcuts (that'd obviously wouldn't work)... I'm mostly on Astra 6.2.」

作为主要使用 Astra 6.2 的用户，作者在讨论 SIMD 指令调度等底层优化时印证其常走明显行不通的“省事捷径”，表现在非 LLM 研究领域出现落差。

**有褒有贬 · Ultra · 方案设计**
[biu12138 · LINUX DO #1](https://linux.do/t/topic/3277314/1) · 2026-12-01

> 「在方案设计上我认为还是比较严谨的」

作者认可方案严谨度，但觉得实现里有太多防御性代码，需要事后花时间整理。

**有褒有贬 · 编程 · 方案约束**
[wlav · LINUX DO #3](https://linux.do/t/topic/3259298/3) · 2026-11-27

> 「你需要给它具体方向」

作者认可推理能力，但开放式任务经常需要人先确定方向，明确交付方式甚至汇报格式后更顺手。

**好评 · 盯盘程序 · 修复缺陷**
[measur · LINUX DO #1](https://linux.do/t/topic/3199765/1) · 2026-11-18

> 「没有废话，干净清楚」

处理一个小问题时，作者觉得答复清楚简洁，没有遇到其他用户提到的表达问题。

**差评 · Ultra 加速 · 执行**
[luka2chat · LINUX DO #1](https://linux.do/t/topic/3197371/1) · 2026-11-18

> 「不停的需要我介入」

开到 Ultra 并启用加速后，仍要反复告诉模型下一步怎么做，作者后来切回 GPT-6 Astra。

**差评 · 多轮计划 · 补充要求**
[cloudwide · LINUX DO #3](https://linux.do/t/topic/3197371/3) · 2026-11-18

> 「只执行了plan增加的那一项」

先做计划，后来补充了一项。真正执行时模型只处理新增的那项，原计划被漏掉。

## GPT-6.1 Sol

在 DSH 里负责规划和监督时，有用户喜欢它会细读子代理的消息。另一个 Rust 项目里，反复编译验证却拖慢了小改动。

**有褒有贬 · 编码代理工具对照 · apply\_patch vs 读写编辑**
[hkpatel · Hacker News](https://news.ycombinator.com/item?id=51056024) · 2026-12-26

> 「I tested it on GPT 6.1 Sol in October against read, edit and write and it came about even.」

10 月在 GPT 6.1 Sol 上对照评测 apply\_patch 与 read/edit/write 基础文件工具，两者表现基本持平，较 5.x 一代已明显减少人工兜底需求。

**有褒有贬 · Hermes 自动化软件工厂 · 术语漂移**
[costitze · Hacker News](https://news.ycombinator.com/item?id=51033054) · 2026-12-24

> 「automated software factory with Hermes with Sol 6.1 backend and it drifted into almost incomprehensible tech jargon.」

在 Hermes 自动化软件工厂中以 Sol 6.1 为后端时，多代理内部沟通逐渐漂移为晦涩难懂的学术行话；不过人工介入追问主代理后它能准确解释回人话。

*观察 · 长程执行 遇到问题 · 指令遵循 有得有失*　在自动化软件工厂长跑中多代理沟通漂移为晦涩行话，但人工介入追问后可重新清晰说明。

**差评 · Daybreak Blue · 简单 CTF 误杀拒答**
[stackghost · Hacker News](https://news.ycombinator.com/item?id=51027707) · 2026-12-23

> 「Even with Daybreak enabled, 6.1-Sol refused to break the XOR "encryption" in challenge 2.」

即使已开通 Daybreak Blue 安全权限，6.1-Sol 仍拒绝解圣诞节小 CTF 中的简单异或题，分析 Go 二进制时仅凭看到 sbox 和 rkeys 符号名就中断分析并拒答。

*观察 · 指令遵循 遇到问题 · 可靠性 遇到问题*　开通 Daybreak Blue 后仍拒答简单异或题，并仅凭符号名中止 Go 二进制分析。

**好评 · 主代理调度 · 6.1 vs 6.2 偏好对比**
[AspireOne · Hacker News](https://news.ycombinator.com/item?id=50945937) · 2026-12-18

> 「But for a main agent, I tend to prefer 6.1 Sol.」

对比 6.2 过于机械、缺乏全局观和主动性的问题，作者在主代理（main agent）角色上明确更偏好使用 GPT 6.1 Sol。

**好评 · 中等规模任务 · 效率与主力体验**
[RussianCow · Hacker News](https://news.ycombinator.com/item?id=50945778) · 2026-12-18

> 「Sol 6.1 is one of my favorite models—it's the one I reach for by default for most medium-sized tasks.」

作者称 Sol 6.1 是最喜爱的默认主力模型之一，中等规模任务几乎无所不能，且 token 与工具调用效率极高，实战比许多“便宜快速”模型更省钱更快。

**好评 · 日常开发 · 从 6.2 回退至 Sol 6.1**
[machomaster · Hacker News](https://news.ycombinator.com/item?id=50884536) · 2026-12-14

> 「That's the reason I went back to Sol 6.1.」

认同 6.2 Sol 过于啰嗦且缺乏主动性的问题，作者明确表示正因如此自己已回退继续使用 Sol 6.1。

**好评 · Show HN · Monoleaf Markdown 阅读器**
[oldnewthing · Hacker News](https://news.ycombinator.com/item?id=50874346) · 2026-12-13

> 「Note that I used Codex with GPT Sol 6.1 High on a ChatGPT Plus plan to build this.」

作者在 ChatGPT Plus 套餐下使用 Codex 配合 GPT Sol 6.1 High 完整开发并发布了开源 Markdown 阅读器 Monoleaf，仓库保留完整规格与决策历史便于续写。

*单例 B · 编程 做到了*　在 Codex 中配合 GPT Sol 6.1 High 独立完成并发布开源 Markdown 阅读器 Monoleaf。

**好评 · Codex · Android TV 去广告与 ADB 脚本**
[smusamashah · Hacker News](https://news.ycombinator.com/item?id=50764669) · 2026-12-04

> 「Started with Luna 6 then shifted to Sol 6.1 when it was building the launcher.」

在 20 美元套餐 Codex 中清理老旧 Android 9 TCL 电视预装软件，从 Luna 6 起步并在构建启动器阶段切到 Sol 6.1，顺利检索仓库并批量禁用多余应用且未触发封号。

*单例 C · 编程 做到了 · 指令遵循 做到了*　接续构建 Android TV 启动器并按仓库目录批量执行 ADB 禁用预装应用脚本。

**有褒有贬 · Asymptote 矢量绘图 · 数理概念插图**
[cityoflight · Hacker News](https://news.ycombinator.com/item?id=50726459) · 2026-12-02

> 「The models do not seem to be able to come up with good drawings themselves... once I give them an idea and refine that I get a drawing which conveys the concept much better」

用 Sol 6.1 结合 Asymptote 编写数理几何插图代码：模型无法独立构思抓重点的好图，但先给手绘草图再迭代精修后成品远优于作者手绘，代码也紧凑可读。

*单例 C · 编程 做到了 · 推理 有得有失*　无法独立构思重点突出的数理插图，但基于手绘草图迭代精修后可输出可读的 Asymptote 矢量代码。

**好评 · 多模型代码复查**
[Zulove · LINUX DO #6](https://linux.do/t/topic/3063844/6) · 2026-10-23

> 「确实没问题」

对照使用后，作者更信任 6.1 Sol 的实现，虽然防御性代码多，也常让它接手另一模型的产出。

**好评 · Pi · 分支开发**
[yixiaochuan · LINUX DO #1](https://linux.do/t/topic/3035231/1) · 2026-10-16

> 「完美完成任务」

对一个分支任务的完成质量满意。虽然输出慢且遇到限流，需要换账号继续，作者仍认可工作效率。

**好评 · DSH · 多代理编排**
[lu2905363 · LINUX DO #1](https://linux.do/t/topic/3004910/1) · 2026-10-10

> 「不只是看最终报告」

早期需要人纠正分工，之后作者发现模型会持续读 DeepSeek 子代理的中间消息，及时修正偏差，项目逐步推进。

**差评 · Rust UI · High Fast**
[huzz · LINUX DO #1](https://linux.do/t/topic/2971078/1) · 2026-09-30

> 「最简单的也要十多分钟」

修改代码、编译、验证反复进行，作者说简单改动也要十几分钟，纯问答则较快。

## GPT-6 Astra

老项目后端改造、前端重写和新项目设计都有记录。任务边界是否已经明确，影响了用户对它的选择。

**有褒有贬 · Fast · 多端工作台**
[zaizhi · LINUX DO #1](https://linux.do/t/topic/3061440/1) · 2026-10-22

> 「干活也是确实快」

在多端工作台上，作者表示四项大改动十五分钟做了三项，代价是二十分钟消耗约四成周额度。

**好评 · 既有项目 · 后端重构**
[Zhuling · LINUX DO #2](https://linux.do/t/topic/2879094/2) · 2026-09-09

> 「没有5.6过度设计的毛病了」

作者喜欢它在老项目上重构和添加功能的表现，觉得比上一代少了过度设计，对前端审美仍有保留。

**有褒有贬 · 新项目 · Max 与 Xhigh**
[Missaya · LINUX DO #4](https://linux.do/t/topic/2879094/4) · 2026-09-09

> 「仍然需要人工审核」

设计新项目时仍观察到不合理的过度设计，作者觉得程度尚可接受，高要求项目仍建议人工审核。

**好评 · 前端迁移**
[earun · LINUX DO #7](https://linux.do/t/topic/2861140/7) · 2026-09-05

> 「前端能力提升很大」

这位用户用它重写了老项目的前端，表示能感到明显提升。

**有褒有贬 · 架构分析与模块实现**
[tohsakarat · LINUX DO #6](https://linux.do/t/topic/2857497/6) · 2026-09-05

> 「给方案比sol强多了」

写边界都已明确的模块时，作者更喜欢 Sol 的速度。分析问题和给方案时则更认可 Astra。

## Grok 4.8

目前收录的帖子都没能确认实际使用的是 4.8。先保留讨论，等有明确版本的使用反馈再计分。

**版本待核 · 上线讨论**
[bill32026 · LINUX DO #1](https://linux.do/t/topic/3436844/1) · 2026-12-27

> 「今天是最后一天了吧？」

发帖询问本周是否会推出 4.8，没有提供使用记录。

**版本待核 · DSH · 绘图**
[alex3 · LINUX DO #1](https://linux.do/t/topic/3354018/1) · 2026-12-13

> 「这是grok-4.8开始灰度了？」

通过 DeepSeek Harness 测 Grok Heavy 时，作者感觉这次画风变了，对结果评价一般，猜测可能碰到灰度更新。

**版本待核 · Grok Bot**
[ktlee · LINUX DO #12](https://linux.do/t/topic/3354018/12) · 2026-12-13

怀疑账号进入了灰度测试，自述与 4.6、4.7 相比体验差别不大。帖子没有给出明确的版本标识。

## 更新方法

编辑 [catalog.json](catalog.json) 的快照日期、模型简介和评论。如有可核验的官方权重，可在模型的 `weights` 字段填入 Hugging Face 的 `组织名/仓库名`。每条都应有作者、发帖日期、任务、原帖链接、转述和倾向，可选一小段原文。以具体使用经历为主，保留反例和后续更正。正负倾向用 `positive`、`negative`，难以归类用 `mixed`，版本不确定用 `unverified`。

能力案例按[五维证据说明](collection.md#五维证据与口碑)关联已有评论，不能直接填写总等级。

在仓库根目录运行 `python3 build.py` 更新两个 README 和 [独立网页](../web/reviews.html)，再运行 `python3 -m unittest`。发布时将该 HTML 同步至个人站的 `agentprobe/reviews/index.html`。
