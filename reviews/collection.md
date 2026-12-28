# 每日社区评论采集

[工作流](../.github/workflows/community-reviews.yml) · [手动运行与日志](https://github.com/Ben3892/AgentProbe/actions/workflows/community-reviews.yml) · [候选池](https://github.com/Ben3892/AgentProbe/tree/review-inbox) · [滚动周报](https://github.com/Ben3892/AgentProbe/blob/review-inbox/weekly.md)

北京时间每天 06:17（UTC 22:17）计划运行。修改主分支的采集工作流、reviews 下的 Python 或 JSON 文件也会触发。手动运行请选择 main。GitHub 调度可能延迟。

## 采了哪些内容

[watchlist.json](watchlist.json) 与 [catalog.json](catalog.json) 的版本 ID 一一对应。每个版本的第一个别名用来搜索，所有别名用于正文和标题识别。新增版本需同步两处并补测相近版本。

| 来源 | 检索范围 | 处理 |
|---|---|---|
| GitHub Issues | 指定公开仓库，每个版本取最近更新的 8 个问题，每个问题取末两页回复，每页最多 100 条 | 只作工程线索 |
| GitHub Discussions | 指定仓库各取最近更新的 10 个讨论，每帖最后 16 条评论和各自最后 8 条回复 | 只作工程线索 |
| Hacker News | [Algolia](https://hn.algolia.com/api) 按版本查故事和评论，每次最多 80 条，展开至多 12 个标题明确的讨论串 | 逐条链接到原帖 |
| V2EX | 可选。配置仓库 Actions secret `V2EX_TOKEN` 后读取指定节点首屏和相关主题前两页回复 | 使用 [个人令牌](https://www.v2ex.com/help/personal-access-token)，不配置则跳过 |

GitHub 自动提供本仓库的令牌。采集任务只读，单独的发布任务将四个数据文件快进推送到 review-inbox，主分支的评论、评分和网页不会自动发生变化。首次运行回看 30 个 UTC 自然日，后续每个来源回到上次成功日期前两天。按原帖创建日期过滤，可能漏掉较早的编辑、未写版本号的楼层和搜索未返回的原帖。这些计数无法代表全站用户。

[LINUX DO 条款](https://linux.do/tos) 和 [Reddit 访问政策](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) 相关来源暂保留人工核验入口。没有自动登录、付费模型调用或向 AI 服务转发原文。

## 阅读候选池

- 优先审核表按每组最近一条的任务和正负倾向筛选，最多展示 50 组。每次通过 [Hacker News 官方 API](https://github.com/HackerNews/API) 对其中最新的最多 50 条 HN 原帖核对编号、作者、UTC 日期和清洗后的正文，连续三次请求异常即暂缓复查。正文差异可能来自编辑或格式变化。复查一致只说明索引和原始数据吻合，仍要阅读上下文，其他候选也应抽查。
- 阅读 README 中各来源的状态和上限次数。部分失败时保存结果并保留失败源的旧进度。全部失败时工作流报错，旧分支不动，诊断文件随运行保留 14 天。零命中也会生成报告。
- 按原帖链接更新，合并相同来源、版本和清洗后正文的重复项。同一平台、账号、版本组合及类别的追评放在一组。已收录账号对同一版本的追评不再作为新票。跨平台账号没有合并。
- 只保留公开链接、日期、账号和内容的散列、版本与规则标签等元数据。快照保留最近 90 天，Git 历史仍可访问旧快照。链接可以定位作者，散列不保证匿名。
- 第一人称、倾向、任务与行为标签都是启发式判断。服务故障、版本不明、多模型比较和 GitHub 反馈会分开显示。周报按原帖日期滚动更新，正式好评率仍按单版本至少 30 条明确正负评价计算。
- `probes.json` 给出反复修改、漏做、未验证等行为的原帖线索。复核后再设计成对任务，例如用 oscillation 检查代理在错误反馈下是否推翻正确修改。任何线索都不等于已复现。

## 人工审核

打开候选原帖，核对作者、具体版本、任务、使用渠道、倾向和后续更正。区分亲测、转述、反讽和平台故障。只转述必要信息，不复制整段正文。以下命令在 main 的仓库根目录执行。

```bash
git fetch origin review-inbox
mkdir -p build
git show FETCH_HEAD:state.json > build/review-inbox.json
python3 -m reviews.triage build/review-inbox.json "$ID" \
  --author "$AUTHOR" --task "$TASK" --verdict mixed --summary "$SUMMARY"
python3 build.py
python3 -m unittest
git diff
```

将环境变量替换成候选编号、原作者、任务和中文转述。根据原帖选择 positive、negative、mixed 或 unverified。后两种不计票。审核工具只接收明确提到单一版本的 Hacker News 和 V2EX 第一人称候选，核验作者和重复记录。其他来源按[人工更新流程](README.md#更新方法)处理。已知作者的新反馈如需保留，合并到该版本原记录。

跳过无效链接可执行 `python3 -m reviews.triage build/review-inbox.json "$ID" --ignore`。以上操作只改本地文件，审查差异后再提交。下次运行会读取已提交的决定。

## 本地排查

```bash
python3 -m unittest tests.test_collection tests.test_reviews
python3 -m reviews.collect --out build/inbox
python3 -m reviews.collect --previous build/inbox/state.json --out build/next
```

测试使用离线样例。后两条命令实际访问公开 API。未设置 `GH_TOKEN` 时跳过 Discussions，Issues 采用匿名限速。不要提交令牌。需要停用时在 Actions 的 Community reviews 页面选择 Disable workflow。
