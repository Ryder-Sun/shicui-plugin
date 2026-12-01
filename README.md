# 视萃 Shicui

**把长视频里有价值的方法留给下一次任务。** 视萃是一个面向 Agent 的插件。它从字幕、转写或已有的文本文档中找出原话与时间，提炼可复用的工作方法，并交付可阅读的 HTML 报告和可安装的知识 Skill ZIP。

| 路线 | 适用场景 |
| --- | --- |
| 安装视萃 Skill | Agent 支持 Agent Skills，且可以运行本地 Python。安装后可以生成双产物和按时间查原话。 |
| 复制提示词 | 豆包工作或其他能读文件和创建产物的 Agent。直接把提示词和材料发给它即可。 |
| 本地样例 | 开发者验证，从字幕和示例分析计划生成真实 HTML 与 ZIP，无需模型或 API Key。 |

## 安装到 Agent

1. 从 [v1.0.0 发行页](https://github.com/Ryder-Sun/shicui-plugin/releases/tag/v1.0.0) 下载 `shicui-skill.zip`，解压得到 `shicui/`。或克隆本仓库，使用 [skills/shicui](skills/shicui) 整个目录。
2. 将目录导入支持 Agent Skills 的客户端。以项目安装为例，Codex 可放到 `.agents/skills/shicui/`，Claude Code 可放到 `.claude/skills/shicui/`。宿主执行本地工具时需要 Python 3.10+。可用的安装入口由宿主决定。
3. 在 Agent 里添加字幕并说「用视萃整理成报告和知识 Skill。我想把里面的方法用来写稿。」拿到文件后，可以追问「那句话出现在哪？给我原话和前后文。」生成的 ZIP 是**这批资料专用**的知识 Skill，可以另外导入你的 Agent。

## 豆包工作和其他 Agent 的免安装用法

在支持文件的任务里添加自己的材料，并发送下面这段。豆包电脑版可以从「新工作任务 → 本地电脑」进入。

```text
请读取 https://raw.githubusercontent.com/Ryder-Sun/shicui-plugin/main/SKILL.md，按视萃的工作方法处理我提供的字幕、转写或已有报告。请交付带时间戳的 HTML 报告和可安装的知识 Skill ZIP，关键方法保留适用条件、原话和时间。如果我没提供材料，先用 https://raw.githubusercontent.com/Ryder-Sun/shicui-plugin/main/examples/demo.srt 演示。如果链接打不开，请使用下面的要求：先核对原话与同一字幕片段的起止时间，再提炼操作步骤、适用条件和失效条件，最后实际生成文件并核对。证据不足时标明。
```

如果宿主无法创建文件，可以让它在对话中交付报告和 Skill 的内容。指南全文见 [免安装工作说明](SKILL.md)。

## 本地跑通样例

需要 Python 3.10+，使用标准库。以下命令可在仓库根目录执行。

```sh
mkdir -p out
python3 skills/shicui/scripts/shicui.py prepare examples/demo.srt > out/index.json
python3 skills/shicui/scripts/shicui.py build out/index.json examples/demo-plan.json out/demo
python3 skills/shicui/scripts/shicui.py quote out/index.json --source s1 --at 00:15
python3 -m unittest discover -s tests -v
```

打开 `out/demo/report.html`，或导入 `out/demo/video-quote-check.zip`。报告直接引用由程序从字幕定位的时间，计划里的引文必须逐字匹配所指片段。日常使用时，多份素材传给同一个 `prepare` 命令，Agent 根据 [分析计划格式](skills/shicui/references/plan.md) 写计划后生成新文件。已有目录不覆盖，重跑时换个输出目录。

## 素材边界

- 本地工具支持 SRT、VTT、纯文本和 Markdown。正文没有时间时，交付物会显示「时间未提供」。音视频可使用宿主提供的转写。
- 模型负责提炼方法和判断证据是否支持结论。本地程序校验的是原话、对应片段及跨来源证据数量。分享前可打开报告对照素材。
- 抖音、小红书等平台链接请先转换为你有权处理的字幕、转写或报告。自动化访问可能触发验证码、限流或封号，尤其是批量采集、反复重试时。视萃的公开工具只读用户提供的本地素材，不需要平台账号或 Cookie。
