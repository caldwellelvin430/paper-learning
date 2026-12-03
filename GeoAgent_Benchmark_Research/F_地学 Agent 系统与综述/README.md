<!-- 自动生成：仅修改 literature_catalog.yaml，再运行 scripts/generate_literature_navigation.py。 -->

# F｜地学 Agent 系统与综述

共 5 篇。整理系统架构、应用需求、研究背景及地学工具使用场景。分类依据为 v1.0；兼有多项贡献的论文以研究用途确定唯一主类别，次要作用写入标签。

| 论文 | 年份 | 分类理由与研究价值 | 重点阅读 | P / R |
|---|---|---|---|---|
| [GIS-Copilot](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GIS-Copilot.md) | 2025 | 主要将LLM与QGIS/GeoPandas和工具文档集成，110任务作为系统实验，保留F而不把系统名当Benchmark。<br>了解真实QGIS工具参数/文档、重试和任务复杂度需求，辅助设计专家成功判据。 | §3–4架构/工具文档；§5评测分层与三次机会；§6参数单位/字段类型与经验库。 | P2 / N/A |
| [MapAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/MapAgent.md) | 2026 | 贡献是规划—执行分层和地图API子Agent，主要在已有MapEval/MapQA上比较，非新增独立Bench。<br>补充地图服务、实时API和多跳问答的工作流需求，区分系统泛化和Benchmark覆盖。 | §3层次工具模块；§4.1四现有数据集；§4评测；§5/局限动态API与地图服务依赖。 | P2 / N/A |
| [AgenticAI_Survey](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/AgenticAI_Survey.md) | 2026 | 整理遥感单Agent/多Agent架构、工具/记忆/规划与评测路线，是综述背景，不建立新的评分真值。<br>支撑研究背景和Agent能力需求清单；将综述列举的问题作为线索而非已审计证据。 | 架构/系统工具记忆章节；§6评价/benchmark；§7碎片化评测、grounding和安全挑战。 | P2 / N/A |
| [Autonomous GIS](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Autonomous%20GIS.md) | 2023 | 以自主GIS五项愿景和LLM-Geo原型/案例为主，未形成独立大规模Benchmark，作为历史与需求背景。<br>定义自生成、自组织、自验证、自执行、自增长需求，避免将系统愿景当已测量能力。 | §2愿景与§3 solution graph；§4三个案例；§6为何需要debug、数据语义验证和记忆。 | P3 / N/A |
| [GeoAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoAgent.md) | 2024 | 主要提出地址标准化工具增强系统；按初始F保留，其地址数据/下游评测不是本研究核心动态GIS基准。<br>作为地理编码、方向偏移与中文地址语义需求例证，防止与GeoAgentBench混淆。 | §3空间工具与知识库；§4.1数据和§4.2不同下游指标；Limitations中文地域与级联误差。 | P3 / N/A |

[论文阅读中心](../../%E8%AE%BA%E6%96%87%E7%BF%BB%E8%AF%91/README.md#f) · [返回科研导航](../README.md)
