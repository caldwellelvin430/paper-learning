<!-- 自动生成：仅修改 literature_catalog.yaml，再运行 scripts/generate_literature_navigation.py。 -->

# D｜地学知识、感知与代码评测

共 6 篇。区分静态知识、感知和代码生成能力与动态Agent工作流能力。分类依据为 v1.0；兼有多项贡献的论文以研究用途确定唯一主类别，次要作用写入标签。

| 论文 | 年份 | 分类理由与研究价值 | 重点阅读 | P / R |
|---|---|---|---|---|
| [Evaluation of Code LLMs on Geospatial Code Generation](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Evaluation%20of%20Code%20LLMs%20on%20Geospatial%20Code%20Generation.md) | 2024 | 评价独立地学函数生成与测试用例，属于D静态代码评测；执行验证方法与审计直接相关故提升阅读优先级。<br>对照相似度评分与多测试场景功能正确性，借鉴边界测例和部分通过规则。 | §3任务复杂度/库覆盖；§4.1预导入依赖、输出裁剪与三指标分母；§5边界案例不足。 | P1 / RU |
| [GeoCode-GPT](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoCode-GPT.md) | 2025 | 同时发布GeoCode-PT/SFT训练语料、GeoCode-Eval和微调模型；本研究按独立代码能力评测归D，不将三语料当三个Benchmark。<br>提取代码认知/摘要/生成rubric，区分训练改进、专家/LLM评分与实际GIS执行。 | §3.3 GeoCode-Eval；§5六认知维度和主观任务rubric；训练集与评价集关系；§6局限。 | P2 / RU |
| [EarthSE](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/EarthSE.md) | 2026 | 主要是地学知识问答和论文支持的多轮科学探索，不要求GIS工具环境执行，按D而非Agent字样归类。<br>比较知识正确率、Judge偏好、语义相似与探索性多样性这些不同构念。 | §3三层数据构建；§3.4/§4.1 SES归一/排序、WR与SS；附录专家验证。 | P2 / RU |
| [GEOBench-VLM](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GEOBench-VLM.md) | 2025 | 静态图像指令评测场景/计数/检测/分割/时序，不是多轮工具执行Benchmark。<br>为地学Agent感知层拆分能力，并避免把MCQ计数准确率当连续数值误差。 | §3数据与GT；§4.2/§5 task-specific metrics；检测阈值和计数选项化；结论泛化边界。 | P2 / RU |
| [GeoMMBench_GeoMMAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoMMBench_GeoMMAgent.md) | 2026 | GeoMMAgent虽是工具系统，主Benchmark仍以1053专家级多模态选项问答为统一评分对象，保留D。<br>研究视觉grounding、地学专业知识与答案格式提取的关系，防止Agent名称引起分类误计。 | §3专家题构建；§4多Agent作为基线；§5.1正则与micro-accuracy；§5.2视觉语言错位。 | P2 / RU |
| [MSEarth](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/MSEarth.md) | 2026 | 基于科学论文图表的caption/MCQ/open QA与训练语料，主要测地学科学感知/推理而非动态执行。<br>提取科学图像证据、开放文本与词法/语义/Judge评分之间的分工。 | §3图文上下文与专家验证；§4.2指标；附录J细则和A学科覆盖限制。 | P2 / RU |

[论文阅读中心](../../%E8%AE%BA%E6%96%87%E7%BF%BB%E8%AF%91/README.md#d) · [返回科研导航](../README.md)
