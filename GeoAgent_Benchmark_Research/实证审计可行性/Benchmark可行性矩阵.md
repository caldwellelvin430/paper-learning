<!-- 自动生成：仅修改 literature_catalog.yaml，再运行 scripts/generate_literature_navigation.py。 -->

# Benchmark 实证审计可行性矩阵

核验日期：2026-12-03。包括全部 89 篇，N/A 明确表示当前非独立审计对象。作者的公开声明、链接可访问、文件已下载及实际运行分别记录。论文/PDF在本地不计实验资产下载。

| 等级 | 数量 | 判定条件 |
|---|---|---|
| R0 | 0 | 任务、GT、评价器和必要环境可得且已验证小规模真实评分/重放与独立证据 |
| R1 | 3 | 主要材料可获取，环境/依赖/轨迹或独立核验条件待补齐/实测 |
| R2 | 1 | 部分核心材料不可获取，目前仅文献或有限实验 |
| RU | 35 | 未核查或完整可用链不足以判断 |
| N/A | 50 | 非本研究当前独立实证审计对象 |

## 逐篇判定

| 论文 | 类别 / 阅读优先级 | 可行性 | 实际依据与未完成事项 | 开源状态 |
|---|---|---|---|---|
| [GeoAgentBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoAgentBench.md) | A / P0 | RU | Task02确认评价目录存在；本次benchmark.csv实际仅返回Git LFS指针（目标193385字节），尚未核实真实GT/数据payload和必要环境。 | 代码目录可见；benchmark CSV为LFS指针，不能按已取得CSV内容记账；未运行。 |
| [GISAgentBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GISAgentBench.md) | A / P0 | RU | 原文承诺公开；Task02精确搜索未定位明确官方任务/GT/scorer入口，搜索无结果不等于材料不存在。 | 部分声明/目录在Task02核查；原文承诺公开；Task02精确搜索未定位明确官方任务/GT/scorer入口，搜索无结果不等于材料不存在。未下载完整实验资产，未运行。 |
| [GeoNatureAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoNatureAgent.md) | A / P0 | R1 | 实际取回93条v5案例JSON（含ground_truth等）与scoring.py；服务/API、运行环境和独立人工判据尚未测试。 | 代码与v5任务/GT实际可访问且已保存工作缓存；当前v7不混入本次v5/v6；未配置服务、未运行。 |
| [GeoContra](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoContra.md) | A / P0 | RU | 论文给GeoContra-Real-Benchmark仓库名，未定位完整官方URL，不能断言资源不可得或已复现。 | 部分声明/目录在Task02核查；论文给GeoContra-Real-Benchmark仓库名，未定位完整官方URL，不能断言资源不可得或已复现。未下载完整实验资产，未运行。 |
| [GeoBenchX](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoBenchX.md) | A / P0 | R1 | 官方tasks_and_reference_solutions.json与evaluation.py已取回；数据环境、模型API和独立标签仍需补齐。 | 任务/参考方案与评分源码实际可访问并缓存；未安装LangGraph/地学环境或运行Judge。 |
| [GeoAnalystBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoAnalystBench.md) | A / P0 | RU | 官方dataset CSV与codes目录可访问，但完整评分器、人工VR规则和执行条件链未核实。 | 部分声明/目录在Task02核查；官方dataset CSV与codes目录可访问，但完整评分器、人工VR规则和执行条件链未核实。未下载完整实验资产，未运行。 |
| [ThinkGeo](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ThinkGeo.md) | A / P0 | RU | 官方代码/OpenCompass目录与HF链接已确认；实际任务资产、scorer配置和SAR资源尚未逐项核查。 | 部分声明/目录在Task02核查；官方代码/OpenCompass目录与HF链接已确认；实际任务资产、scorer配置和SAR资源尚未逐项核查。未下载完整实验资产，未运行。 |
| [HTAM_EarthAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/HTAM_EarthAgent.md) | A / P0 | R1 | 独立GeoPlan-bench测试目录、含ground_truth_tool_flow的样例JSON与correctness.py已取回；依赖、Judge和完整重放尚未测试。 | GeoPlan-bench任务/GT和metrics源码可访问；EarthAgent母仓库仅说明并推迟系统代码，二者不混同。 |
| [GeoLLM-Engine](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoLLM-Engine.md) | A / P0 | R2 | 实际检查作者项目仓库/HTML，当前code和dataset标记coming soon，尚未取得核心GT和scorer，可先文献分析。 | 作者项目页可访问，代码/数据并非项目网页资产；GT/评价器未取得，未运行。 |
| [Benchmarking the Benchmarks](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Benchmarking%20the%20Benchmarks.md) | B / P0 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | Task01已下载并核查官方Tool-Veritas/Harness Lab关键源码；未安装运行。此方法论文不作为本研究地学实证对象，故N/A不等于资源不可用。 |
| [Measuring What Matters](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Measuring%20What%20Matters.md) | B / P0 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Oracle Failures](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Oracle%20Failures.md) | B / P0 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [AgentSuite](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/AgentSuite.md) | B / P0 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Beyond the Final Answer](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Beyond%20the%20Final%20Answer.md) | B / P0 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [ABC](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ABC.md) | B / P0 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [AgentJudgeBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/AgentJudgeBench.md) | B / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [BetterBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/BetterBench.md) | B / P1 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Fantastic Bugs](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Fantastic%20Bugs.md) | B / P1 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [T01_Nickerson_Taxonomy_Development](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T01_Nickerson_Taxonomy_Development.md) | B / P0 | N/A | 方法论参考文献，未纳入独立实证审计对象。 | 随包出版版标注保留所有权利，PDF、英文提取稿、图表和中文节译仅本地归档。 |
| [T05_Taxonomy_Quality_Attributes](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T05_Taxonomy_Quality_Attributes.md) | B / P0 | N/A | 方法论参考文献，未纳入独立实证审计对象。 | 原版采用 CC BY-NC。转载用于非商业研究并保留署名，英文稿为逐页提取，图表为原页裁切，中文稿为节译。 |
| [T08_IS_Artifact_Evaluation_Taxonomy](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T08_IS_Artifact_Evaluation_Taxonomy.md) | B / P0 | N/A | 方法论参考文献，未纳入独立实证审计对象。 | 随包版本标注 Taylor & Francis 版权，未确认可公开转载，PDF、英文提取稿、图表和中文节译仅本地归档。 |
| [Agent-as-a-Judge](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Agent-as-a-Judge.md) | B / P0 | N/A | 当前作为审计方法/创新性对照，不列独立地学实证审计对象；N/A不代表无代码或Benchmark | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [AgentProcessBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/AgentProcessBench.md) | B / P0 | RU | 文献显示有可审计任务或固定输出/GT，但任务、GT、scorer及必要环境的完整可用链未核查，保留RU；有本地论文不等于实验资产可用 | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [RuVerBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/RuVerBench.md) | B / P0 | RU | 文献显示有可审计任务或固定输出/GT，但任务、GT、scorer及必要环境的完整可用链未核查，保留RU；有本地论文不等于实验资产可用 | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [Protocol_Validity_HackDetect](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Protocol_Validity_HackDetect.md) | B / P0 | N/A | 当前作为审计方法/创新性对照，不列独立地学实证审计对象；N/A不代表无代码或Benchmark | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [SCIRIGOR](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/SCIRIGOR.md) | B / P0 | RU | 文献显示有可审计任务或固定输出/GT，但任务、GT、scorer及必要环境的完整可用链未核查，保留RU；有本地论文不等于实验资产可用 | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [Double_Measurement_Confound](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Double_Measurement_Confound.md) | B / P0 | N/A | 当前作为审计方法/创新性对照，不列独立地学实证审计对象；N/A不代表无代码或Benchmark | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [Gale Framework Method](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Gale%20Framework%20Method.md) | B / P1 | N/A | 通用定性分析方法，未提出独立可运行的 Agent Benchmark。 | 原论文 CC BY 2.0；补充文件为方法演示。 |
| [Building a Conceptual Framework](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Building%20a%20Conceptual%20Framework.md) | B / P1 | N/A | 通用定性分析方法，未提出独立可运行的 Agent Benchmark。 | 出版社原 PDF 标明 CC BY 2.0。 |
| [Intercoder Reliability in Qualitative Research](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Intercoder%20Reliability%20in%20Qualitative%20Research.md) | B / P1 | N/A | 通用定性分析方法，未提出独立可运行的 Agent Benchmark。 | 原文标明 CC BY-NC 4.0；本归档用于非商业学术阅读。 |
| [Best Practices for Developing and Validating Scales](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Best%20Practices%20for%20Developing%20and%20Validating%20Scales.md) | B / P1 | N/A | 通用定性分析方法，未提出独立可运行的 Agent Benchmark。 | 出版方标明 CC BY 开放许可。 |
| [FEDS](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/FEDS.md) | B / P1 | N/A | 通用定性分析方法，未提出独立可运行的 Agent Benchmark。 | 出版方标示 CC BY 3.0 通用许可。 |
| [An Update for Taxonomy Designers](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/An%20Update%20for%20Taxonomy%20Designers.md) | B / P1 | N/A | 通用定性分析方法，未提出独立可运行的 Agent Benchmark。 | 原刊 CC BY 4.0。 |
| [T12_MacKenzie_Construct_Measurement](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T12_MacKenzie_Construct_Measurement.md) | B / P0 | N/A | 方法论参考文献，未纳入独立实证审计对象。 | 未核实随包版本的公开转载许可。PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T14_Lambert_Construct_Validation](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T14_Lambert_Construct_Validation.md) | B / P0 | N/A | 方法论参考文献，未纳入独立实证审计对象。 | 随包出版版标注作者版权，SAGE 卷期页列为受限访问，未核实公开转载许可。PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T16_Tricco_PRISMA_ScR](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T16_Tricco_PRISMA_ScR.md) | B / P0 | N/A | 方法论参考文献，未纳入独立实证审计对象。 | 随包版本标注 American College of Physicians 版权，未核实公开转载许可。PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T17_LLM_Agent_Evaluation_Survey](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T17_LLM_Agent_Evaluation_Survey.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | 出版版第 1 页注明 CC BY 4.0。 |
| [T18_Evaluation_of_LLM_Agents](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T18_Evaluation_of_LLM_Agents.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | ACL Anthology 许可政策将此 ACL 会议论文纳入 CC BY 4.0。 |
| [T19_Evolutionary_Perspectives](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T19_Evolutionary_Perspectives.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | 随包出版版许可段落注明 CC BY 4.0。 |
| [T20_Defining_AI_Agents](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T20_Defining_AI_Agents.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | arXiv v1 采用授予 arXiv 的非独占分发许可。随包 PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T21_HELM](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T21_HELM.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | TMLR 作者指南将期刊发表版本纳入 CC BY 4.0。 |
| [T22_Agent_Evaluation_Meta_taxonomy](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T22_Agent_Evaluation_Meta_taxonomy.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | CC BY-NC-ND 4.0 允许非商业分享原始 PDF。本目录的随包 PDF 未经修改。中文节译、英文提取稿及裁图仅本地归档。 |
| [T23_Agent_Safety_Benchmark_Taxonomy](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T23_Agent_Safety_Benchmark_Taxonomy.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | arXiv v1 采用授予 arXiv 的非独占分发许可。随包 PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T24_Benchmarks_to_Deployment](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T24_Benchmarks_to_Deployment.md) | B / P0 | N/A | 专题方法参考，未纳入独立实证审计对象。 | 随包出版版及 Springer 许可段落注明 CC BY 4.0。 |
| [T26_DiBiase_Geospatial_Technology_Competency_Model](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T26_DiBiase_Geospatial_Technology_Competency_Model.md) | B / P0 | N/A | 作为 GIS 能力方法参考，未纳入独立地学 Agent 实证审计对象。 | 未核实论文公开转载许可。正确的 DiBiase 等原始 PDF 已从宾州州立大学课程页另行归档。随包 Gaudet 与 Annulis 的文章为错配件，单独保留在本地。 |
| [T27_Lee_Bednarz_Spatial_Thinking_STAT](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T27_Lee_Bednarz_Spatial_Thinking_STAT.md) | B / P0 | N/A | 作为 GIS 能力方法参考，未纳入独立地学 Agent 实证审计对象。 | 未核实随包 Routledge 出版版的公开转载许可。PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T28_Scholz_Textbook_Spatial_Thinking](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T28_Scholz_Textbook_Spatial_Thinking.md) | B / P0 | N/A | 作为 GIS 能力方法参考，未纳入独立地学 Agent 实证审计对象。 | 未核实随包 Routledge 出版版的公开转载许可。PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T30_Thayaseelan_STAT_Revalidation](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T30_Thayaseelan_STAT_Revalidation.md) | B / P0 | N/A | 作为 GIS 能力方法参考，未纳入独立地学 Agent 实证审计对象。 | 随包出版版及 Springer 许可声明注明 CC BY 4.0。中文稿为节译，英文稿为 PDF 逐页文本提取，图表为原版裁切。 |
| [T31_Nelson_Guide_Geographic_Approach](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T31_Nelson_Guide_Geographic_Approach.md) | B / P0 | N/A | 作为 GIS 能力方法参考，未纳入独立地学 Agent 实证审计对象。 | 随包出版版采用 CC BY-NC-ND 4.0，原始 PDF 按非商业条件分享，未作修改。中文节译、英文提取稿和裁图仅本地归档。 |
| [T34_Greco_Composite_Indices](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T34_Greco_Composite_Indices.md) | B / P0 | N/A | 综合评价方法参考，未纳入独立实证审计对象。 | 随包出版版及 Springer 权利声明注明 CC BY 4.0。英文稿为文本提取，图表为原页裁切，中文稿为未完成的节译。 |
| [T35_Malczewski_GIS_MCDA](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T35_Malczewski_GIS_MCDA.md) | B / P0 | N/A | 综合评价方法参考，未纳入独立实证审计对象。 | 随包出版版标注 Taylor & Francis 版权，未核实公开转载许可。PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [T36_OECD_Composite_Indicators_Handbook](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/T36_OECD_Composite_Indicators_Handbook.md) | B / P0 | N/A | 综合评价方法参考，未纳入独立实证审计对象。 | 2008 年版版权页要求公开使用与翻译权另行申请。随包 PDF、英文提取稿、图表及中文节译仅本地归档。 |
| [DORA](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/DORA.md) | C / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [EarthVerse](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/EarthVerse.md) | C / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Earth-Agent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Earth-Agent.md) | C / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Earth-Agent-Pro](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Earth-Agent-Pro.md) | C / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [EO-Gym](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/EO-Gym.md) | C / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [ClimateAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ClimateAgent.md) | C / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [GeoDisaster](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoDisaster.md) | C / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [OpenEarthAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/OpenEarthAgent.md) | C / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [TerraLogic](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/TerraLogic.md) | C / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [UnivEARTH](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/UnivEARTH.md) | C / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Zephyrus](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Zephyrus.md) | C / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Evaluation of Code LLMs on Geospatial Code Generation](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Evaluation%20of%20Code%20LLMs%20on%20Geospatial%20Code%20Generation.md) | D / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [GeoCode-GPT](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoCode-GPT.md) | D / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [EarthSE](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/EarthSE.md) | D / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [GEOBench-VLM](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GEOBench-VLM.md) | D / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [GeoMMBench_GeoMMAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoMMBench_GeoMMAgent.md) | D / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [MSEarth](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/MSEarth.md) | D / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [ToolSandbox](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ToolSandbox.md) | E / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [AgentBoard](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/AgentBoard.md) | E / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [tau-bench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/tau-bench.md) | E / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [DS-1000](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/DS-1000.md) | E / P1 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [SWE-bench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/SWE-bench.md) | E / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [API-Bank](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/API-Bank.md) | E / P2 | RU | 尚未核查任务、GT、评价器与必要环境的完整可用链，不凭论文公开声明评级 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [BLADE](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/BLADE.md) | E / P1 | RU | 文献显示有可审计任务或固定输出/GT，但任务、GT、scorer及必要环境的完整可用链未核查，保留RU；有本地论文不等于实验资产可用 | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [DiscoveryBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/DiscoveryBench.md) | E / P1 | RU | 文献显示有可审计任务或固定输出/GT，但任务、GT、scorer及必要环境的完整可用链未核查，保留RU；有本地论文不等于实验资产可用 | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [ScienceAgentBench](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ScienceAgentBench.md) | E / P1 | RU | 文献显示有可审计任务或固定输出/GT，但任务、GT、scorer及必要环境的完整可用链未核查，保留RU；有本地论文不等于实验资产可用 | 原文给出的资源声明/链接已记录；未独立请求代码、任务、GT、评分器或环境，未运行 |
| [GIS-Copilot](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GIS-Copilot.md) | F / P2 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [MapAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/MapAgent.md) | F / P2 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [AgenticAI_Survey](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/AgenticAI_Survey.md) | F / P2 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Autonomous GIS](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Autonomous%20GIS.md) | F / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [GeoAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoAgent.md) | F / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [ReAct](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ReAct.md) | G / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Plan-and-Solve](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Plan-and-Solve.md) | G / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Voyager](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Voyager.md) | G / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Generative Agents](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Generative%20Agents.md) | G / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Segment Anything](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Segment%20Anything.md) | G / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |
| [Attention Is All You Need](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Attention%20Is%20All%20You%20Need.md) | G / P3 | N/A | 方法或系统背景文献，当前不作为独立实证审计对象 | 代码、任务/数据、GT、评分器和环境的当前完整可用链尚未核查；RU或N/A不由论文链接自动升级；未运行。 |

## 分项与证据阶段

每篇独立记录另列十项条件和五阶段资源状态。R1 是进一步做小规模验证的候选，不是已经复现；未核查的条件保留 RU/未核查。现阶段没有完成小规模真实评分/重放验证，不授予 R0。
