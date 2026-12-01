# 视萃分析计划

从 `prepare` 的索引读取原文并按条提取。分析计划是 UTF-8 JSON。

| 字段 | 必须提供的内容 |
| --- | --- |
| title | 报告名称 |
| skill_name | 输出 Skill 的名称，最长 64 字符，仅小写英文、数字和单连字符 |
| outline | 至少一条，每条含 heading 和 evidence |
| methods | 每条含 name、kind、condition、steps、check、limits 和 evidence |
| limitations | 字符串数组，列出未纳入的材料、时间精度和证据缺口 |

`evidence` 是由 `cue_id` 和 `quote` 构成的数组。用同一片段中的连续原文。时间由程序读取索引，不填在计划中。展开 `steps` 时可按「1. … 2. …」写为一段文字。

`kind` 可用「作者做法」「跨素材综合」「应用建议」。跨素材综合至少有两个不同来源。材料中的举例与假设始终注明，作者表达与 Agent 新建议分别描述。仅具有观点、缺少足够操作依据时，可以令 `methods` 为空并填写资料缺口。
