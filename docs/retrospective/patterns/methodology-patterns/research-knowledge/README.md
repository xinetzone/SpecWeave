---
type: Pattern
id: "research-knowledge-readme"
title: "research-knowledge — 外部研究、信息获取与知识融合方法论"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/patterns/methodology-patterns/research-knowledge/README.toml"
---

# research-knowledge — 外部研究、信息获取与知识融合方法论

> 外部网站分析、竞品研究、vendor子模块学习、跨项目知识融合等依赖外部信息源和知识吸收的任务方法论

## 核心关注点

围绕外部信息获取、信息源分层兜底、访问障碍应对、多源交叉验证、vendor知识融合的研究方法论。

## 边界说明

包含外部网站访问受阻时的分层降级策略、信息源可信度评级、三角验证法在外部研究中的适配、vendor/外部知识融合三步流程；不包含内部知识复盘沉淀、文档架构治理、AI协作提示词设计或产品竞争策略本身。

## 模式清单

> 本表为人工维护（每条含人工撰写的一句话说明，未纳入 `generate-readme.py` 标记区）；新增模式文件后须同步补录，避免清单滞后于目录实际内容。

| 模式文件 | 一句话说明 | 成熟度 |
|---------|-----------|-------|
| [ai-revenue-three-layer-decomposition.md](ai-revenue-three-layer-decomposition.md) | AI 收入三层拆解法：把市场规模拆成总支出/可争夺收入/可触达收入三段，沿算力/模型/应用三层定位收入归属，再用计费模式/集中度/持续性三项验证；解决同一市场口径相差 42 倍的混用问题，1 次验证（AI 变现全景调研） | L1 |
| [feasibility-claim-evaluation.md](falsifiable-claim-evaluation.md) | 可证伪愿景检验法：评估技术主张时，分水岭不是指标数字精确性，而是指标是否定义了可证伪验收标准；四类状态分级（技术事实/待验证/待公开/营销话术）+上下文校准防误杀，1次验证（MaineCoon批判性审查） | L1 |
| [adversarial-review-protocol.md](adversarial-review-protocol.md) | 对抗性审查协议：六模块框架（来源三级分类+可信度四级评分+五维验证+九种偏差清单+异常标记+验证日志），质量内建而非事后质检，实现77.3%一级来源、0D级内容 | L2 |
| [knowledge-archive-four-layer.md](knowledge-archive-four-layer.md) | 知识档案四层架构：规则层(00)→领域内容层(01-N)→跨领域整合层→索引层(README)，规则先行、内容解耦、整合后置、索引最后，解决索引过早固化问题 | L2 |
| [cross-domain-semantic-drift.md](cross-domain-semantic-drift.md) | 跨领域语义漂移防御：Spec阶段概念扫描→歧义术语显式标注→术语表单一事实源，解决跨领域知识整合中"同一术语不同含义"的隐性陷阱，防御可降低15%+返工 | L2 |
| [cross-cultural-reverse-hermeneutics-defense.md](cross-cultural-reverse-hermeneutics-defense.md) | 跨文化比较反向格义防御七步法（CP-1至CP-7）：原典优先→体系内定位→注疏覆盖→差异先于共性→不等同声明→反笼统标签→目的论自觉，解决"X就是中国的Y"框架先行偏差，跨文化/跨时代思想比较的前置防御 | L1 |
| [credibility-dual-track.md](credibility-dual-track.md) | 可信度评分+验证日志双轨制v1.1：🟢🔵🟡🔴emoji标记+独立来源判定标准(5类独立/6类非独立/4类灰色地带)+可信度动态调整规则(升级/降级触发条件)+credibility-stats.py工具支持，两次项目验证成熟度L2 | L2 |
| [core-scenario-dual-layer.md](core-scenario-dual-layer.md) | 核心-场景双层知识架构：底层共享核心原语(概念/标记/通用工具)+上层层场景化方法论，解决"万能框架过度裁剪"和"独立建设重复不一致"两难，遵循三次抽象原则和单向依赖 | L1 |
| [cpp-header-first-fact-collection.md](cpp-header-first-fact-collection.md) | 大型C/C++项目头文件优先事实采集策略：R阶段以include/头文件为API权威来源、实现文件仅用于验证、构建系统文件(Kconfig/CMakeLists)补充模块依赖，V阶段在头文件中Grep验证类名/宏名并检查命名空间前缀，消除版本迁移期API虚构风险，2次验证（Apache TVM/TuyaOpen） | L2 |
| [knowledge-system-five-foundations.md](knowledge-system-five-foundations.md) | 知识系统五维根基框架：设计知识系统时从五个基础学科原理推导出必须回答的根本问题（知识质量/认知防御/信任架构/术语统一/质量生成），避免凭直觉/类比搭建导致的维度缺失，五维完备则0返工，缺失一维则返工率15-30% | L1 |
| [cross-vendor-knowledge-fusion.md](cross-vendor-knowledge-fusion.md) | 跨Vendor知识融合三步法：理解Vendor→认知自我→优势互补融合，避免"全盘照搬"和"NIH综合征"两个极端，融合后1+1>2 | L1 |
| [vendor-high-level-doc-first-research.md](vendor-high-level-doc-first-research.md) | Vendor仓库"自顶向下"研究法：先读AGENTS.md/CLAUDE.md等AI友好高层文档建立全局框架，再按需深入源码，效率提升5-10倍，基础设施故障时的救命稻草 | L2 |
| [external-website-analysis-fallback-strategy.md](external-website-analysis-fallback-strategy.md) | 外部网站分析四层信息源分层兜底策略（直接访问→工具增强→官方替代源→第三方权威源），含反自动化检测突破（40362/JS challenge）、云厂商SPA预判、控制台登录预判、工具间降级原则、浏览器MCP四步SOP、降级决策流程与三角验证SOP，2次实战验证（贝锐403+知乎反爬） | L2 |
| [extreme-scale-pressure-test.md](extreme-scale-pressure-test.md) | 极值压力测试法：不直接回答原问题，先把关键尺度变量推到两极（极大/极小）找常识结论翻转点，再回正常尺度把真约束转写为防护条款与监控指标；含4条反模式与3条检验标准，1次验证（《列子》寓言结构萃取，单文本待跨域验证） | L1-draft |
| [small-sample-analysis-methodology.md](small-sample-analysis-methodology.md) | 小样本分析方法论与三层分析框架适用性边界：样本量<5时执行"保留/降级/标注"三规则，三层框架（系统性学习→深度洞察→知识萃取）各层降级映射，解决"分析精度 vs 原始内容信度"根本矛盾 | L1 |
| [progressive-spec-planning-for-external-content.md](progressive-spec-planning-for-external-content.md) | 外部内容分析渐进式Spec规划：三阶段时间盒（最小可行Spec 15min→内容获取试错30min→基于样本调整10min），核心原则"最小启动+渐进细化"，避免规划阶段耗时过长 | L1 |
| [external-article-deep-analysis-workflow.md](external-article-deep-analysis-workflow.md) | 外部文章深度分析端到端工作流：四阶段编排（defuddle获取→spec三件套→单一子智能体执行→Grep数据验证三查法），含14章节报告结构模板，4次验证（mattpocock/agent-reach/codex/mainecoon），质量可预测 | L2 |
| [external-article-deep-analysis-methodology.md](external-article-deep-analysis-methodology.md) | 外部文章深度分析方法论（六步法）：内容提取→观点提炼→逻辑分析→知识萃取→可靠性评估→批判性思考六步认知法，与端到端工作流互补（工作流聚焦"如何编排执行"，六步法聚焦"如何思考分析"），1次验证（mainecoon） | L1 |
| [entry-doc-mirror-analysis.md](entry-doc-mirror-analysis.md) | 入门文档镜像分析法：8维度信号清单+判断矩阵，系统性提取Vendor入门文档中的产品定位、能力边界、设计哲学信号 | L1 |
| [first-principles-feature-analysis.md](first-principles-feature-analysis.md) | 第一性原理功能分析法：悬置→拆解→质疑→重构四步SOP，含必要条件建模法、反锚定工具箱、证据反向扫描（四档分级含🔴反效果）、功能边界对比框架、7个反模式，解决类比思维陷阱和功能清单思维，1次验证（学习模式功能分析） | L1 |
| [b2b-product-page-ux-five-dimensions.md](b2b-product-page-ux-five-dimensions.md) | ToB产品页UX分析五维框架（信息架构/价值传达/CTA策略/视觉呈现/信任背书），含AIDA模型对应关系、反模式识别、五维检查清单 | L2 |
| [b2b-product-seven-segment-ia.md](b2b-product-seven-segment-ia.md) | B端技术产品页面七段式认知递进信息架构（Hero→能力→优势→场景→架构→案例→CTA），严格遵循用户决策路径，含完整性检查清单和各段设计规范 | L2 |
| [b2b-value-quantification-case-validation.md](b2b-value-quantification-case-validation.md) | B端产品价值量化与案例验证双闭环模式：首屏量化亮剑→优势区解释→场景区匹配→案例区验证，形成"承诺→解释→场景→验证"完整证据链，解决空洞形容词和无效Logo墙问题 | L2 |
| [b2b-ai-last-mile-positioning-framework.md](b2b-ai-last-mile-positioning-framework.md) | B2B AI产品最后一公里定位分析框架：区分"开发框架(0→1)"与"生产平台(1→100)"的本质差异，四大价值支柱（安全合规/可观测性/集成生态/成本治理）识别企业AI落地真正壁垒，避免功能列表对比陷阱 | L1 |
| [platform-gap-filling-base-reuse-model.md](platform-gap-filling-base-reuse-model.md) | 「断层填补+基座复用」产业平台化模式：五层架构（社区→底座→基座→平台→创新）分析框架，识别产业从技术验证到规模量产阶段的平台机会，区分表面PR合作与深度协同，含4个跨领域迁移验证和4大反模式警示 | L2 |
| [vendor-doc-info-compensation-search.md](vendor-doc-info-compensation-search.md) | 厂商技术文档信息补偿六源搜索策略：控制台需登录/文档截断时，按SDK/Skill→QuickStart→插件市场→GitHub→社区→博客优先级搜索补偿信息源，含Mermaid决策流程、DX机制解释、反模式清单 | L1 |
| [vendor-product-learning-twelve-step-template.md](vendor-product-learning-twelve-step-template.md) | 外部产品系统性学习分析十二步任务模板：标准化任务分解确保产品学习全面深入可复用，支持技术工具类和商业模式类两类产品，4次验证（SearchInfinity/Sandbox/Ark双产品/方舟入门文档），催生镜像分析法和默认配置探针法 | L2 |
| [knowledge-system-construction-template.md](knowledge-system-construction-template.md) | 知识体系构建SOP模板：从0到1全套方法论，含8大章节（结构框架/Frontmatter标准/内容组织/质量控制/实施流程/工具链/12个反模式陷阱/适配指南）、7阶段实施流程、Mermaid流程图、不同规模/类型/资源约束的裁剪方案，1次完整端到端验证（第一性原理知识体系v1.0→v1.7） | L2 |
| [source-pipeline-penetration-method.md](source-pipeline-penetration-method.md) | 源码学习管线穿透法：四步SOP（找入口→走主路径→逐层深入→补辅助模块），顺着数据流动管线从入口穿透到出口，先建立端到端主路径心智模型再深入细节，效率比随机浏览高3-5倍，1次验证（WeasyPrint渲染引擎源码分析） | L1 |
| [essential-contradiction-three-step.md](essential-contradiction-three-step.md) | 技术方案本质矛盾三步法：拆矛盾→列痛点→看回答，第一性原理分析框架快速穿透宣传话术抓住方案本质，区分可修复缺点与架构级硬伤，识别方案取舍和适用边界，1次验证（WeasyPrint PDF生成方案分析） | L1 |
| [spec-anchored-questioning.md](spec-anchored-questioning.md) | Spec锚定提问法：以spec.md的FR/NFR/AC条款为锚点生成深度问题，确保审计提问可追溯、可验证、系统性，与五维验证互补构成六维审查，1次验证（对抗性审查知识库开放性提问） | L1 |
| [five-layer-progressive-analysis.md](five-layer-progressive-analysis.md) | 五层递进分析框架：认识论→方法论→偏差→实践→边界，从"为什么"到"怎么做"再到"何时失效"的完整追问链，覆盖知识库质量全光谱，1次验证（对抗性审查知识库开放性提问） | L1 |
| [reverse-order-doc-learning.md](reverse-order-doc-learning.md) | 逆序文档学习法：百篇级、多人贡献、时效不均的社区文档站不按官方目录顺读——先用版本控制接口逆向还原真实结构与时效地图（文件树量化、骨架扫描、提交记录定年），再按学习者问题域重组路径并三方交叉验证，含5个反模式，1次完整验证（openKylin 237篇文档站逆向导读） | L1 |
| [riev-doc-learning-method.md](riev-doc-learning-method.md) | RIEV文档学习法：R(事实采集)→I(洞察提炼四元组)→E(结构化指南)→V(三视角对抗审查)+归档收尾，四段式知识沉淀流水线，含G1-G3质量门和6个反模式，2次实战验证（秒悟大使入驻指南/秒悟Meoo实训案例） | L2 |
| [methodology-overflow-paradigm.md](methodology-overflow-paradigm.md) | 方法论溢出范式：技术演进不是"全新领域全新范式"，而是"成熟方法论向新领域溢出"，学习新领域最快方式是寻找新旧领域方法论映射，预判新领域赢家（擅长既有领域工程化的玩家），1次验证（Vercel Eve前端方法论迁移） | L1 |
| [open-source-repo-four-layer-identification.md](open-source-repo-four-layer-identification.md) | 开源仓库四层架构识别法：学习新仓库时先识别规范层/参考实现层/工具层/示例层四层，按40%/25%/15%/10%/10%时间分配，避免上来就读源码迷失细节，30秒完成目录扫描建立全局认知，1次验证（Knowledge Catalog仓库） | L1 |
| [vendor-neutral-three-layer-learning.md](vendor-neutral-three-layer-learning.md) | 厂商项目三层剥离学习法（双视角）：学习者视角剥离营销话术→规范层重点投入；架构师视角识别"开放吸引生态+工具绑定变现"的成熟商业开源策略，含倒闭/竞品/本质三问+4大厂商策略识别，4次验证（OKF/Android/K8s/OpenAPI） | L2 |
| [classic-patterns-reuse-heuristic.md](classic-patterns-reuse-heuristic.md) | 经典模式优先复用启发式：遇到新领域问题先检索成熟领域（OS/数据库/分布式/设计模式）的既有解法，把"发明"降级为"检索+映射"，6次验证（Headroom冷热分层/RAG虚拟内存/中间件/内容路由/可逆设计/MoE路由） | L2 |
| [decomposable-recognition-ladder.md](decomposable-recognition-ladder.md) | 可分离承认阶梯法：当"承认某形式"被当作全有全无开关时，把其承载功能拆成按符号触及度与保护强度双轴排序的阶梯，让零符号成本的功能保障先行落地，1次验证（一夫多妻议题分析） | L1 |
| [example-first-alignment.md](example-first-alignment.md) | 示例优先对齐模式：开始任何新类型任务前先花5分钟研究现有成熟示例再创作，比从零猜测格式/结构/风格效率高5-10倍且保证一致性，5次验证 | L2 |
| [gap-two-round-verification.md](gap-two-round-verification.md) | 缺口双轮核验法：公开信源轮（供给侧观测）+零变更功能轮（制品解包/二进制/CLI取证）把报告中"取不到"的未知项逐项关闭到明确证据等级，避免把访问失败误判为事实不存在，1次验证（openKylin评估关闭8个缺口、新增61条带URL事实） | L1-draft |
| [knowledge-system-evolution-three-stages.md](knowledge-system-evolution-three-stages.md) | 知识体系三阶段演化模型：按"建构→解构→自反"三阶段推进知识体系/方法论/课程体系，配套边界条件与成熟度判定，避免原教旨主义与万能论，2次验证（第一性原理知识体系v1.0→v1.7） | L2 |
| [symbol-vs-variable-decomposition.md](symbol-vs-variable-decomposition.md) | 符号之争与变量之争分离法：把"是否应承认某形式"的二元道德之争重写为"哪个变量通过什么机制影响结果"，先做因果检验再确定争点，1次验证（一夫多妻议题分析，74条编号事实） | L1 |
| [three-tier-suspension-argument.md](three-tier-suspension-argument.md) | 三层悬置论证法：把证据不足的议题组织成「常识解→反常识解→限度声明」固定三层，不可判定项三态单列且强制附补全条件与防截取结构；含4条反模式与4条检验标准，1次验证（《列子》寓言结构萃取，单文本待跨域验证） | L1-draft |
| [vendor-case-claim-tiering.md](vendor-case-claim-tiering.md) | 案例成效分层核验：读厂商客户案例/白皮书时把页面事实、作者主张、平台能力与成效数字分层，用「口径—来源—对齐」三查给每个成效数字定引用级别（缺独立出处即 `flagged`、不接盘），再剥离平台前提提取可迁移做法；含5条反模式与9项检查清单，1次验证（秒悟 Meoo 软件交付案例，46 事实/18 项 P0 核验 10✅7⚠️1❌） | L1-draft |
