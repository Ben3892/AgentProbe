# 模型能力与口碑 · 社区评论

[交互筛选](https://ben3892.github.io/agentprobe/reviews/) · [原始数据](catalog.json) · [返回 AgentProbe](../README.md) · 快照 2026-12-31

[每日采集与审核](collection.md) · [候选池](https://github.com/Ben3892/AgentProbe/tree/review-inbox) · [运行记录](https://github.com/Ben3892/AgentProbe/actions/workflows/community-reviews.yml)

选取公开社区的实际使用反馈，按作者对该次体验的态度标注。样本包含工具、服务渠道和订阅额度的影响，不能代表全站用户或模型能力排名。收录官方模型卡的版本附权重链接，使用许可请查阅原卡。未附链接的版本未作开放性判断。

少于 30 条明确好评或差评的版本暂不定口碑等级。

### 按任务选模型

每行展示一组用户报告的成果与局限。能力由 AI 按任务标注，未做统一环境复现。点击版本可筛选定级依据和五维表现。

| 版本 | 能力初评 | 适合先试 | 有人做到了什么 | 哪一步可能卡住 |
|---|---|---|---|---|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | B | 小修复和插件开发 | [一次故障排查中，1214 约半小时修好，作者在另一台电脑用 Kimi 约 5 分钟完成。](https://linux.do/t/topic/3441528/87) | [用户只问故障原因，模型却越过已有约定直接改了代码。](https://linux.do/t/topic/3450916/1) |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | C | 本地分工与小功能 | [Neon 规划并拆出 15 个子代理任务，Qwen4 写代码和自检，约 3.5 小时完成动画播放器。](https://linux.do/t/topic/3318183/1) | [一位开发者用 OpenCode 重放九个历史缺陷，27 次尝试中有 10 次没交出修复。使用自制量化版，每次限 80 步。](https://www.reddit.com/r/LocalLLaMA/comments/1ycylh7/qwen435ba3b_as_a_coding_agent_clean_fixes_but/) |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | B | 需求拆解和交互原型 | [和 Opus 讨论后，Neon 多代理约两小时做出看盘、画线和指标界面，尚未接入交易模块。](https://linux.do/t/topic/3288546/13) | [一位用户在老项目里小修很顺利，几次从零开工却只得到框架，最后换模型重做。](https://linux.do/t/topic/3288546/1) |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | B | 疑难定位和独立审查 | [并发限制在部分场景失效，Carbon 自查没定位，换 Astra 后找到了原因。](https://linux.do/t/topic/3410735/35) | [手机相册功能多次返工，用户指出图片预览和视频播放过于简单后才补齐。](https://linux.do/t/topic/3441587/6) |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | B | 跨模块排错和复核 | [游戏装备看似没生效。约 11 分钟后定位到客户端显示问题，团队复核了最小修复方案。](https://linux.do/t/topic/3363540/1) | [有用户称批量替换后报错从 119 个升至近万，修到约五千个时功能仍未恢复。](https://www.reddit.com/r/DeepSeek/comments/1ym1891/somehow_deepseek_is_too_lazy_and_broke_things/) |

按用户报告的任务难度和介入程度初评。S 至 C 取至少两位作者在不同主题中达到或超过的最高档。单次出彩不升档。D 需要至少两位作者在不同主题中报告简单任务反复纠正仍失败，且没有 C 或以上的交付案例。证据不足就暂缓定级。五维记录每条评论中的具体表现，可跨维，不能相加或当作成功率。口碑票数不参与能力计算。

**S** 能独立完成复杂项目或长程疑难任务，有外部验收记录　**A** 能承担主要开发工作，少量监督即可交付　**B** 能完成边界明确的功能或独立交付物　**C** 适合局部修改、辅助编码和拆好的子任务　**D** 简单任务也需反复纠正，仍难可靠交付

### 五维任务证据

依次为做到了 / 有得有失 / 遇到问题的案例数，— 表示未收录。点版本查看分项原帖。目标为每版 50–100 条明确评价，能力证据另外标注。

| 版本 | 编程 | 推理 | 指令遵循 | 长程执行 | 可靠性 | 明确评价 |
|---|---:|---:|---:|---:|---:|---:|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | 5 / 0 / 0 | 2 / 1 / 1 | 2 / 0 / 3 | 2 / 0 / 2 | 1 / 2 / 1 | 19 / 50 |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | 7 / 2 / 0 | 2 / 1 / 0 | 2 / 0 / 3 | 4 / 1 / 5 | 0 / 7 / 4 | 12 / 50 |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | 3 / 1 / 2 | 6 / 1 / 1 | 1 / 0 / 2 | 1 / 0 / 2 | 2 / 1 / 6 | 22 / 50 |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | 3 / 1 / 2 | 3 / 1 / 1 | 4 / 1 / 7 | 1 / 0 / 4 | 0 / 1 / 7 | 22 / 50 |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | 3 / 0 / 1 | 4 / 0 / 1 | 1 / 0 / 4 | 1 / 0 / 2 | 3 / 0 / 3 | 24 / 50 |

### 各版本口碑

| 模型 | 记录 | 好评 / 差评 | 有褒有贬 | 版本待核 | 口碑 | 能力初评 | 官方权重 |
|---|---:|---:|---:|---:|---|---|---|
| [Kimi K3.2 Flash](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-2-flash) | 25 | 14 / 5 | 4 | 2 | 暂不定级 | B | — |
| [Qwen4-35B-A3B](https://ben3892.github.io/agentprobe/reviews/#qwen4-35b-a3b) | 25 | 8 / 4 | 12 | 1 | 暂不定级 | C | [模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| [Claude Opus 5.5](https://ben3892.github.io/agentprobe/reviews/#claude-opus-5-5) | 6 | 2 / 3 | 1 | 0 | 暂不定级 | 待补证据 | — |
| [Gemini 4 Neon](https://ben3892.github.io/agentprobe/reviews/#gemini-4-neon) | 27 | 14 / 8 | 5 | 0 | 暂不定级 | B | — |
| [GPT-6.3 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-3-astra) | 31 | 11 / 11 | 9 | 0 | 暂不定级 | B | — |
| [DeepSeek V4.1 Flash 1214](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1214) | 30 | 12 / 12 | 6 | 0 | 暂不定级 | B | [模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| [GLM-5.4](https://ben3892.github.io/agentprobe/reviews/#glm-5-4) | 5 | 2 / 1 | 2 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/zai-org/GLM-5.4) |
| [MiniMax M4](https://ben3892.github.io/agentprobe/reviews/#minimax-m4) | 9 | 2 / 4 | 3 | 0 | 暂不定级 | 待补证据 | — |
| [Step-5](https://ben3892.github.io/agentprobe/reviews/#step-5) | 4 | 2 / 0 | 2 | 0 | 暂不定级 | 待补证据 | — |
| [Kimi K3.1 Pro](https://ben3892.github.io/agentprobe/reviews/#kimi-k3-1-pro) | 4 | 2 / 1 | 1 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) |
| [GLM-5.3](https://ben3892.github.io/agentprobe/reviews/#glm-5-3) | 6 | 3 / 1 | 1 | 1 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/zai-org/GLM-5.3) |
| [DeepSeek V4.1 Flash 1017](https://ben3892.github.io/agentprobe/reviews/#deepseek-v4-1-flash-1017) | 4 | 0 / 1 | 3 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |
| [Qwen3.8-27B](https://ben3892.github.io/agentprobe/reviews/#qwen3-8-27b) | 4 | 2 / 1 | 1 | 0 | 暂不定级 | 待补证据 | [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) |
| [GPT-6.2 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-sol) | 5 | 1 / 3 | 1 | 0 | 暂不定级 | 待补证据 | — |
| [GPT-6.2 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-2-astra) | 5 | 1 / 2 | 2 | 0 | 暂不定级 | 待补证据 | — |
| [GPT-6.1 Sol](https://ben3892.github.io/agentprobe/reviews/#gpt-6-1-sol) | 4 | 3 / 1 | 0 | 0 | 暂不定级 | 待补证据 | — |
| [GPT-6 Astra](https://ben3892.github.io/agentprobe/reviews/#gpt-6-astra) | 5 | 2 / 0 | 3 | 0 | 暂不定级 | 待补证据 | — |
| [Grok 4.8](https://ben3892.github.io/agentprobe/reviews/#grok-4-8) | 3 | 0 / 0 | 0 | 3 | 暂不定级 | 待补证据 | — |

## 怎么读这些评价

每个平台的同一账号对同一版本只收一条，合并追评。好评率为好评数除以好评与差评之和，百分比向下取整。有褒有贬、版本待核的记录只展示。近 7 天含快照当天，按原帖日期统计。少于 30 条明确好评或差评时只展示条数，口碑暂不定级。30 至 99 条为初步评价。好评率 80% 起为好评，70% 起为多半好评，40% 起为褒贬不一，20% 起为多半差评，其余为差评。至少 100 条且达到 80% 或低于 20% 时分别为特别好评、特别差评。至少 500 条且达到 95% 或低于 5% 时分别为好评如潮、差评如潮。

这是 AgentProbe 的小样本分级。帖子标题和正文用于识别版本，未独立核验后端路由。论坛点赞、跑分和本站脚本回放不计入。引号内保留原文，其他内容是中文转述。链接指向原帖、楼层或 Reddit 讨论串，可按账号查找回复。

2026-12-31 补充的五款模型案例由 AI 逐帖阅读 LINUX DO 和 Reddit 后转述。明确限定版本的主题内，直接回应同一模型的评论按主题归类。区分不清的版本只作线索。相同作者的跨模型对照可出现在多个版本下。候选池的自动倾向标签不参与计票。

2026-12-28 扩充时以模型版本名搭配「使用」「体验」「编程」「项目」等检索公开帖子，保留任务、渠道和作者后续补充。早期样本也包含定向查找的失败案例。收录范围受搜索结果影响，未遍历全部楼层。跨模型比较按涉及的版本分别记录，网页可展开同帖对照。

## Kimi K3.2 Flash

目标写清楚时，适合快速改一处、补一个功能。只想问原因时，要明确是否允许动代码。

**建议验收方式**　先只读定位，再限定可写文件，确认最小改动和回归测试。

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

**好评 · 本地 IQ3 · 画面与动作**
[Aikaid · LINUX DO #1](https://linux.do/t/topic/3340865/1) · 2026-12-11

作者在 RTX 4090 上用 DSH 测试绘图，认为鸟的动作和细节基本正常，认可这套配置在非工程任务中的实用性。

*单例 C · 指令遵循 做到了*　完成指定动作和绘图细节，范围较小。

**有褒有贬 · 本地 IQ3 · 工程修改**
[beibeizi · LINUX DO #1](https://linux.do/t/topic/3340215/1) · 2026-12-11

> 「但效率有点低」

在 3080 上修改工程和做绘图任务，作者认可产物质量，虽然每秒生成约 70 至 80 个 token，单个问题经常仍要等二十多分钟。

*单例 C · 编程 做到了*　已有工程上的局部修改获得认可。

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

**好评 · 语音工作流 · 多代理修复**
[\_rick\_sanchez\_c\_137\_ · Reddit](https://www.reddit.com/r/AntigravityGoogle/comments/1yu0scc/neon_mogs_astra_63_hard_its_not_even_a_joke/) · 2026-12-26

用户把语音活动检测和轮次判断问题交给 Neon 与 Helium 代理协作，报告很快完成修复，还能切换供应商和本地模型。无法拆分各代理贡献。

*观察 · 编程 做到了 · 可靠性 做到了*　多代理共同修复语音工作流，无法归到单一执行者。

**有褒有贬 · 两次故障 · 交叉排查**
[whl2606555 · LINUX DO #36](https://linux.do/t/topic/3410735/36) · 2026-12-23

Neon 曾三分钟修好 6.3 Astra 没定位的问题。换一次故障却卡了一上午，最后由对方一轮解决。

*观察 · 推理 有得有失 · 可靠性 有得有失*　两次故障定位结果相反。

**好评 · 网站开发 · 原因分析**
[feek · LINUX DO #37](https://linux.do/t/topic/3410735/37) · 2026-12-23

作者在自己的网站项目中更喜欢 Neon，认为它能较快抓住问题核心。没有给出其他任务上的比较。

**差评 · 代码质量 · 复核**
[PQguanfang · LINUX DO #24](https://linux.do/t/topic/3375249/24) · 2026-12-17

作者尝试后发现生成的代码中有明显缺陷，交给其他模型重写，此后只让 Neon 先出方案和提示词。

*观察 · 编程 遇到问题 · 可靠性 遇到问题*　错误实现最后由其他模型重写。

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

**差评 · 主代理 · 中途追加要求**
[accx · LINUX DO #31](https://linux.do/t/topic/3456297/31) · 2026-12-30

作者多次尝试让 Astra 统筹任务，发现中途补充想法后，它容易集中处理最新一句，主线反而停了。

*观察 · 长程执行 遇到问题 · 指令遵循 遇到问题*　中途补充信息后，主线需求容易被挤掉。

**差评 · 多轮项目 · 规则保持**
[RandallCabbage · Reddit](https://www.reddit.com/r/ChatGPT/comments/1yx3v65/astra_63_constantly_breaking_rules_getting/) · 2026-12-30

用户持续一周反复要求模型保存并遵守约定，模型答应后仍多次偏离规则，项目主线几乎没有推进。

*观察 · 指令遵循 遇到问题 · 长程执行 遇到问题*　反复提醒仍未能长期维持项目规则。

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

**好评 · Blender · 视频制作**
[JLeeee · LINUX DO #1](https://linux.do/t/topic/3440026/1) · 2026-12-27

> 「这种感觉真不一样」

平时主要用编程代理，这次借助 Astra 和 Blender 完成了家庭纪念视频，对最终渲染效果很满意。

*单例 B · 指令遵循 做到了*　用户借助 Blender 完成了目标视频。

**差评 · 语音工作流 · 接口联调**
[\_rick\_sanchez\_c\_137\_ · Reddit](https://www.reddit.com/r/AntigravityGoogle/comments/1yu0scc/neon_mogs_astra_63_hard_its_not_even_a_joke/) · 2026-12-26

作者已讨论过语音活动检测等需求，但 Astra 的实现仍没接好检测逻辑，轮次判断也有问题，改用其他模型处理。

*观察 · 编程 遇到问题 · 指令遵循 遇到问题*　语音检测与轮次判断未按讨论结果接通。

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

**好评 · 着色器改造 · 兼容性检查**
[paring · LINUX DO #32](https://linux.do/t/topic/3375249/32) · 2026-12-17

修改原有着色器后，用户交给 Neon 复核，只挑出少量浏览器兼容和降级问题。作者认可这次改造，同时提醒仍要查漏项。

*单例 B · 编程 做到了 · 可靠性 有得有失*　完成既有着色器改造，复核还发现兼容性边界。

**好评 · 修复与交叉审查**
[hiio · LINUX DO #35](https://linux.do/t/topic/3375249/35) · 2026-12-17

作者几次交换 Astra 和 Neon 的修复、评审角色。Astra 仍能指出 Neon 的问题，反向评审最后没有新问题。帖子未给出独立测试。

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

## DeepSeek V4.1 Flash 1214

有日志、复现步骤和验收条件时，值得拿来追根因、做第二轮审查。批量修改要分批验收。

**建议验收方式**　先复现，再小批修改。保留回归用例，按实际行为验收。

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

**差评 · 硬件资料查询**
[logic443355 · LINUX DO #1](https://linux.do/t/topic/3428394/1) · 2026-12-25

> 「它在试图找到厂家的图纸或说明文件」

想确认插头的 1 号针脚。模型认出型号后继续找厂家文件，作者认可核实的价值，但觉得简单问题也这样查太耗费。

*观察 · 推理 做到了*　查找厂家文件核对针脚，用户不满意耗时。

**有褒有贬 · CSV 仪表盘**
[Kar\_tolina · Reddit](https://www.reddit.com/r/opencode/comments/1ytfilb/kimi_k32_flash_vs_hy41_flash_vs_deepseek_v41/) · 2026-12-25

同一需求下，它额外做了数据导出，但用了 35 分 12 秒。作者猜测与频繁调用工具有关，帖子没有提供调用日志。

*单例 B · 编程 做到了*　仪表盘增加了导出功能，耗时另计。

**好评 · 日常编程与设计沟通**
[capsid · Reddit](https://www.reddit.com/r/DeepSeek/comments/1ysmcsm/just_tried_deepseek_flash_41_1214_after_a_couple/) · 2026-12-24

长期用其他快速模型的开发者换到 1214 后，觉得代码和设计更容易理解，接受纠正时也会提出反对意见，已将它用于日常开发。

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

**好评 · 持续开发 · 多轮协作**
[wejack959 · LINUX DO #3](https://linux.do/t/topic/3333925/3) · 2026-12-10

> 「用着相对稳一些」

和 M4 一起用时，觉得 K3.1 Pro 相对稳，虽然速度偏慢，开发任务还是更常交给它。

**好评 · Kimi Code Max · Three.js**
[ruojin · LINUX DO #1](https://linux.do/t/topic/3231570/1) · 2026-11-24

> 「光照自然」

约二十分钟完成雨夜庭院。作者认为光照和风格控制不错，交互正常，指出屋檐附近一排水滴位置偏高。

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

**有褒有贬 · DSH High · Three.js**
[ruojin · LINUX DO #1](https://linux.do/t/topic/3231570/1) · 2026-11-24

> 「控制器完美」

57 分钟完成雨夜庭院，作者满意交互控制和自动旋转，但部分光源方向、涟漪及发光效果不自然。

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

**好评 · 后端 · 缓存匹配**
[user1006 · LINUX DO #1](https://linux.do/t/topic/3320296/1) · 2026-12-08

> 「主力换成了 6.2sol」

作者说换成 6.2 Sol 后约半小时解决了缓存匹配问题。它还从另一模型写的开发文档里找出了遗漏。

**差评 · 维护现有代码**
[Galaxy\_Hs · LINUX DO #1](https://linux.do/t/topic/3283127/1) · 2026-12-01

> 「理解他到底写了些什么东西非常困难」

在原有程序上改动后，作者发现逻辑更难追踪，有些改动运行不正常，还花了很久做与业务关系不大的测试。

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
