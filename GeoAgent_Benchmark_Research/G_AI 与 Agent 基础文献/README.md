<!-- 自动生成：仅修改 literature_catalog.yaml，再运行 scripts/generate_literature_navigation.py。 -->

# G｜AI 与 Agent 基础文献

共 6 篇。理解基础模型、推理行动循环、规划、记忆与感知工具。分类依据为 v1.0；兼有多项贡献的论文以研究用途确定唯一主类别，次要作用写入标签。

| 论文 | 年份 | 分类理由与研究价值 | 重点阅读 | P / R |
|---|---|---|---|---|
| [ReAct](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ReAct.md) | 2023 | 贡献是交替thought/action/observation的Agent范式，不是新的地学或审计基准。<br>理解现有GeoAgent常用执行循环与反馈来源，为后续固定轨迹表示提供背景。 | §2形式化thought/action；§3 QA与§4决策环境的不同测量；局限中的重复行动与有限prompt。 | P3 / N/A |
| [Plan-and-Solve](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Plan-and-Solve.md) | 2023 | 将先计划再求解用于零样本推理，主要是prompt方法，在既有数学/常识/符号数据上实验。<br>理解规划策略与missing-step错误，避免把提示方法的答案提高当工作流执行正确证据。 | §2 PS/PS+指令；§3–4数据与accuracy；§5错误分析；§7语义误解和prompt敏感。 | P3 / N/A |
| [Voyager](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Voyager.md) | 2023 | 自动课程、技能代码库和反馈迭代是具身Agent基础架构，研究领域与当前地学审计较间接。<br>借鉴可执行技能、失败反馈与自验证边界；不以物品探索指标替代地学任务完成。 | §2课程/技能库/迭代；§3探索与transfer；§4自验证误判/幻觉和成本限制。 | P3 / N/A |
| [Generative Agents](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Generative%20Agents.md) | 2023 | 记忆、反思与规划架构服务人类行为模拟，主要输出可信行为，不是工具正确性基准。<br>借鉴记忆/长期行为机制及控制实验固定历史的设计，明确believability不等于事实或地学正确。 | §4记忆检索/反思/计划；§6冻结同一历史的消融与人标排序；§8.2短时与成本。 | P3 / N/A |
| [Segment Anything](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Segment%20Anything.md) | 2023 | 提出promptable segmentation任务、SAM与SA-1B数据，作为地学Agent常用感知工具基础，不当作动态Agent Benchmark。<br>理解掩膜歧义、IoU与人类质量判定的边界，区分感知工具误差与上游Agent误差。 | §2–4任务/模型/数据引擎；§6.1单点可多解与人标；Limitations细结构/边界/域适用性。 | P3 / N/A |
| [Attention Is All You Need](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Attention%20Is%20All%20You%20Need.md) | 2017 | 提出attention-only序列建模架构，属于LLM基础技术，不提供地学Agent审计对象。<br>查询注意力、并行性和上下文表示背景；BLEU是翻译度量，不能作为地学结果正确性依据。 | §3 attention/positional encoding；§4复杂度；§6 BLEU与消融；结论可推广范围。 | P3 / N/A |

[论文阅读中心](../../%E8%AE%BA%E6%96%87%E7%BF%BB%E8%AF%91/README.md#g) · [返回科研导航](../README.md)
