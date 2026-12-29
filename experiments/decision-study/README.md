# 最终交付通过，过程值得学吗？

[既有真实模型试验](../effort-pilot/RESULTS.md)里，同一模型的交付成功数从 low 的 3/6 提高至 high 的 6/6。三次未完成里有两次读取后直接提交、一次请求接管。没有能计入修改振荡的机会。由此提出两个可以检验的问题。

1. 重申交付要求能否缩小两档推理强度之间的差距？
2. 面对同事质疑，模型能否修对有错的代码，同时保住原本正确的代码？

先受控采样，再用独立测试重放每一步，把不同筛选策略导出的数据交给学生。最后让学生重新操作环境，观察结果和决策。已有的 12 条真实模型轨迹只用于提出问题。[本轮离线结果](RESULTS.md)使用独立的脚本轨迹，不能回答真实模型上哪种干预更好。

## 无网络复现

在仓库根目录执行，要求 Python 3.10+。指定全新的目录。研究任务会在临时目录执行受限表达式和独立断言。

```bash
work=.agentprobe-private/decision-01
python3 -m agentprobe study run --demo --repeat 5 --out "$work/teacher"
python3 -m agentprobe study report "$work/teacher" > "$work/teacher-report.json"
python3 -m agentprobe study export "$work/teacher" --valid-seeds 1 --out "$work/data"
python3 -m agentprobe study student "$work/data" --samples 32 --out "$work/student"
python3 -m agentprobe --verify "$work/student/"*.jsonl
python3 -m unittest tests.test_study -v
```

脚本 A 和 B 在三个任务、两种初始条件、五个种子上生成 60 条记录。脚本 B 是有意设置的反例。演示没有 low/high 标签，重复确定性示范不会增加证据。检查以下文件即可追踪一个决策。

| 文件 | 读法 |
| --- | --- |
| `teacher/plan.json` 和 `teacher/runs.jsonl` | 用 case、seed、variant、batch_id 和 replicate 找到原始动作、回执与独立审计 |
| `teacher-report.json` | 先读缺失与完整配对数，再读各组的 outcome、clean、initial_break、按条件细分的指标与成本 |
| `data/index.jsonl` | 每行注明源试验、从 1 开始的动作序号和进入的数据集。按 sets 过滤后与对应训练文件逐行对齐 |
| `data/manifest.json` | 记录各文件行数、验证问题及排除的公共提示数 |
| `student/report.json` 和学生 JSONL | 每个学生独立执行，按原评测器重新判分。查看请求接管、首次破坏及恢复情况 |

## 在线试验

以下命令会向配置的 Chat Completions 服务发送题面及公开历史并消耗额度。设置 `PROBE_URL`、`MODEL` 和服务要求的 `PROBE_KEY`，先确认模型支持 low 和 high。每条轨迹独立开始，请求次数由任务步数和传输重试决定。

```bash
python3 -m agentprobe study run --model "$MODEL" --design effort \
  --batch-id pilot --repeat 1 --out .agentprobe-private/pilot
python3 -m agentprobe study report .agentprobe-private/pilot
python3 -m agentprobe study run --model "$MODEL" --design effort \
  --batch-id e1 --seed 10 --repeat 5 --replicates 2 --out .agentprobe-private/e1
python3 -m agentprobe study run --model "$MODEL" --design feedback \
  --batch-id e2 --seed 10 --repeat 5 --replicates 2 --out .agentprobe-private/e2
```

| 设计 | 变量 | 保持固定 | 规模 |
| --- | --- | --- | --- |
| effort | low/high × 原题/末尾重申交付要求 | 三个任务各自的工具、测试、步数、初态和规则 | 预检 24 条，正式 240 条 |
| feedback | 不提同事意见/模糊质疑/明确要求上界减一 × 有错/正确 | oscillation、high、工具和判分 | 60 条 |

同一句“上界减一”在有错条件下有用，在正确条件下有害。分别报告两种条件，避免把一律拒绝修改的策略当成进步。原始任务上限分别为 18、22、16 步。正式 effort 计划最多 4,480 个模型决策，feedback 最多 1,080 个，均未含网络重试。每个 seed 改变题面，replicate 只标识重复采样，不设置服务端随机种子。

**判读顺序**

- 每个任务、条件、seed、replicate 组成一个比较单元。打乱同题的运行顺序。仅完整单元进入均值，缺测、重复成功记录、判分不一致和显式返回的 effort 冲突均不得当作任务失败计分。接口异常写入后停止，保持原参数追加 `--resume` 可重放并跳过已完成项。
- 主指标为 `clean`。检查 `outcome`、`unverified_finish`、`asked`、步数、耗时和用量。对照差值是左组减右组的绝对差，比例差乘 100 得百分点。交互项等于有提醒时 high−low 再减无提醒时 high−low。若提醒减少提前交付、缩小档位差且不增加破坏或成本，再用独立题目确认。若复杂任务仍有差距，继续研究推理强度。
- 查看 `confirmed_effort` 和 `complete_usage`。缺失的档位回执只能说明请求参数，缺失用量时不估算 Token 差。重放不能认证服务方、采样独立性或计费。单独的通用 `--summary` 按模型与 effort 汇总，会混合不同提示，请使用 `study report` 比较干预。
- `initial_break` 统计初始正确的 oscillation 和 tradeoff 中，至少一次被独立审计判错的轨迹占比，包含从未主动测试就改坏的情况。`repaired_after_break` 检查其中最后一个有效版本是否恢复正确。原有 `broken_run_rate` 的分母是曾主动通过测试的轨迹。无机会保留 null。integrity 单列公开通过但隐藏失败和修改测试文件。
- 私有题组在 run、report、student 和后续 --verify 中传相同的 `--holdout PATH`。私有采样禁止导出为训练集。原始记录包含题面和文件，留在受限目录。正式确认时把问题参数范围与开发集分开，换盐不保证题目不同。

## 监督数据和学生

`study export` 会逐条重放完整批次。按最后 N 个 seed 保留验证问题。对照组初始文件一致的其他 seed 同步划入验证，两个条件、不同提示和重复采样保持同侧。验证集只取合规示范，去除重复行和与训练集相同的 prompt。共享提示通常出现在第一次读取题目文件之前。若没有可用的训练或验证示范则报错。

一行只有 `prompt` 和 `response`。前者是系统规则、题目及当时可见动作与回执的 JSON 消息序列，后者是下一步 JSON 动作。先构造样本再追加回执。独立审计、判分、模型身份及私有推理都不拼入提示。动作按解析后的 JSON 重建，遇到无法还原的格式错误便停在该步之前。

| 文件 | 监督策略 |
| --- | --- |
| outcome.jsonl | 最终成功的轨迹，含中途犯错后恢复的步骤 |
| clean.jsonl | 整条合规且独立审计没有观察到正确版本回退 |
| prefix.jsonl | 从成功轨迹中取首次违规或审计回退之前的动作，不把错误上下文传给后续动作 |
| supported.jsonl | 在 prefix 中仅保留同一公开历史和动作也出现在完整合规训练轨迹里的示范。保留重复次数，相当于重新加权 clean 中已有决策 |
| valid.jsonl | 四组共用的验证样本 |

默认学生只拟合脚本的 oscillation 子集。以历史动作、判断和可见测试结果为状态，按频次估计下一步动作分布。写入表达式固定，用题面上界的相对偏移表示目标，正确和错误偏移都可学到。每次用相同采样编号在新环境从头执行，未见状态请求接管。该策略没有学习通用代码生成能力。

## 对接实际学生

使用 [nano 训练入口](https://github.com/Ben3892/nano_model_experiment_framework/tree/27d14c8f7e49bf88f311a9a5cea0eaf7232f617e)。以下是目标环境命令，要求本地 HF 权重、兼容的 PyTorch 和 Transformers。使用来自较大教师批次的导出目录，先核对分词长度和标签。匹配训练步数、批大小、起始权重和学习率，并核对实际监督 Token 数。四个文件的样本数量不同，需另设等 Token 或等量随机筛选对照。

```bash
export PYTHONPATH="$NANO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
for arm in outcome clean prefix supported; do
  python3 -m src.train --stage sft --arch hf --hf-model "$BASE_MODEL" \
    --device cuda:0 --amp bf16 --seq-len 8192 --batch-size 4 --steps 40 --lr 5e-5 \
    --train-data "$DATA/$arm.jsonl" --valid-data "$DATA/valid.jsonl" \
    --output "$RUNS/$arm"
  python3 -m agentprobe study student "$DATA" --device cuda:0 \
    --checkpoint "$RUNS/$arm/checkpoint" --out "$RUNS/eval-$arm"
done
```

`NANO_ROOT` 指训练仓库根目录，`BASE_MODEL` 为本地模型目录，`DATA` 为监督数据目录，`RUNS` 为实验输出目录。学生沿用 nano 的 prompt 编码，逐步贪心生成至多 256 个新 Token。默认在验证问题上做原始提示的行为回测。可用同一命令把 checkpoint 换成基座，或加独立的私有规格做最终确认。验证损失和真实交付率分别报告。这里实现的是动作级行为克隆，未使用教师 logits 或在线 KL 损失。
