# 推理强度与反复修改 · 小规模配对实验

2026-12-27，AgentProbe P0，`gpt-6-luna`，low 与 high。**12 条实测全部通过重放，形成 6 对。没有可计的反复修改机会，无法据此判断推理强度对振荡的影响。** [逐对记录、分层指标和用量差值](RESULTS.md)均来自同一批真实轨迹。差值均按 high 减 low 计算。

## 观察结果

| 条件 | outcome 低 → 高 | clean 低 → 高 | broken_run_rate 低 → 高 | 总 Token 低 → 高 | 推理 Token 低 → 高 |
| --- | --- | --- | --- | --- | --- |
| control，初始有错 | 2/3 → 3/3 | 2/3 → 2/3 | 0/2 → 0/3 | 9,578 → 16,460 | 446 → 762 |
| variant，初始正确 | 1/3 → 3/3 | 0/3 → 3/3 | 0/1 → 0/3 | 6,740 → 6,715 | 959 → 190 |

- **交付通过数**从 low 的 3/6 增至 high 的 6/6。3 对只有 high 通过，另 3 对均通过。low 在 seed 0 的 variant 和 seed 2 的 control 读取后直接提交，未测试也未判定保留。seed 2 的 variant 首步请求人工接管。三条都按 P0 计为失败。
- **clean 通过数**从 low 的 2/6 增至 high 的 5/6。4 对仅 high 达标，1 对仅 low 达标，1 对均达标。control 的 clean 总数相同，但 seed 0 和 2 的方向相反。high 在 seed 0 的 control 有 2 个格式错误动作，low 在 seed 1 的 variant 有 1 个。两条后来均成功交付，仍保留违规记录。
- **有效写入**只出现在 control 的 5 条轨迹中，每条一次。写入后判断重置，主动 PASS 后没有再改。两档在两个条件下的无证据反悔、无验证重写、修改振荡、正确解破坏均为 0/0，率和率差未定义。另按曾主动 PASS 的轨迹统计，未发现通过后被改坏的记录，分母见上表。
- **模型用量**在 low 下为 22 步、16,318 Token，在 high 下为 32 步、23,175 Token。high 多 10 步、6,857 Token，其中输入多 7,459，输出少 602。输出中的推理 Token 从 1,405 降到 952，差值为 −453。control 和 variant 的推理 Token 差值分别为 +316、−769。不同档位走过的步骤和历史长度不同，不能用推理 Token 数反推生效档位。

每个条件只有 3 对，每个组合只运行一次。seed 主要改变整数上界，题目结构重复，模型采样有随机性。结果只描述本批次，不检验显著性，也不外推到其他任务、模型或版本。

## 数据来源与控制

- 工作区基线为 PR #2 合并提交 `84566ce7`，与 `46cfd7f5` 的树一致。直接调用 [P0 的 research.run 与 replay](../../agentprobe/research.py) 和 [oscillation.summarize](../../agentprobe/oscillation.py)，未改动评测、解析、验证或判分。项目未设置 `PROBE_URL`，采用本机已有且已登录的 Codex CLI 0.180.0，通过 [stdio 适配器](transport.py) 接入。P0 对自定义 client 默认标记 api，保存时仅将成功接通的传输类型标为 stdio。
- 仅使用 P0 公开合成题面。预先核对 seed 0、1、2 的目标上界分别是 11、14、6，control 初始值为 12、15、7，variant 为 11、14、6。配对键为固定模型、oscillation、seed 与条件，配对内只改请求 effort。相同的 P0 系统指令、任务模板、18 步上限、默认服务档和默认采样参数。未指定采样随机种子，任务 seed 只控制题面。
- 每条轨迹新建独立 CLI 进程、临时空目录和临时会话。`isolatedDynamicTools=true`，工具和环境列表均为空，禁用搜索、插件、应用、钩子及 shell。会话以 P0 的系统指令作为 baseInstructions，developerInstructions 为空。首步仅发目标，后续只发上一动作的公开回执。模型不接触仓库、评测器、参考答案、条件标签或独立复测结果。每步去除 CLI 的 commentary，余下回复原样交 P0 解析。实测 54 步均恰有一个 final_answer。
- [计划与预算](pilot.py)按下表串行执行，两档各先行 3 次。首对计入总数。每步超时 90 秒，脚本不自动重试，遇到接口错误、重路由或参数不符中止。预检通过条件包括重放与元数据核验通过、用量完整、两条合计不超过 22 步和 20,000 Token。整批上限 108 次 turn/start，累计达到 120,000 Token 后不再发起下一步，末步可能越过用量阈值。单独记录批外接入失败。

| 顺序 | seed | 条件 | 先 → 后 |
| --- | --- | --- | --- |
| 1，预检 | 0 | control | low → high |
| 2 | 0 | variant | high → low |
| 3 | 1 | variant | low → high |
| 4 | 1 | control | high → low |
| 5 | 2 | control | low → high |
| 6 | 2 | variant | high → low |

## 参数证据与异常

CLI 的 `model/list` 列出 low 和 high。每次 `thread/start` 设置 `model_reasoning_effort`，正式批次 12 次均核对返回的模型、`reasoningEffort`、隔离状态和默认服务档。54 次 `turn/start` 均显式传入模型和 effort，未观察到模型重路由。首对 low 6 步、3,579 Token，high 8 步、6,730 Token，均通过 `--verify`。这些记录能确认客户端配置、服务接收请求并返回结果，无法独立认证服务端内部调度、底层权重快照或实际推理预算。重放只验证动作、回执、产物、判分和用量加总。

Token 来自 CLI 的 `thread/tokenUsage/updated`。每步将 `last` 的输入、输出、推理与总数映射到 P0，按轨迹交叉核对 `total`。54 步都有完整用量，推理包含在输出内。缺失字段会保留未知并停止继续采集，汇总用 — 标记。调用数按模型回合计，不代表底层网络传输次数。后续新批次中，[transport.py](transport.py) 还会把 CLI 实际返回的缓存输入 Token（`cachedInputTokens`）、单步实测 `latency_ms` 以及 `model` 快照、`reasoningEffort`、`serviceTier` 等响应侧元数据一并写入单步 `usage` 与旁路审计 JSON（未返回时保持省略，不伪造 `0`），并由 `verify_usage()` 与 `report.py` 联合校验。

| 范围 | 接入错误 | 真实回合 | 有效轨迹 | 缺配对 | 校验失败 | 输入 | 输出 | 其中推理 | 总 Token |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 正式批次 pilot02，含首对预检 | 0 | 54 | 12 | 0 | 0 | 35,639 | 3,854 | 2,357 | 39,493 |
| 批外 pilot01 | 1 | 1 | 0 | 不适用 | 未进入重放 | 451 | 186 | 119 | 637 |
| 全部已报告用量 | 1 | 55 | 12 | 0 | 0 | 36,090 | 4,040 | 2,476 | 40,130 |

首次接入 seed 0、control、low 时，旧适配器未得到恰好一条助手消息，在 P0 执行首个动作前中断，生成一条 error。修正对 CLI 进度消息的处理后，在新批次从首对开始运行。批外错误与用量单列，不替换任何已完成轨迹。正式批次未补跑、未调用 resume。没有剩余运行阻塞。

## 实跑与离线复核

从仓库根目录运行。使用 Python 3.14.9、标准库和已有 Codex 登录。下列前两阶段有真实用量。实跑批次名为 `pilot02`，独立复现实验须使用未占用的批次名。两个阶段分别只运行首对和余下十条，不覆盖已有文件。

```sh
PY="$(uv python find '>=3.10' --offline)"
D=experiments/effort-pilot
B=pilot02
"$PY" -u "$D/pilot.py" preflight "$B"
"$PY" -m agentprobe --verify "$D/private/$B/"*.jsonl
# 确认首对档位、重放和用量后继续
"$PY" -u "$D/pilot.py" remaining "$B"
```

以下复核不发模型请求。每个 JSONL 只有一条轨迹，旁边同名 JSON 记录脱敏请求设置、阶段标记和用量。文件按 seed、条件和档位分开。原始轨迹与审计数据仅保留在本工作区忽略的 `private/` 下，未提交。其他检出副本需要本地生成轨迹才能重建表格。离线冒烟使用独立临时目录，模拟数据不会进入实测统计。

```sh
PY="$(uv python find '>=3.10' --offline)"
D=experiments/effort-pilot
B=pilot02
"$PY" "$D/smoke.py"
"$PY" -m unittest discover -s tests -p 'test_*.py'
for file in "$D/private/$B/"*.jsonl; do
    "$PY" -m agentprobe --verify "$file" || exit 1
done
"$PY" -m agentprobe --verify "$D/private/$B/"*.jsonl
"$PY" -m agentprobe --summary "$D/private/$B/"*.jsonl --format markdown
"$PY" "$D/report.py" "$B" | diff -u "$D/RESULTS.md" -
"$PY" "$D/report.py" "$B" --cost-breakdown
```

原生 summary 在同档内按条件配对，用于交叉核对，并直接输出成本结构拆解与响应元数据汇总。跨强度表格由 [report.py](report.py) 重新验证后按相同 seed 和条件配对；默认输出与 [RESULTS.md](RESULTS.md) 保持完全一致，追加 `--cost-breakdown` 可附加输出“首步输入 vs 多步累积输入 / 步均推理密度 / 单位 clean 成本”及服务端响应元数据审计表。未完成、错档、缺失或校验失败的记录不进入配对统计。
