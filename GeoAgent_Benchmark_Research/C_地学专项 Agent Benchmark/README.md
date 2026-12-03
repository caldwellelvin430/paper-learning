<!-- 自动生成：仅修改 literature_catalog.yaml，再运行 scripts/generate_literature_navigation.py。 -->

# C｜地学专项 Agent Benchmark

共 11 篇。补充灾害、地球观测、气候和天气任务，验证方法的领域适用范围。分类依据为 v1.0；兼有多项贡献的论文以研究用途确定唯一主类别，次要作用写入标签。

| 论文 | 年份 | 分类理由与研究价值 | 重点阅读 | P / R |
|---|---|---|---|---|
| [DORA](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/DORA.md) | 2026 | 515项真实灾害应对任务覆盖多模态与行动规划，按灾害专项用途保留C；具有后续提升A的实质候选价值。<br>直接借鉴类型化最终答案与确定性算子、可重放专家轨迹；补足灾害场景审计。 | §3.2答案类型/容差；§3.3 fill-the-blank replay；§4金轨迹推理时仍用感知模型，不能当完美答案oracle。 | P1 / RU |
| [EarthVerse](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/EarthVerse.md) | 2026 | 405项事件包调查评估多源证据、可执行计算和科学结论，按地球系统/灾害专项保留C，记录为A提升候选。<br>为多条合法路径下的结果单元、过程rubric及完整性审计提供差异化参照。 | §3.5发布门与可再生值；§4.1 Judge与unit的关系；§5受控证据路径/接口修正实验；跨基准不可直接排总榜。 | P1 / RU |
| [Earth-Agent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Earth-Agent.md) | 2026 | Earth-Agent系统配套Earth-Bench跨RGB/光谱/产品任务，专项研究价值在地球观测定量执行而非仅系统示例。<br>追溯TAO/TIO/TEM/参数指标来源，比较轨迹匹配与最终EO答案。 | §3.3 dual protocol；§4任务与GT；附录B.2公式；区分Earth-Agent与HTAM EarthAgent。 | P1 / RU |
| [Earth-Agent-Pro](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Earth-Agent-Pro.md) | 2026 | 将Earth-Bench扩展到数据获取—预处理—计算—证据答案全链，并提出执行自适应系统，保留EO专项C。<br>审查开放数据获取链、计划与执行分开、运行证据和参考相似之间的关系。 | §III任务开放化与数据；§VI-A(c)不同基准/最终数值15%规则；planner-only与oracle-plan执行消融。 | P1 / RU |
| [EO-Gym](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/EO-Gym.md) | 2026 | 用Gymnasium式本地workspace评主动时空/跨传感器检索与多步工具使用，属于独立EO交互环境与任务集。<br>借鉴零调用失败门、Pass@k、Judge校准以及工具重命名/留出迁移控制。 | §5–6 verified/main协议、600例人工一致性；§7–8工具重命名和迁移；Pass@k不等于tau pass^k。 | P1 / RU |
| [ClimateAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/ClimateAgent.md) | 2026 | 85项气候分析全流程与报告任务有独立评价协议，虽主要提出多Agent系统，按初始专项Benchmark用途归C。<br>补充数据API获取、气候科学报告及多模态rubric的审计场景。 | §4任务编制/复杂度分层；§4.5 report rubric及参考；§5基线共享模型但执行结构不同的控制边界。 | P2 / RU |
| [GeoDisaster](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/GeoDisaster.md) | 2026 | 2921例灾害geo-intelligence任务与角色契约框架共同提出，按灾害专项基准归C。<br>检查GT构建的确定性与实际评分使用LLM是否分离，以及契约满足/答案成功是否一致。 | GT段与§5评分分开读；公平协议/训练数据；表4–8的答案、参数、委派与契约分工。 | P2 / RU |
| [OpenEarthAgent](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/OpenEarthAgent.md) | 2026 | 统一可执行工具registry并提供1169评估轨迹和配套协议，包含可独立比较的EO专项任务，非仅系统背景。<br>核对逐步参数名/值、工具集合/重复顺序与最终生成任务的不同成功门。 | 数据生成/重放验证；§5两协议与p12指标；生成图像任务不等于直接像素内容正确性核验。 | P2 / RU |
| [TerraLogic](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/TerraLogic.md) | 2026 | 545项层次化场景任务及HieraPlan基线主要针对光学/SAR/IR地球观测认知推理，按专项C归档。<br>补充地学语义—几何—定量组合与长链层次任务，关注工具类别同名不同含义。 | §3层次标注与HieraPlan；§4.1 P/O/L含义和Judge；§4.2错误分类与§4.4组合子集。 | P2 / RU |
| [UnivEARTH](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/UnivEARTH.md) | 2026 | 408个NASA文章来源yes/no问题要求Agent写并执行GEE脚本获取证据，虽答案二元仍属于交互EO代码任务。<br>研究文章答案真值、GEE数据可得性和代码执行错误之间的分离。 | §3.2数据可得性/审查；§4执行和输出解释、JS/Python/reflexion；限制和附录审查说明。 | P2 / RU |
| [Zephyrus](../%E6%96%87%E7%8C%AE%E5%85%83%E6%95%B0%E6%8D%AE/%E9%80%90%E7%AF%87/Zephyrus.md) | 2026 | 天气环境、Agent及自动任务基准联合提出，按天气科学专项C用于补充原型而非通用GIS核心。<br>借鉴位置EMD、数值/描述答案分型和重复试验方差，扩展空间误差机制比较。 | §4按任务类型的correctness与EMD；§5/A.4工具撤除、真值预报上界及run-to-run variance。 | P2 / RU |

[论文阅读中心](../../%E8%AE%BA%E6%96%87%E7%BF%BB%E8%AF%91/README.md#c) · [返回科研导航](../README.md)
