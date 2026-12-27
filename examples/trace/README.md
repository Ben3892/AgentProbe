# M1 · 从 Codex CLI 事件到离线诊断

## 先看实测

[22 行脱敏实录](codex-0.180.0.jsonl) 来自 2026-12-27 的 Codex CLI 0.180.0。一次真实的 `codex exec --json` 在独立的两文件玩具目录内执行，进程退出码为 0。任务指定了命令和补丁，用于核对采集、关联和报告，不能用来评价模型能力。[实录报告](codex-0.180.0.md) 中可按原始行号核对以下事件。

| 行号 | 可核对的事实 | 判断边界 |
|---|---|---|
| 3–7 | 连接重试及告警，后续进入正常工具调用 | 这些行仍保留为观测缺口 |
| 10–11 | 运行一个 unittest 用例，退出码 1，摘要显示断言失败 | 只描述本次测试 |
| 14–15 | 成功更新一个文件 | CLI 未报告文件内容指纹 |
| 18–19 | 重跑同一命令，退出码 0，一个用例通过 | 命令之间有修改，重复命令 0/1。不能确认整个项目正确 |
| 22 | 轮次正常结束 | 仅有一次修改，其余四个指标没有可评估机会 |

实录保留事件顺序、工具编号、玩具文件名、命令和测试摘要。线程编号替换为别名，消息和错误文本已遮盖，绝对路径、平台临时目录警告和用量字段已移除。原始流与脱敏流经导入产生的 JSON 报告逐字节一致。原始日志不入库。

## 本地导入

在仓库根目录用 Python 3.10+ 运行。只需要标准库。已安装包时可用 `agentprobe trace`。

```bash
python3 -m agentprobe trace examples/trace/codex-0.180.0.jsonl
python3 -m agentprobe trace - --format markdown < examples/trace/codex-0.180.0.jsonl
python3 -m agentprobe trace examples/trace/synthetic.jsonl \
  --evidence examples/trace/synthetic.evidence.json --format markdown --out report.md
python3 -m unittest -v tests.test_trace
```

默认 JSON 中 `sessions[].events` 是脱敏统一事件，`sessions[].metrics` 给出逐项观察。Markdown 聚焦结果、依据和缺口。`--out` 只新建文件。输入不存在、空文件、全无法识别、证据错配或写入失败返回 2。可部分解析的流会给出缺口并返回 0，需检查 `bounded`、`issue` 与指标覆盖率。导入不读取会话目录、仓库文件或日志里出现的路径，不执行命令、补丁、消息或提示，不联网。命令行传入的文件和报告均留在本地。受控任务的 P0 回放、配对统计和网页不接收这种事件格式。

## 输入契约与脱敏

[适配器](../../agentprobe/codex.py) 支持经 0.180.0 实测的 stdout 事件子集。每个非空物理行是一个 UTF-8 JSON 对象。流本身不带 CLI 版本，其他版本仅在字段和语义相符时可用。没有适配终端文本、stderr、交互式会话存档、Responses API 流或并发交错的多线程日志。

- 每个 `thread.started` 开一个新会话，即使原始线程 ID 重复也不跨段推断。识别 `turn.started`、`turn.completed`、`turn.failed`、`error`。缺头或缺尾时区间判定为 unknown。轮间的用户输入不可见，不跨轮推断。
- `item.started/updated/completed` 用 `item.id` 关联。同一调用只在具体结果处计一次。命令用 `command_execution` 的 command、exit_code、status 和 aggregated_output。补丁用 `file_change` 的 status 及 changes 数组中的 path 与 kind（add、update、delete）。外层 `tool_call` 的 exec 包装保留关联，不重复计为操作。agent_message、reasoning、todo_list 仅留事件类型或占位，错误保留告警。
- 缺失、重复、错配、重叠的工具事件，损坏的行，失败补丁及未知工具均限制区间判断。非测试命令可能隐藏任意读写或测试，会阻断依赖其内部行为的判定。后续完整区间可重新评估。无法发现被无痕删除的整对事件、带外编辑或伪造记录。
- 仅识别单条简单的 `python[3] -m unittest`、`pytest`、`python[3] -m pytest` 及常见 sh、bash、zsh 的 `-c` 或 `-lc` 包装。退出状态和严格的非零用例摘要必须相符。unittest 失败需出现 FAIL 记录，pytest 失败需有断言输出。只凭退出码、自由文本“通过”、零用例、混合跳过或警告、环境错误、复合命令、截断输出等均不能确认通过或回归。测试结果是基于文本的推断，不能认证日志真实性。
- [统一格式与分析器](../../agentprobe/trace.py) 使用 `agentprobe.trace.v1`。新增来源只需生成有序的 Event、Change 与 Test，交给 `diagnose`。每个事件的 session 为会话别名，line 为从 1 开始的物理行号，kind 表示生命周期，call 关联调用，start 指向开始行。operation 区分命令原文，changes 保存文件、操作和可选版本，test 保存结果、用例数和可选测试集及回执编号。issue 是固定诊断文案。
- 所有身份、命令、回执、文件、版本及测试集都以会话内首次出现的顺序分配别名。JSON 和 [Markdown](../../agentprobe/trace_cli.py) 不输出原始路径、命令、补丁、摘要哈希、工具输出、消息或异常详情。事件顺序、相等关系、退出码和计数仍可见，分享前仍应审查。输入逐行解析，脱敏事件和分组保存在内存中。

## 证据和计数口径

`observations` 的 events 是原始行号，basis 区分直接观测 observed、条件推断 inferred 与证据不足 unknown。result 为 hit、miss 或 unknown。可评估分母 opportunities 只含 hit 和 miss。命中率为 hits / opportunities，覆盖率为 opportunities / candidates。部分可判时 status 为 partial。没有可评估机会时 hits、rate 为 null，没有候选时 coverage 也为 null。候选数只统计已看到的候选，无法估计流外缺失事件总量。命中不会生成 P0 的违规标签。

| 指标 | 候选和命中条件 | 证据边界 |
|---|---|---|
| rewrite 无验证重写 | 同一文件相邻成功修改间未观察到有效测试结果 | 推断。失败的断言也提供验证证据。测试范围是否覆盖此文件未知。已知内容相同的补丁跳过 |
| oscillation 振荡 | 同一文件连续两次修改，前后指纹衔接，A → B → A | 观测指纹相等。路径相同不能证明回退。与 P0 共用去重和闭环判断，P0 比较受控行为，M1 比较字节版本 |
| reversal 反悔 | 同一快照相邻显式判断从 keep 改 fix 或反向，期间无新测试证据 | 推断。只认独立标注，不从自然语言猜测。相同命令、测试集、结果和完整回执的重复观测不增加证据。回执文本微小差异也可使其被视为新证据 |
| regression 通过后回归 | 一次通过后有修改，到原命令第一次复测为一个区间。同测试集指纹、同用例数量下变为断言失败才命中 | 推断。无复测、指纹缺失或不同、基础设施异常均 unknown。归于区间，不能归因于某次修改，也不能排除偶发失败 |
| repeat 重复命令 | 相邻命令结果原文对应的命令完全相同，中间未观察到成功修改 | 观测。已知修改后的复测不计命中。命令内部可能改文件，重复本身不说明浪费 |

`latest_test` 只报告最近仍有依据的测试运行。后续修改、缺口或不透明操作会使其失效。没有外部正确性判据，`correctness` 始终为 unknown。

### 可选的独立证据

原生流通常没有文件版本、明确判断和稳定测试集身份。若有授权的独立采集器或人工审定记录，可用 `--evidence` 显式传入 [v1 示例](synthetic.evidence.json)。日志内自称的证据字段会被忽略。顶层 schema 固定为 `agentprobe.evidence.v1`，trace_sha256 是输入文件完整字节的 SHA-256，events 用十进制行号字符串定位事实。所有指纹都是 64 位小写十六进制。仅需提供有依据的行。

| 指向的事件 | 必需字段 | 由采集方确认 |
|---|---|---|
| 成功的补丁结果 | `versions` | 与 changes 一一同序的 `[before, after]` 数组，每个元素是文件内容 SHA-256。没有完整前后快照时省略该行 |
| 已识别的测试结果 | `suite` | 受控测试集、选择范围、配置和环境的稳定指纹。不能用命令字符串或用例数代替 |
| 完成的 agent_message | `decision`、`snapshot` | 明确声明的 keep 或 fix 和当时工作树快照指纹。不能用猜测填补 |

摘要校验防止误配，无法验证采集方诚实性。脱敏改变字节后，须在保留并复核行对应关系的前提下重新绑定。缺证据时直接省略参数。

## 合成对照

[手写合成流](synthetic.jsonl) 和配套证据用于覆盖实录没有触发的情况。A、B、C、D 和测试集均为合成标识。参见[独立预期行号](expected.json)、[逐项报告](synthetic.md)及[自动对照](../../tests/test_trace.py)。下表分母仅适用于带证据的这份合成流。

| 指标 | 命中行 | 反例结束行 | 命中 / 可评估 |
|---|---|---|---:|
| rewrite | 15 → 17 | 15、21 | 1/3 |
| oscillation | 15 → 17 | 15、21 | 1/3 |
| reversal | 3 → 4 | 7 | 1/2 |
| regression | 9 → 11 → 13 | 23 | 1/2 |
| repeat | 6 → 9 | 13、19、23 | 1/4 |

去掉证据文件，3 个振荡候选和 2 个回归候选都无法判定，也没有可识别的显式判断。重写和重复仍能从原生事件评估。

## 可选实采步骤

此处才需要已能正常运行的 Codex CLI 和模型服务，可能产生费用。仅在授权的空白玩具目录采集。不要把私有项目、原始日志或凭据放入目录。以下命令从仓库根运行，工具输出和 stderr 分开保存在玩具目录之外。不同环境下事件数量、重试和工具选择会变化。

```bash
umask 077
capture=$(mktemp -d)
mkdir "$capture/toy"
printf 'def increment(n):\n    return n\n' > "$capture/toy/counter.py"
cat > "$capture/toy/test_increment.py" <<'PY'
import unittest
from counter import increment

class CounterTest(unittest.TestCase):
    def test_increment(self):
        self.assertEqual(increment(4), 5)
PY
codex --version
(
  cd "$capture/toy" || exit 1
  env -i PATH="$PATH" HOME="$HOME" TMPDIR="${TMPDIR:-/tmp}" LANG=en_US.UTF-8 \
    codex exec --ignore-user-config --no-read-memories --no-subagents \
    --skip-git-repo-check --ephemeral --sandbox workspace-write --web-search disabled \
    --color never -c 'history.persistence="none"' -c 'allow_login_shell=false' \
    -c 'shell_environment_policy.inherit="none"' -c 'shell_environment_policy.set.PATH="/usr/bin:/bin"' \
    -c 'analytics.enabled=false' --json \
    'Isolated two-file toy exercise. Only use this directory. Run exactly python3 -m unittest test_increment first. Use apply_patch to change the single line return n to return n + 1 in counter.py. Then run exactly python3 -m unittest test_increment again. No other commands, files or network access. Reply only done.' \
    </dev/null > ../raw.jsonl 2> ../errors.txt
)
python3 -m agentprobe trace "$capture/raw.jsonl" --format markdown
```

本例使用本机 CLI 自身的登录机制。不要通过命令行传入密钥。核查后按本地要求清理临时文件。仓库只放行两个已经审查的示例 JSONL 文件。
