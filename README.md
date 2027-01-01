# AgentProbe · 社区评论候选池

2027-01-01 UTC · 新增 387 条 · 合并同文 0 条 · 已处理 1 条 · 当前 2175 个链接，归为 1909 组

**384 组第一人称体验待核**。自动标签仅供查找，所有候选均未计票。

[审核说明](https://github.com/Ben3892/AgentProbe/blob/main/reviews/collection.md) · [滚动周报](weekly.md) · [行为线索](probes.json) · [快照](state.json) · [运行记录](https://github.com/Ben3892/AgentProbe/actions/runs/53078391840)

| 来源 | 从何日检索 | 状态 | 查询 | 读取 | 命中 | 触及上限 |
|---|---|---|---:|---:|---:|---:|
| GitHub Issues | 2026-12-29 | ok  | 51 | 1007 | 77 | 31 |
| GitHub Discussions | 2026-12-29 | ok  | 2 | 78 | 8 | 2 |
| Hacker News | 2026-12-29 | ok  | 48 | 621 | 447 | 0 |
| V2EX | 2026-12-03 | skipped  | 0 | 0 | 0 | 0 |

读取和命中按去重前的帖子与回复统计。触及上限说明只读取了部分结果。skipped 表示未配置，partial 或 failed 表示有请求失败。

有任务且有正负倾向的体验共 54 组。Hacker News 官方接口复查了 50 条，其中 50 条作者、日期、编号与清洗后正文均一致。倾向仍需人工判断。

## 优先审核

按每组最新一条筛选，最多列出 50 组，已复查一致的排在前面。本表是下方体验组的子集。初筛会漏掉含蓄、讽刺或褒贬并存的评价。

| 版本 | 任务 | 倾向初筛 | 官方接口复查 | 原帖 | 编号 |
|---|---|---|---|---|---|
| deepseek-v4-1-flash-1214 | agent, coding | positive | 一致 | [Hacker News · 2027-01-01](https://news.ycombinator.com/item?id=51141209) | cdf5af28b0b8f347c8d1971b |
| claude-opus-5-5 | coding | negative | 一致 | [Hacker News · 2027-01-01](https://news.ycombinator.com/item?id=51140578) | 463e31a44005d9a28f6dc6ee |
| gpt-6-3-astra | agent, design | positive | 一致 | [Hacker News · 2026-12-31](https://news.ycombinator.com/item?id=51139071) | f8cf78069a559bb2cfa3e2c7 |
| gpt-6-3-astra | coding | positive | 一致 | [Hacker News · 2026-12-31](https://news.ycombinator.com/item?id=51137543) | f337c43fcdbda224da1dee7c |
| gpt-6-3-astra | agent, coding | negative | 一致 | [Hacker News · 2026-12-31](https://news.ycombinator.com/item?id=51140300) | b5e1b6468bbfccd5dd5b191c |
| claude-opus-5-5 | coding, design | positive | 一致 | [Hacker News · 2026-12-31](https://news.ycombinator.com/item?id=51137049) | 18e021fbaa6f2c672f27fa33 |
| gpt-6-2-sol | coding | negative | 一致 | [Hacker News · 2026-12-31](https://news.ycombinator.com/item?id=51127892) | 042673f1c32623f2be1c3079 |
| deepseek-v4-1-flash-1214 | agent, coding, research | positive | 一致 | [Hacker News · 2026-12-30](https://news.ycombinator.com/item?id=51121813) | 4c26c9e9b4ff64e14f9d3670 |
| gpt-6-3-astra | coding | negative | 一致 | [Hacker News · 2026-12-30](https://news.ycombinator.com/item?id=51118936) | 141849cf50976de9b49e64db |
| deepseek-v4-1-flash-1214 | agent, coding | negative | 一致 | [Hacker News · 2026-12-29](https://news.ycombinator.com/item?id=51106160) | dce474aaebc413490c7f4cc0 |
| qwen4-35b-a3b | agent | positive | 一致 | [Hacker News · 2026-12-28](https://news.ycombinator.com/item?id=51095006) | da1b01e0c428a5ae6e1a70df |
| qwen4-35b-a3b | agent | positive | 一致 | [Hacker News · 2026-12-28](https://news.ycombinator.com/item?id=51083179) | a93033e93b08a858870f0203 |
| gpt-6-3-astra | agent, coding, design | positive | 一致 | [Hacker News · 2026-12-28](https://news.ycombinator.com/item?id=51095705) | 54d4ca4533d404fe7a512c9d |
| gemini-4-neon | design | positive | 一致 | [Hacker News · 2026-12-27](https://news.ycombinator.com/item?id=51071576) | 17c72b47372e0a6a6d2a47bf |
| gpt-6-3-astra | agent, coding | positive | 一致 | [Hacker News · 2026-12-26](https://news.ycombinator.com/item?id=51065451) | b07af35e52e4c4f9b6be8b4a |
| claude-opus-5-5 | coding | positive | 一致 | [Hacker News · 2026-12-26](https://news.ycombinator.com/item?id=51055738) | 8cd826de425ac5ad2fdf6110 |
| claude-opus-5-5 | research | positive | 一致 | [Hacker News · 2026-12-26](https://news.ycombinator.com/item?id=51066164) | 500bd1ad942e277dcb27356e |
| claude-opus-5-5 | agent, research | negative | 一致 | [Hacker News · 2026-12-25](https://news.ycombinator.com/item?id=51054291) | f1562dc77672cb9cf0f3bad6 |
| deepseek-v4-1-flash-1214 | agent, coding, design | negative | 一致 | [Hacker News · 2026-12-25](https://news.ycombinator.com/item?id=51047976) | b4fd6b894f00582a07c5635b |
| gpt-6-3-astra | research | positive | 一致 | [Hacker News · 2026-12-25](https://news.ycombinator.com/item?id=51044480) | 723f95da939c47b838a0147b |
| qwen4-35b-a3b | agent, coding | positive | 一致 | [Hacker News · 2026-12-25](https://news.ycombinator.com/item?id=51051134) | 18f22418283ca9b55e47016c |
| gpt-6-3-astra | agent | negative | 一致 | [Hacker News · 2026-12-24](https://news.ycombinator.com/item?id=51032828) | 9b4b840053291afb663599cb |
| qwen4-35b-a3b | coding | positive | 一致 | [Hacker News · 2026-12-24](https://news.ycombinator.com/item?id=51042136) | 85a3a2e91867e1f1e225abec |
| qwen4-35b-a3b | coding | positive | 一致 | [Hacker News · 2026-12-24](https://news.ycombinator.com/item?id=51044283) | 6b57b5d934c114f59f8253e4 |
| deepseek-v4-1-flash-1017 | agent, coding | negative | 一致 | [Hacker News · 2026-12-24](https://news.ycombinator.com/item?id=51044182) | 1f91fd319f509778f015608a |
| claude-opus-5-5 | coding | positive | 一致 | [Hacker News · 2026-12-23](https://news.ycombinator.com/item?id=51025969) | b6b9a10cc5265e47da3f7b22 |
| kimi-k3-1-pro | coding | positive | 一致 | [Hacker News · 2026-12-23](https://news.ycombinator.com/item?id=51029018) | 9add81a8062c9fb8e59f3680 |
| deepseek-v4-1-flash-1214 | coding | positive | 一致 | [Hacker News · 2026-12-23](https://news.ycombinator.com/item?id=51018811) | 6fd5fd5c8bf31690015e9f32 |
| qwen4-35b-a3b | research | negative | 一致 | [Hacker News · 2026-12-23](https://news.ycombinator.com/item?id=51024762) | 62450c2e75ed7520900155ae |
| deepseek-v4-1-flash-1214 | agent, coding | positive | 一致 | [Hacker News · 2026-12-23](https://news.ycombinator.com/item?id=51022828) | 50b828667d271484ab314726 |
| gpt-6-3-astra | agent, coding, research | positive | 一致 | [Hacker News · 2026-12-22](https://news.ycombinator.com/item?id=51006234) | c692e3cda6fea78eeb9e31d0 |
| gpt-6-2-astra | research | positive | 一致 | [Hacker News · 2026-12-22](https://news.ycombinator.com/item?id=51015765) | 91e9ba1742282452f5f2012a |
| claude-opus-5-5 | agent, coding | positive | 一致 | [Hacker News · 2026-12-22](https://news.ycombinator.com/item?id=51012039) | 54e8fe4d2b67e3300a794cea |
| claude-opus-5-5 | design | negative | 一致 | [Hacker News · 2026-12-22](https://news.ycombinator.com/item?id=51008401) | 0d74d8f7f240cc5a362e3744 |
| deepseek-v4-1-flash-1214 | research | negative | 一致 | [Hacker News · 2026-12-21](https://news.ycombinator.com/item?id=50992738) | e6a8260adfefb8338aa081eb |
| gpt-6-3-astra | agent, coding, design | positive | 一致 | [Hacker News · 2026-12-21](https://news.ycombinator.com/item?id=50998920) | d1ee4dc92878cff606213cb2 |
| gpt-6-3-astra | coding | negative | 一致 | [Hacker News · 2026-12-21](https://news.ycombinator.com/item?id=50996373) | 1987afbe10bd551f1cb9722c |
| kimi-k3-1-pro | agent, coding | negative | 一致 | [Hacker News · 2026-12-21](https://news.ycombinator.com/item?id=50993294) | 161254261d48cf84ee60e513 |
| deepseek-v4-1-flash-1214 | research | negative | 一致 | [Hacker News · 2026-12-20](https://news.ycombinator.com/item?id=50971818) | f89fc8af453660b0c2885da3 |
| deepseek-v4-1-flash-1214 | agent | positive | 一致 | [Hacker News · 2026-12-20](https://news.ycombinator.com/item?id=50977408) | d8d770eb14cdb987301e86e6 |
| deepseek-v4-1-flash-1214 | coding, research | positive | 一致 | [Hacker News · 2026-12-20](https://news.ycombinator.com/item?id=50982535) | 1db12a9b90b4626976c4a48d |
| qwen3-8-27b | agent, research | negative | 一致 | [Hacker News · 2026-12-20](https://news.ycombinator.com/item?id=50976297) | 09e3751afc4c62958c70f459 |
| gpt-6-3-astra | agent | negative | 一致 | [Hacker News · 2026-12-19](https://news.ycombinator.com/item?id=50964463) | 4cd387d033e931f2731c464e |
| gpt-6-2-sol | agent | positive | 一致 | [Hacker News · 2026-12-15](https://news.ycombinator.com/item?id=50902009) | cded2789ccd2d85a9b4eede3 |
| gpt-6-3-astra | research | positive | 一致 | [Hacker News · 2026-12-14](https://news.ycombinator.com/item?id=50883791) | 3464c74b14be5dd1b139cc75 |
| gpt-6-3-astra | agent | positive | 一致 | [Hacker News · 2026-12-12](https://news.ycombinator.com/item?id=50870889) | 105bcb86753e4182ca3a10f3 |
| gpt-6-2-sol | coding | positive | 一致 | [Hacker News · 2026-12-11](https://news.ycombinator.com/item?id=50849996) | 99aa3e34ddb900e5c6e42e60 |
| qwen3-8-27b | agent, coding | positive | 一致 | [Hacker News · 2026-12-07](https://news.ycombinator.com/item?id=50791490) | 5be4b2812064641e81313cc5 |
| gpt-6-2-sol | agent | positive | 一致 | [Hacker News · 2026-12-07](https://news.ycombinator.com/item?id=50795459) | 2968300449c12e910b9cf897 |
| qwen3-8-27b | agent | positive | 一致 | [Hacker News · 2026-12-06](https://news.ycombinator.com/item?id=50783974) | 58b259fba7e3346ac1cbb636 |

## 重点版本补样

下列链接打开英文检索页，需阅读原帖。每版先收集 50 条明确评价。案例数单独统计，含有褒有贬的任务报告。

| 版本 | 明确评价 | 待补 | 已标任务案例 | 第一人称待核组 | 手动检索 |
|---|---:|---:|---:|---:|---|
| Kimi K3.2 Flash | 19 | 31 | 13 | 4 | [Reddit 回复](https://www.reddit.com/search/?q=%22Kimi+K3.2+Flash%22&sort=new&type=comments) |
| Qwen4-35B-A3B | 12 | 38 | 22 | 33 | [Reddit 回复](https://www.reddit.com/search/?q=%22Qwen4-35B-A3B%22&sort=new&type=comments) |
| Gemini 4 Neon | 22 | 28 | 19 | 21 | [Reddit 回复](https://www.reddit.com/search/?q=%22Gemini+4+Neon%22&sort=new&type=comments) |
| GPT-6.3 Astra | 22 | 28 | 21 | 73 | [Reddit 回复](https://www.reddit.com/search/?q=%22GPT-6.3+Astra%22&sort=new&type=comments) |
| DeepSeek V4.1 Flash 1214 | 24 | 26 | 16 | 39 | [Reddit 回复](https://www.reddit.com/search/?q=%22DeepSeek+V4.1+Flash+1214%22&sort=new&type=comments) |

## 第一人称体验待核 · 384 组

| 日期 | 版本线索 | 任务与行为 | 倾向初筛 | 原帖与追评 | 编号 |
|---|---|---|---|---|---|
| 2027-01-01 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141207) | efcf8732a7a94b37f204051a |
| 2027-01-01 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141186) | dfdfb5fde9c54be5977470c0 |
| 2027-01-01 | deepseek-v4-1-flash-1214 | agent, coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51141209) | cdf5af28b0b8f347c8d1971b |
| 2027-01-01 | gpt-6-3-astra | coding, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142016) | bd91e196b4a0b3abaa70a621 |
| 2027-01-01 | gpt-6-3-astra | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51140884) | 583b4e3fb9336240fc956e35 |
| 2027-01-01 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140722) | 4837a1ae3362944aeb506c12 |
| 2027-01-01 | claude-opus-5-5 | coding | negative | [Hacker News](https://news.ycombinator.com/item?id=51140578) | 463e31a44005d9a28f6dc6ee |
| 2027-01-01 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141593) | 192073e21c4e4840aa777713 |
| 2026-12-31 | gpt-6-3-astra | agent, design | positive | [Hacker News](https://news.ycombinator.com/item?id=51139071) | f8cf78069a559bb2cfa3e2c7 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138395) | f439fdc42449eb35cbdeb286 |
| 2026-12-31 | gpt-6-3-astra | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51137543) | f337c43fcdbda224da1dee7c |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139743) [Hacker News](https://news.ycombinator.com/item?id=51139293) | f17c7f8c6ad4e22d3a4f903c |
| 2026-12-31 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135426) | eee524f909d23eab8512fd40 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134801) | cd2de713c621dab3a5e0ceff |
| 2026-12-31 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135808) | c2cdcf22039d30af487bec49 |
| 2026-12-31 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51131633) | b9db6cca530f38be437a196a |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140168) | b9bbf5fd28c9d9aaba848050 |
| 2026-12-31 | qwen4-35b-a3b | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51136976) [Hacker News](https://news.ycombinator.com/item?id=51135389) | b9687ec4286dae12e5e62d05 |
| 2026-12-31 | grok-4-8 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133160) | b8e77a620a5951671077a99b |
| 2026-12-31 | gpt-6-3-astra | agent, coding | negative | [Hacker News](https://news.ycombinator.com/item?id=51140300) | b5e1b6468bbfccd5dd5b191c |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51131936) | b212746ba174c8ad271785c9 |
| 2026-12-31 | claude-opus-5-5 | — | negative | [Hacker News](https://news.ycombinator.com/item?id=51139409) | a1c5874e139184a0e6ef872e |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136286) | 99c5e759189bc525af16acc5 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140267) | 993cc37c191686952e6959cf |
| 2026-12-31 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51132476) | 8fbb5a8aaba507031de71141 |
| 2026-12-31 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139037) | 83e0206a6e8f204252324c86 |
| 2026-12-31 | gpt-6-3-astra | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51139582) | 724cd2c254e8bcb016b2e0fa |
| 2026-12-31 | gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139458) | 67080fcb4db1333e9afb7ebb |
| 2026-12-31 | claude-opus-5-5 | instructions | negative | [Hacker News](https://news.ycombinator.com/item?id=51139412) | 5aaabc147b8f16d5aa294d2b |
| 2026-12-31 | qwen4-35b-a3b | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51137282) | 4b5135d35e09a2dda0bd917e |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136481) | 4035fd3b6451c41afd44a8d0 |
| 2026-12-31 | glm-5-3 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51137002) [Hacker News](https://news.ycombinator.com/item?id=51003955) | 3f670558d978dc0c0f223333 |
| 2026-12-31 | glm-5-3 | coding | mixed | [Hacker News](https://news.ycombinator.com/item?id=51130820) | 394d6926514dfb740bca5797 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133511) | 36ca44d6d4207d928b163355 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51130177) | 35a99669b5563a9100814ac4 |
| 2026-12-31 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133253) [Hacker News](https://news.ycombinator.com/item?id=51048619) | 2ff29f6a9ec569f13750e849 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51132041) | 2ac8d3b3f2bacf39c91962d2 |
| 2026-12-31 | claude-opus-5-5 | coding, design | positive | [Hacker News](https://news.ycombinator.com/item?id=51137049) | 18e021fbaa6f2c672f27fa33 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139337) | 0c34b4359ef1084964b06f00 |
| 2026-12-31 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51137168) | 0ae3c29f9a28237433e46e3a |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51128188) | 08b2a1634f6e1114c823c003 |
| 2026-12-31 | qwen3-8-27b | — | negative | [Hacker News](https://news.ycombinator.com/item?id=51135046) | 08879525bcb54c5100d92636 |
| 2026-12-31 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138410) [Hacker News](https://news.ycombinator.com/item?id=51041906) | 075549039ebdfdfa19cde89f |
| 2026-12-31 | gpt-6-2-sol | coding | negative | [Hacker News](https://news.ycombinator.com/item?id=51127892) | 042673f1c32623f2be1c3079 |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51123568) | f7f6069b5b705aee6e766c0c |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51114825) | f0e55273e6e27e3cac12e767 |
| 2026-12-30 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51112314) | ee5f88d3f9be07c579833e7b |
| 2026-12-30 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51119215) | ccd6dadc9bf668ad9a844287 |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51117398) | af8d87509e2fd21f83512c44 |
| 2026-12-30 | glm-5-4 | agent, coding, research, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51125769) | a5501a11579dd839dc178efc |
| 2026-12-30 | claude-opus-5-5 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51121125) | 56e830d912970ee9b1424f9c |
| 2026-12-30 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51117495) | 5269dc4d13ace6985957773f |
| 2026-12-30 | deepseek-v4-1-flash-1214 | agent, coding, research | positive | [Hacker News](https://news.ycombinator.com/item?id=51121813) | 4c26c9e9b4ff64e14f9d3670 |
| 2026-12-30 | claude-opus-5-5 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51126192) | 37c0b0c4c582f344117d8bf8 |
| 2026-12-30 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51115497) | 176c5590fa503077ef62ac2b |
| 2026-12-30 | gpt-6-3-astra | coding | negative | [Hacker News](https://news.ycombinator.com/item?id=51118936) | 141849cf50976de9b49e64db |
| 2026-12-30 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51112313) | 0a6341633579b07e74f7a7de |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51123972) | 03137722ce56637c69db4126 |
| 2026-12-29 | claude-opus-5-5 | — | negative | [Hacker News](https://news.ycombinator.com/item?id=51109410) | f16e19255529ac76cf05e393 |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51102215) | f10b72d45574e05bd0af4547 |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110481) | e0b032c506482bd6a543fb27 |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51105229) | de6488656a77ee94daa38f26 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | agent, coding | negative | [Hacker News](https://news.ycombinator.com/item?id=51106160) | dce474aaebc413490c7f4cc0 |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110189) | d8d729df9244cc20575074dd |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107997) [Hacker News](https://news.ycombinator.com/item?id=51050124) | ce675091793f476bf7f872d5 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51097904) | c625f7017f5cb81bf16b5f82 |
| 2026-12-29 | qwen3-8-27b | agent, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110394) | c5d2b8a0b533cc04090898ac |
| 2026-12-29 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109308) [Hacker News](https://news.ycombinator.com/item?id=51109205) | c3f11fa0ded749ac0aeb6652 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110559) [Hacker News](https://news.ycombinator.com/item?id=51097396) | bff96425b36541ce3c137394 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110461) | bd8c4ab99e9a10d1b364f28b |
| 2026-12-29 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107277) | bab4b6f4ec6f66cabeff09b2 |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109858) | a9191e1aab424cf041bb225f |
| 2026-12-29 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107781) | a160f44305a80cd2433bb654 |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51099128) | 68f220605cdc808bcbffb98d |
| 2026-12-29 | gpt-6-3-astra | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51108269) | 63107fbdd104d48bdeadc0a1 |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51098870) | 5d3a444d938c1bf4b9b24009 |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51102071) | 57267a34c67408ee486dd3c5 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100567) | 514186e910ac226ed99621fa |
| 2026-12-29 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51099648) | 2ece71b490e0fb1e8217b383 |
| 2026-12-29 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100923) | 27095aaac5ac688fbcc0c6eb |
| 2026-12-29 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51108818) | 2334444b33ff1c860f4ea0aa |
| 2026-12-29 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51104027) [Hacker News](https://news.ycombinator.com/item?id=50855963) [Hacker News](https://news.ycombinator.com/item?id=50852587) | 1487e9b75b7a96a65af09b2d |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109981) | 0c9560417d07d67a57e7286f |
| 2026-12-29 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51098593) | 083a9537ac10e77060f6de66 |
| 2026-12-28 | gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51089236) | f1120bbcc08bd0e002641420 |
| 2026-12-28 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51095728) | eac1e8ec9efa31d0bc081bd5 |
| 2026-12-28 | claude-opus-5-5 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51089534) | ea7677bd48c855aeb9e86f02 |
| 2026-12-28 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51084465) | e6f46f2b3b92de617ef4db8e |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51094035) | de3fe51a898f89a4d0168143 |
| 2026-12-28 | qwen4-35b-a3b | agent, oscillation | positive | [Hacker News](https://news.ycombinator.com/item?id=51095006) | da1b01e0c428a5ae6e1a70df |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51086216) | d6672d7d9a2dfaee45ebd8af |
| 2026-12-28 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51087438) | cee5ce8d974895be84861bff |
| 2026-12-28 | gemini-4-neon | agent, research | mixed | [Hacker News](https://news.ycombinator.com/item?id=51096438) | cdcd91c5715f80b6a35b511b |
| 2026-12-28 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51095238) | b6b9322247d76856d1094664 |
| 2026-12-28 | gpt-6-3-astra | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51090479) | b55a88d0661eb0463de77e3b |
| 2026-12-28 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51081790) | b0ff22a328903c6e47afc252 |
| 2026-12-28 | qwen4-35b-a3b | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=51083179) | a93033e93b08a858870f0203 |
| 2026-12-28 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51096554) | a673294cb4f17aaefcd85c92 |
| 2026-12-28 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51088658) | 97eba084bf3b5cf41692876e |
| 2026-12-28 | claude-opus-5-5 | — | negative | [Hacker News](https://news.ycombinator.com/item?id=51094620) | 8f4c103646a3b2be54fdbfd0 |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51080526) | 866b800b7794b4d4c663c19c |
| 2026-12-28 | gpt-6-3-astra | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51089376) | 59b50b8344859d9230a613b5 |
| 2026-12-28 | gpt-6-3-astra | agent, coding, design | positive | [Hacker News](https://news.ycombinator.com/item?id=51095705) | 54d4ca4533d404fe7a512c9d |
| 2026-12-28 | glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51088269) | 4fe06ee8b88b73906209b967 |
| 2026-12-28 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51081892) | 4328635a8fee353ac7bd2d91 |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51089324) | 3d9a016b12345882196eacdf |
| 2026-12-28 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51088274) | 3aa32c6048f3530c7a5b4dec |
| 2026-12-28 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51093539) | 37a5b83fc15e59ef57f25c45 |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51088157) | 3469ec17e8e33d4643755ff3 |
| 2026-12-27 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51073655) | f2e85047ccfb9e635bda0c76 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51073713) | f1788b3941bdfa824a7b4a8a |
| 2026-12-27 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51071496) | ebf789ee6bf2156b5bbd1ba7 |
| 2026-12-27 | deepseek-v4-1-flash-1214 | — | mixed | [Hacker News](https://news.ycombinator.com/item?id=51079628) | d340ad55f5a1ad8a2dd3abc6 |
| 2026-12-27 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068780) | bd1df747e16a8cf264f60702 |
| 2026-12-27 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51069761) | b094db90cf854a86b4f04762 |
| 2026-12-27 | gemini-4-neon | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51070365) | b0027a5e46a90d175888389b |
| 2026-12-27 | claude-opus-5-5 | hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068676) | a513cdf5945684582f744d7d |
| 2026-12-27 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51075059) | 95ca2a65f21040d405f3ec7c |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51072414) | 810c5b5c50ab4dde39a94dae |
| 2026-12-27 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51072586) | 7b74b9fe51205f38ea7f32c2 |
| 2026-12-27 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51072250) | 6bf4edb3745adce63a7b99c0 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51077648) | 59df70e2845ebd43170f300c |
| 2026-12-27 | qwen4-35b-a3b | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51069788) [Hacker News](https://news.ycombinator.com/item?id=51043672) | 4d4798cc131c22fcafaa36d3 |
| 2026-12-27 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51072508) | 3706ae6efea7df4c106a660d |
| 2026-12-27 | gemini-4-neon | design | positive | [Hacker News](https://news.ycombinator.com/item?id=51071576) | 17c72b47372e0a6a6d2a47bf |
| 2026-12-26 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057312) | e53b3f8c9d858e1f6217fe1e |
| 2026-12-26 | claude-opus-5-5 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066911) | e0c73d01cb3c213a0d5c8116 |
| 2026-12-26 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056068) | c830340376a69e689caa2188 |
| 2026-12-26 | claude-opus-5-5 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51067795) | c68c92c0cc6bc2d16f1d345b |
| 2026-12-26 | claude-opus-5-5 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067413) | b9560c555fa43298cad7229c |
| 2026-12-26 | gpt-6-3-astra | agent, coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51065451) | b07af35e52e4c4f9b6be8b4a |
| 2026-12-26 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057297) | 9bfb128d3309eb647f03fe5f |
| 2026-12-26 | claude-opus-5-5 | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51055738) | 8cd826de425ac5ad2fdf6110 |
| 2026-12-26 | glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51055703) | 8c2cc64fec92ea040cd536eb |
| 2026-12-26 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51064095) | 893f91712f3822d5cac8207f |
| 2026-12-26 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51062521) | 6f792910bb67dd7c32e0cccb |
| 2026-12-26 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51062598) | 6f4189abe684b2304a101579 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51063210) | 65f789beba850c807d8c10ee |
| 2026-12-26 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51061392) | 55abc72937c838987ae97018 |
| 2026-12-26 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056024) | 54b1f5eddecf8dfca70528fe |
| 2026-12-26 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51065249) | 5200518db06743ea4396768f |
| 2026-12-26 | claude-opus-5-5 | research | positive | [Hacker News](https://news.ycombinator.com/item?id=51066164) | 500bd1ad942e277dcb27356e |
| 2026-12-26 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51063737) | 4fbd40c30358903e1bf66223 |
| 2026-12-26 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51065227) | 30e7b2ca00905666be5add11 |
| 2026-12-26 | glm-5-4 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057545) | 1934223f50c44b2bd00ab968 |
| 2026-12-26 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059132) | 0bf9be07affca724327e6223 |
| 2026-12-26 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067319) | 067fba58fdea02337a53489a |
| 2026-12-25 | claude-opus-5-5 | agent | mixed | [Hacker News](https://news.ycombinator.com/item?id=51051244) | f600e68a8ccc78595fa05104 |
| 2026-12-25 | claude-opus-5-5 | agent, research | negative | [Hacker News](https://news.ycombinator.com/item?id=51054291) | f1562dc77672cb9cf0f3bad6 |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51046474) | de01d00f5022e553987d381d |
| 2026-12-25 | deepseek-v4-1-flash-1214 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51046694) | d04158ec583d67a077a040cc |
| 2026-12-25 | deepseek-v4-1-flash-1214 | agent, coding, design | negative | [Hacker News](https://news.ycombinator.com/item?id=51047976) | b4fd6b894f00582a07c5635b |
| 2026-12-25 | claude-opus-5-5 | research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51045900) | a6d0a1fee11a77bfbe20303f |
| 2026-12-25 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51052002) | 7ea62da52b63c138e2b9c50c |
| 2026-12-25 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51048917) | 788c220dbd52a648f11256cd |
| 2026-12-25 | gpt-6-3-astra | research | positive | [Hacker News](https://news.ycombinator.com/item?id=51044480) | 723f95da939c47b838a0147b |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51044538) | 716b8805541ae3a9887cbd61 |
| 2026-12-25 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51048205) | 64a9a5f03f08ce33f5334bd6 |
| 2026-12-25 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51054579) | 5abfc16e1d39081e7a7e4d71 |
| 2026-12-25 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51048125) | 1d7d4b6d34df097e530efc13 |
| 2026-12-25 | qwen4-35b-a3b | agent, coding, scope | positive | [Hacker News](https://news.ycombinator.com/item?id=51051134) | 18f22418283ca9b55e47016c |
| 2026-12-25 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51050756) | 11b769d0c2f02a244b1ab31d |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51046560) | 06b31f3aee639bc5485b241b |
| 2026-12-24 | qwen4-35b-a3b | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51035047) | f169624f938b956eaa6dd3a5 |
| 2026-12-24 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51044067) | e77a4f2269f1fc08ee5a6223 |
| 2026-12-24 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51038038) | d5b2fc5a659e5a17ebdcdc6a |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51039605) | d4871728fb5716cd4e72e03a |
| 2026-12-24 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51038151) | d42dbd2bb1630753b8dbc642 |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51036987) | ab6d4e65b03c48fc0baeb9e3 |
| 2026-12-24 | gpt-6-3-astra | agent | negative | [Hacker News](https://news.ycombinator.com/item?id=51032828) | 9b4b840053291afb663599cb |
| 2026-12-24 | qwen4-35b-a3b | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51037132) [Hacker News](https://news.ycombinator.com/item?id=51024874) | 9546be251cb8b3be40ba8e9c |
| 2026-12-24 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51034714) [Hacker News](https://news.ycombinator.com/item?id=51006495) | 90cb1d231034eb6e66f582de |
| 2026-12-24 | qwen4-35b-a3b | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51042136) | 85a3a2e91867e1f1e225abec |
| 2026-12-24 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51032015) | 8107511d224129cd2f53364c |
| 2026-12-24 | gpt-6-1-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51033054) | 79b221efc270d3375e8155ca |
| 2026-12-24 | glm-5-4 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51033757) | 77ceffb201f8cfbddae5facc |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51036887) | 74ffcef4ce7e24eaae615085 |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51031631) | 6ba26c27a71849ebce743e4f |
| 2026-12-24 | qwen4-35b-a3b | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51044283) | 6b57b5d934c114f59f8253e4 |
| 2026-12-24 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51032416) | 6a1a13ffdbfa084d94e88971 |
| 2026-12-24 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51035532) | 4b89df958aace23f7de4f695 |
| 2026-12-24 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51038443) | 41d6058e249396964603c0c6 |
| 2026-12-24 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51040489) | 20caef54739c42ec75ffbd51 |
| 2026-12-24 | deepseek-v4-1-flash-1017 | agent, coding, oscillation | negative | [Hacker News](https://news.ycombinator.com/item?id=51044182) | 1f91fd319f509778f015608a |
| 2026-12-24 | gpt-6-3-astra | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51035412) | 0cbdd0024557427e8ec74f93 |
| 2026-12-24 | claude-opus-5-5 | — | mixed | [Hacker News](https://news.ycombinator.com/item?id=51035028) | 0a70f795a5cbb69c73612116 |
| 2026-12-24 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51036988) | 0836dd4cb948e023dc8c40b4 |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030747) | fe874852f4ac0d12cf466308 |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030568) | f773faf4b905221d2a97b2b1 |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51027367) [Hacker News](https://news.ycombinator.com/item?id=51030460) | f51a69650cce913cce217ba7 |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021699) | f3b4b86a22c76bdb1a86138a |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026987) | f2816d9f8f1e411ce7591c6c |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024821) | e9a0239571aa2b94ffee1369 |
| 2026-12-23 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021405) | ded7dfacd58e66798e2bbfb3 |
| 2026-12-23 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026312) [Hacker News](https://news.ycombinator.com/item?id=51026281) [Hacker News](https://news.ycombinator.com/item?id=51025072) [Hacker News](https://news.ycombinator.com/item?id=51024422) [Hacker News](https://news.ycombinator.com/item?id=51026236) | d9bafc0e3eae69b5e22164f8 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021531) | c2e98024eebcab391ba69b41 |
| 2026-12-23 | glm-5-3 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51027121) | be69ecbe5d1374490584fd48 |
| 2026-12-23 | claude-opus-5-5 | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51025969) | b6b9a10cc5265e47da3f7b22 |
| 2026-12-23 | claude-opus-5-5 | — | negative | [Hacker News](https://news.ycombinator.com/item?id=51025279) | a6cecd1de7171d8a06da59f2 |
| 2026-12-23 | kimi-k3-1-pro | coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51016217) | a1fee90ee49ca260d91151d0 |
| 2026-12-23 | kimi-k3-1-pro | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51029018) | 9add81a8062c9fb8e59f3680 |
| 2026-12-23 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51027707) | 97e5914aed0684b6a12c8b84 |
| 2026-12-23 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51028152) | 8ba65e54bc58a16cd1e08f22 |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024203) | 829d6cef47c5b312161dc1ff |
| 2026-12-23 | deepseek-v4-1-flash-1214 | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51018811) [Hacker News](https://news.ycombinator.com/item?id=51009308) | 6fd5fd5c8bf31690015e9f32 |
| 2026-12-23 | glm-5-4 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025156) | 6c312990adad34c7b27aa873 |
| 2026-12-23 | qwen4-35b-a3b | research | negative | [Hacker News](https://news.ycombinator.com/item?id=51024762) | 62450c2e75ed7520900155ae |
| 2026-12-23 | gpt-6-1-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51028842) | 60a4d22d7c7dd2a6bd113239 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | agent, coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51022828) | 50b828667d271484ab314726 |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51027456) | 4311bdc983b3e84731d30071 |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026338) | 290d138fc9d18fe1d2cce0db |
| 2026-12-23 | claude-opus-5-5 | research, hallucination | mixed | [Hacker News](https://news.ycombinator.com/item?id=51025370) | 1fa26d8e35d9857c838ebc45 |
| 2026-12-23 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51027631) | 1ccc525cd9bbe39f88917dcc |
| 2026-12-23 | kimi-k3-1-pro | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021784) | 14ab6b2fe3d600fb60063573 |
| 2026-12-23 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51027099) | 1218cd974a1bab7cf06e1c97 |
| 2026-12-23 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021501) | 1044f0ef23692fd0148c5fe8 |
| 2026-12-23 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024305) | 0d30c523a8f920ec3090a282 |
| 2026-12-23 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51027317) | 09f12c64de09df3e4e818fc6 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51025203) | 06136b73d995614d1fdb83e7 |
| 2026-12-22 | gemini-4-neon | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003876) | f5a0dd32f9ce62b64089334d |
| 2026-12-22 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51014890) [Hacker News](https://news.ycombinator.com/item?id=51014101) [Hacker News](https://news.ycombinator.com/item?id=50998421) | ed31f97ef217c7e739d4ab9c |
| 2026-12-22 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003105) | e7d763eea37d858d35e26e64 |
| 2026-12-22 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006837) | cc89b29cc100b5a7837a621d |
| 2026-12-22 | gpt-6-3-astra | agent, coding, research | positive | [Hacker News](https://news.ycombinator.com/item?id=51006234) | c692e3cda6fea78eeb9e31d0 |
| 2026-12-22 | gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011938) | c1e41a6acdcf0ec343048cce |
| 2026-12-22 | kimi-k3-1-pro | coding | mixed | [Hacker News](https://news.ycombinator.com/item?id=51003845) | b3a6feb6931875b3aa2f663f |
| 2026-12-22 | qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004580) | b37d17944dd5529855aac762 |
| 2026-12-22 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010724) | ab7d4fea198c47a00bfa1c71 |
| 2026-12-22 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000272) | aa55928d0ac3ed42d2b270a9 |
| 2026-12-22 | claude-opus-5-5 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003873) | 9c3f661a97c9d5b70ef353e2 |
| 2026-12-22 | glm-5-3 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002751) | 993a9392f45156046001269f |
| 2026-12-22 | deepseek-v4-1-flash-1017 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004332) | 96b789984d919ab88ade717b |
| 2026-12-22 | gpt-6-2-astra | research | positive | [Hacker News](https://news.ycombinator.com/item?id=51015765) | 91e9ba1742282452f5f2012a |
| 2026-12-22 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009123) [Hacker News](https://news.ycombinator.com/item?id=51014378) [Hacker News](https://news.ycombinator.com/item?id=50986066) | 914f6d2e32ba40f78948052f |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002047) | 91438b3f1ea6533eed893049 |
| 2026-12-22 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002433) | 665113ead9afeae11b4a8059 |
| 2026-12-22 | glm-5-3 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003734) | 60eb9247da779e69cacd2877 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004599) | 587dd7416020af2c9094cf32 |
| 2026-12-22 | claude-opus-5-5 | agent, coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51012039) | 54e8fe4d2b67e3300a794cea |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005419) | 514499b7a1753d44d2bb3463 |
| 2026-12-22 | claude-opus-5-5 | coding, design | mixed | [Hacker News](https://news.ycombinator.com/item?id=51000055) | 506d8b15ffebe828108b2a36 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012304) | 4f9f918a74433fdf84e21951 |
| 2026-12-22 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008037) | 4e7a86219fdc0a6c3eb56e36 |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51014719) | 4ad91701ec58c11561d1f1ca |
| 2026-12-22 | gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009204) | 46a0e859c6a6bd07984fc267 |
| 2026-12-22 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002677) | 3e8570cd153efaffe8a5144d |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003198) | 3d7c57627e2013247d979970 |
| 2026-12-22 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012225) | 3bbb880ef460f24271034e9f |
| 2026-12-22 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003931) | 34bec274468c0b4d52d1164b |
| 2026-12-22 | glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006784) | 331cf5a4c40ee02e44c3ce1f |
| 2026-12-22 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012339) | 22889a89e0cc36e9d2ba4ddb |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010009) | 13db1805fd52ca90c46562d1 |
| 2026-12-22 | claude-opus-5-5 | design | negative | [Hacker News](https://news.ycombinator.com/item?id=51008401) | 0d74d8f7f240cc5a362e3744 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001738) | 0aa73ff2af4faeccf3ae2224 |
| 2026-12-22 | kimi-k3-2-flash | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51015321) | 0a8563b01c385800f8e607c3 |
| 2026-12-21 | deepseek-v4-1-flash-1017 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997993) | fd3a85bfdb590ee374ff86c0 |
| 2026-12-21 | gpt-6-3-astra | agent, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50992150) | fb587e0a89beec8d4e43fb2b |
| 2026-12-21 | deepseek-v4-1-flash-1214 | research | negative | [Hacker News](https://news.ycombinator.com/item?id=50992738) | e6a8260adfefb8338aa081eb |
| 2026-12-21 | gpt-6-3-astra | agent, coding, design | positive | [Hacker News](https://news.ycombinator.com/item?id=50998920) | d1ee4dc92878cff606213cb2 |
| 2026-12-21 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995758) | cfd84fec553d21a3528d0163 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50994567) [Hacker News](https://news.ycombinator.com/item?id=50991404) | b9d78f6281cc37a99494b15f |
| 2026-12-21 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997144) | 9e527a8ccfb8247e6bf03d9f |
| 2026-12-21 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50998929) | 89eb21bfa966d489ad1ff73d |
| 2026-12-21 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50990512) | 7f693dbaf6e384f5bcba164d |
| 2026-12-21 | gpt-6-2-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50986518) [Hacker News](https://news.ycombinator.com/item?id=50975910) | 6feb681c8817c24814f40b08 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997904) | 6e7c2f3ce0b478de8cd635b7 |
| 2026-12-21 | gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995423) | 4e30890b1eb9e25ad4b518a1 |
| 2026-12-21 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996532) | 45de3a76fa4dfa091e9afe1e |
| 2026-12-21 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995742) | 39de23b7c1913f0d96bd9e63 |
| 2026-12-21 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997117) | 3320d5e6662d7955e4757cc2 |
| 2026-12-21 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995495) | 2569409a24bd8c1b5b0129c2 |
| 2026-12-21 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50984053) | 1f9762d5b1793c5a4c3d4f79 |
| 2026-12-21 | gpt-6-3-astra | coding | negative | [Hacker News](https://news.ycombinator.com/item?id=50996373) | 1987afbe10bd551f1cb9722c |
| 2026-12-21 | kimi-k3-1-pro | agent, coding | negative | [Hacker News](https://news.ycombinator.com/item?id=50993294) | 161254261d48cf84ee60e513 |
| 2026-12-20 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50973985) | fc5bd9477a63cf7475d97b08 |
| 2026-12-20 | deepseek-v4-1-flash-1214 | research | negative | [Hacker News](https://news.ycombinator.com/item?id=50971818) | f89fc8af453660b0c2885da3 |
| 2026-12-20 | gpt-6-3-astra | agent, coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50980254) | ee3d0db273b6dae7b29b209a |
| 2026-12-20 | deepseek-v4-1-flash-1214 | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=50977408) | d8d770eb14cdb987301e86e6 |
| 2026-12-20 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50979235) | bd8f954619442e35bad61d0e |
| 2026-12-20 | gemini-4-neon | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50980818) | b04d5214186bf6b354861a57 |
| 2026-12-20 | gpt-6-3-astra | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50977541) | a0be35c6d665b07db8128289 |
| 2026-12-20 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50977731) | 4508c606ffdc1e588c10b5e4 |
| 2026-12-20 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50977642) [Hacker News](https://news.ycombinator.com/item?id=50861450) | 44df53e5841d3e4323d93310 |
| 2026-12-20 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50972361) | 3477deec2850d58d80cee13a |
| 2026-12-20 | deepseek-v4-1-flash-1214 | coding, research | positive | [Hacker News](https://news.ycombinator.com/item?id=50982535) | 1db12a9b90b4626976c4a48d |
| 2026-12-20 | qwen3-8-27b | agent, research | negative | [Hacker News](https://news.ycombinator.com/item?id=50976297) | 09e3751afc4c62958c70f459 |
| 2026-12-19 | gemini-4-neon | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50965286) | f5caf359227b9879a6c978dc |
| 2026-12-19 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50959422) | f43db25a2332530bd6a1fd36 |
| 2026-12-19 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50967645) | b8aecd1bab5072c4a288e052 |
| 2026-12-19 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50961288) | a410f856737ec16c9ec9696c |
| 2026-12-19 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50962019) | 957ab152c81698630e48671d |
| 2026-12-19 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50969768) | 944fc3dcb238ca64a1500b63 |
| 2026-12-19 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50970871) | 655893b2e08bc35f3110d3ff |
| 2026-12-19 | gpt-6-3-astra | agent | negative | [Hacker News](https://news.ycombinator.com/item?id=50964463) | 4cd387d033e931f2731c464e |
| 2026-12-19 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50968094) | 0f576ce211d20dcd217702f5 |
| 2026-12-18 | gpt-6-1-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50945937) | d2478c4a71ce06422c974573 |
| 2026-12-18 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957896) | cd2e8cb95330052f2ab834c2 |
| 2026-12-18 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50948073) | c7d416fa5bb5f9dc8fbdc429 |
| 2026-12-18 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50945778) | bd19b56c975db58950f7a549 |
| 2026-12-18 | gpt-6-2-sol | — | negative | [Hacker News](https://news.ycombinator.com/item?id=50950625) | bc822dc0196b9e4357ffe98b |
| 2026-12-18 | gpt-6-2-sol | hallucination | positive | [Hacker News](https://news.ycombinator.com/item?id=50946386) | b177fb116706657fcb19b3b8 |
| 2026-12-18 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957303) | 9293eb8343900b22544eeffe |
| 2026-12-18 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50956069) | 8ed73993a47125ffe63fdd30 |
| 2026-12-18 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50954289) | 8db57cf87804df6d9d00e0f0 |
| 2026-12-18 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957676) | 80cb68203d70032502829949 |
| 2026-12-18 | kimi-k3-1-pro | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957692) | 473d6392b47b15761111cfa3 |
| 2026-12-18 | qwen3-8-27b | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50958025) | 0c8d8bb6ad253c0b34fccdc6 |
| 2026-12-18 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50953386) | 0b224b2f2d3d30f603830462 |
| 2026-12-17 | gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50928633) | f148f9c39e79024275ff8618 |
| 2026-12-17 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50943839) | 6f2f900b3b138826af0ccfcf |
| 2026-12-17 | gpt-6-2-astra | agent, coding, research, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=50942137) | 6464e1dff4674d75edb51a1b |
| 2026-12-17 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50940319) | 4803f4be34ef6971fc76a7bb |
| 2026-12-17 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50935978) | 1ddb21bc08dab2ec18cc4074 |
| 2026-12-17 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50932719) | 10d9be59336c34a638ad5952 |
| 2026-12-16 | gpt-6-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50924331) | d7dbddfdd56cd1fbc7f13eb9 |
| 2026-12-16 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50912893) | ae622c5b21add546213d6b2b |
| 2026-12-16 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50925534) | 97e59d1ecb652abc8105d7db |
| 2026-12-16 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50924186) [Hacker News](https://news.ycombinator.com/item?id=50924693) | 8c44bf0efb3d168a49850472 |
| 2026-12-16 | gpt-6-3-astra | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50919580) | 7ae5c73df20bada9ce7e87a4 |
| 2026-12-16 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50927128) | 08f94e4dd0fe182b1d6db0d3 |
| 2026-12-15 | deepseek-v4-1-flash-1214 | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50902067) | d41c87340fc3a0a2d5af8a7c |
| 2026-12-15 | gpt-6-2-sol | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=50902009) | cded2789ccd2d85a9b4eede3 |
| 2026-12-15 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50912138) | b04d80ec6b474e222eda04dc |
| 2026-12-15 | gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50906433) | 8cf3260fd83ebaec8eb7a427 |
| 2026-12-15 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50901667) | 4e37b954f4aadd9909b8004e |
| 2026-12-14 | gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50896618) | f1c178c31dbdef5558deab61 |
| 2026-12-14 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50886152) | f0d773065513b11059ad2ff7 |
| 2026-12-14 | gpt-6-2-sol | instructions | unknown | [Hacker News](https://news.ycombinator.com/item?id=50886537) | 7c63f99b0b2c7ab6194dea01 |
| 2026-12-14 | gpt-6-3-astra | research | positive | [Hacker News](https://news.ycombinator.com/item?id=50883791) | 3464c74b14be5dd1b139cc75 |
| 2026-12-14 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50892762) | 28731f8911855284d7eb5717 |
| 2026-12-14 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50884536) | 1e9a60e1bbb0ad99d563c4a2 |
| 2026-12-13 | deepseek-v4-1-flash-1017 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50871809) | f4c46de65930cc88232fcd64 |
| 2026-12-13 | gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50873218) | ee76dd71a16aef91dd2d901d |
| 2026-12-13 | gpt-6-1-sol | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50874346) | 4973d2df5de4df1207befacb |
| 2026-12-13 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50872052) | 346525cc1a9ea856a89dd25c |
| 2026-12-12 | gpt-6-3-astra | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=50870889) | 105bcb86753e4182ca3a10f3 |
| 2026-12-12 | gpt-6-2-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50868681) | 07f57ccab95b272965bd20de |
| 2026-12-11 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50859046) | fcfc123c215e614a33ec8619 |
| 2026-12-11 | deepseek-v4-1-flash-1017 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50856894) | a805bdf4ea3953421f50bb41 |
| 2026-12-11 | gpt-6-2-sol | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=50849996) | 99aa3e34ddb900e5c6e42e60 |
| 2026-12-11 | glm-5-4 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50848952) | 98e10fe2015b43bd76dfa3da |
| 2026-12-11 | deepseek-v4-1-flash-1017 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50853649) | 24e89c89e8809a263ed39a5c |
| 2026-12-11 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50854839) | 1b6755541941d8730419628b |
| 2026-12-10 | glm-5-4 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50842247) | bca0f379daa9beb9fde7cf01 |
| 2026-12-10 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50831274) | 517f7ad9da311e3ce081f838 |
| 2026-12-10 | deepseek-v4-1-flash-1017 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50843675) | 1a8bd0fa98aee4a9d500dd0f |
| 2026-12-10 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50835567) | 0c4213a062425fdd97f16f62 |
| 2026-12-09 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50818774) | b1d29aa168a82c3d409e9ef0 |
| 2026-12-09 | kimi-k3-1-pro | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50828944) | 991c50f5ae434b9b1cbf82a9 |
| 2026-12-09 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50828486) | 52de8313d7b5c76e19839008 |
| 2026-12-09 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50823715) | 283792b583db71d30a477894 |
| 2026-12-08 | qwen3-8-27b | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50806056) | fce41d83e24dd63aced1fb8f |
| 2026-12-08 | minimax-m4 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50813792) | bd83a4248171f73b8b11e09d |
| 2026-12-08 | gpt-6-2-sol | agent, coding, instructions | unknown | [Hacker News](https://news.ycombinator.com/item?id=50807735) | 079d975fa56e595a9d210a37 |
| 2026-12-07 | qwen3-8-27b | agent, coding | positive | [Hacker News](https://news.ycombinator.com/item?id=50791490) | 5be4b2812064641e81313cc5 |
| 2026-12-07 | gpt-6-2-sol | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=50795459) | 2968300449c12e910b9cf897 |
| 2026-12-06 | deepseek-v4-1-flash-1017 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50788502) | d9c9f05d741e7da18a2caeb0 |
| 2026-12-06 | qwen3-8-27b | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=50783974) | 58b259fba7e3346ac1cbb636 |
| 2026-12-06 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50784864) | 2ee437ff8204a0788207eda3 |
| 2026-12-06 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50787124) | 1d5edd5f92bd1569f9accfd2 |
| 2026-12-05 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50772964) | 410c3cb356ccd6f50fdc79e3 |
| 2026-12-04 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50767942) | d414c8cbf011920c80494649 |
| 2026-12-04 | gpt-6-1-sol | coding | negative | [Hacker News](https://news.ycombinator.com/item?id=50764669) | 45f09af5d692cbf25608a33d |
| 2026-12-04 | deepseek-v4-1-flash-1017 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50754655) | 3b7fdede1006ee49aaad8b66 |
| 2026-12-04 | claude-opus-5-5 | agent | mixed | [Hacker News](https://news.ycombinator.com/item?id=50760921) | 0fbde5aa0a43bb6cb86d4fd2 |
| 2026-12-03 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50742701) | afcd1f95ea21c72bebd23d61 |
| 2026-12-03 | gpt-6-2-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50740053) | 96ce217136a4f591926e11d8 |
| 2026-12-03 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50754151) | 94727d428d8d9a8f84d56d57 |
| 2026-12-03 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50740620) | 83de405e6225a44a9f4e4b3f |
| 2026-12-03 | gpt-6-2-sol | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50741262) | 585d662a7f6e24f5cf6d6b9b |
| 2026-12-02 | qwen3-8-27b | coding, research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50731349) | dd7f527c12c1b6f6e537aaa2 |
| 2026-12-02 | gpt-6-1-sol | research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50726459) | db57b565572b474563232fb0 |
| 2026-12-02 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50726219) | c0161d60e468d8728925e0bb |
| 2026-12-02 | qwen3-8-27b | coding | mixed | [Hacker News](https://news.ycombinator.com/item?id=50732401) | 9e52940283f499583e162175 |
| 2026-12-02 | gpt-6-2-sol | coding, design | positive | [Hacker News](https://news.ycombinator.com/item?id=50729042) | 164910390293c2ecefd02d3c |
| 2026-12-01 | qwen3-8-27b | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=50716300) | add236caf2ea79e5cc6936a6 |
| 2026-12-01 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50716394) | 773d7748f06bea220541bcde |
| 2026-12-01 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50721898) | 4d8ada3aace36c6850c6b360 |
| 2026-12-01 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50719372) | 2a32d442562954b4d7e0c4e5 |
| 2026-11-30 | qwen3-8-27b | research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50704839) | f5e033afd0c4a15525c8725c |
| 2026-11-30 | gpt-6-2-sol | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50704946) | ea61742803c646f63bb92bf1 |
| 2026-11-30 | gpt-6-1-sol | agent | positive | [Hacker News](https://news.ycombinator.com/item?id=50695896) | e33628393c2433e65484e61d |
| 2026-11-30 | qwen3-8-27b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50698542) | c801eddc14133a2d6f1db514 |
| 2026-11-30 | glm-5-4 | coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50695772) | 65fb003cfb6b140862f44c50 |

## 工程问题 · 189 组

| 日期 | 版本线索 | 任务与行为 | 倾向初筛 | 原帖与追评 | 编号 |
|---|---|---|---|---|---|
| 2027-01-01 | gpt-6-3-astra | coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/71989) | aac8734304cdec42318e893d |
| 2027-01-01 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/56405#issuecomment-8269272472) | 75c0adb958d2cd75f17b9bbe |
| 2027-01-01 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/72002) | 282b661d57fdd566fb34b568 |
| 2026-12-31 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36374) | fc98d82d5bd3eb7930b50c6d |
| 2026-12-31 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77773#issuecomment-8259627125) | fa771fffd6a75e79ff740b12 |
| 2026-12-31 | gemini-4-neon | research | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/119780#issuecomment-8250569197) | e7932e2932e1c0c295d743e3 |
| 2026-12-31 | glm-5-4 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/75975#issuecomment-8253465413) | e7673e1dab1a36fcdfebcbea |
| 2026-12-31 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8246033626) | e37b02e4008b9e071f7a02a9 |
| 2026-12-31 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/71902#issuecomment-8265754926) | cb2067c7bccc58b6a0affbb7 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/65654#issuecomment-8268361658) | c93dbe64e98aa934f7aefcd5 |
| 2026-12-31 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/71582#issuecomment-8263620511) | c468dd83d483486da8c42531 |
| 2026-12-31 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/cline/cline/issues/16302#issuecomment-8266940952) | c2c292d46eb8dcc91717584d |
| 2026-12-31 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/64580#issuecomment-8260006837) | b6b1354e126b39d388271770 |
| 2026-12-31 | kimi-k3-2-flash | coding, oscillation | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77754) | 993c8ec3a6ec04716965e094 |
| 2026-12-31 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/77765) | 95eae4f725abf9954fd8d0dc |
| 2026-12-31 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36456) | 8cbd9fa9b616709c523b72bb |
| 2026-12-31 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/71896) | 5e5392a5be773cffc01da06e |
| 2026-12-31 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/68110#issuecomment-8246904637) | 49a8c93c0e6371523a28dae4 |
| 2026-12-31 | qwen4-35b-a3b | agent, coding, oscillation | mixed | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36360) | 44e9e950b776b8ed61ad313d |
| 2026-12-31 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77793) | 3591df983949a8791548eb3a |
| 2026-12-31 | gpt-6-2-sol | coding | negative | [GitHub](https://github.com/openai/codex/issues/71853) | 2ae9be6806b1687350c8d493 |
| 2026-12-31 | kimi-k3-2-flash | — | negative | [GitHub](https://github.com/anomalyco/opencode/issues/59110#issuecomment-8247974189) | 051d26552a4b13e641e3dd71 |
| 2026-12-31 | glm-5-3 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/52042#issuecomment-8250472812) | 041619653025544990c24fdd |
| 2026-12-30 | glm-5-3 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76454#issuecomment-8227706347) [GitHub](https://github.com/anomalyco/opencode/issues/76454#issuecomment-8101127855) | f5461818f8f03dd8a3c31520 |
| 2026-12-30 | qwen4-35b-a3b | coding | positive | [GitHub](https://github.com/ggml-org/llama.cpp/issues/21725#issuecomment-8232214652) | ebfa798a2819a208f576fad3 |
| 2026-12-30 | qwen3-8-27b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/32810#issuecomment-8225833883) | eb84278de967464d0b02eb24 |
| 2026-12-30 | deepseek-v4-1-flash-1214 | coding | positive | [GitHub](https://github.com/openai/codex/discussions/71356#discussioncomment-20915240) | e836c92d8fe1013686864140 |
| 2026-12-30 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/71942#issuecomment-8207568958) | c5f31ec1d8097f1e386a5c8e |
| 2026-12-30 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34920#issuecomment-8237729237) | ba4f3525bcbb4196963be41b |
| 2026-12-30 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36221#discussioncomment-20898196) [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36221) | b5c5c3f78486e8d9c72ab10b |
| 2026-12-30 | claude-opus-5-5 | coding | negative | [GitHub](https://github.com/anthropics/claude-code/issues/119876#issuecomment-8208045492) | ad942e67e0b74a07afbe159e |
| 2026-12-30 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71326#issuecomment-8206956505) | 994793b8664c4308480a1c20 |
| 2026-12-30 | qwen4-35b-a3b | coding, research | positive | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36339) | 558fc891e41b2c0d2b030eb7 |
| 2026-12-30 | claude-opus-5-5 | coding, incomplete | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/121646) | 5342d41dbff1aec6cf5f6c70 |
| 2026-12-30 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8209963798) | 51753bb4b1f157e63ce5cf14 |
| 2026-12-30 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36221#discussioncomment-20889612) | 3d7e82017331eb1ba2f56cae |
| 2026-12-30 | qwen4-35b-a3b | agent, coding, research, incomplete | unknown | [GitHub](https://github.com/QwenLM/qwen-code/issues/23387) | 28f89a5f38878817d1d0cd1d |
| 2026-12-30 | deepseek-v4-1-flash-1017 | coding, scope | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77581) | 27160292db05c8168882eaa8 |
| 2026-12-30 | gpt-6-3-astra | coding | positive | [GitHub](https://github.com/openai/codex/issues/70642#issuecomment-8222022031) | 1eb5a8fa156c2f37aa7f5744 |
| 2026-12-30 | claude-opus-5-5 | agent, coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8205694893) | 16476a06e6ebed3c8ff43b4e |
| 2026-12-30 | qwen4-35b-a3b | agent | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/24055#issuecomment-8228706379) [GitHub](https://github.com/ggml-org/llama.cpp/issues/24055#issuecomment-7872336275) | 123e9e2b4709386a4d012ae4 |
| 2026-12-30 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/15021#discussioncomment-20927024) | 07693e1b72a0850225c898a0 |
| 2026-12-30 | qwen3-8-27b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/28867#issuecomment-8222815651) | 008054cae3af9a188b2f6d2b |
| 2026-12-29 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33673#issuecomment-8173120399) [GitHub](https://github.com/ggml-org/llama.cpp/issues/33673#issuecomment-8172228019) [GitHub](https://github.com/ggml-org/llama.cpp/issues/36101) | ff181901d7ba6d7831c4a7ad |
| 2026-12-29 | glm-5-4 | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36252#issuecomment-8202791251) [GitHub](https://github.com/anthropics/claude-code/issues/121375#issuecomment-8195421336) | fbd6b79bbc0b4751f365cda7 |
| 2026-12-29 | gpt-6-2-sol | agent, coding, research | negative | [GitHub](https://github.com/openai/codex/issues/45955#issuecomment-8174910754) | f8cdf167cb0b8657440590a0 |
| 2026-12-29 | claude-opus-5-5 | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/89281#issuecomment-8176137078) [GitHub](https://github.com/anthropics/claude-code/issues/121246) | f6a74485720d72c31e84dfff |
| 2026-12-29 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/77099) | dbecff2b70b273e73ffa0104 |
| 2026-12-29 | minimax-m4 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77091) | dab923ffa12ec22bef77f5c2 |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71490) | c32ed726df6198fbd1c013f2 |
| 2026-12-29 | gpt-6-2-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71326#issuecomment-8177309368) | c0e9e30f3b98515b794f7487 |
| 2026-12-29 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8199813121) | b76ae712dcf6ce6eb3913e25 |
| 2026-12-29 | qwen3-8-27b | coding, oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/32475#issuecomment-8172856626) | a94d35e964037d17f340edb7 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/77260) | a5880f1b84e57bc0617a29c8 |
| 2026-12-29 | claude-opus-5-5 | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/120737#issuecomment-8193197855) | 91287d3354ce63988b4a7c8f |
| 2026-12-29 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77247#issuecomment-8198245910) | 83a7793acbd37030de46d60b |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36101#issuecomment-8189278630) | 7d998946bac57ea149b64b89 |
| 2026-12-29 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20863847) | 6bafe0a028ab68f4f730dd1e |
| 2026-12-29 | qwen3-8-27b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36037#issuecomment-8172032302) | 615c80a0881ba00e014da568 |
| 2026-12-29 | qwen4-35b-a3b | agent, coding, oscillation | unknown | [GitHub](https://github.com/cline/cline/issues/16272) | 583db56fa614746fd6502164 |
| 2026-12-29 | qwen3-8-27b | coding, oscillation | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35562#issuecomment-8190119923) [GitHub](https://github.com/ggml-org/llama.cpp/issues/35562#issuecomment-8160079218) | 4f2c9e1e6bceddd603e094bc |
| 2026-12-29 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8169687269) | 4595f25839b91727fb7dc757 |
| 2026-12-29 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33817#issuecomment-8194751328) | 3b810895aa8bcb227e990341 |
| 2026-12-29 | gpt-6-2-sol | coding | negative | [GitHub](https://github.com/openai/codex/issues/62152#issuecomment-8171047188) | 35538164cbb36bcc0ecc7bed |
| 2026-12-29 | qwen4-35b-a3b | agent, coding, design, oscillation | negative | [GitHub](https://github.com/QwenLM/qwen-code/issues/23098) | 302951b2fd10a38c0d677eec |
| 2026-12-29 | gpt-6-3-astra | agent, coding, incomplete, oscillation | positive | [GitHub](https://github.com/openai/codex/issues/71536) | 2876d71ae82ee8cfa9a328f0 |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77271) | 0efba276b19890464890e416 |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35923#issuecomment-8187289821) | 07b802b1ae56a9a00217ccee |
| 2026-12-29 | gpt-6-3-astra | agent, coding, incomplete | negative | [GitHub](https://github.com/openai/codex/issues/71480) | 0251de4bba44e9f73af094d6 |
| 2026-12-28 | glm-5-3 | agent, coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/76966) | e3d7b8a88179af2e2ae07465 |
| 2026-12-28 | glm-5-3 | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/19102#discussioncomment-20825576) | e216d72b3f754f60304de79d |
| 2026-12-28 | gpt-6-3-astra | coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8138681010) | df58361b0dfdb4243f475a4b |
| 2026-12-28 | qwen4-35b-a3b | coding | mixed | [GitHub](https://github.com/ggml-org/llama.cpp/issues/31509#issuecomment-8133792234) | da1d2274bdfbf03fcc480d05 |
| 2026-12-28 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/30010#issuecomment-8167792937) [GitHub](https://github.com/ggml-org/llama.cpp/issues/34117) | d67753a87a24185a908761ab |
| 2026-12-28 | claude-opus-5-5 | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/119769#issuecomment-8135322993) | ce2d6c7bf23ff785d9273edd |
| 2026-12-28 | gemini-4-neon | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8134316978) | bf39b1f5d85df56858f95467 |
| 2026-12-28 | deepseek-v4-1-flash-1214 | agent, coding, incomplete, oscillation | negative | [GitHub](https://github.com/anomalyco/opencode/issues/76925) | bb29f2fae3d3b4e449c4edce |
| 2026-12-28 | claude-opus-5-5 | agent, coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/121185) | a729febef5e962077bce7ec5 |
| 2026-12-28 | qwen4-35b-a3b | agent, coding, incomplete | positive | [GitHub](https://github.com/anomalyco/opencode/issues/59259#issuecomment-8167924597) | a3af94f155b181f49a99a712 |
| 2026-12-28 | deepseek-v4-1-flash-1214 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59857#issuecomment-8163027417) | 9ec81a185307339178cdec5d |
| 2026-12-28 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/27093#issuecomment-8146540378) | 8aa4bd1c24c3c7e05b47f786 |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71367) | 6cb55bb3200e9ceb852bebff |
| 2026-12-28 | gpt-6-2-sol | coding | negative | [GitHub](https://github.com/openai/codex/issues/70932#issuecomment-8164210634) | 65035bbddc066455d4545694 |
| 2026-12-28 | gpt-6-3-astra | coding, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/70536#issuecomment-8163500664) | 58a25769ab4a05b39ad63aa0 |
| 2026-12-28 | qwen3-8-27b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/30010#issuecomment-8158869080) | 28263b616a5f3de81562bbf0 |
| 2026-12-28 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8155949688) | 0a9e46318ea7136d31bf6b7b |
| 2026-12-27 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76626#issuecomment-8119957185) | ebcd3fd024713d82c4b0f3d7 |
| 2026-12-27 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/26873#issuecomment-8132259750) | c60c6ce2fd83d0f55d1c85e2 |
| 2026-12-27 | qwen4-35b-a3b | agent, coding | negative | [GitHub](https://github.com/QwenLM/qwen-code/issues/22798#issuecomment-8128016228) | a821ff3c4d031a1ee9920e97 |
| 2026-12-27 | gpt-6-3-astra | coding, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/66392#issuecomment-8113182104) | a0b40e4214d242820ad9b916 |
| 2026-12-27 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/64325#issuecomment-8116402664) | 7fd9d1a42b6df69c22d26a0e |
| 2026-12-27 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8107829104) | 759b31c24258748b6febe550 |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69640#issuecomment-8126844112) | 3f323690f0fe69ba863c9225 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/62152#issuecomment-8121213761) | 2007cc78c0799f8ab032f7da |
| 2026-12-26 | qwen4-35b-a3b | coding, research, incomplete, oscillation | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35954) | d3f9a63193394c3a99cb7458 |
| 2026-12-26 | glm-5-4 | agent, coding, oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35931) | b6600327b4fae09b3c8916de |
| 2026-12-26 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/68860#issuecomment-8102800377) | 9bc3e516d1b41df71f4b7625 |
| 2026-12-26 | deepseek-v4-1-flash-1214 | coding, oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/19102#discussioncomment-20758177) | 96c5ac18839c1b5f00025ac7 |
| 2026-12-26 | claude-opus-5-5 | agent, coding, research, oscillation, scope | mixed | [GitHub](https://github.com/anthropics/claude-code/issues/120773) | 8f834ff0cbc84da1141d1a28 |
| 2026-12-26 | glm-5-4 | coding | unknown | [GitHub](https://github.com/QwenLM/qwen-code/issues/14410#issuecomment-8091633902) [GitHub](https://github.com/QwenLM/qwen-code/issues/15545#issuecomment-8044179787) | 8d7b3eddc322594385a34330 |
| 2026-12-26 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/26873#issuecomment-8096447645) | 87a45887831c9350d4356671 |
| 2026-12-26 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/68686#issuecomment-8090950905) | 5214e8cf27415d2e68b73a9a |
| 2026-12-26 | glm-5-4 | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35931#issuecomment-8091375479) | 26cb69ca3a0d8185d09d05c6 |
| 2026-12-26 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/68860#issuecomment-8101497637) | 16a8191c7987e35ca21ae3ec |
| 2026-12-26 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69561#issuecomment-8088668573) | 099ce4941538db51c299ab51 |
| 2026-12-25 | deepseek-v4-1-flash-1214 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76221#issuecomment-8077622421) [GitHub](https://github.com/anomalyco/opencode/issues/76221) | f1aa93405025cead496ffab4 |
| 2026-12-25 | deepseek-v4-1-flash-1214 | agent, coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/58354#issuecomment-8059335638) | f0a8c4f57ff8383a1e8dcb41 |
| 2026-12-25 | claude-opus-5-5 | coding | negative | [GitHub](https://github.com/anthropics/claude-code/issues/120428) | da9d1e3c40ff052ed462673e |
| 2026-12-25 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70408#issuecomment-8075299674) | 352fcadd0500fc07aee5ddee |
| 2026-12-25 | deepseek-v4-1-flash-1214 | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/19102#discussioncomment-20748686) | 29a7d24e1ecff4883822b3ab |
| 2026-12-24 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-8046695716) | fcde938f89f5dcd7fc444c39 |
| 2026-12-24 | gpt-6-2-sol | coding | positive | [GitHub](https://github.com/openai/codex/issues/70375#issuecomment-8027572757) | dc015b72a61cb5c56b40cc12 |
| 2026-12-24 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-8035270477) | c2aa731aec02d51bd3639b16 |
| 2026-12-24 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8041612339) | ac60089b30310a8d32ae892c |
| 2026-12-24 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8045824760) | 843345800c3662c1052963a9 |
| 2026-12-24 | minimax-m4 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/71609#issuecomment-8029231981) | 7fdea49adb30e8690879e68b |
| 2026-12-24 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8015095564) | 73ca6dba73699da6cc4b2311 |
| 2026-12-24 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-8036011940) | 6277b28d04cdac40b19cae8c |
| 2026-12-24 | deepseek-v4-1-flash-1214 | agent, coding | mixed | [GitHub](https://github.com/anomalyco/opencode/issues/71197#issuecomment-8036315650) | 491767eee7aec617f10eacee |
| 2026-12-24 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8017648568) | 0435980f35a1611917d093a3 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | agent, coding | positive | [GitHub](https://github.com/anomalyco/opencode/issues/75673) | 9b90638008fa47798ff22613 |
| 2026-12-23 | glm-5-4 | coding, oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35709) | 9854aecb16b381baa10b7b85 |
| 2026-12-23 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7990632136) | 51485f01ac97c568a0bfb9aa |
| 2026-12-23 | gpt-6-3-astra | coding | mixed | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7972784225) [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7962075234) | 009173356a01220a91f21e16 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/74941) | e0ef60869489ab406ca7b3ab |
| 2026-12-22 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7948470617) | d914dd8faf63f09f8c1f774c |
| 2026-12-22 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/64568#issuecomment-7946132705) | 807d1b4218702e7e69fce05d |
| 2026-12-22 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/69875#issuecomment-7971484501) | 2141c677c2bdf8e03c657c7c |
| 2026-12-21 | gpt-6-3-astra | coding, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/64568#issuecomment-7905067670) | ee30fec51e4f87014fd94fba |
| 2026-12-21 | gpt-6-3-astra | agent | unknown | [GitHub](https://github.com/openai/codex/issues/69127#issuecomment-7913558779) | b79f12a5c995d7ff7dd2e3b7 |
| 2026-12-21 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/68686#issuecomment-7915746042) [GitHub](https://github.com/openai/codex/issues/68686#issuecomment-7858647880) | 869451347200ccdd01493acc |
| 2026-12-20 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7880732407) | e11d2357a6d1ac0988b139c0 |
| 2026-12-20 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7880743662) | ca7043f9decf035f15016327 |
| 2026-12-20 | gemini-4-neon | oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35313) | 4eea28bc99ecd76303e75c21 |
| 2026-12-20 | qwen4-35b-a3b | coding | positive | [GitHub](https://github.com/QwenLM/qwen-code/issues/14215#issuecomment-7880961915) | 3648c42505aa773525aa046e |
| 2026-12-20 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7882858247) | 177cdbc4aae755b018f50f38 |
| 2026-12-19 | glm-5-3 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/71609#issuecomment-7876717271) | b4ddddca59c87655e7652bed |
| 2026-12-19 | gpt-6-2-sol | agent | unknown | [GitHub](https://github.com/openai/codex/issues/68231#issuecomment-7857434425) | 93c140cde799c476afb523c2 |
| 2026-12-18 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7849714628) | b0cd8376ff6b83dd54cdfcae |
| 2026-12-18 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/68686#issuecomment-7833746600) | 9459ef43dfdb3fee0f3cab87 |
| 2026-12-18 | gpt-6-3-astra | coding, research | negative | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7833168485) | 55da1030d2a6086727b0c906 |
| 2026-12-18 | gemini-4-neon | agent, coding, instructions | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/73184) | 4dc4662872628f3283f79e53 |
| 2026-12-17 | gpt-6-3-astra | — | negative | [GitHub](https://github.com/openai/codex/issues/68686#issuecomment-7795080669) | f5d71fa85b6d8eb15b141fc2 |
| 2026-12-17 | kimi-k3-1-pro | coding, research | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/72446#issuecomment-7823538568) [GitHub](https://github.com/anomalyco/opencode/issues/72446) | ec63c920a2e888ed73b5b54b |
| 2026-12-17 | claude-opus-5-5 | coding, research | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/72268) | 5da3c0e43548874dec6e8be7 |
| 2026-12-17 | gemini-4-neon | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/56862#issuecomment-7813781953) | 44a0f10fa125591ae3855f6a |
| 2026-12-17 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/30884#issuecomment-7812498050) | 2b5c02eaf666ee5e29e91fc0 |
| 2026-12-16 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7758507898) | df0f893f34be67f1564540fc |
| 2026-12-16 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/71609#issuecomment-7762541510) | b7829e34bf5e30ed5eaa0a13 |
| 2026-12-16 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7754047222) | 8e9ca5b0eec7501f2463efcb |
| 2026-12-16 | qwen4-35b-a3b | oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34920) | 605e0a858282d81187a5c965 |
| 2026-12-16 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7764098345) | 381c95c85526f405c1ff5923 |
| 2026-12-16 | glm-5-4 | agent, research | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34906) | 25ae0e305f8cb4cd71d58c52 |
| 2026-12-16 | claude-opus-5-5 | coding | negative | [GitHub](https://github.com/anthropics/claude-code/issues/117873) | 25655c78ecf32316000c02d0 |
| 2026-12-15 | gemini-4-neon | agent, coding, instructions | positive | [GitHub](https://github.com/anthropics/claude-code/issues/2544#issuecomment-7745073849) | aabab434efd1ceec662fa09d |
| 2026-12-15 | deepseek-v4-1-flash-1214 | coding, oscillation | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/54861#issuecomment-7718597600) | 676bbd35130eb9670033f42f |
| 2026-12-15 | qwen3-8-27b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34117#issuecomment-7743302014) | 3c8de2baf269af982fb5a14c |
| 2026-12-15 | gemini-4-neon | agent, coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/2544#issuecomment-7736869465) | 38fcbad808ebfac8814c2c18 |
| 2026-12-15 | minimax-m4 | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/60420#issuecomment-7724692400) | 1653dfec54d550e7c5b8c3b1 |
| 2026-12-14 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34117#issuecomment-7704050345) | d836debace167c44ffc15b31 |
| 2026-12-14 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7699690717) | d53451a7b790d47a790b6e47 |
| 2026-12-14 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34117#issuecomment-7714740071) | c95f53a406f1c4d72812d153 |
| 2026-12-14 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7717198161) | 84f01708f30aa6b1de3e1863 |
| 2026-12-14 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7705906699) | 5e9591587f664d7fb3fafbf3 |
| 2026-12-14 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7696817061) | 4f3e57e9df0befdf26e05615 |
| 2026-12-14 | gpt-6-2-sol | agent | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7684764090) | 3fa2544d86d225d1bc31edc6 |
| 2026-12-13 | gpt-6-3-astra | agent, coding, design, incomplete, oscillation | negative | [GitHub](https://github.com/openai/codex/issues/66392#issuecomment-7665521617) | 401e4381f2ce7329043cfbd7 |
| 2026-12-12 | minimax-m4 | coding | positive | [GitHub](https://github.com/anomalyco/opencode/issues/70477) | b862a6440df361f33090781e |
| 2026-12-12 | qwen3-8-27b | oscillation | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/32810#issuecomment-7641607773) | 7202a68ee747eccac9a8c906 |
| 2026-12-12 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34485) | 53a5e016031508644f18e38f |
| 2026-12-11 | minimax-m4 | coding, incomplete | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/54801#issuecomment-7621870146) | 22c8d9b6ba59c07f533846fa |
| 2026-12-10 | minimax-m4 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/54801#issuecomment-7586599661) | fd2123c911f41e3006739cfd |
| 2026-12-10 | gemini-4-neon | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/66318#issuecomment-7589466511) | 9697d0c87d11445cd92e95f9 |
| 2026-12-09 | step-5 | agent, coding, oscillation | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/45442#issuecomment-7542294146) | e3d94afdf948c6c0a5078f7e |
| 2026-12-09 | kimi-k3-1-pro | agent, coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/69512#issuecomment-7564840039) [GitHub](https://github.com/anomalyco/opencode/issues/69512) | d530adfcaadf9f28ffe18171 |
| 2026-12-09 | minimax-m4 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/54801#issuecomment-7539903868) | c6ee0790f3e44ef90560fb7c |
| 2026-12-08 | claude-opus-5-5 | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/115056) | df2ba8cfbfce29ac921c8e34 |
| 2026-12-07 | claude-opus-5-5 | agent, coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/114995) | 94dbeda1601e0278c36cd89c |
| 2026-12-06 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7467441684) | ec34421fc4d93bd7ffb9dd56 |
| 2026-12-05 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7439962060) | 5e14ee87ad3cb0eb2b29898c |
| 2026-12-05 | qwen4-35b-a3b | coding, oscillation, instructions | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/23268#issuecomment-7444562887) | 59c030f4c1e39c0b6f03bb44 |
| 2026-12-04 | gpt-6-2-astra | design, incomplete | negative | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7408019254) | b7b3e1d447b6cf68f5f08ed4 |
| 2026-12-04 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751) | 6a198c3ce3cd8c20e48aca57 |
| 2026-12-04 | qwen3-8-27b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/32810#issuecomment-7397460678) | 5bf02dc2e95b79d1c82e50ac |
| 2026-12-04 | minimax-m4 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/53914#issuecomment-7416073033) | 386f1de9943e984f66865b9f |
| 2026-12-03 | deepseek-v4-1-flash-1017 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/67923#issuecomment-7375068335) | cd049867a70913cdcc3d1ac3 |
| 2026-12-03 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/63779#issuecomment-7372170482) | 7bb4835a10e09428c32140a1 |
| 2026-12-03 | deepseek-v4-1-flash-1017 | agent, coding | mixed | [GitHub](https://github.com/anomalyco/opencode/issues/67942) | 24000f0ebe4f4ba3067930b9 |
| 2026-11-30 | kimi-k3-1-pro | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/61775#issuecomment-7277529663) | 3dcc206d0befcc39401e483b |

## 服务与渠道 · 149 组

| 日期 | 版本线索 | 任务与行为 | 倾向初筛 | 原帖与追评 | 编号 |
|---|---|---|---|---|---|
| 2027-01-01 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/71999) | fc272088c6fb90d4f46c4a76 |
| 2027-01-01 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71995) | 92ac75f838fa837ee066d520 |
| 2027-01-01 | gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141747) | 5cd3ce524fa730b41d801539 |
| 2027-01-01 | gpt-6-3-astra | coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8271109277) | 1fbe57171476dcd291a6a9bd |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71885) | fc54a919a7ce75c987956983 |
| 2026-12-31 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71981) | faadfaf35c32500225b5ab14 |
| 2026-12-31 | kimi-k3-1-pro | — | positive | [GitHub](https://github.com/anomalyco/opencode/issues/74834#issuecomment-8262062077) | f8ecf0b709817f73306098c5 |
| 2026-12-31 | gpt-6-3-astra | agent, coding, research, verification | unknown | [GitHub](https://github.com/openai/codex/issues/71986) | e489251b8658ef9ed3508130 |
| 2026-12-31 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/121804) | d93f4edd18527ee3385cbcdb |
| 2026-12-31 | gpt-6-2-sol | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51137227) | d7f6bebba1f33b0a28ab4a2e |
| 2026-12-31 | gpt-6-1-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71982) | ca974fcb3af496fe4fc180d0 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138883) | ca4c2bb0c1286a90a4976919 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71851) | c6bb379a847756d6943b900b |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71696#issuecomment-8242264725) | b8d0003dafb6d39d291c1b5a |
| 2026-12-31 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77742) | a85d57db4b06be1fd608c458 |
| 2026-12-31 | gpt-6-2-sol | coding, design | negative | [GitHub](https://github.com/openai/codex/issues/71888) | 8d2d93ee5eaeb5b329538078 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138518) | 8b07efc9bb51bfc17d8b72a8 |
| 2026-12-31 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/71847) | 80b7a63db71028e04567731f |
| 2026-12-31 | qwen4-35b-a3b | coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36037#issuecomment-8245717835) | 69bcb9153f421c6e425401c3 |
| 2026-12-31 | gpt-6-3-astra | agent, coding | mixed | [GitHub](https://github.com/openai/codex/issues/70780#issuecomment-8240125724) | 39144aeb8fa6a8520d47bae0 |
| 2026-12-31 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/66392#issuecomment-8248738592) | 339a9f0d504d00572a97ed30 |
| 2026-12-31 | gpt-6-3-astra | agent, coding, design, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71855) | 103e989552265b34189b6c5e |
| 2026-12-31 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71859) | 0e8aeb5bb4d338e430de58ef |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139268) | 02ced833033d79a19f8045cd |
| 2026-12-30 | gpt-6-3-astra | coding | positive | [Hacker News](https://news.ycombinator.com/item?id=51114936) | f93bef480dfe5ba35b5fd22c |
| 2026-12-30 | gpt-6-3-astra | coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/70289#issuecomment-8205316279) [GitHub](https://github.com/openai/codex/issues/69659#issuecomment-8205315910) | f5dd023d0af24b4f88e445ae |
| 2026-12-30 | gpt-6-3-astra | design | unknown | [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8231215498) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8231197006) | daa2e09a5586a9449f857965 |
| 2026-12-30 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8213852426) [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8195602112) [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8134386817) [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8163737590) | c88caf48db055932cb56a7a1 |
| 2026-12-30 | gpt-6-3-astra | coding, research | mixed | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8205533529) | af9b60663604a74892741769 |
| 2026-12-30 | glm-5-4 | coding, oscillation | negative | [GitHub](https://github.com/anomalyco/opencode/issues/77533) | 9683b6f23147c9638d0a4fbe |
| 2026-12-30 | gpt-6-3-astra | coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/71675) | 8354b73901b9e7cc8af0d227 |
| 2026-12-30 | gpt-6-3-astra | agent, coding, incomplete, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/71677) | 6488d92288e04c35302dd1d1 |
| 2026-12-30 | glm-5-4 | coding | positive | [GitHub](https://github.com/anomalyco/opencode/issues/47788#issuecomment-8228830880) | 60488235e81473c449671c40 |
| 2026-12-29 | gpt-6-2-sol | coding | positive | [GitHub](https://github.com/openai/codex/issues/71502) [GitHub](https://github.com/openai/codex/issues/69640#issuecomment-8175675541) | fe8a3f62d6f120d6228a7b43 |
| 2026-12-29 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/77049) | e1a4082f356422d6bca534b9 |
| 2026-12-29 | glm-5-3 | agent, coding, design | positive | [Hacker News](https://news.ycombinator.com/item?id=51101855) | da0ccd0cc4489f18aaf40012 |
| 2026-12-29 | claude-opus-5-5 | — | positive | [Hacker News](https://news.ycombinator.com/item?id=51098455) | d9a655ba73f104ce01170f67 |
| 2026-12-29 | gpt-6-3-astra | coding, design | negative | [GitHub](https://github.com/openai/codex/issues/71029#issuecomment-8185282255) | d0869b88814fffe359bfa42e |
| 2026-12-29 | gpt-6-3-astra | coding, design, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71582) | ce991f3ba0382f4d36bfb081 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/77051) | c4610f24f25e110012c749d2 |
| 2026-12-29 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/71494) | af0ba8ce70f1897b1248a359 |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71029#issuecomment-8195230442) | acf50ad930313d4efe30893f |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69653#issuecomment-8174056209) | a0c532b6cdc1d45d88becfda |
| 2026-12-29 | gpt-6-2-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71572) | 93f37cb30779ad074c09f679 |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51099491) | 91de8c2bb267f011df5950b5 |
| 2026-12-29 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71492) | 91cc4d00b8389c975bd25079 |
| 2026-12-29 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/45955#issuecomment-8178396654) | 86af394dae72d41b1bd946fd |
| 2026-12-29 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109576) | 7d4c0f96da250dd0567719ed |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100233) | 7a7caec8da2a6ccf5439f58c |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51097903) | 5c5577e78c82a9d416b0ad0a |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/64325#issuecomment-8176606726) | 4c568ea2a7b6ab5bde0247d8 |
| 2026-12-29 | glm-5-4 | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71609#issuecomment-8194055364) | 29703d9df1034d27576dd4e3 |
| 2026-12-29 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/42717#issuecomment-8197806057) | 0b3ee529e9e3204c155835aa |
| 2026-12-28 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/73471#issuecomment-8138484557) | fdcddb1119a77a50df6e9644 |
| 2026-12-28 | gpt-6-2-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71326) | e67da4adfcdf9fec8e6a0e71 |
| 2026-12-28 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8138824924) | e0ad2decd664763158e5e059 |
| 2026-12-28 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71333) | a4b4745930a5f0d7405edb1b |
| 2026-12-28 | glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51088099) | 76d1fe3158f26263747464b4 |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70815#issuecomment-8147001596) | 74e14206962598675e8c758f |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/70815#issuecomment-8139314696) | 56ae0cc893b52cf159cf51bc |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76837#issuecomment-8147021989) | 3bb03b6aa8db047256b190d9 |
| 2026-12-28 | gpt-6-3-astra | agent, coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71381) | 2ee028da527b0d8d45bb774d |
| 2026-12-28 | claude-opus-5-5 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/63318#issuecomment-8155574473) | 0e222b447eeeb78b83e076f8 |
| 2026-12-27 | gpt-6-3-astra | design | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8122697435) | f770a6932d054a0360d025cd |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71182) | f30b72f33d8780fa682bf97a |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70815#issuecomment-8119872961) [GitHub](https://github.com/openai/codex/issues/70815#issuecomment-8118938334) [GitHub](https://github.com/openai/codex/issues/70815#issuecomment-8120400008) | f1985e1e7a372ee13c93ea12 |
| 2026-12-27 | qwen4-35b-a3b | agent, coding, research, incomplete | negative | [GitHub](https://github.com/QwenLM/qwen-code/issues/22798) | e8debd99b95c7e3085db10eb |
| 2026-12-27 | qwen4-35b-a3b | agent, coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/58354#issuecomment-8129548487) | c7aa4b691407f140478573d3 |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71180) | a9d48cc5487241d68b4013da |
| 2026-12-27 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/71165) | 9534e6c68f94760c4d1793c6 |
| 2026-12-27 | gpt-6-3-astra | — | negative | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8126314161) | 89bf153ebd23c1e0389ce61c |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-8109776741) | 566144b2f8304bc471e54449 |
| 2026-12-27 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36078) | 50e14e14a25ec84b76661ab9 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/70463#issuecomment-8115639004) | 252e58e80793f4097b630c1a |
| 2026-12-26 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70932) | c454d162b23e0bd98c28e17a |
| 2026-12-26 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-8092029963) | 24ed797f3f4e6954c169cc91 |
| 2026-12-26 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/70815) | 1b4df98502892991006d4e4a |
| 2026-12-26 | gpt-6-2-sol | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/70825) | 107318b2c56e926d621b6d7c |
| 2026-12-25 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/76080) | 9ab78a56e64a6455fee35812 |
| 2026-12-25 | qwen4-35b-a3b | agent, coding, research, design | mixed | [GitHub](https://github.com/openai/codex/issues/70730) | 455c762d29f7257aae4af150 |
| 2026-12-25 | deepseek-v4-1-flash-1214 | coding | positive | [GitHub](https://github.com/anomalyco/opencode/issues/76220) | 0dd0e851236538b49713372d |
| 2026-12-24 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51042517) | ddea817512a5351342033ed9 |
| 2026-12-24 | glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51042153) | d51ef4c5c52aae5b079fa072 |
| 2026-12-24 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-8019408770) | a42f27fe83a09d654c42c074 |
| 2026-12-24 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-8014038388) | 7c31d43719b77f2ea15e6a4c |
| 2026-12-24 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69748#issuecomment-8037007569) | 7bdd110a4c1440ef473e8752 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51020801) | f5abcb29c5ff9c13b901a7f4 |
| 2026-12-23 | gpt-6-2-sol | incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/70375) | e17ad11cf12537c7cb23a369 |
| 2026-12-23 | gpt-6-3-astra | agent, coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-7994982446) | e158bf02ac366290b5239228 |
| 2026-12-23 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51022986) | c8ab02829f92f328216d60e4 |
| 2026-12-23 | gpt-6-2-sol | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/70408) | 98eb952a869d4fc020477168 |
| 2026-12-23 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/35607) | 8e0f0b8dda9605543e4a4e18 |
| 2026-12-23 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69875#issuecomment-7983116910) | 63d028c069ce2c8e1fa59b56 |
| 2026-12-23 | qwen3-8-27b | coding | negative | [Hacker News](https://news.ycombinator.com/item?id=51024462) | 6189e34429acb27230e217a6 |
| 2026-12-22 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003581) | f326d965de1e8150dc7c0fe4 |
| 2026-12-22 | gpt-6-3-astra | agent, coding | mixed | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7938394726) | c2dbb2ba7da860f86d415f26 |
| 2026-12-22 | glm-5-3 | — | mixed | [Hacker News](https://news.ycombinator.com/item?id=51012116) | b01ae39702635d9d3f4d61a2 |
| 2026-12-22 | glm-5-4 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/74212#issuecomment-7941069968) | abc0deb6f76cdf5b666a8a79 |
| 2026-12-22 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008335) | 7cbdd96763884a11ae346c67 |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011970) | 7b31c967b5904c61a5befd2e |
| 2026-12-22 | gpt-6-3-astra | coding, research, design | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-7971897331) | 5b3bb03b0f4f758a6e1f93aa |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003659) | 55f494200afd7699dd765153 |
| 2026-12-22 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004338) | 18ec4c969b3a9276caa00f81 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/68686#issuecomment-7899944271) | fc34a08073971838f9a31ee9 |
| 2026-12-21 | deepseek-v4-1-flash-1214 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7916158693) | e58f43a84acb6e9e9a30a163 |
| 2026-12-21 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69910) | 6ab5b91a46a3d38909c74b0c |
| 2026-12-21 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995629) | 516f7c236b173c5e2fd34a60 |
| 2026-12-21 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995140) | 4a55cbf9df357aff9b450c8a |
| 2026-12-21 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7921878357) | 46a8fce0ab69a88d073f4bba |
| 2026-12-21 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/74212) | 00f951c935235fc9efba96ad |
| 2026-12-20 | gpt-6-3-astra | coding, design | negative | [GitHub](https://github.com/openai/codex/issues/69605) | 75c766bf078d2e0e76bfb73a |
| 2026-12-20 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-7890011939) [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-7874652008) | 2950ee26688df157fa0b3540 |
| 2026-12-19 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50970687) | e1059ef0aed3c7217e220701 |
| 2026-12-19 | gpt-6-2-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50971495) | b29d9c14b3d8ec21708992a0 |
| 2026-12-19 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50971397) | b105213565b55d88a1d7c5d4 |
| 2026-12-18 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7836879366) | f191411017feccc383aeff06 |
| 2026-12-18 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7829920181) | b5e3e713a200b4227de45ae1 |
| 2026-12-18 | gpt-6-2-sol | coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7839732466) | 81b7e5d0602610bcf274850d |
| 2026-12-17 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7818405154) | dac865704a8fb3d8bb62408b |
| 2026-12-17 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7814023653) | cea3035b4edd51fb4986944c |
| 2026-12-17 | gpt-6-3-astra | coding | mixed | [GitHub](https://github.com/openai/codex/issues/68686) | b68b3e1e0f1e94823d0c58f2 |
| 2026-12-17 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7801691511) | af1c970387802ecc6637fc86 |
| 2026-12-17 | qwen4-35b-a3b | coding | mixed | [GitHub](https://github.com/anomalyco/opencode/issues/71942) [GitHub](https://github.com/anomalyco/opencode/issues/71942#issuecomment-7800770115) | 4876072cd544f005f18815b1 |
| 2026-12-16 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7764213188) | e939a7101ead854d09d9e0fc |
| 2026-12-16 | gpt-6-1-sol | coding, incomplete, instructions | negative | [GitHub](https://github.com/openai/codex/issues/68605) | d466f4b41008efa4c3b69a94 |
| 2026-12-16 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7786585376) | 8da45c70821947dfa01fa1cd |
| 2026-12-16 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7782419558) | 069b7e91914b9b88cae7ad92 |
| 2026-12-15 | gemini-4-neon | — | positive | [Hacker News](https://news.ycombinator.com/item?id=50899059) | ff19e9f1abb4d35e5eaa80cd |
| 2026-12-15 | qwen4-35b-a3b | agent, coding | positive | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34485#issuecomment-7725913279) | ac0c2fbd19abcdac9822746f |
| 2026-12-15 | gpt-6-3-astra | agent, coding | negative | [GitHub](https://github.com/openai/codex/issues/67776#issuecomment-7734693759) | 521a44f9bc4c79bd0ea5c105 |
| 2026-12-15 | gpt-6-3-astra | coding, incomplete | negative | [GitHub](https://github.com/openai/codex/issues/68110) | 16c8350f5d9a2d82fa20b690 |
| 2026-12-14 | gpt-6-3-astra | coding | negative | [GitHub](https://github.com/openai/codex/issues/67815) | 3a09f60867942f87823bc011 |
| 2026-12-13 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67729) | d26c6b4975e3b18e7b8ac6cf |
| 2026-12-13 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50876014) | cb27fa4cf7de1d1e4bc0dd0c |
| 2026-12-13 | gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50871987) | c1f7b54f31f2ba373139485b |
| 2026-12-12 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539) | fbeba5b142466ef9e6002bb5 |
| 2026-12-12 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50870073) | 4f420d0e5e598536a214a134 |
| 2026-12-11 | deepseek-v4-1-flash-1017 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50850973) | cf64349ae6e106960fe1a725 |
| 2026-12-11 | kimi-k3-1-pro | agent, coding, research | positive | [Hacker News](https://news.ycombinator.com/item?id=50859597) | 9fa883e1011bea4cbca2495e |
| 2026-12-11 | glm-5-3 | agent | positive | [GitHub](https://github.com/anomalyco/opencode/issues/59293#issuecomment-7623818403) | 4791e2990206090ced1cf940 |
| 2026-12-10 | gpt-6-2-astra | agent, coding, research, oscillation, instructions | negative | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7598932840) | 480a7efbd011285b5f1ad464 |
| 2026-12-06 | qwen4-35b-a3b | agent, coding | negative | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7467442688) | 56c1178cabad659afd5d6fa4 |
| 2026-12-05 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50779355) | 47ae7e82fd99ed65993c38d0 |
| 2026-12-03 | glm-5-4 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/67284#issuecomment-7394554789) | c797c4dc5f46fccc43d6861d |
| 2026-12-03 | glm-5-3 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7363121651) | 65ba76bd041ad9ac649d082b |
| 2026-12-03 | deepseek-v4-1-flash-1017 | coding | negative | [GitHub](https://github.com/anomalyco/opencode/issues/67923) | 2e1977f738b30c2e181b6602 |
| 2026-12-03 | gpt-6-2-sol | coding | negative | [GitHub](https://github.com/openai/codex/issues/65462) | 2bcd554dcf117a772d4af761 |
| 2026-12-01 | gemini-4-neon | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/65419#issuecomment-7301726811) | 8582fef231505955fe936483 |
| 2026-11-29 | deepseek-v4-1-flash-1017 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50690687) | 79e5447630ff76badcccb11f |

## 版本或比较对象待核 · 1023 组

| 日期 | 版本线索 | 任务与行为 | 倾向初筛 | 原帖与追评 | 编号 |
|---|---|---|---|---|---|
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141919) | ff38ae76ee3edb0f081f673c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140936) | fedcd20229ad1d3f48e5a792 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141820) [Hacker News](https://news.ycombinator.com/item?id=51140268) [Hacker News](https://news.ycombinator.com/item?id=51140112) | fd9be77a18218391e9ab4682 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141776) | fc76196a2d943c41aa4a23a7 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141139) | f784822674c65d2b83a05779 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140635) | f5ece1edaec5785bf4c699c2 |
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142128) [Hacker News](https://news.ycombinator.com/item?id=51141472) | f5e94394fda2f6547787ea5b |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141910) | f5b57d10c2b44ddeba0a1424 |
| 2027-01-01 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141391) | f576f73866cc6b339d0f39e1 |
| 2027-01-01 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141793) | f4b60557e8ce6e8040cefc85 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140586) [Hacker News](https://news.ycombinator.com/item?id=51140422) [Hacker News](https://news.ycombinator.com/item?id=51139948) [Hacker News](https://news.ycombinator.com/item?id=51140202) | f28497a691be4193647d0a83 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142145) | f1a9a219b33c449bf6080a8b |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140871) [Hacker News](https://news.ycombinator.com/item?id=51140389) | f1309b347ea14bfb2ee6b8b0 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140610) | eefed7ca59d26fcc150cac50 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141155) | eed7608f1261b7601f0b63b7 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141073) | ec2a65555c5fd98222c267e8 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141378) | eb348816d1452a97d9bc2f0b |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142159) [Hacker News](https://news.ycombinator.com/item?id=51140285) | e8d829c66ece14d287ba57bf |
| 2027-01-01 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141095) | e879afc2e41eab1853d8517c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140581) [Hacker News](https://news.ycombinator.com/item?id=51140633) | e80e98ff4db8970724e407a0 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141705) [Hacker News](https://news.ycombinator.com/item?id=51141738) | e714ec1d6c0707e56c3fa7af |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140837) | e49d667979a754c24e9d80fc |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142026) | da4be0645dc9628a4865d933 |
| 2027-01-01 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141408) | d4daa3c49df8a95ecb1132bb |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141014) | d487ccd7d3cf32bb0589ab12 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142057) [Hacker News](https://news.ycombinator.com/item?id=51141983) [Hacker News](https://news.ycombinator.com/item?id=51142089) [Hacker News](https://news.ycombinator.com/item?id=51142030) | d3b3737a1b96bd5a17da0d5f |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141112) | d37cf236aa8acc9ed64b2916 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141979) | d2a7c7acb8a931649ccdfc2d |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140571) [Hacker News](https://news.ycombinator.com/item?id=51140181) | d1cb07d46fa6b3a74210f251 |
| 2027-01-01 | gpt-6-1-sol, gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/70426#issuecomment-8268682177) [GitHub](https://github.com/openai/codex/issues/70426#issuecomment-8268875105) [GitHub](https://github.com/openai/codex/issues/70426#issuecomment-8212765066) | d0fafd22e8a308e3f0495bda |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141832) | cbffb6b0834f59283b3539b2 |
| 2027-01-01 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141950) | cb9bcbd230cc3761644ca5f3 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140938) | ca375e65e668b2441fdfb256 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141393) | c94eb1cc2f6ca9c3e4ff083f |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142054) | c6f00d03e8036b23a96a198b |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140562) [Hacker News](https://news.ycombinator.com/item?id=51140262) [Hacker News](https://news.ycombinator.com/item?id=51140318) | c688c0b093cbcfb8b3169bc6 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141133) [Hacker News](https://news.ycombinator.com/item?id=51141198) | c5a2ca8111ef245124cc58af |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141894) | c41f443cd097725c7fa1072a |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140916) | c361989315ce7c48d777fe7f |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140797) | c1e04cb617fce3b6a4f4b194 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140963) [Hacker News](https://news.ycombinator.com/item?id=51140383) | c122d6f0cd6c713e95d79a78 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141727) | be7e1482f92c3197edfde2d9 |
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141077) | bd3f28a81de6524ff2dc0218 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141292) | bd0222e5e8067cc7c92c0904 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140974) | bc1d392553504af2e897c882 |
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/117251#issuecomment-8270507294) | b643b68fb3da05dd9ca34c47 |
| 2027-01-01 | claude-opus-5-5 | research, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141392) | b5b7384183bb66e08f891fc9 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142157) | b4e932d6a8bf41c31d120b27 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141349) | b1056065b5c283e6fcc5c88e |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140756) | b0375c6dd09233e27601f258 |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141053) | aa7871971a12c596b1c85be3 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142150) | a830b4350399346985b049a7 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140885) | a72f2e756415afcb81c39d69 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141181) [Hacker News](https://news.ycombinator.com/item?id=51140698) | a6f899bc2327db147a85d2dc |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141863) | a3aec91b24de54b0534e3a15 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141034) [Hacker News](https://news.ycombinator.com/item?id=51141051) | a30c753026321b58829a8e8c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141108) | a172c5de7c773e5f1252f132 |
| 2027-01-01 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142027) [Hacker News](https://news.ycombinator.com/item?id=51141586) [Hacker News](https://news.ycombinator.com/item?id=51141632) [Hacker News](https://news.ycombinator.com/item?id=51141845) | a04579da3f8cdd4af50ff5ea |
| 2027-01-01 | grok-4-8 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142040) | 9e2443a0769347e51ac4820c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141847) | 9dcbe522981427e3c767f016 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140725) [Hacker News](https://news.ycombinator.com/item?id=51140282) [Hacker News](https://news.ycombinator.com/item?id=51140251) | 9d08b715318f64b56fabef4f |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141645) | 9a5163e635e44cc9d276adbd |
| 2027-01-01 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141707) | 99a8fbddb1b2f0202884b153 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140652) | 98a4342d636e5179f0c83fb3 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141157) | 9452739bd8e357a99f4ca51a |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141122) | 8e939e881af90ff3d865f6c0 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140990) [Hacker News](https://news.ycombinator.com/item?id=51141005) | 8e80221e22781c74e201b588 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140537) | 8ce499ec452e54702d547758 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142034) | 89dba76fe3a41287d609c434 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140923) | 82b69f60ed1206d1421398c9 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140772) | 823b83db2251b60afd167111 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141484) | 817adba9f5a77abeb4876dc8 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141399) | 80e9603b870e67966e3f6d04 |
| 2027-01-01 | gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141911) | 79ea61539f7d29feb37bf4d9 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141479) | 71d40b3bbec29007b136a531 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140617) [Hacker News](https://news.ycombinator.com/item?id=51140665) | 6f4c965e5bd84e1f205d2d6f |
| 2027-01-01 | claude-opus-5-5 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141810) | 6f4553de70f1b21c6197e60c |
| 2027-01-01 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140621) | 6df2533eec82c346f2488e95 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141990) | 6cb5f95e913de7caf7ac2e58 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141156) | 6a3a44618b017c359353a0f3 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142068) | 69b66c8c925e19b75bbbe71e |
| 2027-01-01 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140727) | 6807ac70008b03197875573c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141079) | 64706f806b3d66fcc345abac |
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141955) | 62a9c8c3b814c67808c0efd6 |
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141864) | 6148fa59561f9c2c8878c1b1 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140762) | 5f11b1f75032e15d26ad5dc2 |
| 2027-01-01 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141597) | 5e2aade64747b5d9c7f81979 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141182) | 5cbbbec81ac671e70af1683d |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140637) | 52b0a73e6a9ee43233c30610 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141904) [Hacker News](https://news.ycombinator.com/item?id=51142073) | 51d609bec5ee500c247a9aea |
| 2027-01-01 | gpt-6-1-sol, gpt-6-2-sol, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70426#issuecomment-8268635364) | 4f6fc289894f8f4ce88e8e60 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141522) | 4b3fe7ec24ae1d5d07030cbe |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140538) | 490e9222a5bda7e129675aa2 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141461) | 45b2dfdd7a9977f3d142cc6f |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141527) | 4578bb4bf642b4e150a08446 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141041) | 3cd723ede2ff52b72921d64c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141952) | 3c658bcb4a4373e26d487499 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140778) | 3a682d2d3c9127081bdec1a5 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142108) | 39620ee44138d956abf928aa |
| 2027-01-01 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140647) | 3533beb2a2acb9595420af7a |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140678) | 3443bd7e982116c50f8cfa3d |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141235) | 3090b2de43ad9af99b86701d |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142081) | 2f7a33075359ae4be54a8794 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140721) | 2328ab50261b9ab1447d803f |
| 2027-01-01 | claude-opus-5-5, kimi-k3-2-flash | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141168) | 22495308210a3ec3d102db23 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141217) | 20f01627362da364b46a092c |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141038) | 1fca3a68406b7e8866e0e7ad |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141241) | 1c48a46fe26cff0adcebc046 |
| 2027-01-01 | gpt-6-2-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141475) | 16f3cbf9d81774620091c708 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51142131) | 16ee36f3b0cc3b370e6aa487 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141912) | 15ef2ac35fff41b61499bc74 |
| 2027-01-01 | claude-opus-5-5 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141804) | 148d438e8d127422eb10944e |
| 2027-01-01 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141580) | 136952b30e40665e8cc89d45 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140757) | 1312fe65d55d6f380bbbefef |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141148) | 12372f8247b2a2c743d24c89 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140880) | 118ece1ce97b17bc531110a5 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140694) | 0f1f201146a7f376a2eeeeab |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141000) | 0d817ef162bd03fdef8103a6 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141189) | 0ba6ac6f1837961269f7d5ff |
| 2027-01-01 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140948) | 0855ff252e11999cebbc47a8 |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141674) | 054d65bf78d1acafc71bd4ae |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141060) [Hacker News](https://news.ycombinator.com/item?id=51140234) | 03cb74935f864e695eaf1b91 |
| 2027-01-01 | gpt-6-1-sol, gpt-6-2-astra | incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/64392#issuecomment-8269453162) [GitHub](https://github.com/openai/codex/issues/64392#issuecomment-8232017931) | 0359f00be71eebb11cb3b50d |
| 2027-01-01 | gemini-4-neon, gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141754) | 013a246cab7112b984874b31 |
| 2027-01-01 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141720) | 006a398344279c293499bd49 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133813) | f91b43d95a5effe3315b4cf7 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135784) [Hacker News](https://news.ycombinator.com/item?id=51003339) | f6f1a49ce9f6c434fd7f3907 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140037) | f5eade1054d64fe7fc23485c |
| 2026-12-31 | deepseek-v4-1-flash-1214, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140448) | f47697d1f0868da8cd7a5fc4 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134104) | f05f0b6fed5d62d8175b19fe |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140243) | ee0876480a32be871035b716 |
| 2026-12-31 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138234) | ecbee9164e00e065360c39fc |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140121) | ec9389d733373deecf76c10a |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140334) [Hacker News](https://news.ycombinator.com/item?id=51140431) | eb751f75e1b27d1af1b8fca2 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133436) | eb0cad438cfdf9be63e4bae2 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134056) [Hacker News](https://news.ycombinator.com/item?id=51134163) [Hacker News](https://news.ycombinator.com/item?id=51004256) | ea9ad9811816bfd01a10c569 |
| 2026-12-31 | gpt-6-2-sol, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70426#issuecomment-8267808925) [GitHub](https://github.com/openai/codex/issues/70426#issuecomment-8208552383) | e62d625d540b12353846f26b |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140443) | e603a863c9d264f9b1076db5 |
| 2026-12-31 | gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136985) | e18d141bed1e89b1b87db648 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140397) | def668e6a26a13830117bddf |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140062) | ded7f01741b0a0e19f3a3eb1 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140250) | dcc5a5e37f5d95bf17938dc4 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136372) | d929ec352c4acea3495abe0c |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135272) [Hacker News](https://news.ycombinator.com/item?id=51135135) | d8bad1b608a4190ac7d9e345 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134607) | d85c0311639413ba7ba4b310 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51132500) | d5a7ff476b91e97bb0f5b802 |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140480) [Hacker News](https://news.ycombinator.com/item?id=51140476) [Hacker News](https://news.ycombinator.com/item?id=51140449) | d59f4fa9e518e137afcd13ad |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138434) [Hacker News](https://news.ycombinator.com/item?id=51000918) [Hacker News](https://news.ycombinator.com/item?id=51009879) | d32639b771b38c2101bda4e7 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140010) [Hacker News](https://news.ycombinator.com/item?id=51140288) | d2bad2eca86174f32db4c886 |
| 2026-12-31 | claude-opus-5-5, glm-5-4, minimax-m4 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139105) | d1d39f6e3bbf3574fee0396a |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139181) | cf73bdae0f37f72458469f4b |
| 2026-12-31 | gpt-6-3-astra | agent, coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135392) | ce5357962a05aab4ba466d4d |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135862) [Hacker News](https://news.ycombinator.com/item?id=51135885) | c8893ab0e19b7a1b0490e5af |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140103) [Hacker News](https://news.ycombinator.com/item?id=51140142) | c7c2d9b260d6aefe5d0c6e08 |
| 2026-12-31 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51132076) | c501e76473208a5fe1d26715 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140056) | c323f6aece44d41a5c16cea5 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134308) | c2a579e872c67f2aafb9569f |
| 2026-12-31 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51126542) | bf5381f57382e8f2fd743be3 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136357) | bd29d081abc020f857964375 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140456) | bb336df7820e6bcde8a3bfcd |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136870) | b9f9855aa4afe40e9715f7b5 |
| 2026-12-31 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136573) [Hacker News](https://news.ycombinator.com/item?id=51134802) | b99a8bda1d463a6d1a07ac10 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140306) | b715f7629e8d8adf27f36ff5 |
| 2026-12-31 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-8244255239) | af5796d540c62d4c3c4240b6 |
| 2026-12-31 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-8260401349) | acba50cb969d9698184df941 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135507) [Hacker News](https://news.ycombinator.com/item?id=51133749) | a9a85a116255da5daa0820c5 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135002) [Hacker News](https://news.ycombinator.com/item?id=51008905) | a8ca345775a986391224638c |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140191) [Hacker News](https://news.ycombinator.com/item?id=51140152) [Hacker News](https://news.ycombinator.com/item?id=51140507) | a859f9fe1ce1703ca8e197b1 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133363) [Hacker News](https://news.ycombinator.com/item?id=51133252) [Hacker News](https://news.ycombinator.com/item?id=51133732) [Hacker News](https://news.ycombinator.com/item?id=51133666) | a6f74fc23ca7238030ee24e6 |
| 2026-12-31 | claude-opus-5-5 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140488) | a51dbf796a93224c12cfc2d2 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134476) | a40c6e92fb66563557ac1a49 |
| 2026-12-31 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139671) [Hacker News](https://news.ycombinator.com/item?id=51139723) | a2d28528d195566a6b05ae22 |
| 2026-12-31 | gemini-4-neon, gpt-6-3-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138752) | a27c156845c66884efd2a20d |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133625) | a0cdd34209260acc2083054a |
| 2026-12-31 | gemini-4-neon, gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8244962633) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8242917856) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8221839784) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8217521703) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8151933565) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8139408605) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8117208992) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8119134966) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8107385473) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8116320180) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8116217049) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8082047107) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8085477311) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8106688492) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8086923492) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8082882382) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8083768806) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8081046480) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7903619675) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7902747844) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7898739975) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7903081997) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7905997459) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7905907084) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7900448898) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7897774287) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7906745481) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7902572672) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7895137223) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-7892795134) | a0bde81a439aa63b746cf125 |
| 2026-12-31 | claude-opus-5-5, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140038) | a04ad24d463db32b6ac560c8 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133295) | 9db743818011038756d0af10 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133918) | 9c2e1dd9eccbe231cc3e98ab |
| 2026-12-31 | gpt-6-3-astra, gpt-6-astra | agent, coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71899) | 9b7a191845830fad6ecd84ab |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136534) [Hacker News](https://news.ycombinator.com/item?id=51136595) | 99e2aa71c4d5192998d2c625 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139379) | 977e9df2b423a9333fc368a6 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136826) | 91753320761f6069574d8eec |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140298) | 900a60917383c59c310ea95c |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140378) | 8f4efdfb09c59689df55e82e |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136407) | 8efc2b57c51bf9b2dd58394e |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/106126#issuecomment-8240351116) | 8b1db3e937ad2f22d29279d6 |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51127049) | 863b862137a7dd9970b97581 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67899#issuecomment-8262707833) | 8515d0a728b68de5924c6641 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140414) | 81cf1183d19ff9bee64680b1 |
| 2026-12-31 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/60153#issuecomment-8245897621) | 79bb0597099b60e3aeac3b29 |
| 2026-12-31 | claude-opus-5-5 | agent, coding, verification | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/121705#issuecomment-8253239670) | 798b9f6cb2a78cb38a03f9f2 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140264) | 782a35adca0d738af29f72f1 |
| 2026-12-31 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/67899#issuecomment-8263564048) | 77f8cb07f208535e8079638c |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140133) | 7544d872d0e6f7316b9bdd10 |
| 2026-12-31 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138278) | 74843c7a3566e9fbb8ffa1ea |
| 2026-12-31 | gemini-4-neon, gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/64580#issuecomment-8259437296) | 744f67bc8df4a0ce77d1a1b5 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133454) | 7266112d8497b29ddfa27854 |
| 2026-12-31 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51131193) | 70959468daf51b48f9d69858 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51132506) | 6e6a11649d5a731b7eb8e6f1 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133544) | 6e57167f19cb5e1e8c2836d7 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133000) | 6db948e6a5db7ad4aaed2e0a |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139875) | 6c9717d186b906184c2b6dbe |
| 2026-12-31 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138927) | 6aa06e2e5223c52feab8957c |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133504) | 667ce2ffc99228702269344a |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139927) | 65d07af606891ca7e28e02ee |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134835) | 65005845d2c97d1203ff6f24 |
| 2026-12-31 | gpt-6-2-sol, gpt-6-3-astra | research | unknown | [GitHub](https://github.com/openai/codex/issues/69127#issuecomment-8248847555) | 64353cf92287dc69a178574c |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135385) | 63ab0f8125205f49e802f6fe |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140365) | 621fbc1d6d0b0b838a4c8f49 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135650) | 617eccc8ccce5e83da084a9e |
| 2026-12-31 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51137388) | 5b549d13f9de1300230e87f9 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135384) | 5601b4b59ba7aea8b2ee68ed |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139957) | 53047c0aa39707962fe544bd |
| 2026-12-31 | claude-opus-5-5, gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135471) | 52545c854b4df8aeb9b78603 |
| 2026-12-31 | glm-5-3 | coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51131686) | 51c01d122a23f250021a3528 |
| 2026-12-31 | kimi-k3-1-pro, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138093) | 4ff4de0b7259d52adcdab83e |
| 2026-12-31 | gpt-6-3-astra | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135728) | 4f70b4a29a2447622be0d48a |
| 2026-12-31 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36459) | 4f06931074bbb9a3fbd026fc |
| 2026-12-31 | claude-opus-5-5 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140391) | 4e1bc14a81d5732f41fa1ad1 |
| 2026-12-31 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140189) | 4dc55ae7787e7e404c144680 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140441) | 4d0638a3ed94a5840d0ca6b9 |
| 2026-12-31 | kimi-k3-1-pro, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138468) | 44288c50be502a687b403f73 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133681) | 42fc5315ab899b16b26915ee |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140289) | 3db4c62ce917b22cab65ba2e |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/121835#issuecomment-8268102631) | 3abcca6dc1de66cb75505bbd |
| 2026-12-31 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20940971) [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20874847) [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20867491) | 3ab586286e023c6e82201c55 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135397) | 3406c8c1e7ca8fe8d1811e44 |
| 2026-12-31 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36221#discussioncomment-20954746) | 33bdf5b605440af42aca9999 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140406) | 31431137f02d3e345caa7314 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140429) | 29096af811a18689af6ec996 |
| 2026-12-31 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134737) | 263fc4facc9274b394cb96cd |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136334) | 237708e3375fcf27781a366f |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140223) | 1ddd27f6581a88ae1c3ecf8f |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140040) | 1dc9bbb7a54351867748fa40 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139151) | 1a00b240ce596f0e0f600032 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135042) | 19d8c285107b50eda751641f |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139986) | 18e38cfeafa2b1cd0b3db0ff |
| 2026-12-31 | deepseek-v4-1-flash-1214, gpt-6-3-astra | agent, coding, oscillation | unknown | [GitHub](https://github.com/openai/codex/discussions/71356#discussioncomment-20950074) | 1816ef48789731a736453016 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134866) | 1202f82dd92579be61967d3d |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140457) | 11b6aabc0a32da32435b4688 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135608) | 0dd33591c5d79cdd571a05e0 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140021) | 0da9146aa4da9d8889ba9ac6 |
| 2026-12-31 | claude-opus-5-5 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140492) | 0d57c47374962269b9a563e4 |
| 2026-12-31 | gpt-6-2-sol, gpt-6-3-astra | oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/71677#issuecomment-8241779921) | 0b1a3cd567b62cfa7796140e |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133705) | 0a1aa782f22087438f75fe49 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140321) | 094480b25384402d3d9d960f |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140511) | 064808eccb8868f0fd296e58 |
| 2026-12-31 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136756) | 05bdfe58c1a3b78440cbb9b0 |
| 2026-12-31 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140114) | 0227933b10e1dc95a6bdc29d |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140256) | 001655b818c4aed1b8d22a3f |
| 2026-12-30 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | coding, verification | unknown | [GitHub](https://github.com/openai/codex/issues/71819) | fe6e4e09b2137003d7c30ca0 |
| 2026-12-30 | gpt-6-3-astra | research | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8206676726) | f4ccc617b8abe272f451d375 |
| 2026-12-30 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51121456) | f0f2ff3fccf3bbf82dead4ab |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51112798) | e10d20b32aa961586fe3dc51 |
| 2026-12-30 | claude-opus-5-5 | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/119868#issuecomment-8204476641) [GitHub](https://github.com/anthropics/claude-code/issues/119868#issuecomment-8172999321) [GitHub](https://github.com/anthropics/claude-code/issues/119868#issuecomment-8173134233) | e01ae7006764fabb579def1b |
| 2026-12-30 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51120195) | deda446184d921241cbf6c36 |
| 2026-12-30 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8214659671) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8204490156) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8231983255) [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8232003346) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8207194243) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8233723517) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8215069772) [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8233729566) [GitHub](https://github.com/openai/codex/issues/70771#issuecomment-8233477155) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8233465976) | dd80e9b445bf35a719397748 |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51123256) | d95fb487182089cf3e9f50da |
| 2026-12-30 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51117554) | d207ee4122d551540a155c45 |
| 2026-12-30 | gemini-4-neon, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8220622019) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8173102167) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8184035229) [GitHub](https://github.com/openai/codex/issues/67539#issuecomment-8175770785) | ce42c447998e2a52568fe266 |
| 2026-12-30 | gpt-6-2-sol, gpt-6-3-astra | agent, coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71826) | b30c0bdaddd65d266121cff5 |
| 2026-12-30 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/60153#issuecomment-8213489465) | b2d59ddc3cec7e25a56c977e |
| 2026-12-30 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71696) | a74ada3e8d05388dea1d7306 |
| 2026-12-30 | qwen4-35b-a3b | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51119946) | a2d7b24c7fbea314ef885044 |
| 2026-12-30 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51123785) | a1e23f774e90bc63f4a4dd28 |
| 2026-12-30 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/67549#issuecomment-8205933490) | 9f5100ac883fa861001bafe0 |
| 2026-12-30 | gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51116440) | 80bbc75f473862042778c52f |
| 2026-12-30 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/71830#issuecomment-8234837108) | 7f0beaeee1fc38d9ceeac745 |
| 2026-12-30 | claude-opus-5-5, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51118390) [Hacker News](https://news.ycombinator.com/item?id=50996613) | 7b77ddb6d744e7c47c1fa861 |
| 2026-12-30 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71830) | 7a25e06623886b10abe2befa |
| 2026-12-30 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51119256) | 74297559a3353fb2f49cd72a |
| 2026-12-30 | gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51124068) | 6f93b1560012595df511bd65 |
| 2026-12-30 | qwen4-35b-a3b | coding, research | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-8209990750) | 658cc9db88abc50d9d98727f |
| 2026-12-30 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51120951) [Hacker News](https://news.ycombinator.com/item?id=51115208) [Hacker News](https://news.ycombinator.com/item?id=51103592) [Hacker News](https://news.ycombinator.com/item?id=51103604) | 59b2a96c896b56e0785a28c5 |
| 2026-12-30 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51123478) | 57857b8e94aae57f5ea1f004 |
| 2026-12-30 | gpt-6-3-astra | agent, coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/70780#issuecomment-8223058776) | 44e7941addfebb5cafe9c73a |
| 2026-12-30 | glm-5-4, gpt-6-2-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51112321) | 35e1de412228f126ab872a83 |
| 2026-12-30 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8214719820) | 3222f491ad4c8efa7a9cb6f3 |
| 2026-12-30 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51123965) | 2d7bd185ef8e4c7cef306719 |
| 2026-12-30 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/36221#discussioncomment-20923452) | 1fa202e4843d8c4bdd66695b |
| 2026-12-30 | gpt-6-1-sol, gpt-6-3-astra | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51112403) [Hacker News](https://news.ycombinator.com/item?id=51100931) | 1cc8a217c4492430d26c8b9f |
| 2026-12-30 | claude-opus-5-5 | agent, coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8204209342) [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8201775964) [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8201441247) [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8194368765) [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8137626659) [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8153306937) [GitHub](https://github.com/anthropics/claude-code/issues/108742#issuecomment-8133362091) | 136a2d56ee006fe8ea007f0d |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51103808) | e4153ded77bc3cd31182e523 |
| 2026-12-29 | gpt-6-2-astra, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/68860#issuecomment-8169728215) | dfd2994398fe1a552b9fc850 |
| 2026-12-29 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8179751080) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8179819987) | def8d1142a9aef1543224394 |
| 2026-12-29 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107814) | cf7702be84bed8c90a6b72a6 |
| 2026-12-29 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51101472) | cb3210dfd0d466edae5a3c37 |
| 2026-12-29 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51103459) | c93d44a54af69d8d0b47432a |
| 2026-12-29 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70825#issuecomment-8170070481) | c8259e3ed1a37fb1254f265b |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8195629488) | c5721a383d059d8053e38d2f |
| 2026-12-29 | qwen3-8-27b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33673#issuecomment-8172033123) | c19816d21aa1093a6b24d89a |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107110) | b2ee74e0bd1e88723a9acb46 |
| 2026-12-29 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8203588973) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8202293287) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8203827269) | b2a06d4eb27131aeb3c92ab5 |
| 2026-12-29 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20872805) [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20878067) | a5d8605c26e5aa212172f46f |
| 2026-12-29 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/38638#issuecomment-8203630185) | 9db7c3482ba9b0cb00daf7ff |
| 2026-12-29 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51102769) [Hacker News](https://news.ycombinator.com/item?id=51106356) | 9487758b454174011095bb6d |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109355) | 833a6464895f603deb4eab8f |
| 2026-12-29 | gpt-6-2-sol, gpt-6-3-astra | coding, hallucination | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8178612019) | 80eb809679a0a80ca3a2b405 |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8196380033) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8203669575) [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8202964823) | 7b704e1c440b11e6b5190bb4 |
| 2026-12-29 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/119868#issuecomment-8187345470) [GitHub](https://github.com/anthropics/claude-code/issues/119868#issuecomment-8083694804) | 756841935268155959f1a97e |
| 2026-12-29 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8186666181) | 72194fd925888958973ee4fa |
| 2026-12-29 | gpt-6-3-astra | agent | unknown | [GitHub](https://github.com/openai/codex/issues/71189#issuecomment-8175534775) | 6b66f658234aca3b27cb7f12 |
| 2026-12-29 | qwen4-35b-a3b | agent | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/33994#discussioncomment-20875987) | 671804a9e497579f52cd87f8 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-8192676127) | 5c7414d6f2e2b9ffb432206d |
| 2026-12-29 | gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51098272) | 504fc7b44406aea8a46981c5 |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36250#issuecomment-8201676282) | 4c74d2d95850f5fb8108db6e |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36250) | 47da91c7f4c165d892fe858c |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/36187) | 422eb9ce371329eeffe28034 |
| 2026-12-29 | gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51099689) | 40d8ac4bdb0b8d5b0ab8766b |
| 2026-12-29 | qwen4-35b-a3b | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110164) | 3352cdf4ca7074c4176e4710 |
| 2026-12-29 | gemini-4-neon | research | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/119780#issuecomment-8180095306) | 2b6b5c5ef05f2d3cc253563d |
| 2026-12-29 | qwen3-8-27b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/32475#issuecomment-8173313581) | 24f3b49ce626aef980820d6a |
| 2026-12-29 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33673#issuecomment-8176076077) | 2467a925fe3d2015188bf809 |
| 2026-12-29 | gpt-6-3-astra | agent, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100943) | 20e67237d6203558df010c37 |
| 2026-12-29 | gpt-6-1-sol, gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/67536#issuecomment-8172664988) | 1630c4993caa5fca7a980cbc |
| 2026-12-29 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71482) | 140129494692b7fe749be8be |
| 2026-12-29 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109454) | 13242adf9b3363192ff86a17 |
| 2026-12-29 | gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100382) | 131be718c76f0f7a6c98c9d0 |
| 2026-12-29 | claude-opus-5-5 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51099512) | 0a2470808166a331ef9234df |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51104098) | 057f1027049ec1120eda970a |
| 2026-12-29 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51108268) [Hacker News](https://news.ycombinator.com/item?id=51065437) [Hacker News](https://news.ycombinator.com/item?id=51050162) [Hacker News](https://news.ycombinator.com/item?id=51050303) | 03e3717d181903f7b6c91b40 |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8147561947) [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-7886239475) | fa9bf6b768a0f89c7924c3ff |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51094360) | f830ba84cedfe17d7f85ff28 |
| 2026-12-28 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/70932#issuecomment-8164346514) | f691e1cf909f9a6ed2557fd5 |
| 2026-12-28 | gpt-6-1-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67536#issuecomment-8163789466) | f3e57677baff01dc6eec4bc3 |
| 2026-12-28 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/70375#issuecomment-8148330574) [GitHub](https://github.com/openai/codex/issues/71333#issuecomment-8148462951) [GitHub](https://github.com/openai/codex/issues/70375#issuecomment-8116114359) [GitHub](https://github.com/openai/codex/issues/70825#issuecomment-8116102345) [GitHub](https://github.com/openai/codex/issues/70825#issuecomment-8100758274) | f09ab52407282025c1aa891b |
| 2026-12-28 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8137644258) | f00a573ebef585d61810118b |
| 2026-12-28 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51091568) [Hacker News](https://news.ycombinator.com/item?id=51082222) [Hacker News](https://news.ycombinator.com/item?id=51088677) | e592ee68a610016b1b36b87c |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-8158019586) | e13829f9c18b77eb6856c7ea |
| 2026-12-28 | gpt-6-3-astra | agent | unknown | [GitHub](https://github.com/openai/codex/issues/71165#issuecomment-8148476152) [GitHub](https://github.com/openai/codex/issues/71180#issuecomment-8148459668) [GitHub](https://github.com/openai/codex/issues/71182#issuecomment-8148472025) | e06295415dd5d4f585de8bb4 |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/71350) [GitHub](https://github.com/openai/codex/issues/71350#issuecomment-8145867232) | d624652d0b910b3ef55d7d08 |
| 2026-12-28 | deepseek-v4-1-flash-1214, kimi-k3-2-flash | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76795) | d567418c303045bad7eb8484 |
| 2026-12-28 | claude-opus-5-5, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51089151) | cc9d34f96ff262fcec9e5ca4 |
| 2026-12-28 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51082750) [Hacker News](https://news.ycombinator.com/item?id=51090565) | c9249cb203f632f0723ea973 |
| 2026-12-28 | gpt-6-2-astra, gpt-6-3-astra | coding, research, design, incomplete, hallucination | unknown | [GitHub](https://github.com/openai/codex/issues/70780#issuecomment-8134102719) | c79a07585f43f86d284b511f |
| 2026-12-28 | gemini-4-neon | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/70843#issuecomment-8152563360) [GitHub](https://github.com/anomalyco/opencode/issues/43628#issuecomment-8152747541) | c6f98718ca6cdf959799e6d0 |
| 2026-12-28 | gpt-6-3-astra | research | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8145038035) [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7847553608) [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7782378223) | be1d40916e060ef6eb6d6776 |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69748#issuecomment-8146434066) | bb713d541c13d8846b0f718c |
| 2026-12-28 | deepseek-v4-1-flash-1214, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51096096) | bb3877e7ef8f74a5320828ed |
| 2026-12-28 | gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51096102) | b8c38008cc409539d0397259 |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51084636) | ad268b8480d6d688822ff0a1 |
| 2026-12-28 | deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1214, glm-5-3, glm-5-4, kimi-k3-1-pro, qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76903) | a5dd5187b4740e0614512f6a |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/71357) | 8cc875426a49272efaac86d4 |
| 2026-12-28 | claude-opus-5-5 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51094533) | 86d8ced0ef7daa321e71b2c8 |
| 2026-12-28 | gpt-6-2-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-8142117314) | 8677a72bf6e436f33b69b074 |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51094590) | 7eef81f883ecf0907d899e2e |
| 2026-12-28 | gemini-4-neon, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51091559) | 7b10826961454331ba49fcbf |
| 2026-12-28 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/71357#issuecomment-8146535566) | 77283a89b00a12e24fe81797 |
| 2026-12-28 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51096520) | 65f6c20517c6433ad546cd32 |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51095397) | 64c132dc611ed36a3253798f |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8148191398) | 61433b5cff27156ee15c437c |
| 2026-12-28 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51085118) | 53844b1c7c6ff31c326f7ee4 |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70375#issuecomment-8143894362) | 4fb70eead1e961d4612dd014 |
| 2026-12-28 | gpt-6-3-astra | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51080215) | 4809c0d633ec3289d8a67909 |
| 2026-12-28 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/108272#issuecomment-8163056349) | 41e62c52202ddf8f11a5e63a |
| 2026-12-28 | gpt-6-3-astra | agent | unknown | [GitHub](https://github.com/openai/codex/issues/71189#issuecomment-8167191384) | 3e10a9566ae1ecc9a592285f |
| 2026-12-28 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51085028) | 379a898d16cd1bbdcbc9cdbe |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-8144911328) | 35458256ff2dd23d5d7a27ff |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/71447) | 2ecb068b911ecf9d5079513d |
| 2026-12-28 | gemini-4-neon, gpt-6-2-astra, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51094581) | 2e48d6f1f3e67cc857d32aff |
| 2026-12-28 | deepseek-v4-1-flash-1214, qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/19102#discussioncomment-20822562) | 1e2c595bf8b17eb9ff1ffb8d |
| 2026-12-28 | gpt-6-3-astra | agent, coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71189#issuecomment-8140099799) | 1b0953eb8effc6011ef98d31 |
| 2026-12-28 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71370) | 159cfe10300a96793c7d514b |
| 2026-12-28 | gemini-4-neon, gpt-6-3-astra | agent, coding, research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51085959) | 11c336a64a1590a7be16b232 |
| 2026-12-28 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51084767) | 10d391cde1401b0fc47bdcdf |
| 2026-12-28 | gpt-6-1-sol, gpt-6-3-astra, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71355) | 0c984d0c098e2a1003c00d9b |
| 2026-12-28 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/71119#issuecomment-8162168374) | 0ac4ec318eb11ab55c19bdb2 |
| 2026-12-27 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068497) | fd0cafc6742919ba8caccb0d |
| 2026-12-27 | gpt-6-2-astra, gpt-6-3-astra | coding, design, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/71119) | f89d3cb3b0596cf431ea81cc |
| 2026-12-27 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8121249168) | f83c660d85d7bf339e4d8b2a |
| 2026-12-27 | gpt-6-1-sol, gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8110390133) | f2f3ab6a2e4faa84c247c080 |
| 2026-12-27 | claude-opus-5-5 | agent, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51078293) [Hacker News](https://news.ycombinator.com/item?id=51078286) | f03f303ca4484bbbe9f5f8de |
| 2026-12-27 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51074381) [Hacker News](https://news.ycombinator.com/item?id=51074528) [Hacker News](https://news.ycombinator.com/item?id=51002072) [Hacker News](https://news.ycombinator.com/item?id=51002254) | e62d75e23dbfe11829d00f2a |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51076754) | e3a81e682d4c983b0c596947 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51071539) | e34a845c85d95990de083f31 |
| 2026-12-27 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/71189) | e190d645f1adedea880d9386 |
| 2026-12-27 | gpt-6-2-astra, gpt-6-3-astra | agent, coding, research, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-8109572498) | dfc72f015b8bebe325312f97 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51072553) | dd994ad84373be011c9c72af |
| 2026-12-27 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/71165#issuecomment-8120462037) [GitHub](https://github.com/openai/codex/issues/71165#issuecomment-8120460148) [GitHub](https://github.com/openai/codex/issues/71165#issuecomment-8120198472) [GitHub](https://github.com/openai/codex/issues/71165#issuecomment-8121010166) | d5be857b77cb6c9bf8502132 |
| 2026-12-27 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | agent, coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/71029) | c25a54532955ad537ef861f5 |
| 2026-12-27 | qwen4-35b-a3b | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51073151) | b3384cf65da1f99e05791ea0 |
| 2026-12-27 | qwen4-35b-a3b, step-5 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76626#issuecomment-8119775232) | 9fe793f6bd9903f340e87e23 |
| 2026-12-27 | qwen3-8-27b | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51071741) | 95d84382fdc6ce34f7d98df7 |
| 2026-12-27 | gpt-6-3-astra | agent, design | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-8110396979) | 8b0d1649184e79f2bd64a52a |
| 2026-12-27 | qwen3-8-27b, qwen4-35b-a3b | coding, design, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51069220) [Hacker News](https://news.ycombinator.com/item?id=51042498) | 8afce351df8444e3c70196e6 |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8122831394) | 89401ce5056e10fad47e37b8 |
| 2026-12-27 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8118928392) [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8094767826) [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8068274035) | 74875e888e078de64c641f0a |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51076887) | 73ea68ea0c589bd95e6e8d05 |
| 2026-12-27 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068513) [Hacker News](https://news.ycombinator.com/item?id=51046333) | 73878f4da0cf9ada811f91e9 |
| 2026-12-27 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51071288) | 52323d085216d14a1d565ed3 |
| 2026-12-27 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51070817) | 26ddd0c0cb465a493e24d78e |
| 2026-12-27 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/64325#issuecomment-8125095129) | 23650e84f3190d03ea47e8bd |
| 2026-12-27 | kimi-k3-1-pro, qwen4-35b-a3b, step-5 | agent, coding, verification | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/76626) | 21fd07f60c7aa49d861918f8 |
| 2026-12-27 | gpt-6-2-sol | — | unknown | [GitHub](https://github.com/openai/codex/issues/70825#issuecomment-8114933676) | 15bc475020ecfa6680463ca7 |
| 2026-12-27 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70670#issuecomment-8126358459) | 11cb0bd593599c0ca959776e |
| 2026-12-27 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/71165#issuecomment-8120942103) | 01e9a4810af6381c9e79e420 |
| 2026-12-26 | gemini-4-neon | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8094852306) | f97796aff71704dac4675399 |
| 2026-12-26 | claude-opus-5-5, gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51064976) | f6ec850294c2d856d2fe12a3 |
| 2026-12-26 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-8084506398) | f4ae152eafb12b6459dbac98 |
| 2026-12-26 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067716) | ef4a14cd8c65fa6dd856ae77 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066583) | eecfb02427ccc64d6eadc143 |
| 2026-12-26 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057871) | e9018de62fb0ec014337ae8c |
| 2026-12-26 | deepseek-v4-1-flash-1214, kimi-k3-1-pro | agent, research, instructions | unknown | [Hacker News](https://news.ycombinator.com/item?id=51064327) | e8e1afed4930b5c88dafca29 |
| 2026-12-26 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059150) | dacde100adbbb108e9a0343a |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067635) | d28106dd1c2cf77e4c92234a |
| 2026-12-26 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-8093276023) | c96282e9135fbc18aceb7e53 |
| 2026-12-26 | gpt-6-3-astra, gpt-6-astra | agent, research, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/69875#issuecomment-8089082332) | c4360c98f1d76514063cb8d4 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057354) | c426e8e53c030528faa44861 |
| 2026-12-26 | glm-5-4 | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35931#issuecomment-8099755064) | c26ef0e27c440c282251668d |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068359) [Hacker News](https://news.ycombinator.com/item?id=51066966) | c227d255053ddccb0ff9eee8 |
| 2026-12-26 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8086732814) | be98eb3cf648b649ad6b40f3 |
| 2026-12-26 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-8089655951) | be29f556cfe0ef15d3913251 |
| 2026-12-26 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057001) | bc34f80ca6e43c368f282a9c |
| 2026-12-26 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066322) | ba664be3dd9a300ee2270c90 |
| 2026-12-26 | qwen3-8-27b | agent, coding, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067483) | ae4089544aeda627296d37cd |
| 2026-12-26 | gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/70825#issuecomment-8101311952) | adf4385a2cb63b67a5328f31 |
| 2026-12-26 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067366) | a8c129d772eb97c2d2b633d7 |
| 2026-12-26 | glm-5-3, glm-5-4 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057144) | a4743b6bd2c666458c27e39d |
| 2026-12-26 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51065080) | a1564b78af9fc11be81a0c04 |
| 2026-12-26 | qwen4-35b-a3b | agent, coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066874) | 8e1561c2a2d538c58e1d90f9 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066505) | 8ba8914f9ec8b1944c830c45 |
| 2026-12-26 | glm-5-4 | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/35931#issuecomment-8099845069) | 89fa93a39866722a268cefe6 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067389) | 853ecb16b747b7c9ea8be3f7 |
| 2026-12-26 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056835) | 784ea18cd467922fd54fe105 |
| 2026-12-26 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8088879421) [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-8090043627) | 6c662c14ab91f3a4db0c82be |
| 2026-12-26 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066637) | 6944fa15b791bb0fd95f33c5 |
| 2026-12-26 | claude-opus-5-5, gpt-6-3-astra, gpt-6-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056367) | 68a0e6ae029343f77dd54c71 |
| 2026-12-26 | deepseek-v4-1-flash-1017, glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059323) | 66ace94084ceaee2474fb7c3 |
| 2026-12-26 | deepseek-v4-1-flash-1214, qwen4-35b-a3b | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51065294) | 5d041127dc4cf6b296e16fae |
| 2026-12-26 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059812) | 5b9e3a0bcbef2252d0e79eb6 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/119868#issuecomment-8084200744) | 5521c66c9c52ec672bcd3564 |
| 2026-12-26 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057179) [Hacker News](https://news.ycombinator.com/item?id=51044265) | 54d4133d271d2e882d00bae9 |
| 2026-12-26 | deepseek-v4-1-flash-1214, glm-5-4 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51064785) | 2e2b3bfb5fc2f73c30287016 |
| 2026-12-26 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/68860#issuecomment-8093495387) | 284bf1b801557d4ec5200128 |
| 2026-12-26 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/68137#issuecomment-8094465095) | 1a819782975149b1d30d0033 |
| 2026-12-26 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059751) | 19b724eaca795bc8337d539b |
| 2026-12-26 | claude-opus-5-5, gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059327) | 17802a446387b13e9c7b7e9c |
| 2026-12-26 | gemini-4-neon, gpt-6-2-sol, gpt-6-3-astra | agent, coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057430) | 1444c8333f20163b2c1377cb |
| 2026-12-26 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51063330) | 136d0b7d0546e2d84116dfb6 |
| 2026-12-26 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056861) | 116e90418f4fb4a2d9007515 |
| 2026-12-26 | gpt-6-2-astra, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/68860#issuecomment-8088337124) | 085a60ccb9ef3e68e7b647e7 |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51047760) | f71452dd9832362dcc339700 |
| 2026-12-25 | qwen3-8-27b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51049256) | edb10e64e825bfd972cc3ea6 |
| 2026-12-25 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51053896) | ed880b1ad498dbc3ab4bb328 |
| 2026-12-25 | claude-opus-5-5, gemini-4-neon | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51048553) | e051aa3abbe1fed9d76d037e |
| 2026-12-25 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8051729117) | da7385d1d9ae7ab220b0f3be |
| 2026-12-25 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8066809051) | d22d67975d49859208cbddb4 |
| 2026-12-25 | gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51045919) | d2017438022589d599ec9232 |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51050241) [Hacker News](https://news.ycombinator.com/item?id=51048921) | c49419a8c97ce50aea6abacc |
| 2026-12-25 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51049765) | bed65b5bdc034ef749c78a64 |
| 2026-12-25 | gpt-6-3-astra | agent, research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51054665) | bc137ab8bb3677d352fe3e8b |
| 2026-12-25 | glm-5-3 | agent, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51054123) | bb56c71fa45604279d50d5a4 |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51044574) [Hacker News](https://news.ycombinator.com/item?id=51044815) | b51b79baed9dfb5b586cd335 |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51048807) | a9ecf1980ca495dfdd027c97 |
| 2026-12-25 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8054554170) | 9f99edcc5de32ecf0bfa016d |
| 2026-12-25 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | agent, coding, incomplete, verification | unknown | [GitHub](https://github.com/openai/codex/issues/70741) | 98900d8eb27b96b74100c3dd |
| 2026-12-25 | gemini-4-neon, gpt-6-3-astra | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51055316) | 77e74dbd095bb8ac1350c557 |
| 2026-12-25 | qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51044558) [Hacker News](https://news.ycombinator.com/item?id=51044591) [Hacker News](https://news.ycombinator.com/item?id=51044331) | 65f5f8003cbbaf1865f0fa71 |
| 2026-12-25 | qwen3-8-27b, qwen4-35b-a3b | agent, coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51045603) | 639c9928166d5caadc1588ce |
| 2026-12-25 | gpt-6-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51049372) | 5d9b477d5fa5a9d10420e1e5 |
| 2026-12-25 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51051670) | 4d782426b4421c71ff6a6de1 |
| 2026-12-25 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/106126#issuecomment-8077439660) | 41c498a18cf6d720582a30e6 |
| 2026-12-25 | claude-opus-5-5, gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51047190) | 3f51d88704aeaf94966f0ab1 |
| 2026-12-25 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51053731) | 13532cf5f715c82cdd2873f0 |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51046515) | 0ea63d970d282c929f8cd71e |
| 2026-12-25 | gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-8078832981) | 013b8008911268a0ccd8dec9 |
| 2026-12-24 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51043727) | f7145d305b770549b65766cd |
| 2026-12-24 | claude-opus-5-5 | agent, coding, research, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51034957) | f2af92c3ef644ea819f5fe2f |
| 2026-12-24 | gpt-6-1-sol, gpt-6-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-8019208007) | ece9c3f2643520f0307c268f |
| 2026-12-24 | claude-opus-5-5, gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51034564) | e534fd0e6ab83c75d2ec339a |
| 2026-12-24 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8049200889) | d9be4b17345c8d4c3148555e |
| 2026-12-24 | deepseek-v4-1-flash-1214, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51039540) | c56f5e64974c85b8c2d3ce1a |
| 2026-12-24 | deepseek-v4-1-flash-1214, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51039219) | ab0eac9e78d2bdddd2a80db4 |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51032304) | a90211f09c7b741f992d29a6 |
| 2026-12-24 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-8029717139) | a2ef33f033304fa738962f5e |
| 2026-12-24 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51032866) | a227459da410989432c5ca22 |
| 2026-12-24 | glm-5-3, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51036163) | 9e49efe0ed164ef84df37f40 |
| 2026-12-24 | deepseek-v4-1-flash-1214, glm-5-3, glm-5-4, kimi-k3-1-pro, minimax-m4 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/70897#issuecomment-8029089845) | 97f383b835869230b6230f94 |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51031939) | 785a0cf3a113b00cddbc3daf |
| 2026-12-24 | kimi-k3-1-pro | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/69512#issuecomment-8029681407) | 74412fd1e47845c856316bed |
| 2026-12-24 | deepseek-v4-1-flash-1214, gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51040036) | 5b6ffbfcbb927c8f0f26aada |
| 2026-12-24 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-8032691934) | 560c94e0dcc7e934b1aba151 |
| 2026-12-24 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51043942) | 54cfaf0af5dd778f902f78dd |
| 2026-12-24 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-8048876990) | 47a46aeaef0f6a3ec2c0e584 |
| 2026-12-24 | gpt-6-2-sol, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/70375#issuecomment-8025109236) | 3afd5ed6f0977065baefb943 |
| 2026-12-24 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51044054) | 2fff88022c18f6e940bae9cd |
| 2026-12-24 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8016438912) | 275647113b84f3b43e6cb2ad |
| 2026-12-24 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8029034729) | 259a625f1c344b7f0ded2d31 |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51033934) | 2442a662f4874e9f7df8b0aa |
| 2026-12-24 | kimi-k3-2-flash | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/69773#issuecomment-8041234094) | 203df1d2a50c322da482a249 |
| 2026-12-24 | kimi-k3-1-pro, kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51033423) | 1d2d92d1823a609bb7d343c0 |
| 2026-12-24 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51037613) [Hacker News](https://news.ycombinator.com/item?id=51003104) | 11500f03f6098a658cdf7478 |
| 2026-12-23 | glm-5-4 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025708) | f8ce1a7485421de5093ae47d |
| 2026-12-23 | qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024553) | eeab0d6886c22315e54a9543 |
| 2026-12-23 | deepseek-v4-1-flash-1214, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030007) | e0d1dd9d4a1dfdb9521bcf4d |
| 2026-12-23 | gpt-6-3-astra | agent, coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7977977004) [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7911182301) | e058853fd8f9bc28488f6b01 |
| 2026-12-23 | glm-5-3, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025003) | d3bf3472bac7e1f87a868a0f |
| 2026-12-23 | claude-opus-5-5, gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51020288) | d24b50220387f3481f937de9 |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51023200) [Hacker News](https://news.ycombinator.com/item?id=51003257) | d0cb5e6c41a341115928f050 |
| 2026-12-23 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026486) | ca50246c3c70a887fbbb19e4 |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021068) | c9e363515126d5242bda23aa |
| 2026-12-23 | kimi-k3-1-pro | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026112) | c08f4a2a8421a5c29b78ce52 |
| 2026-12-23 | deepseek-v4-1-flash-1214, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51020768) | c07bd1bcfcefee49d78025aa |
| 2026-12-23 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51016666) | b8e4037a9949671dcf0522fa |
| 2026-12-23 | gpt-6-3-astra | agent | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-7992855343) | b7a61e57b4c30083b6bc20f3 |
| 2026-12-23 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51020916) | b36ccb6c1fb26be96f72454a |
| 2026-12-23 | gpt-6-3-astra | research, incomplete, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51029578) | b2475fcb19672935c3ffec36 |
| 2026-12-23 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7981686590) | adb77bcbb0aef65e620eaae4 |
| 2026-12-23 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51021369) | ad865080d3d4f5e27ce493b1 |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-8005729179) | a7112695f58a664c192aed84 |
| 2026-12-23 | gpt-6-2-astra, gpt-6-3-astra, gpt-6-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365#issuecomment-7977657558) | a5a6002ffc357e4b4ed5eb2f |
| 2026-12-23 | kimi-k3-2-flash | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51018975) [Hacker News](https://news.ycombinator.com/item?id=51006080) [Hacker News](https://news.ycombinator.com/item?id=51006105) [Hacker News](https://news.ycombinator.com/item?id=51008098) [Hacker News](https://news.ycombinator.com/item?id=51006403) [Hacker News](https://news.ycombinator.com/item?id=51006098) | a409743b9d64d019eb4a5a7f |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51016584) | a1fae713c40a5df05c44e629 |
| 2026-12-23 | glm-5-3, glm-5-4 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/75564) | 9b516fd0ae87b946d21e7eaf |
| 2026-12-23 | glm-5-3, qwen3-8-27b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51022045) | 99fe85a515b8a852a4f87d92 |
| 2026-12-23 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024906) | 979166cf8fbdca9192a7d4ad |
| 2026-12-23 | deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025715) | 96a61027290fece3d12224bf |
| 2026-12-23 | claude-opus-5-5, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030573) | 92371e2d6e6047c101e8667c |
| 2026-12-23 | glm-5-4, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024880) | 9091862aa49ffb16d586daa7 |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024831) | 8b84b95f2e19d27f82b0ffc4 |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51020460) | 835c599adc0573856349fbe9 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51022495) | 761553fe43364ef92f2aa4d8 |
| 2026-12-23 | gpt-6-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51016226) | 70b1ddc361955ba208fd684e |
| 2026-12-23 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025240) | 660ed045e98103bdfc2a9cc1 |
| 2026-12-23 | claude-opus-5-5, gemini-4-neon | agent, incomplete | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025868) | 5fdd8d11815220da8f03d3b3 |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025317) | 43cbea36f202b35adffc2346 |
| 2026-12-23 | gpt-6-2-sol, gpt-6-3-astra | coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7984137709) | 41016bc4091bad8db5a83b67 |
| 2026-12-23 | glm-5-4, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025539) | 40fe0a287dbf6b3c24906ffe |
| 2026-12-23 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024155) | 40dd861715ed308664d4dc0b |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024985) | 3e8424b6e5295240c79e1bf8 |
| 2026-12-23 | gpt-6-1-sol, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51020989) | 2dad05c050fed04aef4567ee |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51023385) [Hacker News](https://news.ycombinator.com/item?id=51001473) | 2b673cf92e21e154b54f6901 |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51022467) | 223fbd307a95cdf84b975cf9 |
| 2026-12-23 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51029989) | 183663df3ed4348ea2a4a031 |
| 2026-12-23 | qwen3-8-27b, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024387) | 088683afe81bafd3dcef02c2 |
| 2026-12-23 | qwen3-8-27b, qwen4-35b-a3b | agent, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51019609) | 01fddc136648e6425e419261 |
| 2026-12-23 | glm-5-3 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025458) | 00d81dd8b484b2da52a84b95 |
| 2026-12-22 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001069) [Hacker News](https://news.ycombinator.com/item?id=51000851) | ff0c556f844d39662aae8c2c |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010521) | fe6aa48cecc3e34d0f3a8a1c |
| 2026-12-22 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009631) | fa53ab721ef68237c1984f9d |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003549) | f87b26d4abbfb1cbe9025922 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001544) | f7d8062f1165016ac5c4923e |
| 2026-12-22 | glm-5-3 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008035) | f73edc9685bece9d62ae7a06 |
| 2026-12-22 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001664) | f73ce6ea15e0851a43f169ab |
| 2026-12-22 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | agent, coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7941694987) | f6260fd0b26ca1099cadba6f |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010700) [Hacker News](https://news.ycombinator.com/item?id=51010695) | f3031dc4b050b0b930a48db1 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004469) [Hacker News](https://news.ycombinator.com/item?id=51000892) [Hacker News](https://news.ycombinator.com/item?id=51001526) [Hacker News](https://news.ycombinator.com/item?id=51000935) [Hacker News](https://news.ycombinator.com/item?id=51001119) | f266503bbcc7c11b9090b2bd |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51007533) [Hacker News](https://news.ycombinator.com/item?id=51002795) | eef0e4f5dad479899ea53180 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000990) [Hacker News](https://news.ycombinator.com/item?id=51000882) | ed8ea94bb8f2e78eb859ebe7 |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010268) | ecd8896edbc61f30c5f97285 |
| 2026-12-22 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012578) | ecb7f361920e0c03a7a7f8c2 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004581) | eb5edc11d0aaaa981f305f41 |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001470) | eb55b48a9216884da4422244 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001862) | e9854c99229c0661aab27fb1 |
| 2026-12-22 | claude-opus-5-5, gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003568) | e83585dd39a74c212b1c7d09 |
| 2026-12-22 | claude-opus-5-5, gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011814) | e76c5496daa754a955e368c6 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001163) [Hacker News](https://news.ycombinator.com/item?id=51002333) [Hacker News](https://news.ycombinator.com/item?id=51001197) [Hacker News](https://news.ycombinator.com/item?id=51001063) | e102edefcf2770cd664f2998 |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001646) | e066a164c8c8623b4d909428 |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004854) | df9304430d8bc6897d975260 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008043) | df8174bfeb9f6d719f0e598a |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006251) | de39bb5124606b03192c4aac |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002508) | dcf4f3dadde2962c9c89b92a |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001577) [Hacker News](https://news.ycombinator.com/item?id=51001456) [Hacker News](https://news.ycombinator.com/item?id=51001303) | d8094829fa4b7f2e4118397e |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004355) | d64124074c6f25b46e37fba8 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006128) [Hacker News](https://news.ycombinator.com/item?id=51006162) | d597add86f1cbb4940e1db2f |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005478) | d119c621f4c8d1317611229b |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001167) | d0a735e8e4737b8f7b32cc23 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005680) | cf890189c211057053caf22f |
| 2026-12-22 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000924) | ce4c704df25008cb15b39d02 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001045) [Hacker News](https://news.ycombinator.com/item?id=51000997) [Hacker News](https://news.ycombinator.com/item?id=51006308) [Hacker News](https://news.ycombinator.com/item?id=51006320) | cc75941a50a4a016661a1394 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001158) | cb47dddec7531dd98dd2746d |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001594) | c958b3dd3c6a07a2e83f5f8c |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005964) | c8a665a6953f157bad3ecd3c |
| 2026-12-22 | claude-opus-5-5, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000791) | c76a40084fbd6ff59141bf9c |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008472) [Hacker News](https://news.ycombinator.com/item?id=51008532) | c42479b8a1adda5492518e89 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004680) | c3ccf6f128e628ee23377d1e |
| 2026-12-22 | kimi-k3-2-flash | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001190) [Hacker News](https://news.ycombinator.com/item?id=51002002) | c3c13c20b7365a5a891c52a5 |
| 2026-12-22 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012096) | be3fdcc38cf8ca07fc95b01d |
| 2026-12-22 | kimi-k3-2-flash | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011534) [Hacker News](https://news.ycombinator.com/item?id=51001306) | ba819737a9e766c550e28348 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011136) | ba0e1c290540f3de022b0d57 |
| 2026-12-22 | claude-opus-5-5, gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011387) | b79a41a555ddab1015113e4e |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001698) [Hacker News](https://news.ycombinator.com/item?id=51001126) | b59a6a189b7b32df6b079af1 |
| 2026-12-22 | claude-opus-5-5, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003115) | b574398d8ed4da04118f09db |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002269) | b154a63e729542fe7b69293d |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006572) | a7109e847c6cbbf1e71d52b8 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001175) | a70def5fc0de922d71d40d28 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000922) | a700197e6d4018e6d1f857a3 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001519) | a6dee0ca46aa6c899450a17e |
| 2026-12-22 | kimi-k3-2-flash | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001341) | a5aae352083c02dd5378d471 |
| 2026-12-22 | gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011055) | a54f9340016522d6ccfe6868 |
| 2026-12-22 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-7953077949) | a26981fba44b77b589a8bb80 |
| 2026-12-22 | glm-5-4, qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51013073) | a24b3408e578d8bb6a43159d |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003971) | a1f647cde367b04e2a8d4636 |
| 2026-12-22 | kimi-k3-2-flash | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002955) | a14b0353fc86e9f171028d33 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005047) | 9ffe529a4a6b4181150892d6 |
| 2026-12-22 | glm-5-4, kimi-k3-1-pro, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51014300) | 9c6a65e4a3ed2cd8bfa105a9 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001510) | 9c4dddaa3d441e26545a1ee7 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002965) | 9c176ef8b54b4de7262eab65 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009680) | 9ab16a513ad42b96d6486fff |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003196) [Hacker News](https://news.ycombinator.com/item?id=51002099) [Hacker News](https://news.ycombinator.com/item?id=51002085) | 974b59a11b4ddbc01cb58f8a |
| 2026-12-22 | claude-opus-5-5, gemini-4-neon | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003633) | 93ae48ce42cdf8834484b139 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001253) [Hacker News](https://news.ycombinator.com/item?id=51001235) [Hacker News](https://news.ycombinator.com/item?id=51001198) | 92bd28ee09ece86c3116c021 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001385) | 928d49b7b9e12f3bb64fe3f5 |
| 2026-12-22 | gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005748) | 9253afc0d2e4737236d2ebee |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006534) | 91420999c98af174ac35e41c |
| 2026-12-22 | qwen4-35b-a3b | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003453) | 8fafb5c4ba47988b5a33d3d3 |
| 2026-12-22 | claude-opus-5-5, deepseek-v4-1-flash-1214, kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001015) | 8f0f3ee2b03b548c2667f633 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002298) | 8df7f8926f9cb848252e98eb |
| 2026-12-22 | gemini-4-neon, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003374) | 8db621487c03c58a9e8e14e4 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000979) [Hacker News](https://news.ycombinator.com/item?id=50889449) | 8d47a4b11690971a6ab2b354 |
| 2026-12-22 | kimi-k3-2-flash | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011872) | 8c869918c53291de5c3dece0 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010417) | 8c822b6bd9a6baaa0498044f |
| 2026-12-22 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7932688582) | 8c81ddb51e8c2dff95f4ed06 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004831) [Hacker News](https://news.ycombinator.com/item?id=51006545) | 8baab1dc739a140f85a1cdf1 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003638) | 8aa130a963a5ce302607c8ae |
| 2026-12-22 | glm-5-3 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003519) | 8a405c9c93a21bc467f3c5f0 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001118) | 88d23850fcd0adf1677b801b |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004543) | 86ffd92b357a60317a815125 |
| 2026-12-22 | deepseek-v4-1-flash-1214, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003872) | 868a5e2347db6b8daea9c565 |
| 2026-12-22 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012044) | 84a46f769682cb10e3839e51 |
| 2026-12-22 | kimi-k3-2-flash | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011653) [Hacker News](https://news.ycombinator.com/item?id=51001187) | 8432e9227921fc8d78fdfcc2 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001018) | 83bd7d3117a9c15c92105e29 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004884) | 80dbb91ffb4c04844c7cd6c1 |
| 2026-12-22 | gemini-4-neon | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003070) | 7eabb44a4596ca0ebe246ecc |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008183) | 7e6e55d82b780726f59d5c8c |
| 2026-12-22 | kimi-k3-1-pro, minimax-m4 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002572) | 7cf56cbc3be775cf439baf7a |
| 2026-12-22 | kimi-k3-2-flash | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002150) | 7ce300eb3449beca54e4a371 |
| 2026-12-22 | gemini-4-neon | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001093) | 7bb296e5ffa784d3cc8a3e45 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002167) | 78210382c957e86a2ea81697 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001396) | 7061cf8f336d98782aaf2d6a |
| 2026-12-22 | claude-opus-5-5, gpt-6-1-sol, gpt-6-3-astra | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009978) | 6b5afa827d0a53fe5f6f8afa |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001313) | 68f373c4f6e2a0a49e4c5b52 |
| 2026-12-22 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000978) | 6650695102a2ec3f758610eb |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000970) | 662c30216dfef66190f86029 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001406) [Hacker News](https://news.ycombinator.com/item?id=51001384) | 65872fc3afca59ebc4db349c |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000930) | 65468bdd82aee3cfb36fc44b |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002727) | 65236006318d751e928e72af |
| 2026-12-22 | gpt-6-1-sol, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001979) | 64e5071a4dbd923820174841 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002881) | 622f7103861ebd8b3aef1d5e |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002537) | 5f6afa5fd46d45f9a39d52ab |
| 2026-12-22 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001201) | 5dbf94cd7073bb28b8b503fd |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003163) | 59cac38f600d3e62b95feb22 |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009143) | 55de355d2da2ef0bd735fa60 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002357) | 5521484b658a4d27a613b15b |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005510) | 534a125b0da6c8fdc1ff4853 |
| 2026-12-22 | kimi-k3-1-pro, kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003895) | 51e0350c4106c35c9108ee96 |
| 2026-12-22 | kimi-k3-1-pro, minimax-m4 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003316) [Hacker News](https://news.ycombinator.com/item?id=50995842) | 4fb594c5736fd22c90a35aa8 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001672) | 465745ffdc18d697d4acdea1 |
| 2026-12-22 | kimi-k3-2-flash | agent, coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001346) | 4651361a7c412c7b46a8724c |
| 2026-12-22 | kimi-k3-1-pro, kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001708) | 4568eecc62daf4d4aac42a45 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009297) | 449c61994cb82e627c77d8bf |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010544) | 4362e3726e1d73227e1737d4 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010189) | 431b83e5ed96125f63d98733 |
| 2026-12-22 | claude-opus-5-5, gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009299) | 42036b65e8bbc6f7590a6e57 |
| 2026-12-22 | kimi-k3-2-flash | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001397) | 40651058393ea36457694126 |
| 2026-12-22 | claude-opus-5-5, gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012674) | 3ca7048a1e478cd59a03e8ba |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001292) | 3be0440f19849e75fdf036f8 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001819) | 39434aca21d62c3b0cf3c539 |
| 2026-12-22 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004474) | 383d14758876276bc9aa9c84 |
| 2026-12-22 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-3-astra | coding, incomplete | unknown | [GitHub](https://github.com/openai/codex/issues/70072) | 36e618aa890fe3a38bb703ef |
| 2026-12-22 | gemini-4-neon, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51013846) | 35f000975be4aeb9a92afbbd |
| 2026-12-22 | kimi-k3-2-flash | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009246) | 33abd0249bc2f7c7ae6749cb |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003121) | 333670810688187d0aaecfc6 |
| 2026-12-22 | deepseek-v4-1-flash-1214, glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005286) | 31e11137d4a4c7347ed660b8 |
| 2026-12-22 | glm-5-3 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004655) | 2ea088f3b59e41664d9c9db0 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003973) | 2e2fa3b9780a20bac4421f0c |
| 2026-12-22 | deepseek-v4-1-flash-1214, kimi-k3-1-pro | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010730) | 2844ac4a25acd01fa82994ce |
| 2026-12-22 | gemini-4-neon, gpt-6-3-astra, gpt-6-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005839) | 26a7875e47e0bef09f3cd59e |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002517) | 20d96aaa6e8884ff29696e42 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002452) | 20d520e16535af76552b5b1f |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003698) | 1b491bdc0d48609d043c2b3a |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003467) | 17f9acdd5024695b11667d02 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009244) | 17f921f361572f12179aa429 |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004695) | 1181071a4cb5be1c02008cce |
| 2026-12-22 | gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005020) | 0ee19c4b295a14fe6cee9e34 |
| 2026-12-22 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7948012792) | 0e48ce3179c80aa1e615d056 |
| 2026-12-22 | claude-opus-5-5, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004942) | 0e47adb0ccc034d6bba51718 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001148) | 0d6770592fdf8ab505e47b99 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000952) | 0c57e86537577518821955d3 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000853) | 09d93ff85309d2381fa755ef |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004328) | 0872d23aa633e6e619e83ea8 |
| 2026-12-22 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51007383) | 070ffbd3ddfd3da8ac9ede8c |
| 2026-12-22 | glm-5-4, kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001545) | 050c63b31293df45fcf86062 |
| 2026-12-22 | kimi-k3-2-flash | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003186) | 04c7c851d3424b1a46648856 |
| 2026-12-22 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003036) | 04aeb57e4ac3097e2994e412 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51000388) | 02627a7580f464eb79bf7278 |
| 2026-12-22 | gpt-6-2-astra, gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011468) | 00ef5446bb907502690bc6f0 |
| 2026-12-21 | gemini-4-neon, gpt-6-3-astra | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50999400) | f8f1a0bca7e6a94b0d238548 |
| 2026-12-21 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7900395183) | f53093ef1c93dc4283a773fe |
| 2026-12-21 | claude-opus-5-5, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995279) | eea6ce2c69f27169390a439e |
| 2026-12-21 | claude-opus-5-5, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50986290) | dec91287f4135f21a8916222 |
| 2026-12-21 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995493) | de70b4be8cf05014c70a3b6f |
| 2026-12-21 | claude-opus-5-5 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995807) | dada4a686d21492b56093c5d |
| 2026-12-21 | claude-opus-5-5, gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50992340) | da9f1dca901c882f1a14ec44 |
| 2026-12-21 | gemini-4-neon, gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997410) | ced3dbd08c11d7af3baeea91 |
| 2026-12-21 | glm-5-3, kimi-k3-1-pro, qwen3-8-27b, qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50990354) | c8aee536272cc935e16b057b |
| 2026-12-21 | gpt-6-3-astra | agent, coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50991489) | c76d7ee7142a11effea8187e |
| 2026-12-21 | claude-opus-5-5, gemini-4-neon | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50998731) | c34314b58184a49197eadf67 |
| 2026-12-21 | gpt-6-3-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997690) | b5a0862787ba22c9f1f4dce5 |
| 2026-12-21 | claude-opus-5-5, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995217) | b06cf1e116354adead394d16 |
| 2026-12-21 | gpt-6-3-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996595) | afa994a1c3cf2e6be4d6c502 |
| 2026-12-21 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-7906869443) | 9e14dc631c7aad990568f4c9 |
| 2026-12-21 | claude-opus-5-5, gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996398) | 9d4882cd92ab322140ebdf39 |
| 2026-12-21 | gpt-6-2-sol, gpt-6-3-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995514) | 968461a3b25b0581733bb584 |
| 2026-12-21 | kimi-k3-1-pro, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50990491) | 9346412fb23470d5a6df8a55 |
| 2026-12-21 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995801) | 8f37709bfc5132c009c33c86 |
| 2026-12-21 | claude-opus-5-5, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996576) | 881328392747d885fa6be75c |
| 2026-12-21 | claude-opus-5-5, gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996429) | 8552bbad1fc4426602e3146a |
| 2026-12-21 | glm-5-3, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50998290) | 84eae252bb7c7dde079c9d17 |
| 2026-12-21 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995674) | 817ea3ff4964c1e02ef0a298 |
| 2026-12-21 | claude-opus-5-5, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50986880) | 8014da19c74d1aca00640c72 |
| 2026-12-21 | claude-opus-5-5, gemini-4-neon, gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995839) | 7606054f7669292a9a82fc68 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50986771) | 6df0afdf817331c9a1630094 |
| 2026-12-21 | qwen3-8-27b, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50989794) | 67537acafe42e713e1f66466 |
| 2026-12-21 | qwen3-8-27b, qwen4-35b-a3b | incomplete, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997839) | 653c7306a8020230baf7cf6a |
| 2026-12-21 | claude-opus-5-5, gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50987165) | 62d9b5b025b97afbb9e34b8e |
| 2026-12-21 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995663) | 606747aab139ad4ed780a156 |
| 2026-12-21 | deepseek-v4-1-flash-1214, gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50984129) | 4f8712367a8c44d31d92455b |
| 2026-12-21 | claude-opus-5-5 | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50997311) | 4c0d108ce4c62872cd099bfc |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50998371) | 43a54950a57b9043f2100375 |
| 2026-12-21 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995960) | 417772821bbdc0ed05d17587 |
| 2026-12-21 | gpt-6-2-astra, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995767) | 3dbee6251a0a63b828e4da2d |
| 2026-12-21 | gpt-6-3-astra, kimi-k3-1-pro | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/69875) | 39c34801397c35d81d3e96b8 |
| 2026-12-21 | claude-opus-5-5, gpt-6-3-astra | coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996564) | 394ce7cb628272545df833e6 |
| 2026-12-21 | glm-5-3 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/59387#issuecomment-7909477603) | 38569c7d8cd27e2a2b522ba0 |
| 2026-12-21 | kimi-k3-1-pro | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50990041) | 2792a79ea6dbb1c5386eca4a |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996636) | 233207f2661ee02b1253e429 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7905574615) | 214ebcb61c31a92abe3f80ff |
| 2026-12-21 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7918400087) | 1a20e1e2384e35fd2a398c62 |
| 2026-12-21 | claude-opus-5-5, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50986067) | 150dafc81863637191978841 |
| 2026-12-21 | gpt-6-1-sol, gpt-6-2-sol, gpt-6-3-astra | coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/69748) | 0ec9dc71ac65fc301dd04419 |
| 2026-12-21 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50995798) | 0c43127fb0b4ce8431b270e7 |
| 2026-12-21 | claude-opus-5-5, deepseek-v4-1-flash-1214, qwen4-35b-a3b | coding, incomplete | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/discussions/19102#discussioncomment-20585037) | 0b0eee87295322b5001073ce |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996278) | 0a1fb9da10d7e0c4d808600b |
| 2026-12-21 | gemini-4-neon, gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50999333) | 09c0d09b8899acbc5cd5101a |
| 2026-12-21 | claude-opus-5-5, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50985085) | 04192a2b79998843745787e1 |
| 2026-12-21 | gpt-6-1-sol, kimi-k3-1-pro | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50990709) | 00e81c35fe64687421f71c0d |
| 2026-12-20 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50973824) | e4b375299e73c972a018fa58 |
| 2026-12-20 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7880756135) [GitHub](https://github.com/openai/codex/issues/67815#issuecomment-7845874351) | d61150d037d560b6cf216d61 |
| 2026-12-20 | gpt-6-3-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/69605#issuecomment-7892502349) | d098a7cb35bf2728bb3e9702 |
| 2026-12-20 | gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50982737) | c90358bb5857b31a5e25164a |
| 2026-12-20 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50974251) [Hacker News](https://news.ycombinator.com/item?id=50983080) | c5be33af9003b866fc98ef4d |
| 2026-12-20 | gpt-6-2-sol | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50976975) | b2ae9545551d23471d5d8f84 |
| 2026-12-20 | claude-opus-5-5, deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50974772) | 9ffbd93b163908c0edb9c535 |
| 2026-12-20 | deepseek-v4-1-flash-1214, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50972030) | 9eaa7aa79f1a30b08959cc85 |
| 2026-12-20 | claude-opus-5-5, gemini-4-neon, gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50975793) | 9253234eb1df8f2b215db00f |
| 2026-12-20 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50976235) | 8ca8e4fda8e0891a6b75e912 |
| 2026-12-20 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50974340) | 861ec298a0ca5f28e61db046 |
| 2026-12-20 | claude-opus-5-5, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50980004) | 7de9c14fd50e3a68570697ef |
| 2026-12-20 | deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1214 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50972107) | 673f6b314aa1ffc87a3c3438 |
| 2026-12-20 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7896698418) | 547e6945c01c2f5b94510e3a |
| 2026-12-20 | gemini-4-neon, gpt-6-2-sol | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50976063) | 47bd60264bea05d6d24e4db0 |
| 2026-12-20 | deepseek-v4-1-flash-1214, gemini-4-neon, kimi-k3-1-pro, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50976370) | 3214797d032bfa9db11bfb17 |
| 2026-12-20 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50975573) | 31afcc458ea1de8236a76bfc |
| 2026-12-20 | claude-opus-5-5, deepseek-v4-1-flash-1214 | coding, design, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50973003) | 21b0794f1439d05dc71ec6a5 |
| 2026-12-20 | gpt-6-3-astra | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50977854) | 117551ba942a30db05dbc637 |
| 2026-12-20 | gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7889172874) | 0e70f07182b085d1a4388d70 |
| 2026-12-20 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50973200) | 0ca940c984956125c432bee5 |
| 2026-12-20 | gpt-6-3-astra | coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/69123#issuecomment-7887327160) | 0b688cd393b266c075f5b867 |
| 2026-12-19 | deepseek-v4-1-flash-1214, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50967404) | fce26807fb830024d67933e4 |
| 2026-12-19 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69365) | bcbdc6707a338f3edb8d95cf |
| 2026-12-19 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50963734) | ba7f73e40944b38365f61a2c |
| 2026-12-19 | claude-opus-5-5, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50969759) | adbfe27caa688cb1241d1a68 |
| 2026-12-19 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50959416) | aa87b14bcc8fe7b477a2fd65 |
| 2026-12-19 | gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50970767) | a3273bb925dc0d28f5188270 |
| 2026-12-19 | deepseek-v4-1-flash-1214, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50966066) [Hacker News](https://news.ycombinator.com/item?id=50967071) | 8f688405eb9e9ddf6480b21d |
| 2026-12-19 | deepseek-v4-1-flash-1214, glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50965068) | 6c54612438e302417946d24c |
| 2026-12-19 | gpt-6-1-sol, gpt-6-astra | coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-7864266617) | 56c1b84d2f5c47651f93c9b5 |
| 2026-12-19 | deepseek-v4-1-flash-1214, qwen4-35b-a3b | coding, verification | unknown | [Hacker News](https://news.ycombinator.com/item?id=50960984) | 4c9db156c6a7e0ab8c4dcfc6 |
| 2026-12-19 | deepseek-v4-1-flash-1214, kimi-k3-1-pro | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50970791) | 4b4d9176a844bf5b279dc1cd |
| 2026-12-19 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7873305465) | 10e6e9dd6671d64f4b3cdeb1 |
| 2026-12-18 | claude-opus-5-5, gpt-6-2-astra, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50951343) | fb238834920b626caa6a95b7 |
| 2026-12-18 | deepseek-v4-1-flash-1017, glm-5-3, kimi-k3-1-pro | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957746) | f97bd2821ca41a315bcd3499 |
| 2026-12-18 | gpt-6-1-sol | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50954802) | e6833e1a698a17a51bd188f6 |
| 2026-12-18 | gpt-6-1-sol, gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50946354) | dda8d3106e6e6d47eb92ba5a |
| 2026-12-18 | claude-opus-5-5, gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50946066) | da8c4d6aa1c35eaeee2a0652 |
| 2026-12-18 | claude-opus-5-5, gpt-6-3-astra | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957794) | d81208f8c6755c917de35697 |
| 2026-12-18 | gpt-6-2-astra, gpt-6-3-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50950736) | d47f72f025ecba53d8c0b10d |
| 2026-12-18 | gpt-6-2-sol, gpt-6-3-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/64568#issuecomment-7844107253) | c8ddef3d2989446505a21395 |
| 2026-12-18 | gpt-6-2-astra, qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50946809) | c0d245d2101f966ee308d1d4 |
| 2026-12-18 | qwen3-8-27b, qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50957882) | 9f75bf0a4386e070bdcc17e6 |
| 2026-12-18 | gpt-6-2-astra, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/69123) | 7769c3b8603eca6278c2c77e |
| 2026-12-18 | qwen3-8-27b, qwen4-35b-a3b | incomplete | unknown | [Hacker News](https://news.ycombinator.com/item?id=50946533) | 653ef30e92adaa2918d01253 |
| 2026-12-18 | qwen3-8-27b, qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34943#issuecomment-7847364687) | 58043a284f4d27fe55306d37 |
| 2026-12-18 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50955462) | 549a310494b37f1020ddf195 |
| 2026-12-18 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50954214) | 27fe7ca2b6c14bbd2597aa94 |
| 2026-12-18 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50945638) | 1baf8953088805c74214a300 |
| 2026-12-18 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50953801) | 125032fd86b1e3f56d4902c3 |
| 2026-12-18 | claude-opus-5-5, gemini-4-neon, gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50956651) | 05d8f2ed3316265c55c485b4 |
| 2026-12-17 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50934070) | ebade7ce4467712967f74083 |
| 2026-12-17 | claude-opus-5-5, gpt-6-3-astra | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50930202) | dcb4d1ce64f585865b2b93a0 |
| 2026-12-17 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50934145) | d2bf64119dc4ba02faafdf8e |
| 2026-12-17 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50934161) | d1f70c850801a29d4765a6a4 |
| 2026-12-17 | claude-opus-5-5, gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50930756) | afd61ad60cb717dd4680bf48 |
| 2026-12-17 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50935850) | a6b516fcc75ea25356bf4f37 |
| 2026-12-17 | gpt-6-2-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7820675060) | 8c344a33b66c3cfd8c0b9fef |
| 2026-12-17 | gpt-6-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50928406) | 869395e12097be9c286e9333 |
| 2026-12-17 | claude-opus-5-5, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50934089) | 79feb0b63b94f60f62012f0e |
| 2026-12-17 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50929922) | 7260ada76e93164e2b7d8fd3 |
| 2026-12-17 | claude-opus-5-5, gpt-6-3-astra | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50929342) | 7014c4a2f7d6241d5a6bdfcb |
| 2026-12-17 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50934812) | 6d6cf831a4b4750a9c1ec30f |
| 2026-12-17 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50939040) | 58be6f4ba17f4c9555d86093 |
| 2026-12-17 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50934511) | 58518a5afe2b052668b1ad77 |
| 2026-12-17 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50933904) | 19de0beb0d39fa9488b4c17c |
| 2026-12-16 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50926478) | fc780b1b32c2fa198bc63b32 |
| 2026-12-16 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50913566) | e7436db318a661f437444aab |
| 2026-12-16 | qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34920#issuecomment-7783099397) | e6f951b49b8fb44b1538bdf0 |
| 2026-12-16 | claude-opus-5-5, gpt-6-1-sol | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50921402) | e5f1730030c12791f45fbd2c |
| 2026-12-16 | deepseek-v4-1-flash-1214, kimi-k3-1-pro | agent, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50925230) [Hacker News](https://news.ycombinator.com/item?id=50924514) | cbe66cc3453e23a21349131b |
| 2026-12-16 | qwen3-8-27b, qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/34943) | bce52a4bca0073146073f8f1 |
| 2026-12-16 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50923012) | bcb6bca0ca40d56dd1998c81 |
| 2026-12-16 | gpt-6-2-sol, gpt-6-3-astra, gpt-6-astra | agent, coding, research | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7764826087) | a9a79056d50a12e7042cfe07 |
| 2026-12-16 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50925069) | a59a8536732b15888708548d |
| 2026-12-16 | gemini-4-neon, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50924378) [Hacker News](https://news.ycombinator.com/item?id=50924358) | 9cf1a6eec8d36203b749d553 |
| 2026-12-16 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50918024) | 2a4c898cc8e45308ed98b498 |
| 2026-12-16 | claude-opus-5-5, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50916752) | 179a85afa6d50045e77d6a7a |
| 2026-12-16 | gpt-6-1-sol, gpt-6-2-astra | verification | unknown | [Hacker News](https://news.ycombinator.com/item?id=50922920) | 0b1cd30130025a0dcee61a0c |
| 2026-12-15 | gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50912068) | efac41b4c6f2e3db714977e3 |
| 2026-12-15 | deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1214, glm-5-3, glm-5-4, kimi-k3-1-pro, minimax-m4 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/70897#issuecomment-7720167236) | de3aaaa6a14856096b121bb8 |
| 2026-12-15 | gpt-6-1-sol, gpt-6-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/50605#issuecomment-7730888268) | dc847559c9634fa4aa8f9ab9 |
| 2026-12-15 | claude-opus-5-5, gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50901797) | d42e817551b0b873bb01208b |
| 2026-12-15 | deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1214 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/71197) | d1e9af7d5be53944a3debf6b |
| 2026-12-15 | gpt-6-2-astra, gpt-6-3-astra | research, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50901134) | d11e43ccdffc791bbe826bc3 |
| 2026-12-15 | claude-opus-5-5, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50903144) | cf8a2878941811aaf9577902 |
| 2026-12-15 | gpt-6-2-astra, gpt-6-3-astra | design, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50908138) | bd192877eee8ce3ef252324b |
| 2026-12-15 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50905540) | ac399b76e13eb8ede04a51d7 |
| 2026-12-15 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50901487) | 94058531bafb1b54c24112d6 |
| 2026-12-15 | deepseek-v4-1-flash-1214, glm-5-3, kimi-k3-1-pro | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/70897#issuecomment-7720575966) | 823014fb9040ef5e08f973da |
| 2026-12-15 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50908438) | 7cf3704fe20f82c184129928 |
| 2026-12-15 | glm-5-3 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50900044) | 6ebf719986d0978e3b16cc1c |
| 2026-12-15 | claude-opus-5-5, gpt-6-2-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50902483) | 5cf0dcc1fbb70acb250e848c |
| 2026-12-15 | claude-opus-5-5, gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50899863) | 5824059f1efc109d26f4ea1d |
| 2026-12-15 | claude-opus-5-5, gemini-4-neon, qwen4-35b-a3b | agent, coding, design | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/24055#issuecomment-7751778061) | 520bda3a74e8a75d924fbf63 |
| 2026-12-15 | gpt-6-3-astra, minimax-m4 | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/34833#issuecomment-7737318629) | 447834523eedfa99d84e6dbe |
| 2026-12-15 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/106126#issuecomment-7744428914) | 3f3c9b48d650dc80c40ec6dd |
| 2026-12-15 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50912467) | 3c9403400392439dd92a1d8e |
| 2026-12-15 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50900900) | 3ac9f5b4f5adce5d6459f1d8 |
| 2026-12-15 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50899214) [Hacker News](https://news.ycombinator.com/item?id=50895141) | 357d87682a24aa66c331760d |
| 2026-12-15 | gpt-6-1-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50905798) | 15e0069f0cd743d2f6c16c70 |
| 2026-12-15 | deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1214 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/71197#issuecomment-7729383815) | 0ad159a53371f122cfe9739c |
| 2026-12-15 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50903217) | 06b024799b36dd05e956f0da |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889665) | ed4555ff8353ef7fec4b1666 |
| 2026-12-14 | deepseek-v4-1-flash-1214, glm-5-4 | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50894882) | e9721b043a5b7a2eea8dd520 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50891855) [Hacker News](https://news.ycombinator.com/item?id=50898621) | e3b5490b2c191b13ccaa8908 |
| 2026-12-14 | deepseek-v4-1-flash-1017 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50898627) | da3722de3d985fa13b9a95c8 |
| 2026-12-14 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889077) | d3dfee1ae5364f25401c5fed |
| 2026-12-14 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50898647) | d2d83aff94108f87739cc9b7 |
| 2026-12-14 | gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889473) | cb86642e5447e8098829756c |
| 2026-12-14 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889702) | c5a8f44f395d2e625842c089 |
| 2026-12-14 | gpt-6-1-sol, gpt-6-2-sol | agent, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/67784#issuecomment-7684748254) | c382c1bee5be1ca64b657b74 |
| 2026-12-14 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50898954) | b4a9008b4db35fe652039e6a |
| 2026-12-14 | deepseek-v4-1-flash-1214, gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889518) | b431b9fe7b7c28fdb7b01b2a |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889557) | ad9c1718160913e01c18956b |
| 2026-12-14 | claude-opus-5-5, deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50890045) | aa5fba2876df3bbea5e067f5 |
| 2026-12-14 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50891709) | aa40c397e5591e6366fc777c |
| 2026-12-14 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889383) | a958ab3f834c4169afc449a7 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50895315) | a115aab1978861bb83f37f42 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50894107) | a096ee0d4acff0dc2dd5e558 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889145) | 97e228c5aae419f69de2da61 |
| 2026-12-14 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889413) | 8cb90a1fb0b65c6027c256db |
| 2026-12-14 | deepseek-v4-1-flash-1214 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50891086) | 856ee166594b67f0ce0ac1e1 |
| 2026-12-14 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50892188) | 83f20626eb09c03c40bf7a99 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889316) | 808b7f6e3d25403aac5255b1 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889461) | 77651ef4c0aa81d984bc92d7 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889243) | 76f91b65d854f26b1192a522 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889668) | 748d1a5f595387bdd7dfcf65 |
| 2026-12-14 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50891119) | 6fa6d0509c3eb599a318ba83 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50888844) | 631e7ebfb877c65e589b9ceb |
| 2026-12-14 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50891523) | 6073e93f67f5c3d31e200ea2 |
| 2026-12-14 | glm-5-3, glm-5-4, kimi-k3-1-pro, minimax-m4 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/70897) | 59a011d917ba6f96ef64a351 |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50893557) | 542631e5347415c94e05663e |
| 2026-12-14 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50884897) | 4844bb7af818dfb7da9d7858 |
| 2026-12-14 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50890009) | 32838ec4b98d1d5fa299ad4a |
| 2026-12-14 | deepseek-v4-1-flash-1017 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50897191) | 29d689471eeb1f1c934702d7 |
| 2026-12-14 | gpt-6-1-sol, gpt-6-2-sol, gpt-6-3-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/60153#issuecomment-7703802728) | 293fd8e318b754838f2be105 |
| 2026-12-14 | gemini-4-neon | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50896933) | 19ae3d721b4970a62fb0994a |
| 2026-12-14 | deepseek-v4-1-flash-1017 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50890430) | 16e35533632a1ac6f591b68b |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50893345) | 087680c346b127381bcb5adf |
| 2026-12-14 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50889527) | 04e6a41b5cd3f1ab624d48ec |
| 2026-12-13 | claude-opus-5-5, gpt-6-2-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50871774) | e3524206137c98c42d632ea5 |
| 2026-12-13 | qwen4-35b-a3b | agent, coding | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7679150549) | dd7334a04f2e14a881ee83a6 |
| 2026-12-13 | gpt-6-1-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50871522) | d95800dac43a4b53ea1c7f00 |
| 2026-12-13 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50877600) | 9a7138a7690a68575fbbc189 |
| 2026-12-13 | gemini-4-neon | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50874578) | 976433f7db78948d813189a4 |
| 2026-12-13 | claude-opus-5-5, gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50872512) | 5cc52ab7e6bff78b8a8a9111 |
| 2026-12-13 | claude-opus-5-5, deepseek-v4-1-flash-1017, gemini-4-neon | agent, coding, design, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50877434) | 3d5b8777836f024167ab0a21 |
| 2026-12-13 | glm-5-3, minimax-m4, step-5 | — | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/69998#issuecomment-7675387813) [GitHub](https://github.com/anomalyco/opencode/issues/69998#issuecomment-7620765631) | 35e50e58bc765bbc273b0a36 |
| 2026-12-13 | gemini-4-neon, qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50874951) | 28bab888dff0fe178d48a74c |
| 2026-12-13 | gpt-6-1-sol, gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50876051) | 239a3e2b0af40a00ea1191b2 |
| 2026-12-13 | gpt-6-2-astra, gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50877281) | 179cfb5393f15e602bef009b |
| 2026-12-12 | claude-opus-5-5, gpt-6-2-sol | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50862771) | e456e4e82f847f2bbb297071 |
| 2026-12-12 | gpt-6-1-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861266) | e19c6d05695e62b90c0d1e4e |
| 2026-12-12 | deepseek-v4-1-flash-1017, glm-5-3, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861934) | df067c836bba811a088c4a83 |
| 2026-12-12 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50864610) | de4f364dcd8926e2c03a3165 |
| 2026-12-12 | gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861510) | d9f9491b48c34813084bd873 |
| 2026-12-12 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50867494) | d359f8f9b5e16a2a8aa36c8d |
| 2026-12-12 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50870296) | bc72fe2ae1e61f9fbc056d19 |
| 2026-12-12 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | agent, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/64568#issuecomment-7649935605) | b6e6a15616735a4cea620895 |
| 2026-12-12 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50863979) | ae02eb7303468a25849a254a |
| 2026-12-12 | gpt-6-2-sol | agent, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861946) | 95afbcbd20472d7a57797c24 |
| 2026-12-12 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861864) | 93f6fec9cdfb1f91ca3f3d55 |
| 2026-12-12 | claude-opus-5-5, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861699) | 8a6af10b3caa60b1d1e2683e |
| 2026-12-12 | gpt-6-2-sol | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50863778) | 7c9286f9b37bc80cc47ca1ec |
| 2026-12-12 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50863370) | 75cbbdd9417f1d8cd566e168 |
| 2026-12-12 | claude-opus-5-5, gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50864531) | 6503b49bc3fe5a012cc87968 |
| 2026-12-12 | claude-opus-5-5, gemini-4-neon | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50870664) | 5f4f80b25983df3af0900b17 |
| 2026-12-12 | gpt-6-2-astra | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50865345) | 584708f65d45dd9d8d83ba4e |
| 2026-12-12 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50862408) | 57f8ebedaa1256125cab4a58 |
| 2026-12-12 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50864848) | 57c74b825e7bb975c9d3cbfa |
| 2026-12-12 | gpt-6-3-astra | agent, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50862390) | 5185d8f330adb2274e41df26 |
| 2026-12-12 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50865358) | 4f0200df6a68737deba8e319 |
| 2026-12-12 | claude-opus-5-5, gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50862653) | 4b048390347cb8704fb69391 |
| 2026-12-12 | gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861075) | 43cd08a62ab61a8e23d34408 |
| 2026-12-12 | claude-opus-5-5, gpt-6-2-astra, gpt-6-3-astra | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50863943) | 193ef35425041dd7ba660d5c |
| 2026-12-12 | gpt-6-1-sol, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861458) | 1848fe5a526e2ab35b245068 |
| 2026-12-12 | gpt-6-2-sol | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50861357) [Hacker News](https://news.ycombinator.com/item?id=50860326) | 09def0600260becfb0092f3f |
| 2026-12-12 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50864662) | 0836a11dc7309b825165bac0 |
| 2026-12-11 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50858701) [Hacker News](https://news.ycombinator.com/item?id=50763288) | fd6309ced4fb9553f70b9212 |
| 2026-12-11 | claude-opus-5-5, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860510) | fcc49debd00970a26e70dc80 |
| 2026-12-11 | gpt-6-2-astra, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860492) | e1779788fb852a11913d8a68 |
| 2026-12-11 | gpt-6-2-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857664) | e06d2b1d18e31a10daae3e81 |
| 2026-12-11 | gemini-4-neon, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860108) | cf622f4ca1ab2c28e0045db7 |
| 2026-12-11 | glm-5-3, glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860205) | b8fbd5a0f044121ae1d93937 |
| 2026-12-11 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857849) | b2d2f79650c420fe7b60fc1b |
| 2026-12-11 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857926) | b2345803911785a8a9e232a8 |
| 2026-12-11 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860576) | a287f166f3fd83c088a6b066 |
| 2026-12-11 | gpt-6-2-astra | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857908) | a1aa5869870ef899bd922d45 |
| 2026-12-11 | deepseek-v4-1-flash-1017, glm-5-3, minimax-m4 | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/69998) | 9b5c84c10754d1b8f87e3563 |
| 2026-12-11 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860920) | 8bfcc8c1466ca11a38a7e77c |
| 2026-12-11 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857955) | 7de2445ed4b6510a9ab55f30 |
| 2026-12-11 | gpt-6-2-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857566) | 7ae1cbc0565c325fc4e0d70b |
| 2026-12-11 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860104) | 70639511e65d478b92050237 |
| 2026-12-11 | gemini-4-neon, kimi-k3-1-pro, minimax-m4 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50855311) | 59675ba7b48859ec81ff41e7 |
| 2026-12-11 | gpt-6-2-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860646) | 50614b94b8d1c48a70d40ffb |
| 2026-12-11 | gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857923) | 41f003081fd64917313ade8a |
| 2026-12-11 | claude-opus-5-5, deepseek-v4-1-flash-1017 | agent, coding, design, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50855683) | 2f8bb040696121808f6df8b0 |
| 2026-12-11 | claude-opus-5-5, kimi-k3-1-pro | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50855080) | 2ede5c2df64f4247eb394f85 |
| 2026-12-11 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50858835) | 2e579f9ac6b73e3e6fe89e97 |
| 2026-12-11 | qwen3-8-27b, qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50852583) | 1577645d17f638b65a283e93 |
| 2026-12-11 | glm-5-4, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50850775) | 12b232c8702c81e4822f7087 |
| 2026-12-11 | gemini-4-neon, gpt-6-2-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50857738) | 0bddc40d1d886183589e1d9a |
| 2026-12-11 | gpt-6-2-astra, gpt-6-2-sol, gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50855074) | 057df61771ad7a186a260971 |
| 2026-12-11 | kimi-k3-1-pro, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50851347) | 0401a30e9d56e0e696d16658 |
| 2026-12-10 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50834630) | a0f0027f281cc12c9e869618 |
| 2026-12-10 | qwen3-8-27b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/26873#issuecomment-7602000620) | 9e5167c1187139fcb8b51448 |
| 2026-12-10 | deepseek-v4-1-flash-1017, kimi-k3-1-pro | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50840650) | 6958e512cec39e7a45bad912 |
| 2026-12-10 | deepseek-v4-1-flash-1017, qwen4-35b-a3b | coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/69769) | 5e6077923d398c0e60577e2b |
| 2026-12-10 | claude-opus-5-5 | agent, instructions | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/106126#issuecomment-7581063104) | 053bbe8df52ed1bdee5fbe94 |
| 2026-12-09 | gemini-4-neon, gpt-6-2-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50827325) | ed0a1d0508d3ff4eed8d158f |
| 2026-12-09 | gpt-6-2-astra, gpt-6-2-sol | agent, coding, oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50829536) | e5e434702c36b00f987a26d1 |
| 2026-12-09 | gemini-4-neon, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50823286) | b38518cb966fca25ecfc5b6f |
| 2026-12-09 | claude-opus-5-5, gpt-6-1-sol, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50817100) | 5cf25220162d1de177348d33 |
| 2026-12-08 | claude-opus-5-5, gpt-6-2-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50812737) | f6af80845bc0ce6dc62f11b2 |
| 2026-12-08 | gpt-6-2-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50810070) | e750d623b7c9f18b2c27a854 |
| 2026-12-08 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol, gpt-6-astra | agent, coding, oscillation | unknown | [GitHub](https://github.com/openai/codex/issues/66392) | db0f89da2491467e83d33dc9 |
| 2026-12-08 | gpt-6-2-astra | coding | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7512533774) | d4e901693e2c962592868237 |
| 2026-12-08 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50815833) | ceec19e6a1e8e1728c92056d |
| 2026-12-08 | claude-opus-5-5, gemini-4-neon, gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50816154) | 91adde8ac258857624e0aa1e |
| 2026-12-08 | claude-opus-5-5, qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7527472353) | 642375f5f93eed9317bb14e7 |
| 2026-12-08 | gemini-4-neon, gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50806890) | 56198623d36687bf0101e2a3 |
| 2026-12-08 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50804016) | 2afa8afe395957f838f1e090 |
| 2026-12-08 | qwen3-8-27b, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50808755) | 0c0f24458ee3761b8bb54084 |
| 2026-12-07 | gpt-6-2-sol | agent, coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7476008609) | f7f73458485fe1e2a6fb1f1a |
| 2026-12-07 | claude-opus-5-5, qwen4-35b-a3b | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50802121) | dc1d5316b18406a7952a05cc |
| 2026-12-07 | claude-opus-5-5, gpt-6-2-sol | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50800009) | 6d7a7ce765159c51903f51f8 |
| 2026-12-07 | gpt-6-1-sol, gpt-6-2-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50789335) | 46276da6e0b1a95cead9ac72 |
| 2026-12-07 | deepseek-v4-1-flash-1017, qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50795976) | 41491ca5f4c34ebd8a5b35fb |
| 2026-12-06 | gemini-4-neon, gpt-6-2-astra, qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50787584) | f9f91afc3a7283aaddf4c3da |
| 2026-12-06 | qwen3-8-27b, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50784906) | f441f9cb10ff9ac9a7869bd6 |
| 2026-12-06 | glm-5-4, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50785055) | eb2cb20ff52819c41630a399 |
| 2026-12-06 | claude-opus-5-5, qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50784487) | d51ac40e943f8890f133be41 |
| 2026-12-06 | claude-opus-5-5, gpt-6-1-sol, gpt-6-astra, kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50785773) | c10cd19b18c24418051f3d42 |
| 2026-12-06 | gpt-6-1-sol | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50787751) | be126905117f9b46db32748f |
| 2026-12-06 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7458173597) | ac7c8e662c7c5cdbcca48ec9 |
| 2026-12-06 | gpt-6-2-astra, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50786367) | a7fbe6d830ef7fdb600b3285 |
| 2026-12-06 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50780960) | 872a19ba03011cee8994261d |
| 2026-12-06 | claude-opus-5-5, kimi-k3-1-pro, qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7462854915) | 86b6589db5e6cf426710c60b |
| 2026-12-06 | claude-opus-5-5, gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50785093) | 2311f0f3154b7bffec36515a |
| 2026-12-06 | gpt-6-1-sol, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50785866) | 22aac8c8ff3aa227c1d4531c |
| 2026-12-06 | grok-4-8 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50788733) | 178870f9d3fa72234fcd8272 |
| 2026-12-06 | gpt-6-2-astra | — | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7453262875) | 11e32dde0900f1a77395b0d5 |
| 2026-12-05 | deepseek-v4-1-flash-1017, glm-5-3, glm-5-4 | agent, coding | unknown | [GitHub](https://github.com/anomalyco/opencode/issues/66134#issuecomment-7445679012) | a645e7f21ddccca11351c315 |
| 2026-12-05 | qwen4-35b-a3b | — | unknown | [GitHub](https://github.com/ggml-org/llama.cpp/issues/33751#issuecomment-7441523207) | 9710edfdd4ee22f7bbbd2b5e |
| 2026-12-05 | gemini-4-neon | coding | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/106126#issuecomment-7444136761) | 8cba82b065343e134fa2ba3f |
| 2026-12-05 | claude-opus-5-5, gpt-6-2-astra | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=50769104) | 6a6d9654c699bbbcf7ce030e |
| 2026-12-05 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50769228) | 36d5a3920a528bf1cab98062 |
| 2026-12-05 | gemini-4-neon, gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50778524) | 28d6436d3f34ef5c7a8adf4a |
| 2026-12-05 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50771954) | 0704ea4cb93d4425e509dfde |
| 2026-12-04 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50758072) | f904c0f711f759c7b65f0fd5 |
| 2026-12-04 | gpt-6-2-astra, gpt-6-2-sol | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50765680) | ef46e9227687db48382fcae1 |
| 2026-12-04 | qwen3-8-27b, qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50755735) [Hacker News](https://news.ycombinator.com/item?id=50755925) | e54d3e4776c3c96c98277825 |
| 2026-12-04 | gpt-6-2-astra, gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/43375#issuecomment-7425695378) | dc09518c09c10d0bfc8dc9e3 |
| 2026-12-04 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50755672) | cb298561f4f483a3c1d29a81 |
| 2026-12-04 | gpt-6-1-sol, gpt-6-2-astra, gpt-6-2-sol | coding | unknown | [GitHub](https://github.com/openai/codex/issues/63779#issuecomment-7413601529) | b5709eda468a4baabf7b9027 |
| 2026-12-04 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50757825) | b13d23ea9b889fddbefb7a03 |
| 2026-12-04 | minimax-m4 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50758645) | 935a0af5e508fc327106a564 |
| 2026-12-04 | claude-opus-5-5, gpt-6-astra, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50761907) | 90fa1baeef5fd1e0f1685fd7 |
| 2026-12-04 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50754696) | 8a78c7a78b4c7b0fde1e091e |
| 2026-12-04 | claude-opus-5-5 | — | unknown | [GitHub](https://github.com/anthropics/claude-code/issues/106126#issuecomment-7400703804) | 7e14e9462f39f745d6809056 |
| 2026-12-04 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50761297) | 773c9fe423231d4bc4283937 |
| 2026-12-04 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50757033) [Hacker News](https://news.ycombinator.com/item?id=50757163) | 707239cdf17945a379897c3a |
| 2026-12-04 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50758815) | 5e68237809c16808b7f54a2a |
| 2026-12-04 | qwen3-8-27b, qwen4-35b-a3b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50761570) | 5815d803ecd9a373073fa4bc |
| 2026-12-04 | glm-5-4 | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=50754743) | 52747f4907210eb7857d57d9 |
| 2026-12-04 | claude-opus-5-5, minimax-m4, qwen4-35b-a3b | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50757924) | 504e13a1dd2d34f8449c2936 |
| 2026-12-04 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50756502) | 3a4fba8a6975d2ea26ae95bf |
| 2026-12-04 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50756553) | 2e1f461290dbb9966ad20567 |
| 2026-12-03 | glm-5-3, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50753628) | c8e621f80adc448e3603a759 |
| 2026-12-03 | minimax-m4 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50753932) | bc3dcbf8469c6942bbcd1f18 |
| 2026-12-03 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50751045) | b6f3460344a490cbc1bfa3b9 |
| 2026-12-03 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50753430) | 910f484be6cfb408b0e4747f |
| 2026-12-03 | kimi-k3-1-pro, minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50752347) | 77b82b29baf569191d2f5cdb |
| 2026-12-03 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50754022) | 7393f0ac9b4b3de744c7a9f3 |
| 2026-12-03 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50750287) | 68d5c153b7bb47e678b0849c |
| 2026-12-03 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50751910) | 582a5ec793ae077295cea7e8 |
| 2026-12-03 | minimax-m4 | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50750051) | 56d6f75e8e6a51d58b96587b |
| 2026-12-03 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50748908) | 424bc1775690e461c6200e53 |
| 2026-12-03 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50749714) | 3da3d4510d703457d671f3b0 |
| 2026-12-03 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50751644) | 3bbaa23d0ec7b2ffc6958993 |
| 2026-12-03 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50749034) | 1073cffb4cee11f40aa9c230 |
| 2026-12-01 | gpt-6-2-astra | agent, coding | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7300865724) | ccc6fc7d473e2f46512f5982 |
| 2026-12-01 | gpt-6-2-astra | agent, coding, design | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7306657934) | 6428b5ecba466f491b674d93 |
| 2026-12-01 | gpt-6-2-astra | agent, research, design | unknown | [GitHub](https://github.com/openai/codex/issues/63466#issuecomment-7329324968) | 158444ddeed8f5fef6c608c9 |

## 其他讨论 · 164 组

| 日期 | 版本线索 | 任务与行为 | 倾向初筛 | 原帖与追评 | 编号 |
|---|---|---|---|---|---|
| 2027-01-01 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141312) [Hacker News](https://news.ycombinator.com/item?id=50984499) [Hacker News](https://news.ycombinator.com/item?id=50984521) | 974f545322bac3b57d0a473e |
| 2027-01-01 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141922) | 782ca204fa1537b62d08ae46 |
| 2027-01-01 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51141684) | 668e177f451da71d3322fac6 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138777) | f20d1ce9a4008c9f0073a59b |
| 2026-12-31 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140495) | d4bf4b24307eef40ba133a94 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51140366) | c999ff1b1f953e2a6de0867d |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138842) [Hacker News](https://news.ycombinator.com/item?id=51138868) [Hacker News](https://news.ycombinator.com/item?id=51091602) | b0eac581d31b9a8c1d9cc161 |
| 2026-12-31 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51135283) | ad8286c1227cab4a4547b997 |
| 2026-12-31 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51131894) | a8b29f34bc917f660ceeec72 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51134075) | 92ef1f1cde74301398a51e62 |
| 2026-12-31 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138508) | 887481e985bc8f3564268c21 |
| 2026-12-31 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136299) | 87c9643bcbdfa14f6b5780d4 |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51126500) | 72483effca3d87c5b3460851 |
| 2026-12-31 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138686) | 4ee47b0943f651c22727a38d |
| 2026-12-31 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51136816) | 42d32c75a23cb384620f8a16 |
| 2026-12-31 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51139278) | 355987f9db8fd76d9385c22f |
| 2026-12-31 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51133084) | 32c796973ab9c7c406affc8f |
| 2026-12-31 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51138405) | 1e99529204476972ba499dfb |
| 2026-12-30 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51124078) | f4e8d660cbd2b589e97976fa |
| 2026-12-30 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51114284) | 8657054611d0fa9bd8f71a6e |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51118911) | 697874b9ee5a76cb9ea3502b |
| 2026-12-30 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51126223) | 6005b35eef8f46b0ccb2a5cf |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51112376) | 424553d21eab6066d34b9728 |
| 2026-12-30 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51121718) | 3ceab5f66b20a9ffa96cc7eb |
| 2026-12-29 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51101461) | f3bdcbcbebad274b4ab5523d |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109368) | e88a11af2eb15e9716aaac2b |
| 2026-12-29 | claude-opus-5-5 | coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107318) | d915adadffe768a6dc0a162a |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51107172) | b4dbc8fc43ace9082fbe859a |
| 2026-12-29 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100371) | af8b2fb0f6bf05c60a36150a |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51110224) | 70d465b4c9262595c7f63574 |
| 2026-12-29 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51100581) | 6258fe70b007cf977ed29f09 |
| 2026-12-29 | gpt-6-3-astra | design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51109240) | 47930c7d2b6d9270a8ab7886 |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51098184) | 3bdc92164f879bad1ef6d31e |
| 2026-12-29 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51105425) | 1564bd39b2cd84667eb7b85b |
| 2026-12-29 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51096815) | 0d4fdf834e0fb1b7c9b805dd |
| 2026-12-28 | gemini-4-neon | agent, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=51086105) | e0e9475a022e8a0f85565bfb |
| 2026-12-28 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51084694) | d24bac933bb41d8df7244816 |
| 2026-12-28 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51087540) | c4dc1d04087e23942459363d |
| 2026-12-28 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51080401) | 46dfe7af697367791548554d |
| 2026-12-28 | qwen3-8-27b | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51082898) | 250c5ab99c346bbc6789912c |
| 2026-12-28 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51087292) | 139e5ddeab9437f405d46fce |
| 2026-12-27 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068520) | e37ebe78f5938ed8a36c96f9 |
| 2026-12-27 | gemini-4-neon | research, hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51077986) | 6e80083f2467101d117d4afc |
| 2026-12-27 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51078123) | 6537717e563ac87729fac703 |
| 2026-12-27 | gpt-6-3-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51069331) [Hacker News](https://news.ycombinator.com/item?id=50912364) | 3a13dc67cd5a86244d2fdacf |
| 2026-12-27 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51072442) | 2859d1f8b17c013b93a9901d |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51063299) | f3131bdcc679e8b588a7dbaf |
| 2026-12-26 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51067541) | bea70ff35d2d465ac3f9b53f |
| 2026-12-26 | claude-opus-5-5 | hallucination | unknown | [Hacker News](https://news.ycombinator.com/item?id=51066326) | be994c49de8aa7f14bfce81d |
| 2026-12-26 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056328) | b597bd26538eff40bfab7423 |
| 2026-12-26 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51057163) | a649bf5f9bbcb0e9f6ccbfb1 |
| 2026-12-26 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51068202) | a407ee167fa4e3dbc64c1e30 |
| 2026-12-26 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51060152) | 92c1e8462e60f6eb60dbb93a |
| 2026-12-26 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056951) | 8bec39a34d9e18befdcc03bb |
| 2026-12-26 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51060221) | 5fd9a500784f1d131f7b54a6 |
| 2026-12-26 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51056351) [Hacker News](https://news.ycombinator.com/item?id=51065232) | 4f91f366f76b3e99a5e0aa4c |
| 2026-12-26 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51063964) | 3c396a7a66f751c3ca5518ac |
| 2026-12-26 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51064134) | 399390c5690d43f7bc82d29b |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51059272) | 32fb4bce4915cf8a186abed8 |
| 2026-12-26 | claude-opus-5-5 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51062511) | 2f7e8db7e90c5f9e050a9fc4 |
| 2026-12-26 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51055561) | 020420080e445c6c82e476b0 |
| 2026-12-25 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51049753) | ca0ec0850d0eb48f8cb19c09 |
| 2026-12-25 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51046958) | 4d51b62a189f604af2791dbf |
| 2026-12-25 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51046340) | 2c3f2fdfef5a7e9b1b2f1242 |
| 2026-12-25 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51047381) | 275ff6fa575030c52d258812 |
| 2026-12-24 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51032487) | b6cb7e9b7af54214785d58ef |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51036909) | 8eba4e088e19f9487f146ad4 |
| 2026-12-24 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51031596) | 890101bcab6c2bad1cb2ba3e |
| 2026-12-24 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51035213) | 81386d53e8d7a116375b542a |
| 2026-12-24 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51031774) | 773d0ec1162e32216ffa4eaa |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51034280) | 6e8cd90e4fd96b402ea0b670 |
| 2026-12-24 | qwen3-8-27b | oscillation | unknown | [Hacker News](https://news.ycombinator.com/item?id=51038166) | 36d11f78ec4cf6eb124f0b09 |
| 2026-12-24 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51035267) | 3338ffe0d266438ad0f50205 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51029120) | fe76a8b9f7812c54307e01b6 |
| 2026-12-23 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51028802) | d72f0eae0f50b27c32609524 |
| 2026-12-23 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51023443) | d69885e16570b2e99bf12908 |
| 2026-12-23 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025928) | cb4ad63b66af38c2ead7a7c9 |
| 2026-12-23 | kimi-k3-1-pro | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51028293) | aada07bacd65b56fb7b3d304 |
| 2026-12-23 | glm-5-4 | agent | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030869) | a1c70614488b8f5d8f9d3481 |
| 2026-12-23 | gpt-6-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030897) | a15db2e77c3b3bd537486e33 |
| 2026-12-23 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51025622) | 94b413866d422e0d7638a587 |
| 2026-12-23 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51022216) | 932f6c78b644267a46cef204 |
| 2026-12-23 | qwen4-35b-a3b | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026298) | 7b54f26ba9d6199efd473e6f |
| 2026-12-23 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030506) | 60f667f7be4aa8e1123cb7fc |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51029777) | 45137a9cd107c716bb2c6ce8 |
| 2026-12-23 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51016106) | 42fb84f026c741276df58e27 |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51029059) | 3ae10513064427af01ae40a1 |
| 2026-12-23 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51026265) | 30b627d40713ff24a4c077ae |
| 2026-12-23 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51024081) | 2d18d66479a7392e35710497 |
| 2026-12-23 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51019756) | 270a5c2e2655b1a6c0fdb127 |
| 2026-12-23 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51030493) | 0bdda08c34e95e2db23ece31 |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001021) | ffadd4dbc0e1fa4077fce09f |
| 2026-12-22 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008246) | f9b12730e5adbeff85e06bfc |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009682) | e6a53625c89806064e9b0fd8 |
| 2026-12-22 | kimi-k3-2-flash | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006253) | df8be78058abbc544d3a63f0 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51002174) | c5dbc5bc23e9c301a15dece1 |
| 2026-12-22 | gpt-6-3-astra | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51003284) | b8f10284302bcdcdb864664f |
| 2026-12-22 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006197) | b8e35a6df560f51429a3ab3e |
| 2026-12-22 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50999858) | b06873a1f4e1ad9934bc24a9 |
| 2026-12-22 | glm-5-3 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51015893) | 964fb1da6096ae7cfbcc4b82 |
| 2026-12-22 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51001176) | 87461a9e75516af748aad7d3 |
| 2026-12-22 | glm-5-3 | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=51009433) | 8368477515823d56d6f82595 |
| 2026-12-22 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004137) | 7eebfe5e438405c8b7f9e738 |
| 2026-12-22 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51015405) | 7a4385f65fe1407b01b3f7df |
| 2026-12-22 | deepseek-v4-1-flash-1214 | agent, coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004315) | 79a4086abacc0c3d7285be9e |
| 2026-12-22 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50999647) | 6d21b23c59c83c29247db803 |
| 2026-12-22 | gemini-4-neon | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006305) | 67af4f08f2f5db6fe967bed4 |
| 2026-12-22 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012816) | 4f51e339835b9f469ad42712 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51004111) | 3a356627834436f25534cb62 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51012269) [Hacker News](https://news.ycombinator.com/item?id=50927703) | 2d57c80f87460aa5010fdcb8 |
| 2026-12-22 | claude-opus-5-5 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=51005601) | 21ddd74cfa236f0563175ce9 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51011720) | 1b0fded8c3797a59364f7bd6 |
| 2026-12-22 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51008074) | 1ae8dad8966502390d9b5fc5 |
| 2026-12-22 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51010135) | 184c9fc24b9cc56363d6dc3b |
| 2026-12-22 | claude-opus-5-5 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=51006204) | 0989ebece419e7cce046b481 |
| 2026-12-21 | gpt-6-3-astra | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50996108) | bf526c245a0ee66cc95ccd4a |
| 2026-12-21 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50992094) | 963ba56739b158b84cebc893 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50999133) | 6fcbf18b362a6b09f0009283 |
| 2026-12-21 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50988890) | 56ae3b212cbd5366e9ceeabf |
| 2026-12-21 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50990548) | 45f372ad02f9d912058ad7d9 |
| 2026-12-21 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50988992) | 083a939314882ba8b6269665 |
| 2026-12-20 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50972863) | b18cb2d39d8823ff49d078d3 |
| 2026-12-20 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50971916) | 7d866b041be673153a731802 |
| 2026-12-20 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50974632) | 7be75511d17c3dbe93e80d5d |
| 2026-12-20 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50974326) [Hacker News](https://news.ycombinator.com/item?id=50930523) | 65bbb6c0e5969cfd04a8e3cb |
| 2026-12-20 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50973143) | 34d61e585e91bb310d122ad7 |
| 2026-12-20 | gpt-6-2-astra | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50978701) | 32a3aa427169957d362c8f5f |
| 2026-12-19 | qwen3-8-27b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50960589) | a34a7a3864b3c7fdc653e6e3 |
| 2026-12-19 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50962227) | 08ac02e21682a84b8af17eea |
| 2026-12-19 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50971347) | 04d1b09c5cb1c05fa417f266 |
| 2026-12-18 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50946321) | e2f9dfd363a6a77bdad30397 |
| 2026-12-18 | gpt-6-2-sol | research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50947121) | e18d1c99ff7c4c83d2ec2abe |
| 2026-12-17 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50943174) | fced50bf16632647dc357874 |
| 2026-12-17 | deepseek-v4-1-flash-1214 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50942068) | d7bd83dd7985b494cd9ca848 |
| 2026-12-17 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50939134) | b5ce18fa6d6159288aaa1806 |
| 2026-12-17 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50944043) | 202e22ab3b85c2128ecce2e6 |
| 2026-12-17 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50928758) [Hacker News](https://news.ycombinator.com/item?id=50850769) | 15b275bb2e641e2ca4b169c3 |
| 2026-12-17 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50941775) | 0f0876a4b849843d174fc5fc |
| 2026-12-16 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50922118) | 673609cee3436049b6136254 |
| 2026-12-15 | deepseek-v4-1-flash-1214 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50901769) | a339beb88c1a80e2a955e528 |
| 2026-12-15 | gpt-6-2-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50909516) | 418d87dda922589f350137dc |
| 2026-12-15 | gpt-6-3-astra | coding, design | unknown | [Hacker News](https://news.ycombinator.com/item?id=50912341) | 2bc9b1e7b618733e1e385b45 |
| 2026-12-15 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50912052) | 292b8b095d70e304cbed3292 |
| 2026-12-13 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50877195) | 5e0a21322fce7bc8ef3febe1 |
| 2026-12-11 | qwen4-35b-a3b | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50855562) | f2bba21d22a8ea7b80970ade |
| 2026-12-11 | gpt-6-3-astra | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860763) | c7aae2217b29d95fd9e7c9b3 |
| 2026-12-11 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50854578) | b827a6da2d7896904924f0a0 |
| 2026-12-11 | deepseek-v4-1-flash-1017 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50852259) | 8ea4fe8fc8ca13c940495829 |
| 2026-12-11 | gpt-6-2-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50860036) | 52a49603888061ca0857562c |
| 2026-12-11 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50853343) | 2603c7c35cd663eb3e4bcd89 |
| 2026-12-11 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50850470) | 25c12fae2ac60e3ae692e20b |
| 2026-12-10 | kimi-k3-1-pro | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50845743) | ec9d3ec7cd8b9c0d0d1eae50 |
| 2026-12-09 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50823112) | 852ee897550409fcdb758f3b |
| 2026-12-09 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50822756) | 57df992f0af059b4426be171 |
| 2026-12-08 | deepseek-v4-1-flash-1017 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50807562) | 1c4261df98ef83908937b846 |
| 2026-12-07 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50801460) | f5725c78c47b9666cb63116c |
| 2026-12-07 | gpt-6-1-sol | agent, coding, research | unknown | [Hacker News](https://news.ycombinator.com/item?id=50789936) | 508928ac4f12279239c65073 |
| 2026-12-07 | gpt-6-1-sol | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50792897) | 3b9b0af92da1a8580b5fd4d0 |
| 2026-12-06 | minimax-m4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50779800) | aabf790f5b502ca6ad2fedca |
| 2026-12-06 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50785698) | 5ab5c4f14dab917b440ca3d6 |
| 2026-12-04 | glm-5-4 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50759249) | e225aaa2e609d50ba1db7af0 |
| 2026-12-04 | deepseek-v4-1-flash-1017 | — | unknown | [Hacker News](https://news.ycombinator.com/item?id=50758421) | 2ef01c940d3321979ff0dde8 |
| 2026-12-04 | qwen3-8-27b | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50763262) | 1b4bea6e56730ef6927d43f6 |
| 2026-11-29 | deepseek-v4-1-flash-1017 | coding | unknown | [Hacker News](https://news.ycombinator.com/item?id=50690701) | 2f59c469d2469dd5e5f77f81 |
