# 人际关系可以被最优定价吗？——经济学理性框架的适用边界、古德哈特定律与关系异化

**Can Interpersonal Relationships Be Optimally Priced? The Applicability Boundaries of Economic Rationality, Goodhart's Law, and Relational Alienation**

---

## 摘要

将新古典经济学与金融风控工具引入亲密及人际关系分析，面临深刻的**量化悖论（Quantification Paradox）**：理性框架虽能精准诊断单边投入耗竭、激励错配与沉没成本滞留，但将其高频、显性地嵌入日常互动却会反噬关系所依赖的信任本体。为此，本文构建统一离散时间双边动态关系模型，将时间稀缺（$T=24$）、调和平均双向流动性（$L_t$）、情感资本衰减（$\lambda$）与关系健康因子（$HF_t$）纳入内洽系统，并首次内生化“外显量化程度”$m_t = \kappa_t \phi_t$（计算强度与互动暴露度之积）以刻画度量行为的反身性。解析证明与数值仿真确立四项核心命题：（1）单边加码遭遇调和平均天花板与非对称耗竭；（2）情感衰减与情绪冲击乘数在 $HF_t=1$ 处触发非线性断崖清算，沉没成本偏差显著放大滞留福利损失；（3）在健康关系中提高 $m_t$ 会经由**古德哈特信号退化**（条件熵 $\Delta H(m_t)$ 上升）与**动机挤出**（温情乘数 $\mu(m_t)$ 下降）导致均衡福利坍塌乃至自证预言式清算；（4）相比盲目信任与全天候显性定价，以事前承诺为锚点的**状态依赖双模式治理框架**在跨期期望福利上严格占优。据此，本文建构日常信任与底线风控切换的四项伦理准则，并结合跨场景案例为界定经济理性的合法边界提供形式化依据。

**关键词**：经济学帝国主义；古德哈特定律；动机挤出；关系异化；健康因子；双模式治理

---

## Abstract

Applying neoclassical economics and financial risk-management frameworks to intimate and interpersonal relationships confronts a fundamental *quantification paradox*: while rational analysis sharply diagnoses unilateral exhaustion, sunk-cost entrapment, and abrupt trust collapse, embedding explicit calculation into everyday interaction undermines the very trust that sustains relational value. To resolve this tension, this paper develops a unified discrete-time dyadic dynamic model integrating time scarcity ($T=24$), harmonic-mean bidirectional liquidity ($L_t$), emotional capital depreciation ($\lambda$), and a relational health factor ($HF_t$). Crucially, we endogenize *exposed quantification* ($m_t = \kappa_t \phi_t$)—the product of calculative intensity and interactional visibility—to formalize the reflexivity of measurement. Analytical proofs and numerical simulations establish four core propositions: (1) unilateral escalation encounters a harmonic-mean ceiling and drives asymmetric exhaustion; (2) emotional depreciation and multiplicative shocks generate a nonlinear liquidation cliff at $HF_t = 1$, where sunk-cost bias severely amplifies welfare losses; (3) elevating $m_t$ within healthy relationships degrades equilibrium welfare through both *Goodhart signal degradation* (rising conditional entropy $\Delta H(m_t)$) and *motivational crowding-out* (declining relational multiplier $\mu(m_t)$), potentially triggering self-fulfilling liquidation; and (4) a pre-committed *state-contingent dual-mode governance* regime strictly dominates both blind trust and continuous explicit pricing in intertemporal expected welfare. Grounded in these theoretical findings, we formulate four normative ethical principles governing the disciplined transition between everyday trust and bottom-line risk control across diverse relational contexts.

**Keywords**: Economics Imperialism; Goodhart's Law; Motivational Crowding-Out; Relational Alienation; Health Factor; Dual-Mode Governance

---

## 1 引言

### 1.1 现实悖论与问题提出

自 Becker (1976, 1981) 将偏好稳定、约束最大化与市场均衡范式系统引入婚姻、家庭与社会互动以来，Lazear (2000) 所称的“经济学帝国主义（Economics Imperialism）”深刻重塑了社会科学对人际关系的分析方式。在时间高度稀缺（$T=24$）的当代社会，面对情感内耗、单边投入失衡与“断崖式决裂”，借用边际分析、激励相容、沉没成本剥离、实物期权与信用清算阈值等工具进行关系诊断，具有极强的解释力与实践解放力——它能帮助陷入长期透支的个体识别非理性滞留并及时止损。

然而，这种工具理性在现实中面临一个根本性的**量化悖论（Quantification Paradox）**：为什么许多深谙博弈论与成本收益核算的个体，一旦将理性度量高频、显性地嵌入日常人际互动（如公开计量回复时长、核对付出对等率或设定情感绩效指标），不仅难以实现“关系效用最大化”，反而往往加速信任瓦解与情感异化？在日常经验中，显性打分常将互动推向两种病态：要么对方学会“按标准表演”，形式指标达标而真意荡然无存；要么原本基于默契的长期互惠骤然降温，沦为斤斤计较的即时交易。其根源在于社会互动中特有的**计算反身性（Reflexivity of Measurement）**：在高度依赖内在动机与非正式默契的亲密关系中，度量行为绝非无摩擦的中性观察器，而是会内生改写博弈规则与心理框架。在信息维度，代理指标一旦被显性化为控制目标，便会触发**古德哈特定律（Goodhart's Law）**（Goodhart, 1975; Strathern, 1997; Manheim & Garrabrant, 2018），诱使对手将精力由真实诚意转向低成本的表演性迎合，导致观测信号失真；在偏好维度，显性计价经由**动机挤出效应（Motivational Crowding-Out）**（Frey & Jegen, 2001; Bowles, 2016）将互动框架由“共同体共享”降维为“市场定价”（Fiske, 1991），从本体上腐蚀关系温情（Anderson, 1993; Sandel, 2012）。由此，核心设问不再是“经济学能否分析关系”，而是**经济理性在人际关系中的合法适用边界究竟位于何处？**

### 1.2 核心论点与研究问题

本文的核心论点是：**经济学理性框架在人际关系中的合法功能并非日常互动的“最优定价器”，而是危机边界的“底线风控仪”**。在健康稳态下，高频显性计价必然带来内生福利损耗甚至诱发“自证预言式清算（Self-Fulfilling Liquidation）”；而在结构性恶化情境下，完全排斥理性核算的盲目信任同样会酿成沉没成本滞留与情绪破产。因此，跨期最优治理并非静态折中的“适度算计”，而是以**事前承诺（Pre-commitment）**（Elster, 1979）为锚点的**状态依赖双模式治理（State-Contingent Dual-Mode Governance）**——安全区主动关闭计算，触及客观底线熔断器时果断切换至内部风控与零基退出。

围绕该论点，本文依次回答三个研究问题：（1）**统一诊断建模**：能否将双向流动性、健康因子、激励相容、零基测试、情绪风险敞口与时间衰减收敛为公理化的离散时间动态系统，形式化刻画单边加码失灵与非线性断崖清算？（2）**反身性双通道机制**：如何内生化外显量化程度 $m_t = \kappa_t \phi_t$，从条件熵上升与动机挤出两条独立通道严格证明量化反噬效应及临界崩溃阈值？（3）**规范边界建构**：在跨期期望福利准则下，状态依赖双模式治理在何种条件下严格帕累托占优于盲目信任与全天候定价，并应遵循怎样的伦理切换准则？

### 1.3 研究方法、核心贡献与结构安排

本文综合采用跨学科文献批判、动态博弈与信息论建模、Python 数值仿真及结构化案例分析四种方法：首先从三条学术谱系凝练计算反身性的理论缺口，继而依托纳什均衡、动态规划与 Shannon (1948) 高斯信道定理完成统一模型与四项核心命题的严格解析证明，再通过数值仿真与蒙特卡洛实验检验非线性相变与跨期福利稳健性，最后落地为规范准则与多场景案例剖析。

本文的边际学术贡献集中于三个方面：第一，**建模创新**，首次将理性计算分解为内心风控强度 $\kappa_t$ 与互动暴露度 $\phi_t$，以乘积 $m_t = \kappa_t \phi_t$ 耦合高斯信道条件熵 $\Delta H(m_t)$ 与动机挤出乘数 $\mu(m_t)$，打破既有模型“零成本外生观察”的隐含假设；第二，**范式桥接**，既为经济哲学关于“市场腐蚀亲密”的规范批判提供严格数理微观基础，又弥补其忽视“单边情感剥削与非理性滞留”的实践盲区；第三，**治理建构**，在形式上证明事前承诺双模式策略的福利占优性，并提出“默认关闭”“事前熔断”“非对称透明度（$\phi$-Control）”与“退出尊严”四项可操作规范准则。

全文结构如下：第 2 节评述三条学术谱系并凝练研究缺口；第 3 节构建统一动态数理模型并陈述四个核心命题（完整解析证明见文末数学附录）；第 4 节开展基准参数标定与四组数值仿真验证；第 5 节建构双模式治理的伦理框架并回应方法论反驳；第 6 节结合职场合伙、长期亲密关系与长期友情三类案例检验治理边界的场景异质性；第 7 节总结全文并展望实验检验路径。

---

## 2 文献综述与学术定位

为精确锚定本文的理论坐标，本节沿着“经济学帝国主义与伦理边界”“动机挤出与古德哈特定律”“信息经济学、关系契约与行为止损决策”三条学术谱系展开批判性评述，并通过表 1 明确既有研究盲区与本文的切入点。

### 2.1 经济学帝国主义与亲密关系的伦理边界

将理性选择工具系统拓展至家庭与亲密互动始于 Becker (1976, 1981)。Becker 认为经济学方法的普适性在于以偏好稳定、稀缺资源约束与均衡分析穿透表层叙事，揭示婚姻分工、情感投入与利他行为背后的隐性价格与机会成本。Lazear (2000) 将这一强调数理抽象与效率评估的跨界扩张概括为“经济学帝国主义”，肯定其在识别激励错配与搭便车方面的分析锐度。对于深陷长期耗竭关系的个体而言，时间预算约束（$T=24$）与边际收益递减确实构成极具解放力的病理诊断视角。

然而，科学哲学、规范伦理学与经济社会学对这一扩张施加了严厉的边界反思。在方法论层面，Mäki (2009) 指出经济学帝国主义须满足“本体论契合”与“认识论增益”双重约束，否则便沦为忽视质性语境的模型霸权（Fine & Milonakis, 2009）。在规范伦理学层面，Anderson (1993) 提出**表达性估值理论（Expressive Theory of Value）**，主张爱、友谊与忠诚的价值内在于非工具性的尊重表达，不可被还原为单一可通约标量效用；Sandel (2012) 进一步区分针对市场化的“公平性批判”与**腐蚀性批判（Corruption Objection）**，强调即便双方地位平等，对某些非市场善品明码标价本身就会改变其内在含义，使其降格变质。

认知心理学与经济社会学为上述伦理直觉提供了经验基础。Fiske (1991) 的**关系模型理论（Relational Models Theory）**将人类社会互动归纳为四种基本语法：**共同体共享（Communal Sharing, CS）**、权威排序、平等匹配与**市场定价（Market Pricing, MP）**。Fiske & Tetlock (1997) 与 Tetlock (2003) 的**禁忌权衡（Taboo Trade-offs）**实验表明，当行动者试图用 MP 语法度量本属 CS 领域的亲密忠诚时，会触发强烈的道德愤怒与信任坍塌。不过，经济社会学并未陷入“情感与经济绝对隔离”的简单二元论：Granovetter (1985) 揭示经济行动始终嵌入于社会信任网络，Zelizer (2005) 更借**关联工作（Relational Work）**批判了“敌对世界（Hostile Worlds）”教条，指出人们日常正是通过精细的符号与边界划分使经济核算与亲密纽带共存。尽管如此，哲学与社会学文献多止步于防范市场侵蚀或定性描述边界协商，鲜少正面回答：**当 CS 框架遭到长期单边滥用时，缺乏形式化风控边界的纯共同体伦理如何避免善良一方沦为自我透支的牺牲品？**

### 2.2 动机挤出、古德哈特定律与指标异化

行为经济学与信息治理文献进一步从**偏好通道**与**信息通道**揭示了显性量化反噬合作均衡的微观机理。

在偏好通道，Frey & Jegen (2001) 提出的**动机挤出理论（Motivation Crowding Theory）**表明，当外部奖惩、核算或监控被感知为“控制性（Controlling）”而非支持性时，会系统性瓦解当事人的内在亲社会动机。Bowles & Polanía-Reyes (2012) 与 Bowles (2016) 指出，经济激励与道德偏好之间存在显著的“不可分性（Non-separability）”：显性度量规则本身即在传递关于互动规范的框架信号，从而直接抑制道德与利他偏好的激活。Gneezy & Rustichini (2000) 的托儿所迟到罚款实验证实了“罚款即价格（A Fine is a Price）”——引入小额罚款反而推高家长迟到率，且取消罚款后规范难以复原，展现出剧烈的框架切换滞后性；Heyman & Ariely (2004) 在“两个市场的故事”中同样发现，社会市场中的努力供给高于低额报酬的货币市场。在微观理论层面，Fehr & Falk (2002) 分析了互惠偏好与控制感知的交互，Bénabou & Tirole (2006) 则证明显性激励会造成**信号稀释（Signal Dilution）**，使外显功利动机污染纯粹善意行为的声誉信号，进而抑制高诚意者的真实投入。

在信息通道，量化考核的失灵体现为**古德哈特定律（Goodhart's Law）**。Goodhart (1975) 在货币管理研究中指出，任何统计规律一旦被用于控制目的便会趋于崩溃；Campbell (1979) 同期提出定性平行的坎贝尔定律，警示用于决策考核的量化指标必将扭曲其本欲测度的社会过程；Strathern (1997) 将其凝练为“当一项测度成为目标，它就不再是一个好的测度”，而 Muller (2018) 在《指标的暴政》中进一步展示了高频定量审计如何引发数据粉饰与目标置换。Manheim & Garrabrant (2018) 将该定律系统划分为**回归型（Regressional）**、**极值型（Extremal）**、**因果型（Causal）**与**对抗型（Adversarial）**四类变体。映射到人际关系中，若一方将联系频次、付出金额或表态时长等可见代理指标显性化为评分目标，便会同时激活因果型与对抗型古德哈特效应：对手迅速将精力由难以观测的真实承诺（$\theta_i$）转向低成本的“刷指标”表演，导致信号与诚意彻底脱钩。然而，既有动机挤出研究主要聚焦于组织与公共领域的**货币激励**，古德哈特文献则偏重政策审计与算法对齐，将二者耦合进私人双边关系的非货币认知计价模型仍是理论空白。

### 2.3 信息经济学、关系契约与行为止损决策

第三条学术谱系从不完全契约与行为偏差视角说明，为何彻底抛弃理性边界同样不可行。在信息经济学中，对方真实承诺不可直接观测：Spence (1973) 的信号博弈表明只有具备差异化成本的行动才能传递可信信息；相反，Crawford & Sobel (1982) 的空谈博弈（Cheap Talk）证明当利益偏好偏离时，零成本言语承诺无法降低信息论意义上的条件熵 $H(\theta \mid Y)$（Shannon, 1948）。Holmstrom & Milgrom (1991) 的多任务代理模型更揭示，当合作同时包含易测度的表面迎合与难测度的真诚关怀时，强考核必然抽干难测度维度的投入。正因如此，Baker, Gibbons & Murphy (2002) 发展的**关系契约理论（Relational Contracts）**强调，高度不完全契约下的长期合作须依靠未来继续价值自执行，而非依赖高频明文清算。

但非正式关系契约一旦步入衰退，个体如何止损？Hirschman (1970) 提出**退出（Exit）、呼吁（Voice）与忠诚（Loyalty）**三元框架：忠诚鼓励个体先通过“呼吁”修复关系，但若丧失可信的“退出”底线，呼吁就会退化为单向消耗。行为决策研究反复揭示了退出阶段的认知失灵：Kahneman & Tversky (1979) 的展望理论表明亏损域的损失厌恶与风险偏好会诱导个体继续押注；Arkes & Blumer (1985) 的**沉没成本效应（Sunk Cost Effect）**说明历史投入越多，当事人越难执行前瞻性的零基评估与实物期权止损（Dixit & Pindyck, 1994）。为弥合“清醒期理性”与“危机期情绪拖延”之间的动态不一致，Elster (1979) 的**事前承诺（Pre-commitment）**机制指出，行动者应在理智状态预先绑定客观规则，从而在危机降临时避免非理性滞留。

**表 1：核心文献谱系与本文边际贡献对照**

| 学术谱系 | 代表文献 | 核心机制与结论 | 对本文框架的支撑 | 遗留盲区与本文切入点 |
| :--- | :--- | :--- | :--- | :--- |
| **一、经济学帝国主义与伦理边界** | Becker (1976, 1981); Lazear (2000); Mäki (2009); Fine & Milonakis (2009) | 效用最大化、家庭生产与隐性价格；帝国主义方法论约束 | 提供时间稀缺（$T=24$）、边际递减与理性退出分析起点 | 将度量视为零反身性中性工具，未建模计价对偏好的内生反噬 |
| **一、经济学帝国主义与伦理边界** | Anderson (1993); Sandel (2012); Fiske (1991); Fiske & Tetlock (1997); Tetlock (2003); Zelizer (2005); Granovetter (1985) | 表达性估值与市场腐蚀批判；CS/MP 语法与禁忌权衡；嵌入性与关联工作 | 为温情乘数 $\mu(m_t)$ 提供伦理与心理基础，打破“敌对世界”二元论 | 多停留在规范批判或定性描述，缺乏防单边剥削的可计算切换规则 |
| **二、动机挤出与古德哈特定律** | Frey & Jegen (2001); Bowles & Polanía-Reyes (2012); Bowles (2016); Gneezy & Rustichini (2000); Heyman & Ariely (2004); Fehr & Falk (2002); Bénabou & Tirole (2006) | 外在控制挤出内在动机；激励与道德不可分；社会与货币市场切换；信号稀释 | 构成命题 3 偏好通道微基础，解释 $m_t>0$ 初期信任剧烈折损 | 偏重显性货币激励与短期实验，未纳入私人心理计价与情感资本动态 |
| **二、动机挤出与古德哈特定律** | Goodhart (1975); Campbell (1979); Strathern (1997); Muller (2018); Manheim & Garrabrant (2018) | 测度成目标即失效；指标暴政；回归、极值、因果与对抗四类变体 | 构成命题 3 信息通道骨架，刻画代理指标博弈化与互信息萎缩 | 集中于宏观政策、公共审计与算法对齐，未耦合条件熵建模人际信任 |
| **三、信息经济学、关系契约与行为决策** | Spence (1973); Crawford & Sobel (1982); Shannon (1948); Holmstrom & Milgrom (1991); Baker, Gibbons & Murphy (2002) | 昂贵信号与空谈博弈；条件熵；多任务扭曲；自执行关系契约 | 说明分歧期空谈难降条件熵、强考核抽干难测度关怀、“不计较”即昂贵信号 | 默认观察解码不反作用于被观察者动机，未引入情感敞口非线性清算 |
| **三、信息经济学、关系契约与行为决策** | Hirschman (1970); Kahneman & Tversky (1979); Arkes & Blumer (1985); Dixit & Pindyck (1994); Elster (1979) | 退出—呼吁—忠诚；沉没成本与展望理论；实物期权；尤利西斯事前承诺 | 支撑命题 2 沉没成本陷阱及命题 4“事前熔断 + 先呼吁后退出”闭环 | 各工具散落于不同学科，缺少防古德哈特反噬的统一双模式福利证明 |

### 2.4 研究缺口与本文切入点

综合上述评述与表 1 的谱系对照，既有文献在回答“人际关系能否被最优定价”这一命题上存在三处亟待弥合的结构性研究缺口（Research Gaps）：

其一，**缺乏刻画计算反身性的统一动态数理框架**。新古典家庭经济学与关系契约模型普遍视信息搜集与效用核查为零摩擦的外生观察器，未能将“理性计算强度 $\kappa_t$”及其“互动暴露度 $\phi_t$”内生化为决策变量；与此同时，动机挤出与古德哈特定律虽分别刻画了偏好扭曲与指标失灵，却尚未整合进同一多期双边博弈系统中，以同时追踪超额条件熵 $\Delta H(m_t)$ 上升、温情乘数 $\mu(m_t)$ 下降与情感资本存量 $C_{\text{emo},t}$ 侵蚀的耦合放大效应。

其二，**缺乏动态风险诊断与反异化伦理的理论桥接**。经济学帝国主义支持者往往低估日常显性计价对亲密本体的腐蚀力，而经济哲学与社会学批评者虽敏锐指出了市场定价的伦理越界，却较少正视当共同体框架被单边滥用时，缺乏量化边界与零基止损机制所引发的非对称耗竭与情绪破产。两派阵营的长期割裂，亟需一个能同时容纳单边加码天花板、健康因子断崖清算与外显量化反噬的解析桥梁。

其三，**缺乏具备跨期福利占优证明的状态切换治理机制**。即便直觉上承认关系应在共同体信任与底线止损之间求得平衡，既有研究尚未在形式上证明为何必须采取“安全区默认关闭、触线即刻切换”的状态依赖双模式策略而非恒定适度算计，为何触发机制必须依托事前承诺而非临场相机抉择，亦未阐明如何通过分离计算强度 $\kappa_t$ 与暴露度 $\phi_t$ 防止风控工具异化为情感控制武器。第 3 节将针对这三项缺口构建统一动态数理模型。
