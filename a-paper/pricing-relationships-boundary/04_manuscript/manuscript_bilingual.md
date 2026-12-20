# 人际关系可以被最优定价吗？——经济学理性框架的适用边界、古德哈特定律与关系异化

*Can Interpersonal Relationships Be Optimally Priced? The Applicability Boundaries of Economic Rationality, Goodhart's Law, and Relational Alienation*

> **说明**：本文档按章节与自然段落/图表严格 1:1 逐段对齐中文正稿（`manuscript_zh.md`）与 JEBO 英文投稿稿（`manuscript_en.md`），便于双语审阅与逐句校对。

---

## 摘要 | Abstract

**[中文 · abstract.1]**

将新古典经济学与金融风控工具引入亲密及人际关系分析，面临深刻的**量化悖论（Quantification Paradox）**：理性框架虽能精准诊断单边投入耗竭、激励错配与沉没成本滞留，但将其高频、显性地嵌入日常互动却会反噬关系所依赖的信任本体。为此，本文构建统一离散时间双边动态关系模型，将时间稀缺（$T=24$）、调和平均双向流动性（$L_t$）、情感资本衰减（$\lambda$）与关系健康因子（$HF_t$）纳入内洽系统，并首次内生化“外显量化程度”$m_t = \kappa_t \phi_t$（计算强度与互动暴露度之积）以刻画度量行为的反身性。解析证明与数值仿真确立四项核心命题：（1）单边加码遭遇调和平均天花板与非对称耗竭；（2）情感衰减与情绪冲击乘数在 $HF_t=1$ 处触发非线性断崖清算，沉没成本偏差显著放大滞留福利损失；（3）在健康关系中提高 $m_t$ 会经由**古德哈特信号退化**（条件熵 $\Delta H(m_t)$ 上升）与**动机挤出**（温情乘数 $\mu(m_t)$ 下降）导致均衡福利坍塌乃至自证预言式清算；（4）相比盲目信任与全天候显性定价，以事前承诺为锚点的**状态依赖双模式治理框架**在跨期期望福利上严格占优。据此，本文建构日常信任与底线风控切换的四项伦理准则，并结合跨场景案例为界定经济理性的合法边界提供形式化依据。

**[English · abstract.1]**

Extending neoclassical economic analysis and financial risk-management tools to intimate and interpersonal relationships confronts a fundamental *quantification paradox*: whereas rational evaluation sharply diagnoses unilateral exhaustion, incentive misalignment, and sunk-cost entrapment, embedding explicit scorekeeping into everyday interaction undermines the trust that generates relational surplus. We develop a unified discrete-time dyadic dynamic model integrating time scarcity ($T = 24$), harmonic-mean bidirectional liquidity ($L_t$), emotional capital depreciation ($\lambda$), and a relational health factor ($HF_t$). Crucially, we endogenize *exposed quantification* ($m_t = \kappa_t \phi_t$)—the product of internal calculative intensity ($\kappa_t$) and interactional visibility ($\phi_t$)—to formalize the reflexivity of measurement. Analytical proofs and numerical simulations establish four core propositions: (1) unilateral investment encounters a strict harmonic-mean ceiling and drives asymmetric exhaustion; (2) emotional depreciation and multiplicative conflict shocks generate a discontinuous liquidation cliff at $HF_t = 1$, where sunk-cost bias severely amplifies exit-delay losses; (3) elevating $m_t$ within healthy relationships erodes equilibrium welfare simultaneously through *Goodhart signal degradation* (rising conditional entropy $\Delta H(m_t)$) and *motivational crowding-out* (declining relational multiplier $\mu(m_t)$), potentially triggering self-fulfilling liquidation; and (4) a pre-committed *state-contingent dual-mode governance* regime strictly dominates both blind trust and continuous explicit pricing—raising intertemporal expected welfare by $+69.64\%$ over blind trust and $+653.74\%$ over continuous pricing in Monte Carlo simulations. Drawing on these results, we derive four normative principles that delineate when everyday trust should prevail and when bottom-line risk controls must activate.

---

**[中文 · abstract.2]**

**关键词**：经济学帝国主义；古德哈特定律；动机挤出；关系异化；健康因子；双模式治理

**[English · abstract.2]**

**Keywords**: Economics Imperialism; Goodhart's Law; Motivational Crowding-Out; Relational Alienation; Health Factor; Dual-Mode Governance

**JEL Classification**: D01, D82, D83, D91, Z13

---

## 1 引言 | 1. Introduction

### 1.1 现实悖论与问题提出 | 1.1 The Empirical Paradox and Research Motivation

**[中文 · 1.1.1]**

自 Becker (1976, 1981) 将偏好稳定、约束最大化与市场均衡范式系统引入婚姻、家庭与社会互动以来，Lazear (2000) 所称的“经济学帝国主义（Economics Imperialism）”深刻重塑了社会科学对人际关系的分析方式。在时间高度稀缺（$T=24$）的当代社会，面对情感内耗、单边投入失衡与“断崖式决裂”，借用边际分析、激励相容、沉没成本剥离、实物期权与信用清算阈值等工具进行关系诊断，具有极强的解释力与实践解放力——它能帮助陷入长期透支的个体识别非理性滞留并及时止损。

**[English · 1.1.1]**

Since Becker (1976, 1981) extended stable preferences, constrained optimization, and equilibrium analysis to marriage, household allocation, and altruism, what Lazear (2000) termed "economics imperialism" has reshaped how the social sciences study interpersonal behavior. Under binding time scarcity ($T = 24$), individuals across intimate partnerships, workplace collaborations, and long-term friendships routinely face emotional exhaustion, asymmetric effort, and cliff-edge relational breakdown. In such distressed ties, tools from microeconomics and financial risk management—diminishing marginal returns, incentive compatibility, sunk-cost separation, real options, and solvency thresholds—offer sharp diagnostic leverage, helping trapped actors recognize irrational persistence and execute timely stop-loss exits.

---

**[中文 · 1.1.2]**

然而，这种工具理性在现实中面临一个根本性的**量化悖论（Quantification Paradox）**：为什么许多深谙博弈论与成本收益核算的个体，一旦将理性度量高频、显性地嵌入日常人际互动（如公开计量回复时长、核对付出对等率或设定情感绩效指标），不仅难以实现“关系效用最大化”，反而往往加速信任瓦解与情感异化？在日常经验中，显性打分常将互动推向两种病态：要么对方学会“按标准表演”，形式指标达标而真意荡然无存；要么原本基于默契的长期互惠骤然降温，沦为斤斤计较的即时交易。其根源在于社会互动中特有的**计算反身性（Reflexivity of Measurement）**：在高度依赖内在动机与非正式默契的亲密关系中，度量行为绝非无摩擦的中性观察器，而是会内生改写博弈规则与心理框架。在信息维度，代理指标一旦被显性化为控制目标，便会触发**古德哈特定律（Goodhart's Law）**（Goodhart, 1975; Strathern, 1997; Manheim & Garrabrant, 2018），诱使对手将精力由真实诚意转向低成本的表演性迎合，导致观测信号失真；在偏好维度，显性计价经由**动机挤出效应（Motivational Crowding-Out）**（Frey & Jegen, 2001; Bowles, 2016）将互动框架由“共同体共享”降维为“市场定价”（Fiske, 1991），从本体上腐蚀关系温情（Anderson, 1993; Sandel, 2012）。由此，核心设问不再是“经济学能否分析关系”，而是**经济理性在人际关系中的合法适用边界究竟位于何处？**

**[English · 1.1.2]**

Yet instrumental rationality confronts a pervasive *quantification paradox*: why do individuals well-versed in game theory and cost-benefit accounting often accelerate alienation once they embed explicit scorekeeping into daily interaction? Tracking response latency, auditing reciprocity ratios, or imposing explicit benchmarks on affection rarely optimizes relational surplus. Instead, overt measurement tends to push ties toward one of two pathologies: either counterparts engage in performative gaming—hitting observable metrics while withdrawing genuine care—or long-horizon reciprocity unravels into short-horizon spot exchange. The underlying mechanism is the *reflexivity of measurement* inherent in social life. Unlike physical systems or standardized commodity markets where observation approximates a frictionless, neutral gauge, explicit valuation in trust-intensive ties endogenously alters both the strategic game and its psychological framing. Along the information channel, elevating proxy indicators into explicit control targets triggers *Goodhart's Law* (Goodhart, 1975; Strathern, 1997; Manheim and Garrabrant, 2018), inducing counterparts to divert effort from unobservable commitment toward low-cost signal jamming and performative compliance. Along the preference channel, overt pricing triggers *motivational crowding-out* (Frey and Jegen, 2001; Bowles, 2016), shifting the interactional grammar from "communal sharing" to "market pricing" (Fiske, 1991) and corroding intrinsic relational value (Anderson, 1993; Sandel, 2012). The central scientific question is therefore not whether economics *can* model interpersonal ties, but *where the legitimate applicability boundaries of economic rationality lie*.

---

### 1.2 核心论点与研究问题 | 1.2 Core Thesis and Research Questions

**[中文 · 1.2.1]**

本文的核心论点是：**经济学理性框架在人际关系中的合法功能并非日常互动的“最优定价器”，而是危机边界的“底线风控仪”**。在健康稳态下，高频显性计价必然带来内生福利损耗甚至诱发“自证预言式清算（Self-Fulfilling Liquidation）”；而在结构性恶化情境下，完全排斥理性核算的盲目信任同样会酿成沉没成本滞留与情绪破产。因此，跨期最优治理并非静态折中的“适度算计”，而是以**事前承诺（Pre-commitment）**（Elster, 1979）为锚点的**状态依赖双模式治理（State-Contingent Dual-Mode Governance）**——安全区主动关闭计算，触及客观底线熔断器时果断切换至内部风控与零基退出。

**[English · 1.2.1]**

Our central thesis is straightforward: *in interpersonal relationships, economic rationality functions legitimately not as an everyday pricing engine, but as a crisis-boundary risk monitor.* In healthy steady states, continuous explicit pricing imposes a strictly positive crowding-out and signal-degradation tax and can even induce *self-fulfilling liquidation*. Conversely, under structural deterioration, blind trust that categorically rejects rational auditing exposes actors to severe sunk-cost entrapment and emotional insolvency. Optimal intertemporal governance therefore consists not of a static compromise ("moderate ongoing calculation"), but of a *state-contingent dual-mode governance* regime anchored in *pre-commitment* (Elster, 1979): actors deliberately deactivate explicit calculation within the safety zone—preserving deliberate relational slack—and switch decisively to private risk auditing and zero-base exit only when ex-ante objective circuit breakers are tripped.

---

**[中文 · 1.2.2]**

围绕该论点，本文依次回答三个研究问题：（1）**统一诊断建模**：能否将双向流动性、健康因子、激励相容、零基测试、情绪风险敞口与时间衰减收敛为公理化的离散时间动态系统，形式化刻画单边加码失灵与非线性断崖清算？（2）**反身性双通道机制**：如何内生化外显量化程度 $m_t = \kappa_t \phi_t$，从条件熵上升与动机挤出两条独立通道严格证明量化反噬效应及临界崩溃阈值？（3）**规范边界建构**：在跨期期望福利准则下，状态依赖双模式治理在何种条件下严格帕累托占优于盲目信任与全天候定价，并应遵循怎样的伦理切换准则？

**[English · 1.2.2]**

Three progressive research questions structure our analysis. First, *unified diagnostic modeling*: can ad hoc economic and financial metaphors—bidirectional liquidity, health factors, incentive compatibility, zero-base testing, emotional exposure, and capital depreciation—be consolidated into an axiomatic discrete-time dynamic system that explains unilateral exhaustion and discontinuous cliff-edge liquidation? Second, *dual-channel measurement reflexivity*: how does endogenizing exposed quantification ($m_t = \kappa_t \phi_t$) jointly generate rising conditional entropy and motivational crowding-out, and when does overt scorekeeping trigger self-fulfilling collapse? Third, *normative boundaries and optimal switching*: under what conditions does pre-committed state-contingent dual-mode governance strictly dominate both blind trust and continuous explicit pricing in intertemporal expected welfare, and what operational rules should govern mode transitions?

---

### 1.3 研究方法、核心贡献与结构安排 | 1.3 Methodology, Marginal Contributions, and Paper Structure

**[中文 · 1.3.1]**

本文综合采用跨学科文献批判、动态博弈与信息论建模、Python 数值仿真及结构化案例分析四种方法：首先从三条学术谱系凝练计算反身性的理论缺口，继而依托纳什均衡、动态规划与 Shannon (1948) 高斯信道定理完成统一模型与四项核心命题的严格解析证明，再通过数值仿真与蒙特卡洛实验检验非线性相变与跨期福利稳健性，最后落地为规范准则与多场景案例剖析。

**[English · 1.3.1]**

Methodologically, this paper integrates four complementary pillars: interdisciplinary literature synthesis, dynamic game-theoretic and Gaussian-channel information-theoretic modeling (Shannon, 1948), numerical simulations with Monte Carlo policy comparisons, and structured cross-context applications. We first distill the theoretical blind spots across three scholarly traditions, then derive closed-form proofs for four propositions via Nash equilibrium analysis, discrete-time dynamics, and Bellman value equations, verify nonlinear phase transitions and comparative statics numerically, and translate our formal findings into actionable governance rules across heterogeneous relational settings.

---

**[中文 · 1.3.2]**

本文的边际学术贡献集中于三个方面：第一，**建模创新**，首次将理性计算分解为内心风控强度 $\kappa_t$ 与互动暴露度 $\phi_t$，以乘积 $m_t = \kappa_t \phi_t$ 耦合高斯信道条件熵 $\Delta H(m_t)$ 与动机挤出乘数 $\mu(m_t)$，打破既有模型“零成本外生观察”的隐含假设；第二，**范式桥接**，既为经济哲学关于“市场腐蚀亲密”的规范批判提供严格数理微观基础，又弥补其忽视“单边情感剥削与非理性滞留”的实践盲区；第三，**治理建构**，在形式上证明事前承诺双模式策略的福利占优性，并提出“默认关闭”“事前熔断”“非对称透明度（$\phi$-Control）”与“退出尊严”四项可操作规范准则。

**[English · 1.3.2]**

The paper offers three marginal contributions to behavioral economics and economic philosophy. First, *modeling innovation*: by decomposing rational auditing into internal calculative intensity ($\kappa_t$) and interactional visibility ($\phi_t$), and coupling their product $m_t = \kappa_t \phi_t$ simultaneously to Gaussian-channel excess conditional entropy $\Delta H(m_t)$ and a convex crowding-out multiplier $\mu(m_t)$, we relax the standard premise that observation and valuation are frictionless exogenous instruments. Second, *interdisciplinary bridging*: our model supplies a formal microfoundation for philosophical and sociological critiques of market encroachment on intimacy while addressing their practical blind spot—unilateral exploitation and sunk-cost entrapment in deteriorating ties. Third, *governance design*: we formally prove the intertemporal welfare dominance of pre-committed dual-mode governance and articulate four operational normative rules—*Default-Off Rationality*, *Ex-Ante Circuit Breakers*, *Asymmetric Visibility ($\phi$-Control)*, and *Dignified Exit*.

---

**[中文 · 1.3.3]**

全文结构如下：第 2 节评述三条学术谱系并凝练研究缺口；第 3 节构建统一动态数理模型并陈述四个核心命题（完整解析证明见文末数学附录）；第 4 节开展基准参数标定与四组数值仿真验证；第 5 节建构双模式治理的伦理框架并回应方法论反驳；第 6 节结合职场合伙、长期亲密关系与长期友情三类案例检验治理边界的场景异质性；第 7 节总结全文并展望实验检验路径。

**[English · 1.3.3]**

The remainder of the paper proceeds as follows. Section 2 reviews three core scholarly lineages and pinpoints existing research gaps. Section 3 constructs the unified dynamic model and states Propositions 1–4 alongside their economic intuition and proof sketches (full formal proofs appear in the Mathematical Appendix). Section 4 presents benchmark parameter calibration and four numerical simulation experiments. Section 5 develops the normative dual-mode governance framework and addresses four methodological and ethical objections. Section 6 evaluates boundary heterogeneity across workplace co-founding partnerships, long-term intimate relationships, and long-term friendships. Section 7 concludes and outlines testable experimental designs.

---

## 2 文献综述与学术定位 | 2. Literature Review and Conceptual Positioning

**[中文 · 2.1]**

为精确锚定本文的理论坐标，本节沿着“经济学帝国主义与伦理边界”“动机挤出与古德哈特定律”“信息经济学、关系契约与行为止损决策”三条学术谱系展开批判性评述，并通过表 1 明确既有研究盲区与本文的切入点。

**[English · 2.1]**

To anchor our analytical framework, this section critically synthesizes three intersecting scholarly lineages—(i) economics imperialism and the ethical boundaries of intimacy, (ii) motivational crowding-out and Goodhart's Law, and (iii) information economics, relational contracts, and behavioral stop-loss decisions—before mapping their respective contributions and blind spots in Table 1.

---

### 2.1 经济学帝国主义与亲密关系的伦理边界 | 2.1 Economics Imperialism and the Ethical Boundaries of Intimacy

**[中文 · 2.1.1]**

将理性选择工具系统拓展至家庭与亲密互动始于 Becker (1976, 1981)。Becker 认为经济学方法的普适性在于以偏好稳定、稀缺资源约束与均衡分析穿透表层叙事，揭示婚姻分工、情感投入与利他行为背后的隐性价格与机会成本。Lazear (2000) 将这一强调数理抽象与效率评估的跨界扩张概括为“经济学帝国主义”，肯定其在识别激励错配与搭便车方面的分析锐度。对于深陷长期耗竭关系的个体而言，时间预算约束（$T=24$）与边际收益递减确实构成极具解放力的病理诊断视角。

**[English · 2.1.1]**

The systematic extension of rational-choice theory to family and intimate life began with Becker (1976, 1981), who contended that economics is defined not by monetary subject matter but by a unified analytical approach grounded in stable preferences, resource scarcity, and equilibrium behavior. Within this paradigm, mate selection, household production, and altruism are analyzed through shadow prices and comparative advantage. Lazear (2000) characterized this expansion across the social sciences as "economics imperialism," emphasizing its analytical precision in exposing hidden opportunity costs, free-riding, and incentive misalignment. For individuals trapped in chronically depleting ties, constraints such as fixed daily time budgets ($T = 24$) and diminishing marginal returns indeed supply liberating diagnostic clarity.

---

**[中文 · 2.1.2]**

然而，科学哲学、规范伦理学与经济社会学对这一扩张施加了严厉的边界反思。在方法论层面，Mäki (2009) 指出经济学帝国主义须满足“本体论契合”与“认识论增益”双重约束，否则便沦为忽视质性语境的模型霸权（Fine & Milonakis, 2009）。在规范伦理学层面，Anderson (1993) 提出**表达性估值理论（Expressive Theory of Value）**，主张爱、友谊与忠诚的价值内在于非工具性的尊重表达，不可被还原为单一可通约标量效用；Sandel (2012) 进一步区分针对市场化的“公平性批判”与**腐蚀性批判（Corruption Objection）**，强调即便双方地位平等，对某些非市场善品明码标价本身就会改变其内在含义，使其降格变质。

**[English · 2.1.2]**

Nevertheless, philosophers of science, normative ethicists, and economic sociologists have articulated incisive constraints on this expansion. Methodologically, Mäki (2009) argued that economics imperialism is legitimate only when it satisfies both *ontological* constraints (respecting the constitutive nature of the target domain) and *epistemological* constraints (yielding genuine explanatory gain), failing which it degenerates into unreflective model hegemony (Fine and Milonakis, 2009). In normative ethics, Anderson (1993) advanced an *expressive theory of value*, maintaining that relational goods such as love, friendship, and loyalty cannot be reduced to a single commensurable scalar utility because their value is constituted by non-instrumental modes of respect and valuation. Sandel (2012) sharpened this critique by distinguishing the *fairness objection* to commodification from the *corruption objection*: even under equal bargaining power, pricing certain non-market goods alters their intrinsic meaning and degrades the very practice being valued.

---

**[中文 · 2.1.3]**

认知心理学与经济社会学为上述伦理直觉提供了经验基础。Fiske (1991) 的**关系模型理论（Relational Models Theory）**将人类社会互动归纳为四种基本语法：**共同体共享（Communal Sharing, CS）**、权威排序、平等匹配与**市场定价（Market Pricing, MP）**。Fiske & Tetlock (1997) 与 Tetlock (2003) 的**禁忌权衡（Taboo Trade-offs）**实验表明，当行动者试图用 MP 语法度量本属 CS 领域的亲密忠诚时，会触发强烈的道德愤怒与信任坍塌。不过，经济社会学并未陷入“情感与经济绝对隔离”的简单二元论：Granovetter (1985) 揭示经济行动始终嵌入于社会信任网络，Zelizer (2005) 更借**关联工作（Relational Work）**批判了“敌对世界（Hostile Worlds）”教条，指出人们日常正是通过精细的符号与边界划分使经济核算与亲密纽带共存。尽管如此，哲学与社会学文献多止步于防范市场侵蚀或定性描述边界协商，鲜少正面回答：**当 CS 框架遭到长期单边滥用时，缺乏形式化风控边界的纯共同体伦理如何避免善良一方沦为自我透支的牺牲品？**

**[English · 2.1.3]**

Cognitive psychology and economic sociology substantiate these philosophical insights. Fiske (1991) proposed *Relational Models Theory*, classifying human social coordination into four elementary grammars: *Communal Sharing* (CS), *Authority Ranking*, *Equality Matching*, and *Market Pricing* (MP). Experimental studies of *taboo trade-offs* by Fiske and Tetlock (1997) and Tetlock (2003) demonstrate that applying MP metrics to sacred values or intimate loyalties governed by CS rules provokes acute moral outrage and trust collapse. Crucially, however, economic sociology rejects a naive dichotomy separating affection from calculation. Granovetter (1985) established that economic action is continuously embedded in networks of interpersonal trust, and Zelizer (2005) dismantled the "hostile worlds" doctrine by documenting how actors perform ongoing *relational work*—deploying differentiated media, symbols, and boundaries so that economic accounting and intimate ties coexist legitimately. Yet philosophical and sociological scholarship largely focuses on curbing market encroachment or describing boundary negotiation qualitatively, leaving an equally urgent question unanswered: *when communal sharing norms are persistently exploited by one party, how can pure relational ethics protect the generous actor from asymmetric exhaustion without a formalized stop-loss boundary?*

---

### 2.2 动机挤出、古德哈特定律与指标异化 | 2.2 Motivational Crowding-Out, Goodhart's Law, and Metric Alienation

**[中文 · 2.2.1]**

行为经济学与信息治理文献进一步从**偏好通道**与**信息通道**揭示了显性量化反噬合作均衡的微观机理。

**[English · 2.2.1]**

Behavioral economics and governance scholarship unpack the micro-level channels—operating through preferences and information—through which explicit quantification endogenously undermines cooperation.

---

**[中文 · 2.2.2]**

在偏好通道，Frey & Jegen (2001) 提出的**动机挤出理论（Motivation Crowding Theory）**表明，当外部奖惩、核算或监控被感知为“控制性（Controlling）”而非支持性时，会系统性瓦解当事人的内在亲社会动机。Bowles & Polanía-Reyes (2012) 与 Bowles (2016) 指出，经济激励与道德偏好之间存在显著的“不可分性（Non-separability）”：显性度量规则本身即在传递关于互动规范的框架信号，从而直接抑制道德与利他偏好的激活。Gneezy & Rustichini (2000) 的托儿所迟到罚款实验证实了“罚款即价格（A Fine is a Price）”——引入小额罚款反而推高家长迟到率，且取消罚款后规范难以复原，展现出剧烈的框架切换滞后性；Heyman & Ariely (2004) 在“两个市场的故事”中同样发现，社会市场中的努力供给高于低额报酬的货币市场。在微观理论层面，Fehr & Falk (2002) 分析了互惠偏好与控制感知的交互，Bénabou & Tirole (2006) 则证明显性激励会造成**信号稀释（Signal Dilution）**，使外显功利动机污染纯粹善意行为的声誉信号，进而抑制高诚意者的真实投入。

**[English · 2.2.2]**

Along the preference channel, *Motivation Crowding Theory* (Frey and Jegen, 2001) demonstrates that external incentives, auditing, or monitoring erode intrinsic prosocial motivation whenever they are perceived as *controlling* rather than supportive. Reviewing extensive experimental evidence, Bowles and Polanía-Reyes (2012) and Bowles (2016) refuted the standard *separability assumption* between economic incentives and moral preferences: explicit incentive or scoring schemes convey framing signals about the governing social norm, frequently displacing civic and altruistic motives. In a landmark field study, Gneezy and Rustichini (2000) showed that introducing a modest monetary fine for late daycare pickups *increased* tardiness ("a fine is a price") by replacing parental guilt with a market transaction—and crucially, removing the fine did not restore prior compliance, revealing sharp hysteresis in frame switching. Similarly, Heyman and Ariely (2004) contrasted "social markets" with "monetary markets," demonstrating that unpaid or non-monetarily thanked participants exerted greater effort than those offered small cash payments. Micro-theoretically, Fehr and Falk (2002) analyzed how perceived control interacts with reciprocity, while Bénabou and Tirole (2006) formalized *signal dilution* (overjustification): attaching explicit rewards or scores to prosocial acts contaminates the reputational signal of pure goodwill, discouraging genuinely altruistic types from contributing.

---

**[中文 · 2.2.3]**

在信息通道，量化考核的失灵体现为**古德哈特定律（Goodhart's Law）**。Goodhart (1975) 在货币管理研究中指出，任何统计规律一旦被用于控制目的便会趋于崩溃；Campbell (1979) 同期提出定性平行的坎贝尔定律，警示用于决策考核的量化指标必将扭曲其本欲测度的社会过程；Strathern (1997) 将其凝练为“当一项测度成为目标，它就不再是一个好的测度”，而 Muller (2018) 在《指标的暴政》中进一步展示了高频定量审计如何引发数据粉饰与目标置换。Manheim & Garrabrant (2018) 将该定律系统划分为**回归型（Regressional）**、**极值型（Extremal）**、**因果型（Causal）**与**对抗型（Adversarial）**四类变体。映射到人际关系中，若一方将联系频次、付出金额或表态时长等可见代理指标显性化为评分目标，便会同时激活因果型与对抗型古德哈特效应：对手迅速将精力由难以观测的真实承诺（$\theta_i$）转向低成本的“刷指标”表演，导致信号与诚意彻底脱钩。然而，既有动机挤出研究主要聚焦于组织与公共领域的**货币激励**，古德哈特文献则偏重政策审计与算法对齐，将二者耦合进私人双边关系的非货币认知计价模型仍是理论空白。

**[English · 2.2.3]**

Along the information channel, metric-driven distortion is epitomized by *Goodhart's Law*. Observing UK monetary policy, Goodhart (1975) warned that any observed statistical regularity tends to collapse once pressure is placed upon it for control purposes. Independently, Campbell (1979) formulated Campbell's Law in program evaluation, noting that the more a quantitative social indicator is used for high-stakes decision-making, the more it is subject to corruption pressures and distorts the underlying social process. Strathern (1997) distilled the principle into its canonical formulation—"when a measure becomes a target, it ceases to be a good measure"—while Muller (2018) documented across healthcare, education, and corporate management how the "tyranny of metrics" fosters gaming, short-termism, and goal displacement. Advancing formal taxonomy, Manheim and Garrabrant (2018) categorized Goodhart failure into four mechanisms: *regressional*, *extremal*, *causal*, and *adversarial*. Translated to dyadic relationships, elevating observable proxies (such as message frequency, gift expenditure, or scripted reassurance) into explicit evaluation targets activates both causal and adversarial Goodhart effects: counterparts reallocate limited effort away from unobservable true commitment ($\theta_i$) toward low-cost performative compliance, severing the statistical link between observed behavior and underlying reliability. Yet motivational crowding-out studies center predominantly on *monetary* incentives in organizational or public settings, while Goodhart analyses focus on macro policy, institutional KPIs, and AI alignment; integrating both mechanisms into non-monetary cognitive pricing within private dyadic ties remains unexplored.

---

### 2.3 信息经济学、关系契约与行为止损决策 | 2.3 Information Economics, Relational Contracts, and Behavioral Stop-Loss Decisions

**[中文 · 2.3.1]**

第三条学术谱系从不完全契约与行为偏差视角说明，为何彻底抛弃理性边界同样不可行。在信息经济学中，对方真实承诺不可直接观测：Spence (1973) 的信号博弈表明只有具备差异化成本的行动才能传递可信信息；相反，Crawford & Sobel (1982) 的空谈博弈（Cheap Talk）证明当利益偏好偏离时，零成本言语承诺无法降低信息论意义上的条件熵 $H(\theta \mid Y)$（Shannon, 1948）。Holmstrom & Milgrom (1991) 的多任务代理模型更揭示，当合作同时包含易测度的表面迎合与难测度的真诚关怀时，强考核必然抽干难测度维度的投入。正因如此，Baker, Gibbons & Murphy (2002) 发展的**关系契约理论（Relational Contracts）**强调，高度不完全契约下的长期合作须依靠未来继续价值自执行，而非依赖高频明文清算。

**[English · 2.3.1]**

Our third scholarly lineage highlights why abandoning rational boundaries altogether is equally untenable in the presence of asymmetric information, incomplete contracting, and behavioral exit biases. Because a partner's true commitment type is unobservable, Spence (1973) established that credible signaling requires actions carrying differential marginal costs. Conversely, Crawford and Sobel (1982) demonstrated in their *cheap talk* framework that when parties' preferences diverge significantly, costless verbal assurances convey no credible information—leaving the receiver's Bayesian uncertainty, formally measured by Shannon (1948) conditional entropy $H(\theta \mid Y)$, unresolved. Moreover, Holmstrom and Milgrom (1991) showed in their multitask principal–agent model that when cooperation blends easily measurable tasks (surface compliance) with hard-to-measure dimensions (genuine empathy and long-run loyalty), high-powered monitoring of measurable proxies systematically crowds out effort on unmeasurable core dimensions. Accordingly, *relational contract theory* (Baker, Gibbons, and Murphy, 2002) demonstrates that under severe contractual incompleteness, durable cooperation relies on self-enforcing informal agreements sustained by the future continuation value ("shadow of the future") rather than continuous formal settlement.

---

**[中文 · 2.3.2]**

但非正式关系契约一旦步入衰退，个体如何止损？Hirschman (1970) 提出**退出（Exit）、呼吁（Voice）与忠诚（Loyalty）**三元框架：忠诚鼓励个体先通过“呼吁”修复关系，但若丧失可信的“退出”底线，呼吁就会退化为单向消耗。行为决策研究反复揭示了退出阶段的认知失灵：Kahneman & Tversky (1979) 的展望理论表明亏损域的损失厌恶与风险偏好会诱导个体继续押注；Arkes & Blumer (1985) 的**沉没成本效应（Sunk Cost Effect）**说明历史投入越多，当事人越难执行前瞻性的零基评估与实物期权止损（Dixit & Pindyck, 1994）。为弥合“清醒期理性”与“危机期情绪拖延”之间的动态不一致，Elster (1979) 的**事前承诺（Pre-commitment）**机制指出，行动者应在理智状态预先绑定客观规则，从而在危机降临时避免非理性滞留。

**[English · 2.3.2]**

Informal relational contracts, however, are vulnerable to structural decay. Hirschman (1970) framed responses to relational or organizational decline through *Exit, Voice, and Loyalty*: loyalty encourages actors to invest in *voice* (constructive repair) before abandoning a tie, yet without a credible *exit* boundary, voice loses its disciplining force and degenerates into unilateral absorption of mistreatment. Behavioral decision research documents why timely exit routinely fails: under Prospect Theory (Kahneman and Tversky, 1979), loss aversion and risk-seeking in the loss domain drive actors to gamble on recovery rather than realize emotional losses, while the *sunk cost effect* (Arkes and Blumer, 1985) traps individuals into escalating commitment to justify irrecoverable past investments, violating forward-looking real-options stop-loss rules (Dixit and Pindyck, 1994). To resolve this intertemporal inconsistency between sober ex-ante judgment and emotionally hijacked ex-post hesitation, Elster (1979) analyzed *pre-commitment* (illustrated by Ulysses binding himself to the mast before hearing the Sirens): boundedly rational agents preserve autonomy by binding themselves to objective decision rules while still clear-headed.

---

**[中文 · 2.3.3]**

**表 1：核心文献谱系与本文边际贡献对照**
| 学术谱系 | 代表文献 | 核心机制与结论 | 对本文框架的支撑 | 遗留盲区与本文切入点 |
| :--- | :--- | :--- | :--- | :--- |
| **一、经济学帝国主义与伦理边界** | Becker (1976, 1981); Lazear (2000); Mäki (2009); Fine & Milonakis (2009) | 效用最大化、家庭生产与隐性价格；帝国主义方法论约束 | 提供时间稀缺（$T=24$）、边际递减与理性退出分析起点 | 将度量视为零反身性中性工具，未建模计价对偏好的内生反噬 |
| **一、经济学帝国主义与伦理边界** | Anderson (1993); Sandel (2012); Fiske (1991); Fiske & Tetlock (1997); Tetlock (2003); Zelizer (2005); Granovetter (1985) | 表达性估值与市场腐蚀批判；CS/MP 语法与禁忌权衡；嵌入性与关联工作 | 为温情乘数 $\mu(m_t)$ 提供伦理与心理基础，打破“敌对世界”二元论 | 多停留在规范批判或定性描述，缺乏防单边剥削的可计算切换规则 |
| **二、动机挤出与古德哈特定律** | Frey & Jegen (2001); Bowles & Polanía-Reyes (2012); Bowles (2016); Gneezy & Rustichini (2000); Heyman & Ariely (2004); Fehr & Falk (2002); Bénabou & Tirole (2006) | 外在控制挤出内在动机；激励与道德不可分；社会与货币市场切换；信号稀释 | 构成命题 3 偏好通道微基础，解释 $m_t>0$ 初期信任剧烈折损 | 偏重显性货币激励与短期实验，未纳入私人心理计价与情感资本动态 |
| **二、动机挤出与古德哈特定律** | Goodhart (1975); Campbell (1979); Strathern (1997); Muller (2018); Manheim & Garrabrant (2018) | 测度成目标即失效；指标暴政；回归、极值、因果与对抗四类变体 | 构成命题 3 信息通道骨架，刻画代理指标博弈化与互信息萎缩 | 集中于宏观政策、公共审计与算法对齐，未耦合条件熵建模人际信任 |
| **三、信息经济学、关系契约与行为决策** | Spence (1973); Crawford & Sobel (1982); Shannon (1948); Holmstrom & Milgrom (1991); Baker, Gibbons & Murphy (2002) | 昂贵信号与空谈博弈；条件熵；多任务扭曲；自执行关系契约 | 说明分歧期空谈难降条件熵、强考核抽干难测度关怀、“不计较”即昂贵信号 | 默认观察解码不反作用于被观察者动机，未引入情感敞口非线性清算 |
| **三、信息经济学、关系契约与行为决策** | Hirschman (1970); Kahneman & Tversky (1979); Arkes & Blumer (1985); Dixit & Pindyck (1994); Elster (1979) | 退出—呼吁—忠诚；沉没成本与展望理论；实物期权；尤利西斯事前承诺 | 支撑命题 2 沉没成本陷阱及命题 4“事前熔断 + 先呼吁后退出”闭环 | 各工具散落于不同学科，缺少防古德哈特反噬的统一双模式福利证明 |

**[English · 2.3.3]**

**Table 1: Core Literature Lineages and Marginal Contributions of This Study**
| Academic Lineage | Representative Studies | Core Mechanisms and Findings | Theoretical Foundation for This Study | Remaining Blind Spots and Our Entry Point |
| :--- | :--- | :--- | :--- | :--- |
| **1. Economics Imperialism & Ethical Boundaries** | Becker (1976, 1981); Lazear (2000); Mäki (2009); Fine and Milonakis (2009) | Constrained utility maximization, household production, shadow prices; methodological limits of imperialism | Provides formal entry point for time scarcity ($T = 24$), diminishing returns, and rational exit | Treats measurement as a frictionless, neutral observer, omitting endogenous feedback of pricing on preferences |
| **1. Economics Imperialism & Ethical Boundaries** | Anderson (1993); Sandel (2012); Fiske (1991); Fiske and Tetlock (1997); Tetlock (2003); Zelizer (2005); Granovetter (1985) | Expressive valuation and corruption objection; CS/MP relational grammars and taboo trade-offs; embeddedness and relational work | Microfounds the crowding-out multiplier $\mu(m_t)$ and moves beyond static "hostile worlds" dualism | Largely normative or qualitative; neglects asymmetric exploitation under unguarded CS norms and lacks formal switching rules |
| **2. Motivational Crowding-Out & Goodhart's Law** | Frey and Jegen (2001); Bowles and Polanía-Reyes (2012); Bowles (2016); Gneezy and Rustichini (2000); Heyman and Ariely (2004); Fehr and Falk (2002); Bénabou and Tirole (2006) | External control crowds out intrinsic motivation; incentive–morality non-separability; social vs. monetary market shifts; signal dilution | Establishes the preference channel of Proposition 3, explaining steep initial trust loss as $m_t$ turns positive | Focuses on overt monetary incentives and static experiments; omits private psychological pricing and dynamic emotional capital |
| **2. Motivational Crowding-Out & Goodhart's Law** | Goodhart (1975); Campbell (1979); Strathern (1997); Muller (2018); Manheim and Garrabrant (2018) | Measures fail when targeted; metric tyranny; regressional, extremal, causal, and adversarial Goodhart variants | Establishes the information channel of Proposition 3, modeling proxy gaming and mutual-information decay | Centered on macro policy, institutional audits, and AI alignment; uncoupled from conditional entropy in dyadic trust |
| **3. Information Economics, Relational Contracts & Stop-Loss** | Spence (1973); Crawford and Sobel (1982); Shannon (1948); Holmstrom and Milgrom (1991); Baker, Gibbons, and Murphy (2002) | Costly signaling and cheap talk; conditional entropy; multitask distortion; self-enforcing relational contracts | Explains why cheap talk fails under divergence, strong auditing drains care, and everyday non-calculation acts as a costly signal | Assumes observer decoding does not reactively alter counterpart motivation; lacks nonlinear emotional liquidation |
| **3. Information Economics, Relational Contracts & Stop-Loss** | Hirschman (1970); Kahneman and Tversky (1979); Arkes and Blumer (1985); Dixit and Pindyck (1994); Elster (1979) | Exit–voice–loyalty; prospect theory and sunk-cost bias; real-options exit; Ulysses pre-commitment | Underpins Proposition 2 sunk-cost entrapment and Proposition 4 ex-ante circuit-breaker + voice-before-exit architecture | Mechanisms remain fragmented across disciplines without a unified anti-Goodhart dual-mode welfare proof |

---

### 2.4 研究缺口与本文切入点 | 2.4 Research Gaps and Theoretical Positioning

**[中文 · 2.4.1]**

综合上述评述与表 1 的谱系对照，既有文献在回答“人际关系能否被最优定价”这一命题上存在三处亟待弥合的结构性研究缺口（Research Gaps）：

**[English · 2.4.1]**

Synthesizing these three traditions and Table 1 exposes three structural *research gaps* concerning whether interpersonal relationships can be optimally priced.

---

**[中文 · 2.4.2]**

其一，**缺乏刻画计算反身性的统一动态数理框架**。新古典家庭经济学与关系契约模型普遍视信息搜集与效用核查为零摩擦的外生观察器，未能将“理性计算强度 $\kappa_t$”及其“互动暴露度 $\phi_t$”内生化为决策变量；与此同时，动机挤出与古德哈特定律虽分别刻画了偏好扭曲与指标失灵，却尚未整合进同一多期双边博弈系统中，以同时追踪超额条件熵 $\Delta H(m_t)$ 上升、温情乘数 $\mu(m_t)$ 下降与情感资本存量 $C_{\text{emo},t}$ 侵蚀的耦合放大效应。

**[English · 2.4.2]**

First, *existing dynamic models rarely endogenize the reflexivity of measurement*. Neoclassical family economics and relational-contract models routinely treat information gathering and payoff evaluation as frictionless exogenous instruments, leaving calculative intensity ($\kappa_t$) and interactional visibility ($\phi_t$) outside the strategic choice set. Meanwhile, motivational crowding-out and Goodhart's Law have evolved along separate tracks without being integrated into a multi-period dyadic game capable of jointly tracking rising excess conditional entropy $\Delta H(m_t)$, falling relational warmth $\mu(m_t)$, and depleting emotional capital $C_{\text{emo},t}$.

---

**[中文 · 2.4.3]**

其二，**缺乏动态风险诊断与反异化伦理的理论桥接**。经济学帝国主义支持者往往低估日常显性计价对亲密本体的腐蚀力，而经济哲学与社会学批评者虽敏锐指出了市场定价的伦理越界，却较少正视当共同体框架被单边滥用时，缺乏量化边界与零基止损机制所引发的非对称耗竭与情绪破产。两派阵营的长期割裂，亟需一个能同时容纳单边加码天花板、健康因子断崖清算与外显量化反噬的解析桥梁。

**[English · 2.4.3]**

Second, *dynamic risk diagnosis and anti-alienation ethics remain disconnected*. Proponents of economics imperialism understate how corrosive everyday explicit scorekeeping is for relational trust, whereas philosophical and sociological critics pay insufficient attention to the asymmetric exhaustion and emotional insolvency suffered when communal norms are exploited without stop-loss protection. Bridging these two camps requires a unified analytical system capable of simultaneously generating unilateral effort ceilings, discontinuous health-factor liquidation, and endogenous quantification backlash.

---

**[中文 · 2.4.4]**

其三，**缺乏具备跨期福利占优证明的状态切换治理机制**。即便直觉上承认关系应在共同体信任与底线止损之间求得平衡，既有研究尚未在形式上证明为何必须采取“安全区默认关闭、触线即刻切换”的状态依赖双模式策略而非恒定适度算计，为何触发机制必须依托事前承诺而非临场相机抉择，亦未阐明如何通过分离计算强度 $\kappa_t$ 与暴露度 $\phi_t$ 防止风控工具异化为情感控制武器。第 3 节将针对这三项缺口构建统一动态数理模型。

**[English · 2.4.4]**

Third, *the literature lacks a welfare-proven, operational state-switching governance mechanism*. Even where scholars intuitively acknowledge the need to balance communal trust against protective boundaries, existing work offers no formal proof establishing why a state-contingent dual-mode policy ("default-off in safety, immediate switch at threshold") strictly dominates constant moderate calculation, why triggers must rely on ex-ante pre-commitment rather than ad hoc discretion, or how separating internal intensity ($\kappa_t$) from external visibility ($\phi_t$) prevents risk controls from degenerating into instruments of emotional manipulation. Section 3 develops our unified dynamic model directly to close these three gaps.

---

## 3 统一动态数理模型与核心命题 | 3. A Unified Dynamic Model of Interpersonal Relationships

**[中文 · 3.1]**

在厘清经济学帝国主义与关系社会学的理论分歧后，本节构建一个内生纳入“理性计算反身性（Reflexivity of Rational Calculation）”的离散时间双边动态关系模型。本模型的核心目标并非以经济学公式替代情感体验，而是通过严格的形式化推演完成两项任务：其一，将分析人际关系时常见的经济学与金融学直觉收敛为一个逻辑自洽、可证伪的动态系统，刻画失衡关系中的单边加码失效与非线性崩塌机制；其二，将显性度量对关系本体的内生反噬引入均衡框架，为界定经济学理性的适用边界奠定数理基础。

**[English · 3.1]**

Having mapped the theoretical divide between economics imperialism and relational sociology, we now formulate a discrete-time dyadic dynamic model that endogenizes the **reflexivity of rational calculation**. Rather than substituting formal equations for lived affective experience, the model serves two analytical purposes: first, it unifies disparate economic and financial intuitions commonly invoked in relational diagnostics into a single internally consistent, falsifiable dynamic system capturing unilateral over-investment and discontinuous breakdown; second, it embeds the endogenous corrosive effect of explicit metering directly into the equilibrium structure, establishing a formal boundary for economic rationality.

---

### 3.1 从“隐喻拼贴”到统一系统：十一项概念的结构映射 | 3.1 From Ad Hoc Metaphorical Patchwork to a Unified System: Structural Mapping of Eleven Economic Concepts

**[中文 · 3.1.1]**

既有跨学科讨论在借用经济学与金融学概念剖析人际互动时，往往停留在零散的“隐喻拼贴（Metaphor Collage）”层面——例如独立谈论“情感止损”“沉没成本”或“双向奔赴”，却缺乏底层的预算约束、状态转移方程与博弈均衡将诸概念贯通起来。为克服这一理论碎片化局限，本文将关系诊断中常用的 11 个经济学、信息论与金融工程模块（4 个常驻核心层模块与 7 个按需诊断层模块）严格嵌入离散时间 $t = 0, 1, 2, \dots$ 上的统一双边动态系统（Dyadic Dynamic Relational System）。各模块在统一系统中的结构定位与形式化映射如表 2 所示。

**[English · 3.1.1]**

Interdisciplinary applications of economics and finance to interpersonal life often remain an *ad hoc metaphorical patchwork*—invoking "emotional stop-loss," "sunk costs," or "reciprocal effort" in isolation without shared budget constraints, state-transition laws, or game-theoretic equilibria to discipline their interaction. To resolve this fragmentation, we integrate eleven analytical modules from economics, information theory, and financial engineering (four core operational modules and seven on-demand diagnostic modules) into a unified **dyadic dynamic relational system** over discrete time $t = 0, 1, 2, \dots$. Table 2 maps each module's structural role and mathematical form within the system.

---

**[中文 · 3.1.2]**

**表 2：原有 11 个经济学与金融学模型在统一动态关系系统中的结构映射**
| 原分层 | 原模型名称 | 统一系统中的形式化角色 | 数学表达 |
| :--- | :--- | :--- | :--- |
| **核心层** | 双向流动性 | 互动产出函数（CES 强互补极限 $\rho = -1$） | $L_t = \frac{2 L_{A,t} L_{B,t}}{L_{A,t} + L_{B,t}}$ |
| **核心层** | 关系健康因子 | 动态偿付能力与情绪存量临界约束（阈值 $1$） | $HF_{i,t} = \frac{C_{\text{emo},i,t}}{E_{\text{act},i,t}}$ |
| **核心层** | 激励相容 | 博弈论纳什最优反应与均衡条件 | $I_{i,t}^* \in \arg\max_{I_i} \mathbb{E}[U_{i,t}(I_i, I_{-i,t}^*)]$ |
| **核心层** | 零基测试 | 剥离沉没成本 $SC_{i,t}$ 的前瞻贝尔曼继续价值判定 | $V_{\text{cont},i,t} \ge 0$（独立于 $SC_{i,t}$） |
| **诊断层** | 关系净效用 | 包含双通道反身性的单期即时效用函数 | $U_{i,t} = \mu(m_t)R_i(L_t) - \gamma_i\Delta H(m_t) - C_i(I_{i,t})$ |
| **诊断层** | 边际递减与成本凸性 | 收益与成本函数的二阶曲率假设 | $R_i'(L)>0, R_i''(L)<0;\; C_i'(I)>0, C_i''(I)>0$ |
| **诊断层** | 条件熵信息不对称 | 承诺类型 $\theta_{-i}$ 的贝叶斯不确定性与信号退化 | $\Delta H(m_t) = H(\theta_{-i}\mid Y_{-i,t}(m_t)) - H(\theta_{-i}\mid Y_{-i,t}(0))$ |
| **诊断层** | 期权价值与持有成本 | 危机预警区间留存等待的简化实物期权表征 | $V_{\text{option},t} = p_t V_{\text{future}} - C_{\text{holding},t}$ |
| **诊断层** | 情绪风险敞口 | 关系负债与情感损耗流（$HF_{i,t}$ 分母项） | $E_{\text{act},i,t} = \underline{e} + S_t D_t F_t + \omega_u\max(0, L_{i,t}-L_{-i,t}) + \omega_m m_t$ |
| **诊断层** | 时间稀缺与机会成本 | 投入预算约束与凸成本的微观经济学来源 | $I_{i,t} + I_{i,t}^{\text{alt}} \le T = 24$ |
| **诊断层** | 时间衰减 | 情感资本存量 $C_{\text{emo},i,t}$ 的自然折旧率 $\lambda$ | $C_{\text{emo},i,t+1} = e^{-\lambda}C_{\text{emo},i,t} + \Delta C_{i,t}$（可修复区间） |

**[English · 3.1.2]**

**Table 2: Structural Mapping of Eleven Economic and Financial Modules in the Unified Dynamic Relational System**
| Original Tier | Original Concept | Formal Role in the Unified System | Mathematical Representation |
| :--- | :--- | :--- | :--- |
| **Core** | Bidirectional Liquidity | Relational production technology (CES strong-complementarity limit $\rho = -1$) | $L_t = \frac{2 L_{A,t} L_{B,t}}{L_{A,t} + L_{B,t}}$ |
| **Core** | Relational Health Factor | Dynamic solvency and emotional-buffer threshold constraint (critical boundary $1$) | $HF_{i,t} = \frac{C_{\text{emo},i,t}}{E_{\text{act},i,t}}$ |
| **Core** | Incentive Compatibility | Nash best-response and equilibrium condition | $I_{i,t}^* \in \arg\max_{I_i} \mathbb{E}[U_{i,t}(I_i, I_{-i,t}^*)]$ |
| **Core** | Zero-Base Test | Forward-looking Bellman continuation criterion (net of sunk costs $SC_{i,t}$) | $V_{\text{cont},i,t} \ge 0$ (independent of $SC_{i,t}$) |
| **Diagnostic** | Relational Net Utility | Single-period payoff incorporating dual-channel reflexivity | $U_{i,t} = \mu(m_t)R_i(L_t) - \gamma_i\Delta H(m_t) - C_i(I_{i,t})$ |
| **Diagnostic** | Diminishing Returns & Convex Costs | Second-order curvature assumptions on returns and effort costs | $R_i'(L)>0, R_i''(L)<0;\; C_i'(I)>0, C_i''(I)>0$ |
| **Diagnostic** | Conditional-Entropy Information Asymmetry | Bayesian uncertainty over commitment type $\theta_{-i}$ under signal degradation | $\Delta H(m_t) = H(\theta_{-i}\mid Y_{-i,t}(m_t)) - H(\theta_{-i}\mid Y_{-i,t}(0))$ |
| **Diagnostic** | Option Value & Holding Costs | Simplified real-option criterion for waiting in a distress warning zone | $V_{\text{option},t} = p_t V_{\text{future}} - C_{\text{holding},t}$ |
| **Diagnostic** | Emotional Risk Exposure | Relational liability and emotional drain flow (denominator of $HF_{i,t}$) | $E_{\text{act},i,t} = \underline{e} + S_t D_t F_t + \omega_u\max(0, L_{i,t}-L_{-i,t}) + \omega_m m_t$ |
| **Diagnostic** | Time Scarcity & Opportunity Cost | Effort budget constraint generating strictly convex effort costs | $I_{i,t} + I_{i,t}^{\text{alt}} \le T = 24$ |
| **Diagnostic** | Temporal Decay | Natural depreciation rate $\lambda$ of emotional capital stock $C_{\text{emo},i,t}$ | $C_{\text{emo},i,t+1} = e^{-\lambda}C_{\text{emo},i,t} + \Delta C_{i,t}$ (repairable regime) |

---

**[中文 · 3.1.3]**

通过表 2 的结构化整合，原本分散的直觉概念被纳入同一套状态变量与最优决策机制之中：时间稀缺赋予投入以凸性成本；调和平均流动性决定了单期回报的战略互补性；情感资本存量与情绪风险敞口共同驱动关系健康因子的演化与非线性相变；而“外显量化程度”作为核心内生治理变量，将制度规则与关系本体的偏好、信息结构紧密耦合。

**[English · 3.1.3]**

Through the structural integration in Table 2, previously isolated intuitions are bound to a shared set of state variables and optimal decision rules: time scarcity generates convex effort costs; harmonic-mean liquidity governs the strategic complementarity of single-period payoffs; emotional capital stocks and emotional risk exposures jointly drive the evolution and nonlinear phase transition of the health factor; and "exposed quantification" serves as the central endogenous governance variable coupling institutional rules directly to the preference and information structure of the relationship.

---

### 3.2 基本设定：稀缺约束、双通道反身性与非线性清算 | 3.2 Baseline Setup: Time Scarcity, Dual-Channel Reflexivity, and Nonlinear Liquidation

**[中文 · 3.2.1]**

考虑离散时间 $t = 0, 1, 2, \dots$ 上由两位有限理性行动者 $i \in \{A, B\}$（对方记为 $-i$）构成的双边长期关系系统，双方具有共同的跨期折现因子 $\delta \in (0, 1)$。

**[English · 3.2.1]**

Consider a long-term dyadic relational system over discrete periods $t = 0, 1, 2, \dots$ populated by two boundedly rational agents $i \in \{A, B\}$ (with partner denoted $-i$) who share a common intertemporal discount factor $\delta \in (0, 1)$.

---

**[中文 · 3.2.2]**

#### （1）时间稀缺约束与双向流动性技术

**[English · 3.2.2]**

#### (1) Time Scarcity and Bidirectional Liquidity Technology

---

**[中文 · 3.2.3]**

在自然界与社会生活的硬约束下，行动者 $i$ 每期（如每日或每周期）拥有固定不变的时间与注意力总预算 $T = 24$，需在当前关系投入 $I_{i,t} \in [0, T_{\max}]$（$T_{\max} < T$ 为扣除基本生存与休息需求后的可支配上限）与替代性生活/工作/其他社交投入 $I_{i,t}^{\text{alt}}$ 之间进行配置，满足 $I_{i,t} + I_{i,t}^{\text{alt}} \le T$。由于时间不可扩张且边际替代用途的价值随投入挤占而递增，投入的机会成本函数满足严格递增与严格凸性（$C_i(0)=0,\; C_i' > 0,\; C_i'' > 0$）。在基准解析与仿真设定中，取二次凸成本形式：

**[English · 3.2.3]**

Subject to the physical scarcity of time, each agent $i$ faces a fixed per-period time and attention budget $T = 24$, allocating effective effort $I_{i,t} \in [0, T_{\max}]$ (where $T_{\max} < T$ denotes disposable capacity after basic subsistence and rest) between the relationship and alternative professional, personal, or social pursuits $I_{i,t}^{\text{alt}}$ subject to $I_{i,t} + I_{i,t}^{\text{alt}} \le T$. Because time is non-expandable and the marginal value of displaced alternatives rises with crowding out, the opportunity cost function is strictly increasing and strictly convex ($C_i(0) = 0,\; C_i' > 0,\; C_i'' > 0$). In our benchmark analytical and numerical specification, we adopt the quadratic form:

---

**[中文 · 3.2.4]**

$$C_i(I_{i,t}) = \frac{c_i}{2} I_{i,t}^2, \qquad c_i > 0$$

**[English · 3.2.4]**

$$C_i(I_{i,t}) = \frac{c_i}{2} I_{i,t}^2, \qquad c_i > 0$$

---

**[中文 · 3.2.5]**

设行动者 $i$ 的内在承诺与诚意类型为私人信息 $\theta_i \sim \mathcal{N}(\bar{\theta}, \sigma_\theta^2)$，其在第 $t$ 期向关系中释放的有效响应度为 $L_{i,t} = \psi_i I_{i,t} > 0$（基准情形标准化 $\psi_i = 1$）。借鉴多边合作生产函数，双边关系的**双向有效流动性（Bidirectional Liquidity）**由双方响应度的调和平均刻画：

**[English · 3.2.5]**

Let agent $i$'s intrinsic commitment and sincerity type be private information drawn from $\theta_i \sim \mathcal{N}(\bar{\theta}, \sigma_\theta^2)$, and let her effective single-period responsiveness be $L_{i,t} = \psi_i I_{i,t} > 0$ (normalized to $\psi_i = 1$ in the benchmark). Drawing on cooperative production theory, the **bidirectional effective liquidity** of the relationship is governed by the harmonic mean of both partners' responsiveness:

---

**[中文 · 3.2.6]**

$$L_t(L_{A,t}, L_{B,t}) = \frac{2 L_{A,t} L_{B,t}}{L_{A,t} + L_{B,t}}$$

**[English · 3.2.6]**

$$L_t(L_{A,t}, L_{B,t}) = \frac{2 L_{A,t} L_{B,t}}{L_{A,t} + L_{B,t}}$$

---

**[中文 · 3.2.7]**

在常替代弹性（CES）生产函数族中，调和平均严格对应替代弹性 $\sigma = 1/2$（即参数 $\rho = -1$）的强互补关系技术。这一形式精准捕捉了人际关系区别于普通商品消费的核心结构特征——**短板约束（Bottleneck Constraint）**：任何一方的情感撤退或冷漠（$L_{-i,t} \to 0$）都会在结构上锁死整体关系产出，无法通过另一方的单方面无限付出来线性替代。

**[English · 3.2.7]**

Within the constant elasticity of substitution (CES) family, the harmonic mean corresponds exactly to an elasticity of substitution $\sigma = 1/2$ (i.e., $\rho = -1$), capturing strong complementarity. This functional form reflects a defining structural property that distinguishes interpersonal relationships from standard market consumption—the **bottleneck constraint**: emotional withdrawal or apathy by either partner ($L_{-i,t} \to 0$) structurally caps aggregate relational output and cannot be linearly substituted by unbounded unilateral sacrifice from the other.

---

**[中文 · 3.2.8]**

#### （2）外显量化程度 $m_t = \kappa_t \phi_t$ 与双通道反身性

**[English · 3.2.8]**

#### (2) Exposed Quantification ($m_t = \kappa_t \phi_t$) and Dual-Channel Reflexivity

---

**[中文 · 3.2.9]**

本文的核心理论创新在于将“理性核算行为本身”从外生无成本的观察视角转化为内生影响关系状态的控制变量。设 $\kappa_t \in [0, 1]$ 表示行动者在第 $t$ 期启动经济学计量、收益评估与止损审计的强度，$\phi_t \in [0, 1]$ 表示该计量核算过程在双边互动中的可观测性或暴露度（例如将隐性心理评估转化为显性记账、打分或高频条件化博弈）。定义**外显量化程度（Exposed Quantification）**为二者的乘积：

**[English · 3.2.9]**

The central theoretical innovation of this paper is to transform the act of rational calculation from an exogenous, costless observational lens into an endogenous control variable that alters relational states. Let $\kappa_t \in [0, 1]$ denote the intensity with which an agent activates economic metering, payoff accounting, and stop-loss auditing in period $t$, and let $\phi_t \in [0, 1]$ denote the observability or visibility of such accounting within dyadic interaction (e.g., externalizing private reflection into overt scorekeeping, explicit ledger comparisons, or high-frequency conditional bargaining). We define **exposed quantification** as their product:

---

**[中文 · 3.2.10]**

$$m_t \equiv \kappa_t \phi_t \in [0, 1]$$

**[English · 3.2.10]**

$$m_t \equiv \kappa_t \phi_t \in [0, 1]$$

---

**[中文 · 3.2.11]**

当 $\kappa_t = 0$（关闭理性计算）或 $\phi_t = 0$（严格保持内部隐私自省而不外显施压）时，均有 $m_t = 0$。反之，一旦 $m_t > 0$，外显量化虽然在 $\kappa_t$ 维度上能够降低决策者的认知估算误差（后文零基测试中详述），但会同时通过偏好与信息两条独立且同向叠加的负向通道反噬关系本体：

**[English · 3.2.11]**

Whenever calculation is turned off ($\kappa_t = 0$) or strictly confined to private internal reflection ($\phi_t = 0$), exposed quantification vanishes ($m_t = 0$). Conversely, when $m_t > 0$, although higher $\kappa_t$ reduces cognitive estimation errors in exit decisions (detailed below), exposed quantification simultaneously erodes the relationship through two independent, mutually reinforcing negative channels:

---

**[中文 · 3.2.12]**

1. **偏好通道——动机挤出乘数（Motivational Crowding-Out）**：依据 Fiske (1991)、Fiske & Tetlock (1997)、Frey & Jegen (2001) 与 Bowles (2016) 的关系模型与动机挤出理论，外显计价会诱发互动框架从“共同体共享（Communal Sharing）”滑向“市场定价（Market Pricing）”，进而对关系内在温情与非对称包容回报施加折损乘数 $\mu(m_t)$：

**[English · 3.2.12]**

1. **Preference Channel—Motivational Crowding-Out Multiplier**: Grounded in relational models theory and motivation crowding theory (Fiske, 1991; Fiske and Tetlock, 1997; Frey and Jegen, 2001; Bowles, 2016), overt pricing shifts the framing of interaction from *Communal Sharing* toward *Market Pricing*, applying a discount multiplier $\mu(m_t)$ to intrinsic relational warmth and unconditional goodwill:

---

**[中文 · 3.2.13]**

$$\mu(m_t) = \mu_{\min} + (1 - \mu_{\min}) e^{-\eta m_t}, \qquad \mu_{\min} \in (0, 1),\; \eta > 0$$

**[English · 3.2.13]**

$$\mu(m_t) = \mu_{\min} + (1 - \mu_{\min}) e^{-\eta m_t}, \qquad \mu_{\min} \in (0, 1),\; \eta > 0$$

---

**[中文 · 3.2.14]**

该乘数满足 $\mu(0) = 1$、$\mu'(m) = -\eta(1-\mu_{\min})e^{-\eta m} < 0$ 与 $\mu''(m) = \eta^2(1-\mu_{\min})e^{-\eta m} > 0$。二阶导数的严格凸性（$\mu''(m) > 0$）呼应了 Gneezy & Rustichini (2000) 与 Heyman & Ariely (2004) 的实验发现：从完全非计价的社会规范跨入显性市场定价的初期（$m$ 由 $0$ 略微抬升），信任框架的破损速率最为陡峭。

**[English · 3.2.14]**

This specification satisfies $\mu(0) = 1$, $\mu'(m) = -\eta(1 - \mu_{\min})e^{-\eta m} < 0$, and strict convexity $\mu''(m) = \eta^2(1 - \mu_{\min})e^{-\eta m} > 0$. Strict convexity echoes the experimental findings of Gneezy and Rustichini (2000) and Heyman and Ariely (2004): the marginal erosion of trust is steepest at the very threshold where an interaction crosses from non-metered social norms ($m = 0$) into explicit pricing ($m > 0$).

---

**[中文 · 3.2.15]**

2. **信息通道——古德哈特信号退化（Goodhart Signal Degradation）**：结合 Goodhart (1975)、Holmstrom & Milgrom (1991)、Crawford & Sobel (1982) 及 Manheim & Garrabrant (2018) 对对抗性指标失灵的分析，当显性考核指标（如回复速度、形式化陪伴时长、仪式化表态）在 $m_t > 0$ 下成为评估关系价值的目标时，对方有激励将精力从真实的长期承诺 $\theta_{-i}$ 转移至低成本的表演性迎合与指标粉饰 $g_{-i,t} \sim \mathcal{N}(0, \sigma_g^2)$（廉价磋商噪声）。由此，行动者 $i$ 观测到的行为信号 $Y_{-i,t}(m_t)$ 退化为：

**[English · 3.2.15]**

2. **Information Channel—Goodhart Signal Degradation**: Synthesizing Goodhart's Law (Goodhart, 1975; Manheim and Garrabrant, 2018), multitask agency distortion (Holmstrom and Milgrom, 1991), and strategic cheap talk (Crawford and Sobel, 1982), making observable proxies (such as response latency, ritualized gestures, or logged shared time) explicit evaluation targets under $m_t > 0$ induces the counterpart to divert effort from genuine long-term commitment $\theta_{-i}$ toward low-cost signal jamming and performative gaming $g_{-i,t} \sim \mathcal{N}(0, \sigma_g^2)$. The behavioral signal observed by agent $i$ consequently degrades to:

---

**[中文 · 3.2.16]**

$$Y_{-i,t}(m_t) = (1 - \alpha m_t)\,\theta_{-i} + \sqrt{\beta}\, m_t\, g_{-i,t} + \varepsilon_t$$

**[English · 3.2.16]**

$$Y_{-i,t}(m_t) = (1 - \alpha m_t)\,\theta_{-i} + \sqrt{\beta}\, m_t\, g_{-i,t} + \varepsilon_t$$

---

**[中文 · 3.2.17]**

其中 $\alpha \in (0, 1)$ 刻画真实承诺权重的稀释速率，$\beta > 0$ 刻画对抗性指标博弈方差的放大系数，$\varepsilon_t \sim \mathcal{N}(0, \sigma_\varepsilon^2)$ 为独立于类型与策略的自然沟通噪声。定义该观测通道的有效信噪比（Signal-to-Noise Ratio）为：

**[English · 3.2.17]**

where $\alpha \in (0, 1)$ captures the rate at which genuine commitment weight is diluted, $\beta > 0$ governs the variance amplification of adversarial metric gaming, and $\varepsilon_t \sim \mathcal{N}(0, \sigma_\varepsilon^2)$ is exogenous natural communication noise independent of type and strategy. Define the effective signal-to-noise ratio (SNR) of the behavioral channel as:

---

**[中文 · 3.2.18]**

$$\text{SNR}(m_t) \equiv \frac{(1 - \alpha m_t)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m_t^2 \sigma_g^2}$$

**[English · 3.2.18]**

$$\text{SNR}(m_t) \equiv \frac{(1 - \alpha m_t)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m_t^2 \sigma_g^2}$$

---

**[中文 · 3.2.19]**

依据 Shannon (1948) 高斯信道定理，对方真实承诺类型 $\theta_{-i}$ 与观测信号 $Y_{-i,t}(m_t)$ 之间的**互信息（Mutual Information）**与**条件微分熵（Conditional Entropy）**具备封闭解析解：

**[English · 3.2.19]**

By the Gaussian channel theorem of Shannon (1948), the **mutual information** and **conditional differential entropy** between the partner's true commitment type $\theta_{-i}$ and the observed signal $Y_{-i,t}(m_t)$ admit exact closed-form expressions:

---

**[中文 · 3.2.20]**

$$I\big(\theta_{-i}; Y_{-i,t}(m_t)\big) = \frac{1}{2} \ln\!\big(1 + \text{SNR}(m_t)\big), \qquad H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) = \frac{1}{2}\ln\!\left(\frac{2\pi e\,\sigma_\theta^2}{1 + \text{SNR}(m_t)}\right)$$

**[English · 3.2.20]**

$$I\big(\theta_{-i}; Y_{-i,t}(m_t)\big) = \frac{1}{2} \ln\!\big(1 + \text{SNR}(m_t)\big), \qquad H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) = \frac{1}{2}\ln\!\left(\frac{2\pi e\,\sigma_\theta^2}{1 + \text{SNR}(m_t)}\right)$$

---

**[中文 · 3.2.21]**

将外显量化所诱发的**超额信息不对称（Excess Conditional Entropy）**记为：

**[English · 3.2.21]**

Define the **excess conditional entropy** (incremental information asymmetry) induced by exposed quantification as:

---

**[中文 · 3.2.22]**

$$\Delta H(m_t) \equiv H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) - H\big(\theta_{-i} \mid Y_{-i,t}(0)\big) = \frac{1}{2}\ln\!\left(\frac{1 + \text{SNR}(0)}{1 + \text{SNR}(m_t)}\right) \ge 0$$

**[English · 3.2.22]**

$$\Delta H(m_t) \equiv H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) - H\big(\theta_{-i} \mid Y_{-i,t}(0)\big) = \frac{1}{2}\ln\!\left(\frac{1 + \text{SNR}(0)}{1 + \text{SNR}(m_t)}\right) \ge 0$$

---

**[中文 · 3.2.23]**

可见，度量本意在于减少信息不确定性，但在具备战略反应能力的人际博弈中，过度外显的指标考核反而通过“信号注水”推高了对真实诚意的条件熵。

**[English · 3.2.23]**

Thus, although measurement is ostensibly intended to reduce informational uncertainty, overt proxy auditing in a strategic dyadic setting perversely raises conditional entropy regarding genuine sincerity via signal dilution.

---

**[中文 · 3.2.24]**

#### （3）单期净效用、情感资本衰减与关系健康因子（$HF_{i,t}$）

**[English · 3.2.24]**

#### (3) Single-Period Net Utility, Emotional Capital Decay, and the Health Factor ($HF_{i,t}$)

---

**[中文 · 3.2.25]**

设基础关系回报函数为严格递增凹函数 $R_i(L) = r_i \ln(1 + L)$（$r_i > 0$，满足 $R_i' > 0, R_i'' < 0$，体现互动边际效用递减）。综合动机挤出、信息猜忌心理折价（系数 $\gamma_i > 0$）与时间机会成本，行动者 $i$ 的单期即时净效用为：

**[English · 3.2.25]**

Let the baseline relational return function be strictly increasing and strictly concave, $R_i(L) = r_i \ln(1 + L)$ ($r_i > 0$, satisfying $R_i' > 0, R_i'' < 0$ to reflect diminishing marginal returns to interaction). Combining motivational crowding-out, the psychological disutility of suspicion and uncertainty (weighted by $\gamma_i > 0$), and convex effort costs yields agent $i$'s single-period net utility:

---

**[中文 · 3.2.26]**

$$U_{i,t} = \mu(m_t)\, R_i(L_t) - \gamma_i\, \Delta H(m_t) - C_i(I_{i,t})$$

**[English · 3.2.26]**

$$U_{i,t} = \mu(m_t)\, R_i(L_t) - \gamma_i\, \Delta H(m_t) - C_i(I_{i,t})$$

---

**[中文 · 3.2.27]**

在动态存量层面，行动者 $i$ 拥有正向的情感资本缓冲存量 $C_{\text{emo}, i, t} > 0$，它刻画了双方经由长期正向互动沉淀下来的信任、默契与容错空间。同时，关系在每一期面临的情绪风险敞口（Emotional Exposure）$E_{\text{act}, i, t}$ 由常规基线摩擦 $\underline{e} > 0$、外部或内部负面冲突的乘数冲击 $S_t \cdot D_t \cdot F_t$（分别代表严重度 Severity、持续时长 Duration 与发生频率 Frequency）、单边付出未被回应的情感透支项 $\omega_u \max(0, L_{i,t} - L_{-i,t})$（$\omega_u > 0$）以及显性核算带来的互动摩擦项 $\omega_m m_t$（$\omega_m > 0$）共同构成：

**[English · 3.2.27]**

At the dynamic stock level, agent $i$ holds a positive stock of **emotional capital** $C_{\text{emo}, i, t} > 0$, representing accumulated trust, mutual understanding, and tolerance built through past positive interaction. Simultaneously, per-period **emotional risk exposure** $E_{\text{act}, i, t}$ aggregates four sources of relational strain: unavoidable baseline friction $\underline{e} > 0$, multiplicative conflict shocks $S_t \cdot D_t \cdot F_t$ (severity, duration, and frequency), unreciprocated unilateral over-investment drain $\omega_u \max(0, L_{i,t} - L_{-i,t})$ ($\omega_u > 0$), and interactive friction generated by overt scorekeeping $\omega_m m_t$ ($\omega_m > 0$):

---

**[中文 · 3.2.28]**

$$E_{\text{act}, i, t} = \underline{e} + S_t \cdot D_t \cdot F_t + \omega_u \max(0, L_{i,t} - L_{-i,t}) + \omega_m m_t$$

**[English · 3.2.28]**

$$E_{\text{act}, i, t} = \underline{e} + S_t \cdot D_t \cdot F_t + \omega_u \max(0, L_{i,t} - L_{-i,t}) + \omega_m m_t$$

---

**[中文 · 3.2.29]**

借鉴金融风控中的偿付能力比率，定义**关系健康因子（Health Factor）**为情感资本存量与当期情绪风险敞口之比：

**[English · 3.2.29]**

Analogous to solvency ratios in financial risk management, we define the **relational health factor** as the ratio of emotional capital buffer to current emotional risk exposure:

---

**[中文 · 3.2.30]**

$$HF_{i,t} \equiv \frac{C_{\text{emo}, i, t}}{E_{\text{act}, i, t}}$$

**[English · 3.2.30]**

$$HF_{i,t} \equiv \frac{C_{\text{emo}, i, t}}{E_{\text{act}, i, t}}$$

---

**[中文 · 3.2.31]**

情感资本存在自然时间衰减率 $\lambda > 0$（对应无维护状态下的指数折旧 $e^{-\lambda}$），并在 $HF_{i,t} = 1$ 处呈现**非线性清算相变（Nonlinear Liquidation）**：

**[English · 3.2.31]**

Emotional capital depreciates naturally at rate $\lambda > 0$ (corresponding to exponential decay $e^{-\lambda}$ without active maintenance) and undergoes a **nonlinear liquidation phase transition** at the threshold $HF_{i,t} = 1$:

---

**[中文 · 3.2.32]**

$$C_{\text{emo}, i, t+1} = \begin{cases}
e^{-\lambda} C_{\text{emo}, i, t} + \rho_c\, \mu(m_t)\,\max(0, L_t - \underline{L}), & \text{若 } HF_{i,t} \ge 1 \text{（可修复区间）} \\[6pt]
\xi\, e^{-\lambda} C_{\text{emo}, i, t}, & \text{若 } HF_{i,t} < 1 \text{（非线性清算坍塌）}
\end{cases}$$

**[English · 3.2.32]**

$$C_{\text{emo}, i, t+1} = \begin{cases}
e^{-\lambda} C_{\text{emo}, i, t} + \rho_c\, \mu(m_t)\,\max(0, L_t - \underline{L}), & \text{if } HF_{i,t} \ge 1 \text{ (repairable regime)} \\[6pt]
\xi\, e^{-\lambda} C_{\text{emo}, i, t}, & \text{if } HF_{i,t} < 1 \text{ (nonlinear liquidation collapse)}
\end{cases}$$

---

**[中文 · 3.2.33]**

其中，$\rho_c > 0$ 为有效正向互动对情感资本的补给效率，$\underline{L} \ge 0$ 为抵消日常冷淡、产生净正情感沉淀的最低流动性门槛，$\xi \in (0, 1)$ 表征一旦情绪敞口击穿情感缓冲（$HF_{i,t} < 1$）后信任锚点断裂所引发的不可逆折损（即现实中常见的“断崖式归零”）。此外，若行动者在 $HF_{i,t} < 1$ 的清算区间仍继续滞留，每期须承受额外的情绪枯竭惩罚 $-\Psi \max(0, 1 - HF_{i,t})$（$\Psi > 0$）。

**[English · 3.2.33]**

Here $\rho_c > 0$ denotes the replenishment efficiency of positive interaction, $\underline{L} \ge 0$ is the minimum liquidity floor required to generate net positive trust accumulation, and $\xi \in (0, 1)$ captures the abrupt severance of the trust anchor once emotional exposure breaches the capital buffer ($HF_{i,t} < 1$)—formalizing the discontinuous threshold collapse (cliff-edge breakdown) widely observed in relational dissolution. Remaining trapped in the liquidation regime ($HF_{i,t} < 1$) also imposes an additional per-period emotional burnout penalty $-\Psi \max(0, 1 - HF_{i,t})$ ($\Psi > 0$).

---

**[中文 · 3.2.34]**

#### （4）前瞻零基测试与沉没成本行为偏差

**[English · 3.2.34]**

#### (4) Forward-Looking Zero-Base Test and Sunk-Cost Behavioral Bias

---

**[中文 · 3.2.35]**

在理性退出决策基准下，行动者应执行**零基测试（Zero-Base Test）**——彻底剥离历史累计沉没成本 $SC_{i,t} = \sum_{s=0}^{t-1} C_i(I_{i,s})$，仅依据未来的期望贴现继续价值判定是否维系关系：

**[English · 3.2.35]**

Under the rational exit benchmark, an agent applies the **Zero-Base Test**: completely stripping away historical cumulative sunk costs $SC_{i,t} = \sum_{s=0}^{t-1} C_i(I_{i,s})$ and deciding whether to continue strictly on the basis of expected discounted continuation value:

---

**[中文 · 3.2.36]**

$$V_{\text{cont}, i, t} = \mathbb{E}_t\left[\sum_{\tau=t}^{\infty} \delta^{\tau-t}\Big(U_{i,\tau} - \Psi \max(0, 1 - HF_{i,\tau})\Big)\right]$$

**[English · 3.2.36]**

$$V_{\text{cont}, i, t} = \mathbb{E}_t\left[\sum_{\tau=t}^{\infty} \delta^{\tau-t}\Big(U_{i,\tau} - \Psi \max(0, 1 - HF_{i,\tau})\Big)\right]$$

---

**[中文 · 3.2.37]**

当 $V_{\text{cont}, i, t} < 0$ 时应当果断退出（在简化单步不确定性视角下，等价于 Dixit & Pindyck (1994) 式的实物期权判据 $V_{\text{option}, t} = p_t V_{\text{future}} - C_{\text{holding}, t} < 0$，其中 $p_t$ 为关系改善概率，$C_{\text{holding}, t}$ 为继续等待的持有成本）。然而，依据 Kahneman & Tversky (1979) 的前景理论与 Arkes & Blumer (1985) 的沉没成本效应，当行动者未启动理性审计（$\kappa_t = 0$）时，其主观留存判据会受到历史沉没成本锚定与认知估算噪声的双重扭曲：

**[English · 3.2.37]**

Rational exit is optimal whenever $V_{\text{cont}, i, t} < 0$ (which reduces in a simplified single-step real-option framing to the real-option exit criterion of Dixit and Pindyck (1994) $V_{\text{option}, t} = p_t V_{\text{future}} - C_{\text{holding}, t} < 0$, where $p_t$ is the probability of relational recovery and $C_{\text{holding}, t}$ is the holding cost of waiting). However, consistent with prospect theory (Kahneman and Tversky, 1979) and the psychology of sunk costs (Arkes and Blumer, 1985), when rational auditing is dormant ($\kappa_t = 0$), an agent's perceived continuation criterion is distorted by historical sunk-cost anchoring and cognitive estimation noise:

---

**[中文 · 3.2.38]**

$$\widehat{V}_{\text{cont}, i, t}(\kappa_t) = V_{\text{cont}, i, t} + (1 - \kappa_t)\,\theta_{SC} \ln(1 + SC_{i,t}) + \varepsilon_{\text{est}}(\kappa_t)$$

**[English · 3.2.38]**

$$\widehat{V}_{\text{cont}, i, t}(\kappa_t) = V_{\text{cont}, i, t} + (1 - \kappa_t)\,\theta_{SC} \ln(1 + SC_{i,t}) + \varepsilon_{\text{est}}(\kappa_t)$$

---

**[中文 · 3.2.39]**

其中 $\theta_{SC} > 0$ 为沉没成本锚定强度，估算误差方差 $\sigma_{\text{est}}^2(\kappa_t)$ 随理性核算强度 $\kappa_t$ 严格递减。上述方程简洁地凝练了全篇的核心张力：提高 $\kappa_t$ 能够通过压制沉没成本偏差与估算盲区保护底线，但若同时放任外显暴露度 $\phi_t > 0$ 导致 $m_t = \kappa_t \phi_t$ 攀升，则会通过 $\mu(m_t)$ 与 $\Delta H(m_t)$ 亲手瓦解健康的信任均衡。

**[English · 3.2.39]**

where $\theta_{SC} > 0$ measures sunk-cost anchoring intensity and the variance of estimation error $\sigma_{\text{est}}^2(\kappa_t)$ strictly decreases in $\kappa_t$. This equation distills the core tension of the entire paper: raising $\kappa_t$ guards the downside by suppressing sunk-cost bias and estimation blind spots, yet allowing visibility $\phi_t > 0$ to push $m_t = \kappa_t \phi_t$ upward simultaneously destroys healthy trust equilibria through $\mu(m_t)$ and $\Delta H(m_t)$.

---

### 3.3 核心命题、经济学直觉与证明思路 | 3.3 Core Propositions, Economic Intuition, and Proof Sketches

**[中文 · 3.3.1]**

基于第 3.2 节构建的统一动态系统，本节导出四个核心命题，分别刻画失衡关系中的单边加码天花板（命题 1）、非线性清算与沉没成本陷阱（命题 2）、健康关系中的量化悖论（命题 3），以及事前承诺双模式治理的最优性（命题 4）。所有命题的完整逐步解析证明见文末**数学附录**，正文聚焦于正式陈述、经济学直觉与核心推导逻辑。

**[English · 3.3.1]**

From the unified dynamic system in Section 3.2, we derive four core propositions characterizing the harmonic liquidity ceiling under unilateral over-investment (Proposition 1), nonlinear cliff liquidation and sunk-cost entrapment (Proposition 2), the quantification paradox in healthy relationships (Proposition 3), and the optimality of pre-committed state-contingent dual-mode governance (Proposition 4). Complete step-by-step formal proofs appear in the **Mathematical Appendix**; the main text presents formal statements, economic intuition, and proof sketches.

---

**[中文 · 3.3.2]**

> **命题 1（单边加码的调和平均天花板与非对称耗竭）**：固定对方有效响应度 $L_B > 0$，令 $L_A = \psi_A I_A$（标准化 $\psi_A = 1$）。则：
> 1. **流动性上界与平方阶衰减**：双向有效流动性存在严格上界 $\lim_{L_A \to \infty} L(L_A, L_B) = 2 L_B$，且边际流动性贡献按平方阶塌缩：
>    $$\frac{\partial L}{\partial L_A} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0, \qquad \frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$
> 2. **唯一最优反应与过载耗竭**：对任意给定的 $L_B > 0$ 与 $m \in [0, 1]$，存在唯一的纳什最优反应投入 $I_A^*(L_B, m) > 0$，满足一阶条件：
>    $$\mu(m)\, R_A'\!\left(\frac{2 I_A^* L_B}{I_A^* + L_B}\right)\frac{2 L_B^2}{(I_A^* + L_B)^2} = C_A'(I_A^*)$$
>    当行动者 $A$ 违背激励相容条件持续单边加码（$I_A > I_A^*$）时，不仅单期边际净效用严格为负（$\partial U_A / \partial I_A < 0$），而且在 $I_A > L_B$ 区间内，情感资本补给存在有限上界 $\overline{C}(L_B) = \frac{\rho_c \mu(m)\max(0, 2L_B - \underline{L})}{1 - e^{-\lambda}}$，而情绪风险敞口 $E_{\text{act}, A}$ 随 $I_A$ 以斜率 $\omega_u > 0$ 无界线性发散。因此必然存在临界加码阈值 $\bar{I}_A(L_B)$，使得对一切 $I_A > \bar{I}_A$，长期稳态健康因子严格跌破清算线：$HF_A^{\text{ss}}(I_A) < 1$。

**[English · 3.3.2]**

> **Proposition 1 (Harmonic Liquidity Ceiling and Asymmetric Exhaustion).** Fix the partner's effective responsiveness at $L_B > 0$ and set $L_A = \psi_A I_A$ (normalized $\psi_A = 1$). Then:
> 1. **Liquidity Upper Bound and Quadratic Decay**: Bidirectional liquidity obeys the strict ceiling $\lim_{L_A \to \infty} L(L_A, L_B) = 2 L_B$, with marginal liquidity collapsing at a quadratic rate:
>    $$\frac{\partial L}{\partial L_A} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0, \qquad \frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$
> 2. **Unique Best Response and Overload Exhaustion**: For any $L_B > 0$ and $m \in [0, 1]$, there exists a unique Nash best-response effort $I_A^*(L_B, m) > 0$ characterized by the first-order condition:
>    $$\mu(m)\, R_A'\!\left(\frac{2 I_A^* L_B}{I_A^* + L_B}\right)\frac{2 L_B^2}{(I_A^* + L_B)^2} = C_A'(I_A^*)$$
>    When agent $A$ violates incentive compatibility by unilaterally escalating effort ($I_A > I_A^*$), single-period marginal net utility turns strictly negative ($\partial U_A / \partial I_A < 0$). Moreover, for $I_A > L_B$, steady-state emotional capital is bounded above by $\overline{C}(L_B) = \frac{\rho_c \mu(m)\max(0, 2L_B - \underline{L})}{1 - e^{-\lambda}}$ whereas emotional risk exposure $E_{\text{act}, A}$ diverges linearly in $I_A$ with slope $\omega_u > 0$. Hence there exists a critical overload threshold $\bar{I}_A(L_B)$ such that for all $I_A > \bar{I}_A$, the long-run steady-state health factor falls strictly below the liquidation line: $HF_A^{\text{ss}}(I_A) < 1$.

---

**[中文 · 3.3.3]**

**经济学直觉与证明思路**：命题 1 在形式上揭示了“只要我付出足够多，就能捂热一段冷淡关系”这一常见直觉的结构性谬误。由于调和平均函数的二阶严格凹性叠加 $R_A'' < 0$ 与 $C_A'' > 0$，目标函数 $U_A(I_A)$ 全局严格凹，保证了最优反应 $I_A^*$ 的存在唯一性。一旦对方响应停滞在低位 $L_B$，行动者 $A$ 的额外投入面对的是受限于 $2L_B$ 的收益天花板，却在分母端不断放大单边失衡敞口 $\omega_u(I_A - L_B)$。这种“分子收敛、分母发散”的不对称动力学最终迫使 $HF_A$ 跌破临界线 $1$，将“单方面挽救”异化为加速关系崩盘的自我耗竭。

**[English · 3.3.3]**

**Economic Intuition and Proof Sketch.** Proposition 1 formalizes the structural fallacy of believing that sufficient unilateral devotion can single-handedly revive an unresponsive relationship. Strict concavity of the harmonic mean compounded with $R_A'' < 0$ and $C_A'' > 0$ ensures global strict concavity of $U_A(I_A)$ and thus a unique interior optimum $I_A^*$. When the partner stagnates at a low $L_B$, agent $A$'s extra effort runs into the hard return ceiling $2L_B$ while linearly expanding unreciprocated emotional drain $\omega_u(I_A - L_B)$ in the denominator of $HF_A$. This "bounded numerator, diverging denominator" asymmetry inevitably drives $HF_A$ below unity, turning unilateral rescue efforts into self-inflicted exhaustion.

---

**[中文 · 3.3.4]**

> **命题 2（非线性断崖清算与沉没成本滞留陷阱）**：设在 $t = t_0$ 时刻关系遭受持续负向冲击（或对方响应大幅退缩），使得初始状态满足 $C_{\text{emo}, t_0} / E_{\text{act}} > 1$，但新环境下的长期稳态情感资本低于情绪风险敞口，即 $\frac{\rho_c \mu(m)\max(0, L - \underline{L})}{(1 - e^{-\lambda})E_{\text{act}}} < 1$。则：
> 1. **有限时间击穿与相变断崖**：存在唯一的有限临界击穿时刻 $t^* = t_0 + \left\lceil \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)\right\rceil < \infty$。在 $t < t^*$ 期间 $HF_t$ 呈平滑指数滑落，而一旦在 $t = t^*$ 首次满足 $HF_{t^*} < 1$，次期情感资本将发生不可逆的向下跳跃 $\Delta C_{\text{jump}} = -(1 - \xi)e^{-\lambda} C_{\text{emo}, t^*} - \rho_c\mu(m)\max(0, L - \underline{L}) < 0$，形成“断崖式归零”。
> 2. **沉没成本滞留福利损失**：相较于依据零基测试在 $t_{\text{ZB}} \le t^*$ 及时止损，存在沉没成本偏差（$\theta_{SC} > 0$）且处于盲目信任状态（$\kappa = 0$）的行动者会将退出推迟至 $t_{\text{delay}} > t^*$，其额外承受的累计贴现陷阱损失严格为正，且退出延迟期数随历史沉没成本 $SC_{t_0}$ 单调非减：
>    $$\mathcal{L}_{\text{trap}} = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big) > 0, \qquad \frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$$

**[English · 3.3.4]**

> **Proposition 2 (Nonlinear Cliff Liquidation and the Sunk-Cost Entrapment Trap).** Suppose that at period $t = t_0$ a relationship suffers a persistent negative shock (or severe partner withdrawal) such that initial solvency holds ($C_{\text{emo}, t_0} / E_{\text{act}} > 1$) while long-run steady-state emotional capital falls short of emotional exposure: $\frac{\rho_c \mu(m)\max(0, L - \underline{L})}{(1 - e^{-\lambda})E_{\text{act}}} < 1$. Then:
> 1. **Finite-Time Breach and Phase-Transition Cliff**: There exists a unique finite breach period $t^* = t_0 + \left\lceil \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)\right\rceil < \infty$. Whereas $HF_t$ declines smoothly along an exponential path for $t < t^*$, breaching $HF_{t^*} < 1$ triggers an irreversible downward jump in next-period emotional capital, $\Delta C_{\text{jump}} = -(1 - \xi)e^{-\lambda} C_{\text{emo}, t^*} - \rho_c\mu(m)\max(0, L - \underline{L}) < 0$, producing a discontinuous threshold collapse.
> 2. **Sunk-Cost Entrapment Welfare Loss**: Relative to exiting via the Zero-Base Test at $t_{\text{ZB}} \le t^*$, an agent with sunk-cost bias ($\theta_{SC} > 0$) operating under blind trust ($\kappa = 0$) delays exit until $t_{\text{delay}} > t^*$, incurring a strictly positive discounted trap welfare loss with exit delay monotonically non-decreasing in historical sunk costs $SC_{t_0}$:
>    $$\mathcal{L}_{\text{trap}} = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big) > 0, \qquad \frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$$

---

**[中文 · 3.3.5]**

**经济学直觉与证明思路**：命题 2 解释了现实人际关系中普遍存在的“长期看似平稳、突然瞬间决裂”的非线性病理。由于早期积累的丰厚情感资本 $C_{t_0}$ 充当了缓冲垫，冲击爆发后的前若干期内 $HF_t$ 仍高于 $1$，这极易诱发行动者的认知麻痹；然而在自然衰减率 $\lambda > 0$ 与高敞口 $E_{\text{act}}$ 的双重夹击下，一阶线性差分轨迹必然在有限期 $t^*$ 触底击穿。更严峻的是，历史投入越深（$SC_{t_0}$ 越大），$\kappa = 0$ 下的主观偏差项 $\theta_{SC}\ln(1+SC_t)$ 越强，使得当事人恰恰在最需要止损的时刻拒绝接受零基测试，从而在击穿断崖后硬抗高额清算惩罚 $\Psi(1-HF_\tau)$。命题 1 与命题 2 共同确证了经济学理性工具在**识别非对称消耗与克服沉没成本拖延**上的显著诊断价值。

**[English · 3.3.5]**

**Economic Intuition and Proof Sketch.** Proposition 2 explains the pervasive real-world pattern of relationships appearing stable for long stretches before collapsing overnight. Historical emotional capital $C_{t_0}$ acts as a shock absorber that temporarily keeps $HF_t > 1$ after structural deterioration begins, fostering cognitive complacency; yet under natural decay $\lambda > 0$ and elevated exposure $E_{\text{act}}$, the linear difference trajectory inevitably crosses unity in finite time $t^*$. Worse still, deeper historical investment ($SC_{t_0}$) amplifies the behavioral distortion $\theta_{SC}\ln(1 + SC_t)$ under $\kappa = 0$, causing the agent to reject the Zero-Base Test precisely when exit is most urgent and forcing her to endure post-cliff liquidation penalties $\Psi(1 - HF_\tau)$. Together, Propositions 1 and 2 establish the substantial **diagnostic utility** of economic rationality in identifying asymmetric drain and overcoming sunk-cost procrastination.

---

**[中文 · 3.3.6]**

> **命题 3（量化悖论：古德哈特信号退化、动机挤出与自证预言式清算）**：考虑初始处于健康稳态的关系（$HF_0 \gg 1$ 且双方在 $m = 0$ 时享有严格正净效用）。当外显量化程度 $m = \kappa\phi \in [0, 1]$ 提高时：
> 1. **古德哈特信息退化**：对任意 $m \in [0, 1]$，观测信号对对方真实承诺类型的互信息严格递减，超额条件熵严格递增：
>    $$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} < 0, \qquad \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = \frac{\partial \Delta H(m)}{\partial m} > 0$$
> 2. **动机挤出与均衡福利坍塌**：在对称纳什均衡 $(I^*(m), I^*(m))$ 下，均衡投入 $I^*(m)$、均衡流动性 $L^*(m)$ 与均衡单期净福利 $U^*(m)$ 均随 $m$ 严格单调递减：
>    $$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0, \qquad \frac{\mathrm{d} U^*(m)}{\mathrm{d} m} < 0$$
> 3. **自证预言式清算（Self-Fulfilling Liquidation）**：均衡稳态健康因子 $HF^{\text{ss}}(m) = \frac{C_{\text{emo}}^{\text{ss}}(m)}{E_{\text{act}}(m)}$ 关于 $m$ 严格递减。若完全暴露定价下的稳态健康因子满足 $HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$，则必存在唯一临界暴露阈值 $\bar{m} \in (0, 1)$，使得对所有 $m > \bar{m}$，**原本完全健康的关系将仅因高频显性计价本身而被内生推入 $HF < 1$ 的清算崩溃区间**。

**[English · 3.3.6]**

> **Proposition 3 (The Quantification Paradox: Goodhart Signal Degradation, Motivational Crowding-Out, and Self-Fulfilling Liquidation).** Consider a relationship initially in a healthy steady state ($HF_0 \gg 1$ with strictly positive net utility at $m = 0$). As exposed quantification $m = \kappa\phi \in [0, 1]$ increases:
> 1. **Goodhart Information Degradation**: For all $m \in [0, 1]$, mutual information between observed behavior and true commitment strictly declines while excess conditional entropy strictly rises:
>    $$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} < 0, \qquad \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = \frac{\partial \Delta H(m)}{\partial m} > 0$$
> 2. **Motivational Crowding-Out and Equilibrium Welfare Collapse**: In the symmetric Nash equilibrium $(I^*(m), I^*(m))$, equilibrium effort $I^*(m)$, equilibrium liquidity $L^*(m)$, and single-period equilibrium net welfare $U^*(m)$ all strictly decrease in $m$:
>    $$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0, \qquad \frac{\mathrm{d} U^*(m)}{\mathrm{d} m} < 0$$
> 3. **Self-Fulfilling Liquidation**: The steady-state equilibrium health factor $HF^{\text{ss}}(m) = \frac{C_{\text{emo}}^{\text{ss}}(m)}{E_{\text{act}}(m)}$ strictly decreases in $m$. Whenever full exposed pricing drives steady-state solvency below unity ($HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$), there exists a unique critical exposure threshold $\bar{m} \in (0, 1)$ such that for all $m > \bar{m}$, **an initially healthy relationship is endogenously pushed into the liquidation collapse zone ($HF < 1$) solely by high-frequency explicit metering itself**.

---

**[中文 · 3.3.7]**

**经济学直觉与证明思路**：命题 3 是全文最为关键的理论转折点，它从数理上正面否定了“把人际关系全天候最优定价”的可行性。通过对均衡福利全导数进行分解（详见附录），外显量化 $m$ 引发三重同向叠加的福利坍塌：其一是动机挤出直接侵蚀内在温情（$\mu'(m) R(I^*) < 0$）；其二是古德哈特信号扭曲使信噪比 $\text{SNR}'(m) < 0$，推高猜忌成本（$-\gamma \Delta H'(m) < 0$）；其三尤为精妙——在调和平均对称均衡中，私人边际流动性仅为 $\frac{1}{2}$，低于社会边际回报 $1$，因此当外显计价诱发双方同步缩减投入（$\mathrm{d}I^*/\mathrm{d}m < 0$）时，会产生额外的**战略互补正外部性萎缩**。最终，分子端情感补给萎缩与分母端计价摩擦 $\omega_m m$ 上升共振，导致 $HF^{\text{ss}}(m)$ 跌穿 $1$：行动者越是试图通过严密考核来“验证对方是否可靠”，就越会把对方推向防卫与表演，从而亲手制造出自己最恐惧的关系瓦解。

**[English · 3.3.7]**

**Economic Intuition and Proof Sketch.** Proposition 3 marks the theoretical pivot of the paper, formally refuting the feasibility of continuously "optimally pricing" interpersonal relationships. Differentiating equilibrium welfare $U^*(m)$ totally with respect to $m$ (see Appendix A.3) decomposes the welfare loss into three strictly negative effects operating in unison: first, motivational crowding-out directly discounts intrinsic relational warmth ($\mu'(m) R(I^*) < 0$); second, Goodhart signal distortion drives $\text{SNR}'(m) < 0$ and inflates suspicion costs ($-\gamma \Delta H'(m) < 0$); and third—a subtle general-equilibrium effect—because private marginal liquidity equals only $\frac{1}{2}$ at a symmetric harmonic-mean equilibrium (half the social marginal return of $1$), mutual effort retrenchment ($\mathrm{d}I^*/\mathrm{d}m < 0$) inflicts an additional **strategic-complementarity externality loss**. As shrinking emotional replenishment in the numerator collides with rising scorekeeping friction $\omega_m m$ in the denominator, $HF^{\text{ss}}(m)$ crosses unity: the harder an agent tries to verify a partner's reliability through overt surveillance, the more she induces defensive performative compliance, manufacturing the very relational collapse she sought to prevent.

---

**[中文 · 3.3.8]**

> **命题 4（事前承诺下状态依赖双模式治理的最优性）**：考虑随机状态切换环境：关系初始处于健康状态 $\mathcal{S}_G$（单期净效用 $U_G(m)$），每期以独立风险概率 $q \in (0, 1)$ 发生外生结构性恶化并跃迁至有毒状态 $\mathcal{S}_B$（若不退出，跌破 $HF < 1$ 并产生单期净损耗 $-D_B < 0$）。比较三种治理策略的跨期期望贴现福利 $W$：
> - **策略 A（纯盲目信任，$\kappa_t \equiv 0, \phi_t = 0$）**：日常零量化税（$m = 0$），但进入 $\mathcal{S}_B$ 后因沉没成本偏差延迟 $\tau_{\text{blind}} \ge 2$ 期方能止损；
> - **策略 B（全天候显性定价，$\kappa_t \equiv 1, \phi_t = \bar{\phi} > 0$）**：进入 $\mathcal{S}_B$ 后可于 $\tau_{\text{price}} = 1$ 期迅速退出，但在所有健康期持续支付外显量化税 $\Delta U_{\text{tax}}(\bar{\phi}) \equiv U_G(0) - U_G(\bar{\phi}) > 0$；
> - **策略 C（事前承诺双模式治理，Dual-Mode）**：在健康区（$HF_t \ge \underline{HF} > 1$）主动关闭理性计算（$\kappa_t = 0, \phi_t = 0$），仅当事前承诺的客观底线熔断器触发（$HF_t < \underline{HF}$）时切换至底线风控模式（$\kappa_t = 1$ 且内部隐私审计 $\phi_t = \phi_{\text{low}} \approx 0$），以一次性切换与审计成本 $k_{\text{sw}} \ge 0$ 在 $\tau_{\text{dual}} = 1$ 期果断执行零基退出。
>
> 只要满足两个温和条件：（1）**尾部风险显著性条件** $\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B > k_{\text{sw}}$；（2）**日常信任溢价条件** $\Delta U_{\text{tax}}(\bar{\phi}) > \delta q k_{\text{sw}}$，则事前承诺双模式治理在跨期期望福利上严格占优于两种极端策略：
> $$W(\text{Dual-Mode}) > \max\big\{W(\text{Blind Trust}),\; W(\text{Continuous Pricing})\big\}$$

**[English · 3.3.8]**

> **Proposition 4 (Optimality of Pre-Committed State-Contingent Dual-Mode Governance).** Consider a stochastic regime-switching environment in which a relationship begins in a healthy state $\mathcal{S}_G$ (per-period net utility $U_G(m)$) and transitions each period with independent hazard probability $q \in (0, 1)$ to an absorbing toxic state $\mathcal{S}_B$ (where remaining incurs a per-period net loss $-D_B < 0$, inclusive of liquidation burnout). Compare the expected discounted intertemporal welfare $W$ of three governance regimes:
> - **Policy A (Pure Blind Trust, $\kappa_t \equiv 0, \phi_t = 0$)**: Incurs zero daily quantification tax ($m = 0$), but upon entering $\mathcal{S}_B$, sunk-cost anchoring delays exit for $\tau_{\text{blind}} \ge 2$ periods;
> - **Policy B (Continuous Explicit Pricing, $\kappa_t \equiv 1, \phi_t = \bar{\phi} > 0$)**: Detects $\mathcal{S}_B$ and exits rapidly after $\tau_{\text{price}} = 1$ period, but pays a continuous daily quantification tax $\Delta U_{\text{tax}}(\bar{\phi}) \equiv U_G(0) - U_G(\bar{\phi}) > 0$ in every healthy period;
> - **Policy C (Pre-Committed Dual-Mode Governance)**: Keeps rational calculation switched off ($\kappa_t = 0, \phi_t = 0$) inside the safe zone ($HF_t \ge \underline{HF} > 1$) and switches to downside risk control ($\kappa_t = 1$ with private internal auditing $\phi_t = \phi_{\text{low}} \approx 0$) exclusively when a pre-committed objective circuit breaker triggers ($HF_t < \underline{HF}$), paying a one-time switching/auditing cost $k_{\text{sw}} \ge 0$ to execute Zero-Base exit at $\tau_{\text{dual}} = 1$.
>
> Whenever two mild conditions hold—(1) **Tail-Risk Significance**: $\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B > k_{\text{sw}}$; and (2) **Daily Trust Premium**: $\Delta U_{\text{tax}}(\bar{\phi}) > \delta q k_{\text{sw}}$—pre-committed dual-mode governance strictly dominates both single-regime extremes in expected intertemporal welfare:
> $$W(\text{Dual-Mode}) > \max\big\{W(\text{Blind Trust}),\; W(\text{Continuous Pricing})\big\}$$

---

**[中文 · 3.3.9]**

**经济学直觉与证明思路**：命题 4 通过马尔可夫贝尔曼值函数求解，正式确立了经济学理性在人际关系中的**最优适用边界**。纯盲目信任（策略 A）在日常零摩擦，却暴露于沉没成本拖延的灾难性左尾风险；全天候显性定价（策略 B）虽能及时止损，却以在占人生绝大多数时间的健康期内缴纳高额“量化异化税”为代价。唯有状态依赖的双模式机制（策略 C）能够将“日常关闭计算（$m=0$）”与“危机启动风控（$\kappa=1, \phi \approx 0$）”解耦。并且，正如 Elster (1979) 的“尤利西斯事前承诺”理论所揭示的，切换门槛 $\underline{HF}$ 必须在关系健康清醒期以客观规则预先锁定：若留待危机临场再相机抉择，高企的沉没成本 $SC_t$ 将引发严重的动态时间不一致（Dynamic Inconsistency），诱使个体逃避真相并退化回策略 A；反之，若因恐惧动态不一致而在日常时刻提防计算，又会堕入策略 B 的量化悖论。

**[English · 3.3.9]**

**Economic Intuition and Proof Sketch.** Solving the Markov Bellman value equations in Appendix A.4 establishes the exact **optimal applicability boundary** of economic rationality in interpersonal life. Pure Blind Trust (Policy A) avoids everyday alienation but remains exposed to catastrophic left-tail losses from sunk-cost entrapment; Continuous Explicit Pricing (Policy B) truncates tail risk but drains relational surplus every healthy period through an exorbitant daily quantification tax. Only State-Contingent Dual-Mode Governance (Policy C) decouples daily trust ($m = 0$) from crisis risk control ($\kappa = 1, \phi \approx 0$). Crucially, following Elster's (1979) theory of "Ulysses pre-commitment," the trigger threshold $\underline{HF}$ must be anchored ex ante during calm, healthy periods: leaving the decision to activate $\kappa_t = 1$ to ex-post discretion invites severe **dynamic inconsistency**, as accumulated sunk costs $SC_t$ bias the distressed agent toward avoiding painful truth (collapsing back into Policy A), whereas maintaining constant vigilance to prevent procrastination collapses into Policy B.

---

## 4 数值仿真与比较静态分析 | 4. Numerical Simulations and Comparative Statics

**[中文 · 4.1]**

为直观检验上述四个核心命题的非线性动态机制、临界阈值敏感性以及随机冲击下的跨期福利分布，本节基于第 3 节的封闭方程组开展四组数值仿真与蒙特卡洛比较静态实验。所有仿真均在无量纲标准化参数体系下运行，确保解析推导与数值结果在机制与量级上严格对应。

**[English · 4.1]**

To illustrate the nonlinear dynamics, threshold sensitivities, and stochastic intertemporal welfare distributions of Propositions 1–4, we conduct four numerical and Monte Carlo comparative-statics experiments based on the exact closed-form equations of Section 3. All simulations run under a dimensionless standardized parameter system ensuring complete consistency between analytical proofs and quantitative outputs.

---

### 4.1 基准参数标定 | 4.1 Benchmark Parameter Calibration

**[中文 · 4.1.1]**

表 3 列示了全套数值仿真的基准参数设定及其对应的理论模块。在参数标定中，回报与成本系数（$r_i = 6.0,\; c_i = 0.25$）保证了无量化干扰（$m=0$）时的对称纳什均衡投入处于合理中值区间（$I^*(0) = 3.0$）；动机挤出参数（$\mu_{\min}=0.40,\; \eta=2.8$）与古德哈特参数（$\alpha=0.70,\; \beta=3.5$）分别对应实证文献中“显性计价初启即大幅削弱内在动机”（Gneezy & Rustichini, 2000; Bowles & Polanía-Reyes, 2012）与“指标考核诱发高方差表演噪声”（Manheim & Garrabrant, 2018）的典型特征；情感资本衰减率 $\lambda = 0.12$ 与清算留存系数 $\xi = 0.20$ 刻画了信任缓慢积累但跌破底线后骤然坍塌的非对称动态。

**[English · 4.1.1]**

Table 3 reports the benchmark parameter values and their corresponding theoretical modules. The return and cost scales ($r_i = 6.0,\; c_i = 0.25$) anchor the unquantified ($m = 0$) symmetric Nash equilibrium cleanly at $I^*(0) = 3.0$; the motivational crowding-out parameters ($\mu_{\min} = 0.40,\; \eta = 2.8$) and Goodhart parameters ($\alpha = 0.70,\; \beta = 3.5$) reflect the empirical stylized facts of steep initial crowding-out upon introducing explicit pricing (Gneezy and Rustichini, 2000; Bowles and Polanía-Reyes, 2012) and high-variance performative gaming under explicit proxy targets (Manheim and Garrabrant, 2018); and the decay rate $\lambda = 0.12$ paired with cliff survival ratio $\xi = 0.20$ captures the asymmetry between gradual trust building and abrupt post-breach collapse.

---

**[中文 · 4.1.2]**

**表 3：统一动态关系模型数值仿真基准参数标定表**
| 参数符号 | 经济学与模型含义 | 基准取值 | 对应理论模块 |
| :---: | :--- | :---: | :--- |
| $r_A, r_B$ | 关系基础效用系数（$R(L) = r\ln(1+L)$） | $6.0$ | 关系净效用与边际递减 |
| $c_A, c_B$ | 时间稀缺凸成本系数（$C(I) = \frac{c}{2}I^2$） | $0.25$ | 时间预算（$T=24$）与机会成本 |
| $\mu_{\min}, \eta$ | 动机挤出底线乘数与衰减速率 | $0.40,\; 2.8$ | 动机挤出效应（Frey & Jegen, 2001） |
| $\alpha, \beta$ | 古德哈特权重转移系数与博弈方差系数 | $0.70,\; 3.5$ | 古德哈特定律信号退化 |
| $\sigma_\theta, \sigma_\varepsilon, \sigma_g$ | 真实承诺先验标准差、自然噪声、粉饰噪声 | $1.0,\; 0.45,\; 1.0$ | 高斯信道互信息与条件熵 |
| $\gamma_i$ | 信息不确定性与猜忌心理折价系数 | $1.6$ | 信息不对称心理成本 |
| $\lambda$ | 情感资本自然时间衰减率 | $0.12$ | 时间衰减动态（$e^{-\lambda}$） |
| $\rho_c, \underline{L}$ | 情感资本补给效率与最低维持流动性门槛 | $0.85,\; 1.2$ | 情感资本存量积累方程 |
| $\underline{e}, \omega_u, \omega_m$ | 基线摩擦、单边透支系数、显性计价摩擦系数 | $0.8,\; 0.65,\; 1.4$ | 情绪风险敞口 $E_{\text{act},i,t}$ |
| $\xi, \Psi$ | 清算击穿留存系数、清算区间单期惩罚斜率 | $0.20,\; 6.0$ | $HF < 1$ 非线性断崖清算 |
| $\delta, q, \theta_{SC}$ | 跨期折现因子、单期外生恶化概率、沉没成本偏差系数 | $0.95,\; 0.05,\; 1.5$ | 零基测试与蒙特卡洛治理对比 |

**[English · 4.1.2]**

**Table 3: Benchmark Parameter Calibration for Numerical Simulations**
| Parameter | Economic and Model Interpretation | Benchmark Value | Theoretical Module |
| :---: | :--- | :---: | :--- |
| $r_A, r_B$ | Relational utility return scale ($R(L) = r\ln(1+L)$) | $6.0$ | Net utility & diminishing returns |
| $c_A, c_B$ | Convex time-cost coefficient ($C(I) = \frac{c}{2}I^2$) | $0.25$ | Time scarcity ($T=24$) & convex costs |
| $\mu_{\min}, \eta$ | Crowding-out floor multiplier and decay speed | $0.40,\; 2.8$ | Motivational crowding-out (Frey and Jegen, 2001) |
| $\alpha, \beta$ | Goodhart weight shift and gaming variance factor | $0.70,\; 3.5$ | Goodhart signal degradation |
| $\sigma_\theta, \sigma_\varepsilon, \sigma_g$ | Commitment prior SD, natural noise SD, gaming noise SD | $1.0,\; 0.45,\; 1.0$ | Gaussian channel mutual info & entropy |
| $\gamma_i$ | Psychological disutility weight on excess entropy | $1.6$ | Information-asymmetry suspicion cost |
| $\lambda$ | Natural temporal decay rate of emotional capital | $0.12$ | Exponential decay dynamics ($e^{-\lambda}$) |
| $\rho_c, \underline{L}$ | Emotional capital replenishment rate and liquidity floor | $0.85,\; 1.2$ | Emotional capital accumulation |
| $\underline{e}, \omega_u, \omega_m$ | Baseline friction, unilateral drain, and metering friction | $0.8,\; 0.65,\; 1.4$ | Emotional risk exposure $E_{\text{act},i,t}$ |
| $\xi, \Psi$ | Liquidation cliff survival ratio and burnout penalty slope | $0.20,\; 6.0$ | Nonlinear cliff liquidation ($HF < 1$) |
| $\delta, q, \theta_{SC}$ | Discount factor, exogenous shock hazard, sunk-cost bias | $0.95,\; 0.05,\; 1.5$ | Zero-Base Test & Monte Carlo governance |

---

### 4.2 核心仿真实验与比较静态结果分析 | 4.2 Simulation Experiments and Comparative Statics Analysis

**[中文 · 4.2.1]**

#### （1）仿真实验一：单边加码的调和平均天花板与非对称耗竭（命题 1）

**[English · 4.2.1]**

#### (1) Experiment 1: Harmonic Liquidity Ceiling and Asymmetric Exhaustion (Proposition 1)

---

**[中文 · 4.2.2]**

在常规基线摩擦（$S_t D_t F_t = 0.2$）与无外显量化干扰（$m = 0$）设定下，本实验考察对方处于不同响应度水平（$L_B \in \{1.15,\, 3.0,\, 5.0\}$）时，行动者 $A$ 沿 $I_A \in [0, 12]$ 单边加码所诱发的双向流动性、单期净效用与稳态健康因子演化，结果见图 1。

**[English · 4.2.2]**

Under baseline daily friction ($S_t D_t F_t = 0.2$) and zero exposed quantification ($m = 0$), Experiment 1 examines how agent $A$'s unilateral effort escalation over $I_A \in [0, 12]$ affects bidirectional liquidity, single-period net utility, and steady-state solvency across three partner responsiveness levels ($L_B \in \{1.15,\, 3.0,\, 5.0\}$). Figure 1 displays the results.

---

**[中文 · 4.2.3]**

![图 1 命题 1 仿真：单边加码的调和平均天花板与非对称耗竭机制](../03_model_and_sim/figures/fig1_harmonic_ceiling.png)

**[English · 4.2.3]**

![Figure 1. Proposition 1 Simulation: Harmonic Liquidity Ceiling and Asymmetric Exhaustion](../03_model_and_sim/figures/fig1_en.png)

---

**[中文 · 4.2.4]**

图 1(a) 直观印证了调和平均技术的“短板锁定”特征：无论行动者 $A$ 如何倍增自身精力投入，双向有效流动性 $L(I_A, L_B)$ 均严格受制于水平渐近线 $2 L_B$。在对称基准响应 $L_B = 3.0$ 时，流动性天花板为 $2 L_B = 6.0$，行动者 $A$ 的唯一纳什最优反应投入为 $I_A^* = 3.0$，对应最大单期净效用 $U_A^* = 7.1928$，此时稳态健康因子距离清算线极远（直至极端的 $I_A = 53.2713$ 才会触及 $HF = 1$）。然而，当对方陷入低响应或搭便车状态（$L_B = 1.15$）时，关系流动性的理论天花板被骤然压缩至 $2 L_B = 2.3$；如图 1(b) 所示，$A$ 的理性最优投入随之收缩至 $I_A^* = 2.2209$（最优单期净效用降至 $U_A^* = 4.9179$），且稳态健康因子峰值仅为 $HF_{\text{peak}} = 1.5856$。若 $A$ 违背激励相容准则继续单边加码以试图挽回关系，其净效用在越过 $I_A = 2.2209$ 后迅速转向下行并跌入负区间；与此同时，情绪风险敞口随 $(I_A - L_B)$ 线性扩张，最终在临界加码点 $\bar{I}_A = 9.4455$ 处直接击穿 $HF_A = 1$ 清算红线。这一数值对比清晰表明：在缺乏双向互惠的低响应关系中，超越最优阈值的“加倍努力”不仅边际效用为负，更会内生触发自我耗竭式的关系崩盘。

**[English · 4.2.4]**

Panel (a) of Figure 1 illustrates the bottleneck constraint of the harmonic mean: regardless of how aggressively agent $A$ escalates effort, bidirectional liquidity $L(I_A, L_B)$ remains strictly capped by the horizontal asymptote $2 L_B$. Under a balanced benchmark partner ($L_B = 3.0$), the liquidity ceiling is $2 L_B = 6.0$, agent $A$'s unique Nash best response is $I_A^* = 3.0$ yielding maximum net utility $U_A^* = 7.1928$, and steady-state solvency remains remote from breakdown (crossing $HF = 1$ only at an extreme $I_A = 53.2713$). By contrast, when the partner drops into low responsiveness or free-riding ($L_B = 1.15$), the theoretical liquidity ceiling collapses to $2 L_B = 2.3$. As Panel (b) shows, agent $A$'s optimal response contracts to $I_A^* = 2.2209$ (with maximum net utility falling to $U_A^* = 4.9179$), and peak steady-state health factor reaches only $HF_{\text{peak}} = 1.5856$. If agent $A$ violates incentive compatibility by unilaterally escalating effort beyond $I_A = 2.2209$ to salvage the relationship, net utility drops sharply into negative territory while unreciprocated exposure grows linearly with $(I_A - L_B)$, breaching the liquidation threshold $HF_A = 1$ at the critical overload point $\bar{I}_A = 9.4455$. In low-reciprocity relationships, unilateral over-investment beyond the optimum not only yields negative marginal utility but endogenously precipitates relational insolvency.

---

**[中文 · 4.2.5]**

#### （2）仿真实验二：健康因子的非线性断崖清算与沉没成本陷阱（命题 2）

**[English · 4.2.5]**

#### (2) Experiment 2: Nonlinear Liquidation Cliff and the Sunk-Cost Trap (Proposition 2)

---

**[中文 · 4.2.6]**

为检验冲击爆发后的动态相变路径与零基测试的止损价值，本实验构建了跨度为 26 期（$t = 0, \dots, 25$）的三路径对照仿真：初始阶段（$t < 6$）关系处于对称健康稳态，情感资本缓冲充裕，健康因子高达 $HF = 13.5303$（若无冲击，全周期累计贴现净福利可达 $105.9466$）。在第 $t = 6$ 期，外生结构性恶化爆发：对方响应度骤降至 $L_B = 0.5$，行动者因焦虑而陷入单边过载投入（$I_A = 6.0$），叠加冲突摩擦跃升至 $S_t D_t F_t = 2.8$，导致单期即时净效用瞬间转负（$U_{A,t} = -0.5764$）。仿真结果如图 2 所示。

**[English · 4.2.6]**

To examine post-shock nonlinear phase transitions and quantify the value of Zero-Base exit, Experiment 2 simulates three contrasting trajectories over a 26-period horizon ($t = 0, \dots, 25$). During the initial healthy phase ($t < 6$), abundant emotional capital sustains a high health factor of $HF = 13.5303$ (yielding cumulative discounted welfare of $105.9466$ over the full horizon in the absence of shocks). At period $t = 6$, an exogenous structural deterioration strikes: partner responsiveness plunges to $L_B = 0.5$, the anxious agent over-invests at $I_A = 6.0$, and conflict friction spikes to $S_t D_t F_t = 2.8$, immediately turning single-period net utility negative ($U_{A,t} = -0.5764$). Figure 2 presents the dynamic paths.

---

**[中文 · 4.2.7]**

![图 2 命题 2 仿真：健康因子 HF 的非线性断崖清算与沉没成本陷阱](../03_model_and_sim/figures/fig2_liquidation_cliff.png)

**[English · 4.2.7]**

![Figure 2. Proposition 2 Simulation: Nonlinear Liquidation Cliff and Sunk-Cost Entrapment](../03_model_and_sim/figures/fig2_en.png)

---

**[中文 · 4.2.8]**

图 2(a) 揭示了关系崩塌的强烈非线性特征：尽管冲击在第 $t = 6$ 期即已导致单期效用转负，但得益于前期沉淀的情感资本存量，当期健康因子仍维持在安全线以上的 $HF_6 = 1.8858$。随后在自然衰减率 $\lambda = 0.12$ 与持续高风险敞口的双重消耗下，健康因子沿平滑指数曲线快速滑落：采用事前预警与零基测试的路径在 $t = 10$ 触发预警门槛（$HF_{10} = 1.1669 < 1.25$）后果断止损退出，锁定累计贴现净福利 $36.1913$。相反，受沉没成本锚定（$\theta_{SC} = 1.5$）支配而拒绝止损的滞留路径在 $t = 12$ 正式击穿清算线（$HF_{12} = 0.9179 < 1$）；一旦越过临界点，信任锚点断裂（$\xi = 0.20$）引发次期健康因子由 $0.9179$ 垂直坠落至 $HF_{13} = 0.1628$，单期缩水超过 $82\%$，呈现典型的“断崖式归零”。图 2(b) 进一步量化了滞留代价：沉没成本拖延路径的全周期累计贴现福利被侵蚀至仅剩 $3.0301$，相较零基测试路径额外承受了高达 $\Delta W = \mathcal{L}_{\text{trap}} = 33.1612$ 的净福利损失——相当于白白吞噬了及时止损本可保全福利的 $91.63\%$。

**[English · 4.2.8]**

Panel (a) of Figure 2 highlights the strongly nonlinear nature of relational breakdown. Although single-period net utility turns negative immediately at $t = 6$, previously accumulated emotional capital buffers the shock so that solvency remains temporarily above unity at $HF_6 = 1.8858$. Under natural decay ($\lambda = 0.12$) and persistent high exposure, however, the health factor slides smoothly downward: the Zero-Base exit policy triggers its pre-committed warning line ($HF < 1.25$) at $t = 10$ ($HF_{10} = 1.1669$) and exits cleanly, preserving cumulative discounted welfare of $36.1913$. Conversely, the sunk-cost trapped agent ($\theta_{SC} = 1.5$) continues staying until breaching liquidation at $t = 12$ ($HF_{12} = 0.9179 < 1$). Once the threshold is crossed, the trust-anchor collapse ($\xi = 0.20$) causes next-period solvency to plummet from $0.9179$ to $HF_{13} = 0.1628$—a single-period drop exceeding $82\%$—locking the relationship into irreversible collapse. Panel (b) quantifies the entrapment cost: cumulative discounted welfare along the sunk-cost path erodes down to $3.0301$, incurring an avoidable net welfare loss of $\Delta W = \mathcal{L}_{\text{trap}} = 33.1612$—erasing $91.63\%$ of the welfare that timely Zero-Base exit would have preserved.

---

**[中文 · 4.2.9]**

#### （3）仿真实验三：量化悖论——双通道退化与自证预言式清算（命题 3）

**[English · 4.2.9]**

#### (3) Experiment 3: The Quantification Paradox—Dual-Channel Degradation and Self-Fulfilling Liquidation (Proposition 3)

---

**[中文 · 4.2.10]**

本实验将外显量化程度 $m = \kappa \phi$ 在区间 $[0, 1]$ 上连续扫描，定量解剖偏好通道（动机挤出）与信息通道（古德哈特信号退化）如何联手摧毁原本健康的关系均衡，结果见图 3。

**[English · 4.2.10]**

Experiment 3 sweeps exposed quantification $m = \kappa \phi$ continuously across $[0, 1]$ to dissect how the preference channel (motivational crowding-out) and the information channel (Goodhart signal degradation) jointly dismantle a healthy relational equilibrium. Figure 3 displays the results.

---

**[中文 · 4.2.11]**

![图 3 命题 3 仿真：量化悖论——古德哈特信号退化、动机挤出与自证预言式清算](../03_model_and_sim/figures/fig3_quantification_paradox.png)

**[English · 4.2.11]**

![Figure 3. Proposition 3 Simulation: The Quantification Paradox and Self-Fulfilling Liquidation](../03_model_and_sim/figures/fig3_en.png)

---

**[中文 · 4.2.12]**

图 3(a) 展示了两条负向反身通道的同步恶化：一方面，随着 $m$ 从 $0$ 升至 $1$，内在温情乘数 $\mu(m)$ 从 $1.0000$ 呈凸性急剧滑落至 $0.4365$（降幅达 $56.35\%$），且在 $m \in [0, 0.3]$ 的计价初启阶段下跌斜率最为陡峭，印证了“一旦开始显性记账，共同体信任框架即刻受损”的行为特征；另一方面，在古德哈特信号博弈作用下，观测行为对对方真实诚意类型的互信息 $I(\theta_{-i}; Y_{-i}(m))$ 由 $0.8907$ 断崖式塌缩至 $0.0120$（信息有效载荷流失 $98.65\%$），相对应的超额条件熵 $\Delta H(m)$ 由 $0$ 飙升至 $0.8787$，表明高频显性考核非但未能“看清对方”，反而制造出近乎纯粹的表演性噪声。

**[English · 4.2.12]**

Panel (a) of Figure 3 illustrates the simultaneous breakdown across both reflexive channels. As $m$ rises from $0$ to $1$, the intrinsic warmth multiplier $\mu(m)$ drops convexly from $1.0000$ to $0.4365$ (a $56.35\%$ reduction), with the steepest slope occurring in the initial metering band $m \in [0, 0.3]$, confirming that the mere introduction of overt scorekeeping immediately damages the communal trust frame. Simultaneously, under adversarial Goodhart gaming, mutual information $I(\theta_{-i}; Y_{-i}(m))$ collapses from $0.8907$ to $0.0120$ (a $98.65\%$ loss of informative signal payload), driving excess conditional entropy $\Delta H(m)$ from $0$ up to $0.8787$. High-frequency explicit auditing thus fails to reveal true sincerity, replacing authentic signals with nearly pure performative noise.

---

**[中文 · 4.2.13]**

图 3(b) 刻画了双通道反身性叠加战略互补缩水后的均衡后果：对称纳什均衡投入 $I^*(m)$ 从 $3.0000$ 收缩至 $1.8426$（降幅 $38.58\%$），均衡单期净福利 $U^*(m)$ 则由 $7.1928$ 暴跌至 $0.9057$（损失高达 $87.41\%$）。更为触目惊心的是，在具有适度常规生活摩擦（$S_t D_t F_t = 1.6$）的健康关系中，当 $m = 0$ 时稳态健康因子高达 $HF^{\text{ss}}(0) = 5.6376$，处于极其稳固的安全区间；然而随着显性量化程度提高，稳态健康因子单调坠落并在临界暴露度 $\bar{m} = 0.5915$ 处跌破 $HF = 1$（至 $m = 1$ 时跌至 $HF^{\text{ss}}(1) = 0.5548$）。这意味着，一旦日常互动中的外显计价强度跨过 $\bar{m} = 0.5915$，关系甚至不需要遭遇任何外部背叛或负面冲击，单凭“持续打分与核算”本身就会内生触发**自证预言式清算**。

**[English · 4.2.13]**

Panel (b) traces how strategic-complementarity retrenchment amplifies these welfare losses. Symmetric Nash equilibrium effort $I^*(m)$ contracts from $3.0000$ to $1.8426$ (a $38.58\%$ decline), while single-period equilibrium net welfare $U^*(m)$ drops from $7.1928$ to $0.9057$ (an $87.41\%$ loss). Under moderate routine life friction ($S_t D_t F_t = 1.6$), an unmetered relationship enjoys robust steady-state solvency at $HF^{\text{ss}}(0) = 5.6376$; yet raising $m$ drives solvency monotonically downward until it breaches $HF = 1$ at the critical exposure threshold $\bar{m} = 0.5915$ (falling to $HF^{\text{ss}}(1) = 0.5548$ at $m = 1$). Beyond $\bar{m} = 0.5915$, an initially healthy relationship needs no external betrayal or exogenous shock to fail—explicit scorekeeping alone triggers **self-fulfilling liquidation**.

---

**[中文 · 4.2.14]**

#### （4）仿真实验四：三种关系治理机制的蒙特卡洛比较（命题 4）

**[English · 4.2.14]**

#### (4) Experiment 4: Monte Carlo Comparison of Relational Governance Regimes (Proposition 4)

---

**[中文 · 4.2.15]**

为在随机动态环境中检验命题 4 的跨期最优性结论，本实验对 $N = 2500$ 条独立随机路径进行了跨期 $T = 60$ 期的蒙特卡洛仿真，考察外生结构性恶化概率 $q \in [0.005, 0.15]$ 变化时，策略 A（纯盲目信任，$\kappa_t \equiv 0$）、策略 B（全天候显性定价，$\kappa_t \equiv 1,\; \bar{\phi} = 0.65$）与策略 C（事前承诺状态依赖双模式治理）的期望贴现福利与尾部风险表现，结果如图 4 所示。

**[English · 4.2.15]**

To evaluate Proposition 4 in a fully stochastic environment, Experiment 4 simulates $N = 2500$ independent random trajectories over $T = 60$ periods across exogenous deterioration probabilities $q \in [0.005, 0.15]$, comparing Policy A (Pure Blind Trust, $\kappa_t \equiv 0$), Policy B (Continuous Explicit Pricing, $\kappa_t \equiv 1,\; \bar{\phi} = 0.65$), and Policy C (Pre-Committed State-Contingent Dual-Mode Governance). Figure 4 presents the comparative outcomes.

---

**[中文 · 4.2.16]**

![图 4 命题 4 仿真：三种关系治理机制的跨期期望福利与尾部风险对比](../03_model_and_sim/figures/fig4_dual_mode_comparison.png)

**[English · 4.2.16]**

![Figure 4. Proposition 4 Simulation: Intertemporal Welfare and Tail-Risk Comparison](../03_model_and_sim/figures/fig4_en.png)

---

**[中文 · 4.2.17]**

首先，在单期健康福利层面，策略 B 虽能防范沉没成本拖延，但持续暴露度 $\bar{\phi} = 0.65$ 将健康期单期效用由 $U_G(0) = 7.1928$ 压低至 $U_G(0.65) = 1.4792$，等价于在每一期正常互动中强行征收高达 $5.7136$ 的“日常量化税”（耗散了 $79.43\%$ 的关系盈余）。由此在图 4(a) 中可以看到，在整个风险参数区间 $q \in [0.005, 0.15]$ 上，策略 C（事前承诺双模式）的期望贴现福利曲线始终严格居于最上方，形成了对策略 A 与策略 B 的全局占优；而策略 A 与策略 B 则呈现出鲜明的权衡交叉——低风险环境下策略 A 凭借免缴量化税优于策略 B，但随着恶化风险 $q$ 攀升，策略 A 的沉没成本延迟损失迅速吞噬其日常优势。

**[English · 4.2.17]**

At the single-period level, although Policy B prevents sunk-cost delay, maintaining continuous visibility $\bar{\phi} = 0.65$ depresses healthy-period utility from $U_G(0) = 7.1928$ to $U_G(0.65) = 1.4792$—imposing a per-period "daily quantification tax" of $5.7136$ that dissipates $79.43\%$ of healthy relational surplus. Consequently, Panel (a) of Figure 4 demonstrates that Policy C strictly dominates both single-regime extremes across the entire hazard domain $q \in [0.005, 0.15]$. Meanwhile, Policies A and B exhibit a classic crossover trade-off: Policy A outperforms Policy B in low-hazard environments by avoiding the daily quantification tax, but as deterioration risk $q$ climbs, Policy A's sunk-cost delay losses overwhelm its everyday advantage.

---

**[中文 · 4.2.18]**

图 4(b) 进一步报告了基准风险情景（$q = 0.05$）下三种策略的期望均值与 $10\%$ 左尾风险分位（$P_{10}$）对比：

**[English · 4.2.18]**

Panel (b) details the expected mean and 10th-percentile left-tail risk ($P_{10}$) at the benchmark hazard rate $q = 0.05$:

---

**[中文 · 4.2.19]**

- **策略 A（纯盲目信任）**：期望福利为 $38.99$，但波动极大（标准差 $61.33$），$10\%$ 尾部风险分位深陷灾难性负区间（$P_{10} = -43.30$），直观映射了“平时毫无防备、遇险血本无归”的情感重创；
- **策略 B（全天候显性定价）**：虽将极端尾部风险收敛至 $P_{10} = -4.77$（标准差降至 $10.06$），但沉重的日常量化税与内生异化风险使其期望福利萎缩至区区 $8.78$，属于典型的“为了防备小概率车祸而彻底放弃行驶”；
- **策略 C（事前承诺双模式治理）**：兼具高均值与强尾部保护，期望贴现福利高达 $66.14$（标准差 $45.14$），且是唯一实现 $10\%$ 左尾分位严格为正（$P_{10} = 5.29$）的治理机制。相较于纯盲目信任与全天候显性定价，双模式治理的跨期期望福利分别实现了 $+69.64\%$ 与 $+653.74\%$ 的显著跃升。

**[English · 4.2.19]**

- **Policy A (Pure Blind Trust)**: Achieves mean welfare of $38.99$ but suffers extreme volatility (SD $= 61.33$) and catastrophic left-tail exposure ($P_{10} = -43.30$), reflecting unprotected emotional ruin upon structural deterioration;
- **Policy B (Continuous Explicit Pricing)**: Contains extreme tail losses at $P_{10} = -4.77$ (SD $= 10.06$), but heavy everyday quantification taxes and endogenous alienation hazard reduce mean welfare to just $8.78$;
- **Policy C (Pre-Committed Dual-Mode Governance)**: Combines high expected returns with robust downside truncation, achieving mean discounted welfare of $66.14$ (SD $= 45.14$) and standing as the **only** regime with a strictly positive 10th-percentile tail outcome ($P_{10} = 5.29$). Relative to Pure Blind Trust and Continuous Explicit Pricing, Dual-Mode Governance delivers expected intertemporal welfare gains of $+69.64\%$ and $+653.74\%$, respectively.

---

**[中文 · 4.2.20]**

上述四组仿真实验从静态均衡、非线性动力学到随机蒙特卡洛分布，构成了环环相扣的数值证据链：经济学理性既非应当被全盘驱逐出人际领域的“异端”，亦非可以无边界嵌入日常互动的“最优定价机器”；其真正且唯一帕累托占优的生态位，在于充当**事前承诺、默认静默、危机触发的底线风控熔断器**。

**[English · 4.2.20]**

Across static equilibria, nonlinear dynamics, and stochastic welfare distributions, the four numerical experiments converge on a single structural conclusion: economic rationality neither belongs outside interpersonal life altogether nor functions as an all-weather pricing engine for everyday intimacy. Its unique welfare-dominant role is that of an **ex-ante pre-committed, default-off, crisis-triggered circuit breaker**.

---

## 5 伦理建构：状态依赖双模式治理的规范准则 | 5. Normative Framework: State-Contingent Dual-Mode Governance

**[中文 · 5.1]**

第 3 节的解析证明与第 4 节的数值仿真共同指向一个核心洞见：将经济学工具直接嵌入日常互动，绝非无成本的“中性观察”，而是会抬升信号条件熵 $\Delta H(m_t)$ 并侵蚀内在动机乘数 $\mu(m_t)$ 的反身性干预（命题 3）；但彻底放弃理性风控，又会使个体困于调和平均天花板与沉没成本滞留陷阱，最终滑向不可逆的情感断崖清算（命题 1、命题 2）。基于命题 4 证明的状态依赖双模式治理最优性，本节建构一套可操作的**规范伦理架构（Normative Ethical Framework）**，界定工具理性的合法边界、提出四项规范准则，并回应核心方法论反驳。

**[English · 5.1]**

The analytical proofs in Section 3 and the numerical simulations in Section 4 converge on a central insight: embedding economic and financial-engineering metrics directly into routine interpersonal interaction is never a costless, neutral measurement act. Rather, it operates as a reflexive intervention that raises signal conditional entropy $\Delta H(m_t)$ and erodes the intrinsic motivation multiplier $\mu(m_t)$ (Proposition 3). Conversely, abandoning rational risk boundaries altogether exposes individuals to the harmonic-mean ceiling and sunk-cost entrapment under asymmetric withdrawal or persistent shocks, culminating in irreversible emotional liquidation (Propositions 1 and 2). Building on the intertemporal optimality of state-contingent dual-mode governance established in Proposition 4, this section translates our formal results into an actionable normative framework—delineating the legitimate domain of instrumental rationality, articulating four operational governance principles, and addressing key methodological and ethical objections.

---

### 5.1 理性工具的合法边界：从“最优定价与情感操控”转向“底线防线与自我保全” | 5.1 The Legitimate Domain of Economic Rationality: From Optimal Pricing to Downside Protection

**[中文 · 5.1.1]**

围绕理性选择框架能否进入非市场领域，既有规范争论长期陷入二元对立。一方面，新古典经济学扩张传统试图将家庭、婚姻与社会互动全面纳入边际效用最大化与均衡分析（Becker, 1976, 1981; Lazear, 2000），在揭示时间稀缺与激励错配时颇具洞见，却普遍将“计算行为本身”视作无摩擦工具；另一方面，经济哲学与经济社会学批评深刻指出，亲密关系与忠诚属于不可通约的非市场善品——依据 Anderson (1993)的表达性估值理论（Expressive Theory of Value），爱与信任的内在价值依赖于非功利的尊重表达，而 Sandel (2012)的“腐蚀性批判（Corruption Objection）”更表明，对非市场善品明码标价本身就会改变其道德性质。在认知层面，Fiske (1991)区分了“共同体共享（Communal Sharing, CS）”与“市场定价（Market Pricing, MP）”两种基本关系语法，用 MP 语法测度 CS 领域的亲密承诺不仅降低效率，还会触发禁忌权衡反感与信任崩塌（Fiske & Tetlock, 1997; Tetlock, 2003）。

**[English · 5.1.1]**

Normative debates over extending rational-choice theory to non-market domains have long divided along a sharp fault line. Neoclassical expansionists bring marriage, household production, and social exchange squarely under utility maximization and equilibrium analysis (Becker, 1976, 1981; Lazear, 2000). While incisive in diagnosing resource scarcity and incentive misalignment, this tradition implicitly treats evaluation itself as a frictionless, non-reactive observer. Moral philosophers and economic sociologists push back on constitutive grounds: under Anderson's (1993) expressive theory of value, love and loyalty depend on non-instrumental modes of regard that scalar pricing cannot represent, while Sandel's (2012) corruption objection argues that pricing non-market goods actively alters and degrades their meaning. From a cognitive perspective, Fiske (1991) distinguishes *Communal Sharing* (CS) from *Market Pricing* (MP) as structurally incompatible relational grammars; importing MP scorekeeping into CS commitments not only reduces efficiency but provokes taboo trade-off outrage and rapid relational unraveling (Fiske and Tetlock, 1997; Tetlock, 2003).

---

**[中文 · 5.1.2]**

然而，完全排斥理性计算的浪漫化立场同样存在伦理盲区：当关系出现持续单边剥削或情绪透支时，缺乏止损边界的“绝对共同体共享”极易沦为道德绑架的温床，迫使高投入方在 $HF_t < 1$ 中耗尽自我。正如 Zelizer (2005)批判“敌对世界（Hostile Worlds）”教条时所指出的，经济边界与亲密纽带并非绝对隔绝，关键在于行动者通过恰当的**关联工作（Relational Work）**为理性工具划定合法的符号边界。

**[English · 5.1.2]**

Yet banishing economic reasoning altogether leaves an equally acute normative blind spot. When a relationship deteriorates into chronic unilateral extraction, free-riding, or emotional depletion, unbounded communal sharing can trap the more committed partner in moral coercion and drive them into emotional insolvency ($HF_t < 1$). Rejecting this "hostile worlds" dichotomy, Zelizer (2005) shows that intimate ties and economic boundaries routinely coexist through deliberate *relational work*—the ongoing social practice of drawing appropriate symbolic lines around calculation and exchange.

---

**[中文 · 5.1.3]**

据此，本文主张对理性工具实施根本性的**规范功能转向**：其合法边界**绝非在健康关系中追求“边际最优定价”或“情感操控”，而是作为时间稀缺约束（$T = 24$）下的“底线防线（Downside Protection）”与“自我保全（Self-Preservation）”机制**。日常互动中工具理性主动退场，以护卫 Anderson (1993)、Sandel (2012)与 Fiske (1991)捍卫的非市场善品纯度；尾部风险防线上则借鉴 Elster (1979)的“尤利西斯事前承诺（Pre-commitment）”，于清醒期预先筑牢客观护栏，实现工具理性与规范伦理的内在自洽。

**[English · 5.1.3]**

We therefore advocate a structural reorientation of economic rationality in personal life: **its legitimate role is not continuous marginal pricing or tactical leverage in healthy ties, but downside protection and self-preservation under the binding daily time constraint ($T = 24$).** Within healthy interaction, explicit calculation steps aside to preserve the non-market norms articulated by Anderson (1993), Sandel (2012), and Fiske (1991). On the downside margin, however, actors rely on Elster's (1979) Ulysses pre-commitment logic, installing objective guardrails while clear-headed to forestall asymmetric exhaustion—reconciling formal decision theory with relational ethics.

---

### 5.2 双模式治理的四项规范准则 | 5.2 Four Normative Principles of Dual-Mode Governance

**[中文 · 5.2.1]**

为将命题 4 的策略 C 转化为行动指南，本文划分**日常信任模式（Mode I：$\kappa_t = 0, \phi_t = 0$）**与**底线风控模式（Mode II：$\kappa_t = 1, \phi_t \approx 0$）**，并确立以下四项规范准则。

**[English · 5.2.1]**

To operationalize Policy C from Proposition 4, we partition relational governance into two discrete regimes—**Routine Trust Mode (Mode I: $\kappa_t = 0, \phi_t = 0$)** and **Downside Risk-Control Mode (Mode II: $\kappa_t = 1, \phi_t \approx 0$)**—governed by four normative principles.

---

**[中文 · 5.2.2]**

#### 准则一：默认关闭原则（Default-Off Rationality）

**[English · 5.2.2]**

#### Principle 1: Default-Off Rationality

---

**[中文 · 5.2.3]**

在关系处于健康安全区（$HF_t \ge \underline{HF} > 1$ 且无原则违约）时，行动者应将理性核算引擎保持“默认关闭”（$\kappa_t = 0$），主动容忍短期非对称投入与模糊账本。命题 3 已证明动机挤出乘数 $\mu(m_t)$ 具有严格凸性（$\mu''(m) > 0$），即从零计价（$m_t = 0$）跨入微弱显性计价（$m_t > 0$）的初期，信任折损斜率最为陡峭，这与 Gneezy & Rustichini (2000)及 Heyman & Ariely (2004)发现的社会规范向市场规范切换断崖高度吻合。依据 Spence (1973)的信号博弈与 Bénabou & Tirole (2006)的亲社会信号机制，**主动放弃即时核算、甘愿承担微小短期吃亏风险，本身即构成不可伪造的昂贵信号（Costly Signal）**，它向对方传递了真实的高承诺类型（$\theta_i$），从而压低猜忌折价 $\gamma_i \Delta H$ 并锁定高互惠均衡。

**[English · 5.2.3]**

Whenever a relationship operates safely above its warning threshold ($HF_t \ge \underline{HF} > 1$) without baseline violations, actors should leave explicit accounting switched off ($\kappa_t = 0$), preserving *deliberate relational slack* and *unmetered reciprocity*. Proposition 3 demonstrates that the crowding-out multiplier $\mu(m_t)$ is strictly convex ($\mu''(m) > 0$): trust erodes most steeply at the initial margin from zero accounting ($m_t = 0$) into even mild explicit scorekeeping ($m_t > 0$), mirroring the discontinuous shift from social to market norms documented by Gneezy and Rustichini (2000) and Heyman and Ariely (2004). Seen through costly signaling (Spence, 1973) and prosocial image models (Bénabou and Tirole, 2006), **voluntarily foregoing real-time scorekeeping—and absorbing modest short-run exposure to opportunism—serves as a credible costly signal** of high intrinsic commitment $\theta_i$. That signal dampens suspicion costs $\gamma_i \Delta H$ and sustains a high-reciprocity equilibrium.

---

**[中文 · 5.2.4]**

#### 准则二：事前熔断原则（Ex-Ante Circuit Breakers）

**[English · 5.2.4]**

#### Principle 2: Ex-Ante Circuit Breakers

---

**[中文 · 5.2.5]**

日常关闭计算并不意味着放任自流，模式切换权必须交由 Elster (1979)式的**事前底线熔断器**，而非危机临场的主观直觉。命题 4 的动态不一致分析表明：若缺乏事前锚定阈值 $\underline{HF}$，当关系坠入恶化态 $\mathcal{S}_B$ 时，历史沉没成本 $SC_t$ 会经由行为偏差项 $\theta_{SC}\ln(1+SC_t)$ 扭曲主观留存估值，诱使个体在亏损域持续加码翻本（Kahneman & Tversky, 1979; Arkes & Blumer, 1985），直至跌破 $HF_t < 1$ 酿成断崖损失。事前熔断要求个体在情绪平稳的清醒期预先确立低频、客观的触发条件——例如不可逾越的原则红线（蓄意欺骗、人格贬损、实质背叛）、连续多期的单边流动性枯竭（$L_{A,t} \gg L_{B,t}$）或可观测的身心耗竭信号（对应 $HF_t < \underline{HF}$），从而同时阻断日常过度算计与危机麻木拖延。

**[English · 5.2.5]**

Suspending routine scorekeeping does not imply unguarded passivity; rather, regime switching must rest on **ex-ante pre-committed circuit breakers** (Elster, 1979) instead of ad hoc judgment under emotional stress. As Proposition 4's dynamic-inconsistency analysis demonstrates, once a relationship slides into state $\mathcal{S}_B$ without a pre-set trigger $\underline{HF}$, accumulated sunk costs $SC_t$ inflate subjective continuation values through $\theta_{SC}\ln(1 + SC_t)$. Anchored by past investment, agents gamble for resurrection in the loss domain (Kahneman and Tversky, 1979; Arkes and Blumer, 1985) until $HF_t < 1$ precipitates a discontinuous threshold collapse. Ex-ante circuit breakers anchor Mode II activation to low-frequency, verifiable triggers agreed upon in calm states—non-negotiable behavioral red lines (deliberate deception, dignity violations, substantive betrayal), multi-period unilateral liquidity collapse ($L_{A,t} \gg L_{B,t}$), or persistent psychological depletion ($HF_t < \underline{HF}$)—disciplining both daily over-monitoring and crisis procrastination.

---

**[中文 · 5.2.6]**

#### 准则三：非对称透明度原则（Asymmetric Visibility / $\phi$-Control）

**[English · 5.2.6]**

#### Principle 3: Asymmetric Visibility ($\phi$-Control)

---

**[中文 · 5.2.7]**

将外显量化程度拆解为核算强度 $\kappa_t$ 与暴露度 $\phi_t$ 的乘积（$m_t = \kappa_t \phi_t$），揭示了一项关键伦理界分：**启动理性审计（$\kappa_t = 1$）绝不意味着将计分板公开摊牌（$\phi_t \to 1$）**。该准则严格区分两类实践：

**[English · 5.2.7]**

Factoring exposed quantification into accounting intensity and observability ($m_t = \kappa_t \phi_t$) reveals a sharp operational boundary: **running a rational downside audit ($\kappa_t = 1$) does not require putting a scoreboard in front of one's partner ($\phi_t \to 1$).** This principle separates two fundamentally distinct practices:

---

**[中文 · 5.2.8]**

1. **内部隐私止损审计（$\kappa_t = 1, \phi_t \approx 0$）**：当预警触发时，行动者在私密复盘中冷静评估情绪敞口 $E_{\text{act},t}$、情感存量 $C_{\text{emo},t}$ 与前瞻价值 $V_{\text{cont},t}$，以校准认知误差并决定自身进退。此时 $m_t \approx 0$，既实现风控纠偏，又切断了古德哈特表演与动机挤出通道。
2. **关系内显性施压计价（$\kappa_t = 1, \phi_t \to 1$）**：将个人算计外化为高频翻旧账、付出清单对质或扣分威胁。此时 $m_t \to 1$，不仅立即触发命题 3 的信噪比塌缩（对手转向低成本粉饰 $g_{-i,t}$）与善意枯竭，更会将防卫工具异化为权力规训武器。因此，除正式商业契约条款外，日常关系审计必须坚持“对己清醒、对人留白”的 $\phi$ 严格收敛原则。

**[English · 5.2.8]**

1. **Private Downside Auditing ($\kappa_t = 1, \phi_t \approx 0$):** Once a circuit breaker trips, the actor privately assesses emotional exposure $E_{\text{act},t}$, emotional capital $C_{\text{emo},t}$, and forward-looking continuation value $V_{\text{cont},t}$ to debias personal judgment and guide exit or boundary decisions. Keeping $m_t \approx 0$ captures the full diagnostic gain without triggering signal jamming or a crowding-out tax.
2. **Overt Coercive Scorekeeping ($\kappa_t = 1, \phi_t \to 1$):** Externalizing private audits into grievance tallies, ledger confrontations, or punitive scorecards drives $m_t \to 1$. By Proposition 3, overt scoring backfires immediately—inducing low-cost performative gaming $g_{-i,t}$, eroding goodwill, and transforming a defensive safeguard into an instrument of interpersonal control. Outside formal commercial agreements, relational auditing requires private clarity paired with strict overt restraint ($\phi$-control).

---

**[中文 · 5.2.9]**

#### 准则四：退出尊严原则（Dignified Exit under Voice & Zero-Base Test）

**[English · 5.2.9]**

#### Principle 4: Dignified Exit under Voice and the Zero-Base Test

---

**[中文 · 5.2.10]**

触发 Mode II 并非冷酷的“即时清仓”。结合 Hirschman (1970)的“退出—呼吁—忠诚”框架，退出前应保留边界清晰的**有限呼吁窗口（Bounded Voice Window）**：行动者以非记账、非施压的坦诚表达传递底线感受与修正期待，检验对方是否付出具备真实成本的改善行动，而非 Crawford & Sobel (1982)意义上的零成本空谈（Cheap Talk）。若呼吁窗口期满后双向流动性 $L_t$ 仍无实质回升，且剥离沉没成本 $SC_t$ 后的零基前瞻价值满足 $V_{\text{cont},t} < 0$（对应实物期权判据 $V_{\text{option},t} = p_t V_{\text{future}} - C_{\text{holding},t} < 0$，参见 Dixit & Pindyck, 1994），则应果断体面退出。该原则确立了时间绝对稀缺（$T = 24$）下自我保全的道德正当性——及时止损不仅保护个体免遭彻底耗竭，也避免双方滑入 $HF_t \ll 1$ 的毁灭性仇恨清算。

**[English · 5.2.10]**

Entering Mode II does not prescribe abrupt, mechanical abandonment. Integrating Hirschman's (1970) *Exit, Voice, and Loyalty* framework, exit should be preceded by a clearly bounded **Voice Window**: the actor communicates core boundaries and unmet needs candidly—without scorekeeping or coercive tallies—and evaluates whether the partner responds with costly, verifiable behavioral adjustment rather than costless promises (cheap talk; Crawford and Sobel, 1982). If bidirectional liquidity $L_t$ fails to recover by the end of the Voice window and the sunk-cost-free continuation value remains negative ($V_{\text{cont},t} < 0$, or in simplified real-options form $V_{\text{option},t} = p_t V_{\text{future}} - C_{\text{holding},t} < 0$; Dixit and Pindyck, 1994), the actor should execute a decisive, dignified exit. Under absolute time scarcity ($T = 24$), exiting a persistently value-destroying relationship is ethically legitimate: it preserves personal solvency while sparing both parties the corrosive hostility of deep insolvency ($HF_t \ll 1$).

---

### 5.3 方法论局限与四项核心反驳回应 | 5.3 Methodological Boundaries and Responses to Four Potential Objections

**[中文 · 5.3.1]**

任何试图形式化人际治理边界的理论，都必须正面回应其经验与规范层面的四大核心反驳：

**[English · 5.3.1]**

Any formal framework delineating relational governance boundaries must confront four central methodological and normative critiques:

---

**[中文 · 5.3.2]**

**反驳一：输入端的主观编码偏差（Subjective Coding Bias）。** 模型中的 $C_{\text{emo},t}$、$E_{\text{act},t}$ 与 $L_{i,t}$ 缺乏客观市场标价，依赖主观感知编码；若个体敏感偏执，双模式机制可能因错误编码频繁误触发 Mode II，造成“假阳性退出”。 *回应*：该局限恰恰反证了双模式框架相对于连续定价的稳健性。本框架并不要求对情感进行精确基数赋值，健康因子 $HF_t$ 与阈值 $\underline{HF}$ 在实践中作为**序数化、分档式的粗粒度风控指标**运行，其抗噪容错率远高于依赖精确边际相等的连续计价；加之事前熔断原则锚定于低频客观事实并辅以 Hirschman 呼吁窗口校验，已将偶发误报成本压缩至命题 4 中的极小项 $k_{\text{sw}}$。

**[English · 5.3.2]**

**Objection 1: Subjective Coding Bias on Inputs.** Critics may argue that emotional capital $C_{\text{emo},t}$, exposure $E_{\text{act},t}$, and responsiveness $L_{i,t}$ lack objective market prices and rely on subjective encoding; hypersensitive individuals might therefore suffer frequent false-positive triggers into Mode II. *Response:* This limitation underscores rather than weakens the advantage of dual-mode governance over continuous pricing. Our framework does not require cardinal precision in scoring affection; operationally, $HF_t$ and $\underline{HF}$ function as **coarse, ordinal risk bands** (safe, alert, breach), which are far more noise-tolerant than continuous marginal-equality conditions. Anchoring triggers to low-frequency objective behavioral facts and confirming them through a bounded Hirschman Voice window keeps expected false-alarm costs within the minor switching-cost term $k_{\text{sw}}$ of Proposition 4.

---

**[中文 · 5.3.3]**

**反驳二：系统非平稳性与外生“黑天鹅”冲击（Non-Stationarity & Structural Breaks）。** 当伴侣或挚友遭遇重病、失业或家庭变故等外生危机时，其短期响应度 $L_{-i,t}$ 必然骤降；若机械套用短板互补与 $HF_t$ 预警，岂非在对方最脆弱时“理性抛弃”？ *回应*：模型中 $L_{-i,t} = \psi_{-i} I_{-i,t}$ 同时受内在承诺 $\theta_{-i}$ 与外生约束支配。可观测的外生困顿并不代表 $\theta_{-i}$ 恶化，亦不应计入恶意单边剥削敞口 $\omega_u \max(0, L_{i,t}-L_{-i,t})$；相反，平时在 Mode I 下累积的情感资本存量 $C_{\text{emo},t}$ 本就是用于吸收此类罕见冲击的**逆周期缓冲垫**。Mode II 熔断器瞄准的是结构性激励背离与持续恶意透支（进入吸收态 $\mathcal{S}_B$），而非暂时性外生危机。

**[English · 5.3.3]**

**Objection 2: Non-Stationarity and Exogenous "Black Swan" Shocks.** When a partner or close friend suffers severe illness, job loss, or bereavement, their short-run responsiveness $L_{-i,t}$ inevitably drops. Does harmonic-mean complementarity imply abandoning loved ones at their most vulnerable moment? *Response:* In our model, $L_{-i,t} = \psi_{-i} I_{-i,t}$ reflects both intrinsic commitment $\theta_{-i}$ and exogenous constraints. Observable exogenous hardship does not signal deterioration in $\theta_{-i}$ and should not be coded as exploitative unilateral exposure $\omega_u \max(0, L_{i,t} - L_{-i,t})$. On the contrary, the substantial emotional capital stock $C_{\text{emo},t}$ accumulated during Mode I exists precisely as a **counter-cyclical buffer** to absorb rare exogenous shocks. Mode II circuit breakers target structural incentive betrayal and persistent unilateral extraction (transition into absorbing state $\mathcal{S}_B$), not temporary exogenous adversity.

---

**[中文 · 5.3.4]**

**反驳三：双边行动者的目标函数异质性（Heterogeneous Objective Functions）。** 现实双方在时间成本 $c_i$、猜忌敏感度 $\gamma_i$、衰减率 $\lambda_i$ 及暴露度耐受上限上往往显著不对称，一方视为正常沟通的界限陈述，另一方可能感知为高暴露施压（$\phi_t$ 骤升）。 *回应*：异质性并未削弱双模式逻辑，反而凸显了**健康期“元沟通（Meta-Communication）”**的重要性。双方应在 Mode I 内就彼此敏感红线与冲突沟通方式达成低摩擦共识（Zelizer, 2005），并在日常互动中遵循“向对量化更敏感一方收敛”的保守暴露度约束；不同关系类型的参数异质性将在第 6 节进一步展开。

**[English · 5.3.4]**

**Objection 3: Heterogeneous Objective Functions Across Partners.** Real-world partners often differ markedly in time opportunity costs $c_i$, suspicion sensitivity $\gamma_i$, decay rates $\lambda_i$, and tolerance for explicit accounting; what one partner views as routine boundary-setting may be perceived by the other as high-exposure scorekeeping ($\phi_t$ spiking). *Response:* Preference heterogeneity reinforces the value of **healthy-state meta-communication** (Zelizer, 2005). Partners should align during Mode I on mutual red lines and acceptable conflict norms, while adopting a conservative visibility ceiling anchored to the more quantification-sensitive partner. Section 6 explores how governance parameters vary systematically across relational contexts.

---

**[中文 · 5.3.5]**

**反驳四：理性工具异化为情感控制武器（Weaponization of Rationality）。** 冷静的“健康因子”“零基止损”话术可能被高控制欲者挪用，作为逃避承诺、威慑伴侣顺从（恶意操控 $\phi_t \to 1$）或包装情感冷漠的工具。 *回应*：这一风险正说明数理工具必须接受四项规范准则的刚性伦理约束。非对称透明度原则（$\phi \approx 0$）明确禁止将止损评估作为日常谈判威慑筹码向对方亮牌——凡恶意抬高 $\phi_t$ 施压者，既违背本框架伦理前提，也会在命题 3 机制下自食均衡福利崩塌之果；而呼吁窗口与退出尊严原则亦排除了借“理性”之名行单方逃避之实的投机逻辑。

**[English · 5.3.5]**

**Objection 4: Weaponization of Rationality for Emotional Control.** Clinical concepts such as "health factor" and "zero-base exit" could be co-opted by manipulative or controlling actors to evade legitimate relational obligations, coerce compliance (deliberately pushing $\phi_t \to 1$), or rationalize emotional detachment. *Response:* This hazard demonstrates precisely why the formal model must be coupled with the four normative principles as binding ethical constraints. Principle 3 ($\phi \approx 0$) explicitly prohibits wielding exit evaluation as an overt bargaining threat; any actor who weaponizes $\phi_t \to 1$ violates our normative premise and, by Proposition 3, self-inflicts equilibrium welfare collapse. Likewise, the Voice window and mutual dignity requirements foreclose opportunistic abandonment disguised as rationality.

---

## 6 跨场景结构化案例剖析 | 6. Structured Applications Across Relational Contexts

**[中文 · 6.1]**

状态依赖双模式治理虽具普适结构，但其具体运行参数——允许暴露度上限 $\phi_{\max}$、预警阈值 $\underline{HF}$、衰减率 $\lambda$ 及主导古德哈特失灵形态——会随场景的**契约化程度、退出成本与情感敞口**呈系统性分化。本节选取三类横跨“市场定价（MP）”至“共同体共享（CS）”光谱的典型关系展开结构化剖析。

**[English · 6.1]**

Although state-contingent dual-mode governance provides a general analytical architecture, its optimal calibration—specifically the permissible visibility ceiling $\phi_{\max}$, warning threshold $\underline{HF}$, natural decay rate $\lambda$, and primary Goodhart failure mode—varies systematically with **formal contractibility, exit costs, and emotional exposure**. Below we apply the framework to three canonical contexts spanning the Market Pricing (MP) to Communal Sharing (CS) spectrum.

---

### 6.1 案例一：初创企业联合创始人与职场深度合伙 | 6.1 Co-Founders and Deep Workplace Partnerships

**[中文 · 6.1.1]**

**场景特征：高契约性、高退出成本与深度信任依赖耦合。** 在早期创业团队或高度协作的专业合伙中，双方兼具强互补产出（调和平均 $L_t$）与高度不完全契约特征（Baker, Gibbons & Murphy, 2002）。股权与退出机制天然属于 MP 契约层，而高不确定性下的战略攻坚与风险共担又深度依赖“背靠背”的非正式信任。

**[English · 6.1.1]**

**Context Profile: High Contractibility, High Exit Costs, and Deep Trust Interdependence.** Early-stage startup co-founders and closely knit professional partners operate under strong task complementarity (harmonic mean $L_t$) alongside pervasive contractual incompleteness (Baker, Gibbons, and Murphy, 2002). Equity splits, vesting schedules, and buyout clauses inhabit the formal MP layer, yet daily execution under acute operational uncertainty relies heavily on a *self-enforcing relational contract* sustained by the *shadow of the future*.

---

**[中文 · 6.1.2]**

**单一极端模式的双面失灵。** 现实创业合伙破裂常对应命题 4 的两极失灵：一是**策略 A 失灵（无章程盲信）**，起步期因忌讳“谈钱伤感情”而回避股权成熟期（Vesting）与退出条款（无事前熔断器），一旦某方投入萎缩（$L_{B,t} \downarrow$），苦撑方陷入命题 1 的短板耗竭与高额 $SC_t$ 锁死，最终在 $HF_t < 1$ 时爆发毁灭性股权纠纷（命题 2）；二是**策略 B 失灵（日常工时计件）**，试图以高频可见指标实时考核合伙人贡献（$\kappa_t=1, \phi_t \to 1$），依据 Holmstrom & Milgrom (1991)的多任务扭曲与命题 3 的古德哈特通道，这会诱导合伙人把精力从“难测度的长期战略与补位协作”转移至“易测度的表演性汇报”（$g_{-i,t}$ 激增、$\Delta H$ 恶化），同时彻底挤出创业使命感（$\mu(m_t)$ 塌缩）。

**[English · 6.1.2]**

**Symmetric Failures of Extreme Strategies.** Co-founder breakdowns routinely mirror the two extreme failures in Proposition 4. Under **Policy A (uncontracted blind trust)**, founders avoid vesting or exit agreements early on for fear of signaling distrust. When one co-founder later shirks ($L_{B,t} \downarrow$), the committed founder hits the Proposition 1 harmonic ceiling while locked in by massive equity and reputational sunk costs $SC_t$, ending in destructive litigation once $HF_t < 1$ (Proposition 2). Under **Policy B (continuous micro-monitoring)**, partners audit contributions daily via logged hours or visible intermediate KPIs ($\kappa_t = 1, \phi_t \to 1$). Consistent with Holmstrom and Milgrom's (1991) multitask distortion and Proposition 3, overt scoring diverts effort away from hard-to-measure strategic stewardship toward easily verifiable performative reporting ($g_{-i,t}$ rises, $\Delta H$ widens) while crowding out shared entrepreneurial mission ($\mu(m_t)$ collapses).

---

**[中文 · 6.1.3]**

**双模式映射：“事前硬章程护航日常软信任”。** 成熟商业合伙恰是双模式治理的制度范本：在关系伊始的清醒期，以高透明度（事前 $\phi \approx 0.6\text{--}0.8$）签署涵盖 4 年股权兑现期、1 年悬崖期（Cliff）、关键里程碑审查与回购定价的硬性协议，构成**外生客观的 Mode II 熔断器**；底线锁定后，日常运营即可切入 **Mode I**（日常低频审查 $\phi \le 0.25$），容忍短期分工轻重不均与非对称补位。可见，**清晰的事前契约并非摧毁信任，而是通过消除尾部清算恐惧，为日常“不计较”的深度信任释放安全空间**。

**[English · 6.1.3]**

**Dual-Mode Mapping: Hard Ex-Ante Charters Enabling Soft Daily Trust.** Mature startup governance exemplifies Proposition 4: during the calm founding window, partners negotiate transparent ex-ante agreements (initial $\phi \approx 0.6\text{--}0.8$) covering four-year equity vesting, a one-year cliff, milestone reviews, and pre-specified buyout formulas—serving as an **objective Mode II circuit breaker**. Once downside exit rules are locked in, daily operations shift smoothly into **Mode I** (low-frequency periodic review, $\phi \le 0.25$), tolerating short-term workload asymmetries. Clear ex-ante contracts do not erode everyday trust; by removing tail-liquidation anxiety, they create safe institutional space for uncalculated daily cooperation.

---

### 6.2 案例二：长期亲密关系 | 6.2 Long-Term Intimate Relationships

**[中文 · 6.2.1]**

**场景特征：低正式契约性、极高情感敞口与巨额沉没成本锁死。** 恋爱与婚姻位于 Fiske (1991)共同体共享（CS）光谱最深处，承载着高度不可通约的情感价值（Anderson, 1993; Sandel, 2012），同时伴随共同生活轨迹、情感依恋与家庭资产形成的极高退出成本与沉没成本 $SC_t$。

**[English · 6.2.1]**

**Context Profile: Low Formal Contractibility, Extreme Emotional Exposure, and High Sunk-Cost Lock-In.** Romantic partnerships and marriages sit at the deepest core of Fiske's (1991) Communal Sharing (CS) domain, embodying highly incommensurable affective goods (Anderson, 1993; Sandel, 2012) alongside substantial exit costs and accumulated sunk costs $SC_t$ across shared years, attachment, and household assets.

---

**[中文 · 6.2.2]**

**微观病理一：“日常付出记账”触发命题 3 的量化悖论。** 当代亲密关系中常见一类内耗，即将消息秒回时长、节日红包金额、家务件数与口头表态频次等代理指标显性化为日常关系评分账本（高 $\kappa_t$、高 $\phi_t$），精准触发命题 3 的双重反噬：在**信息通道**上，依据 Strathern (1997)与 Manheim & Garrabrant (2018)的对抗型古德哈特效应，对方很快转向低成本的套路化表演 $g_{-i,t}$（如敷衍的定时打卡与流水线礼物）应付考核，导致行为信号与真实爱意 $\theta_{-i}$ 的互信息塌缩、条件熵 $\Delta H(m_t)$ 骤升，使计分者陷入“越测越怀疑、越怀疑越测”的死循环；在**偏好通道**上，自发关怀被外部考核标签化后触发剧烈动机挤出（Frey & Jegen, 2001; Bénabou & Tirole, 2006），叠加显性摩擦 $\omega_m m_t$ 推高情绪敞口 $E_{\text{act},t}$，即便原本健康的关系也可能因高频翻旧账被推破 $HF_t < 1$，沦为**自证预言式清算**。

**[English · 6.2.2]**

**Pathology I: Routine Effort Scorekeeping and the Quantification Paradox (Proposition 3).** Contemporary relational distress frequently begins when one partner converts observable proxies—message reply latency, holiday spending, chore counts, or verbal affirmations—into an explicit daily scorecard (high $\kappa_t$, high $\phi_t$). Both channels of Proposition 3 fire simultaneously. Through the **information channel**, adversarial Goodhart incentives (Strathern, 1997; Manheim and Garrabrant, 2018) induce performative gaming $g_{-i,t}$—mechanical check-ins and formulaic gifts—jamming the signal of genuine care $\theta_{-i}$ and driving up $\Delta H(m_t)$. As noise rises, the monitor escalates scrutiny, locking the dyad into a "measure-more, trust-less" spiral. Through the **preference channel**, recasting spontaneous care as scorecard compliance imposes a steep crowding-out tax (Frey and Jegen, 2001; Bénabou and Tirole, 2006), while overt accounting friction $\omega_m m_t$ inflates $E_{\text{act},t}$—pushing even an initially healthy couple past $HF_t < 1$ into **self-fulfilling liquidation**.

---

**[中文 · 6.2.3]**

**微观病理二：长期单向消耗中的命题 1 与命题 2 陷阱。** 镜像极端则表现为策略 A 悲剧：面对持续冷暴力、原则性背叛或长期情感撤退（$L_{B,t}$ 极低、$S_t D_t F_t$ 持续飙升），高投入方往往幻想以加倍牺牲感化对方，却受制于命题 1 的调和平均天花板（流动性永不超 $2 L_B$），超额投入尽数转化为单边透支敞口 $\omega_u(L_{A,t} - L_{B,t})$；同时多年积累的庞大 $SC_t$ 放大沉没成本锚定（Arkes & Blumer, 1985）并高估微小改善期权概率 $p_t$，直拖至身心崩溃的断崖清算。

**[English · 6.2.3]**

**Pathology II: Prolonged Unilateral Depletion (Propositions 1 and 2).** The mirror failure reflects Policy A: facing sustained emotional withdrawal, stonewalling, or repeated betrayal (persistently low $L_{B,t}$ and elevated $S_t D_t F_t$), the committed partner often escalates unilateral sacrifice hoping to revive reciprocity. Yet Proposition 1 proves that liquidity can never exceed $2 L_B$, converting excess effort directly into unilateral exposure $\omega_u(L_{A,t} - L_{B,t})$. Meanwhile, vast historical $SC_t$ amplifies sunk-cost anchoring (Arkes and Blumer, 1985) and inflates subjective optimism about turnaround probability $p_t$, delaying exit until psychological breakdown.

---

**[中文 · 6.2.4]**

**双模式治理落位。** 亲密关系要求最严格的“低暴露—高缓冲”配置：日常严格奉行默认关闭原则，将外显暴露度压至极低（$\phi_{\max} \approx 0\text{--}0.1$），杜绝公开记账施压；同时在内心前置清晰的隐私底线熔断器（如暴力、实质背叛、长期单向消耗）与较高安全缓冲阈值（$\underline{HF} \approx 1.3\text{--}1.5$）。一旦私密审计（$\kappa_t=1, \phi_t \approx 0$）确认跌破预警线，先开启坦诚、非记账式的有限 Hirschman 呼吁窗口；若实质修正落空且零基前瞻价值为负，则剥离 $SC_t$ 果断体面止损。

**[English · 6.2.4]**

**Dual-Mode Calibration.** Long-term intimacy demands the strictest "low-visibility, high-buffer" configuration: daily interaction must enforce Default-Off Rationality with minimal overt exposure ($\phi_{\max} \approx 0\text{--}0.1$), strictly banning public ledger confrontations, while maintaining clear private ex-ante circuit breakers (e.g., abuse, substantive infidelity, chronic unilateral depletion) and a generous safety buffer ($\underline{HF} \approx 1.3\text{--}1.5$). Once a private audit ($\kappa_t = 1, \phi_t \approx 0$) confirms a breach, the actor initiates a candid, non-accounting Voice window; if costly repair fails and zero-base value is negative, dignified exit prevents catastrophic insolvency.

---

### 6.3 案例三：长期友情与社交圈演进 | 6.3 Long-Term Friendships and Evolving Social Networks

**[中文 · 6.3.1]**

**场景特征：低退出成本、高时间机会成本与显著自然衰减 $\lambda$。** 成年后的友情与泛社交圈面临三重约束：每日 $T = 24$ 固定预算被职业与家庭大幅挤压，边际时间成本 $C_i'(I_{i,t})$ 陡升；缺乏日常绑定导致情感资本自然衰减率 $\lambda$ 显著偏高，互动不足（$L_t < \underline{L}$）时存量 $C_{\text{emo},t}$ 按 $e^{-\lambda t}$ 缓降；但同时关系的降级与退出成本极低。

**[English · 6.3.1]**

**Context Profile: Low Exit Costs, Steep Time Opportunity Costs, and High Natural Decay $\lambda$.** Adult friendships and broader social circles face three structural constraints: the fixed $T = 24$ daily budget is tightly squeezed by career and family demands, making marginal opportunity cost $C_i'(I_{i,t})$ steep; the absence of daily cohabitation or formal project ties yields a markedly higher natural decay rate $\lambda$ (causing $C_{\text{emo},t}$ to depreciate along $e^{-\lambda t}$ whenever $L_t < \underline{L}$); yet relational downgrading or exit incurs very low friction.

---

**[中文 · 6.3.2]**

**核心辨识：区分“自然衰减的弱连接”与“单边索取关系”。** 在 $T = 24$ 约束下，社交内耗往往源于混淆两类截然不同的低活跃关系：

**[English · 6.3.2]**

**Core Diagnostic Distinction: Naturally Decaying Weak Ties vs. Unilateral Extraction.** Under $T = 24$ scarcity, social exhaustion frequently stems from conflating two fundamentally distinct low-activity ties:

---

**[中文 · 6.3.3]**

1. **高衰减、低敞口的“自然弱化关系”**：昔日挚友因时空分岔联系变少，情感存量随 $\lambda$ 自然折旧，但并无恶意耗损，情绪敞口 $E_{\text{act},t}$ 停留在低基线 $\underline{e}$。若一方强行以显性计价追责（“我发了节日问候你未秒回”），人为推高 $m_t$ 反而会毁掉原本美好的情谊；最优治理是尊重社会网络的自然嵌入演进（Granovetter, 1985），允许其无摩擦沉淀为低维持成本、高善意存量的弱连接。
2. **高敞口、短板锁死的“单边索取关系”**：对方仅在求助或倾倒负面情绪时高频出现，真实互惠 $L_{B,t} \to 0$ 而越界冲击 $S_t D_t F_t$ 与单边透支持续走高。若被“多年交情”的沉没成本束缚，继续占用稀缺时间预算迎合索取，既承受负边际净效用（命题 1），又挤出滋养核心关系的精力。

**[English · 6.3.3]**

1. **High-Decay, Low-Exposure Natural Drift:** Former close friends separated by geography or life stage interact infrequently, allowing $C_{\text{emo},t}$ to decay naturally with $\lambda$, while emotional exposure stays near baseline $\underline{e}$. Confronting such ties with overt scorekeeping (raising $m_t$ over slow holiday replies) needlessly destroys accumulated goodwill; optimal governance respects natural network embeddedness (Granovetter, 1985), allowing low-maintenance, benign weak ties to settle peacefully.
2. **High-Exposure, Short-Side Locked Extraction:** Nominally friendly ties who appear only to solicit favors or unload emotional distress exhibit $L_{B,t} \to 0$ alongside surging boundary-violation shocks $S_t D_t F_t$. Remaining bound by historical sunk costs ("years of acquaintance") yields strictly negative marginal utility (Proposition 1) while crowding out scarce time needed for high-reciprocity core ties.

---

**[中文 · 6.3.4]**

**双模式轻量化实践。** 友情治理的关键在于**低摩擦静默调仓**：日常 Mode I 保持高度宽容，不计较联系频次与礼尚往来小额偏差；隐私审计层面（$\phi \approx 0$）因退出成本低，可设定较紧凑的预警线（$\underline{HF} \approx 1.1\text{--}1.2$）。一旦识别出持续单边索取关系，无须发起高摩擦公开对质（防止无谓抬高 $\phi_t$），只需通过静默缩减投入 $I_{i,t}$ 与礼貌设限，即可近乎零摩擦地完成社交资源的再配置。

**[English · 6.3.4]**

**Dual-Mode Calibration.** Because exit costs are minimal, friendship governance centers on **low-friction quiet rebalancing**. In Mode I, actors remain relaxed about intermittent contact; during private auditing ($\phi \approx 0$), a tighter warning threshold ($\underline{HF} \approx 1.1\text{--}1.2$) suffices. Upon identifying persistent unilateral extraction, actors need not stage high-friction public confrontations (avoiding unnecessary $\phi_t$ spikes); quietly tapering effort $I_{i,t}$ and setting polite boundaries smoothly reallocates scarce time toward mutually nourishing relationships.

---

### 6.4 跨场景比较与治理参数矩阵 | 6.4 Cross-Context Comparative Governance Matrix

**[中文 · 6.4.1]**

表 4 汇总了上述三类典型场景在关键治理维度上的系统性差异。

**[English · 6.4.1]**

Table 4 synthesizes the structural contrasts in optimal governance calibration across the three relational contexts.

---

**[中文 · 6.4.2]**

**表 4：跨场景人际关系治理参数与双模式切换矩阵**
| 比较维度 | 案例一：职场深度合伙 / 联合创始人 | 案例二：长期亲密关系 | 案例三：长期友情与社交圈 |
| :--- | :--- | :--- | :--- |
| **Fiske 关系语法** | MP（事前契约层）与 CS（日常协作层）双轨耦合 | 深度 CS（共同体共享）主导，严斥日常 MP | CS 与轻度 EM（平等匹配）混合，强受 $T=24$ 约束 |
| **契约化与退出成本** | 极高契约化；高财务与声誉退出成本 | 极低日常契约化；极高情感与沉没成本 $SC_t$ | 无正式契约；低退出与降级成本 |
| **衰减率 $\lambda$ 与敞口** | 中等 $\lambda$；任务失衡与激励背离敞口显著 | 较低 $\lambda$（高黏性）；极高情绪冲击乘数 $S_t D_t F_t$ | 较高 $\lambda$（时空敏感）；易混淆自然衰减与单边索取 |
| **允许暴露度 $\phi$ 上限** | 事前建约期高（$0.6\text{--}0.8$）；日常低频审查（$\le 0.25$） | 日常极低（$0\text{--}0.1$）；严禁公开记账施压 | 极低（$\approx 0$）；坚持私密校准，避免显性算账 |
| **推荐预警阈值 $\underline{HF}$** | 中等偏高（$1.2\text{--}1.3$），防范项目级联停摆 | 最高安全缓冲（$1.3\text{--}1.5$），严防创伤性断崖清算 | 温和紧凑（$1.1\text{--}1.2$），依托低摩擦动态调仓 |
| **主导古德哈特风险** | 多任务扭曲：刷可见 KPI/工时，抽干战略补位 | 情感表演化：套路化打卡与敷衍礼物，真意熵增 $\Delta H$ | 人情形式化：功利群发与表面寒暄，掏空精神共鸣 |
| **推荐 Mode II 熔断机制** | 股权兑现/悬崖条款 + 里程碑复盘 + 约定回购拆分 | 隐私内省审计（$\phi \approx 0$）+ 有限呼吁 + 零基止损 | 区分衰减与索取；对索取型关系静默缩减投入 $I_{i,t}$ |

**[English · 6.4.2]**

**Table 4: Cross-Context Governance Parameters and Dual-Mode Switching Matrix**
| Comparative Dimension | Case 1: Co-Founders & Workplace Partnerships | Case 2: Long-Term Intimate Relationships | Case 3: Long-Term Friendships & Social Circles |
| :--- | :--- | :--- | :--- |
| **Fiske Relational Grammar** | Dual-track coupling of MP (ex-ante charter) and CS (daily teamwork) | Deep CS dominance; acute intolerance for daily MP | Mixed CS and light EM under tight $T = 24$ scarcity |
| **Contractibility & Exit Costs** | High formal contractibility; high financial and reputational exit costs | Minimal daily contractibility; extreme emotional and sunk costs $SC_t$ | No formal contracts; minimal exit or downgrading friction |
| **Decay Rate $\lambda$ & Exposure** | Moderate $\lambda$; salient workload imbalance and incentive-shirking risk | Low $\lambda$ (high stickiness); severe shock multiplier $S_t D_t F_t$ | High $\lambda$ (context-sensitive); risk of conflating drift with extraction |
| **Permissible Visibility Ceiling ($\phi_{\max}$)** | High at founding ($0.6\text{--}0.8$); low-frequency periodic review ($\le 0.25$) | Near-zero daily exposure ($0\text{--}0.1$); overt scorekeeping strictly barred | Near-zero ($\approx 0$); private boundary calibration without overt tallies |
| **Recommended Warning Threshold ($\underline{HF}$)** | Moderately high ($1.2\text{--}1.3$) to prevent cascading organizational stall | Highest safety buffer ($1.3\text{--}1.5$) to prevent traumatic cliff liquidation | Compact and agile ($1.1\text{--}1.2$) enabled by low-friction rebalancing |
| **Primary Goodhart Failure Risk** | Multitask distortion: gaming visible KPIs/hours while starving strategic effort | Performative affection: mechanical check-ins inflating conditional entropy $\Delta H$ | Superficial sociability: formulaic gestures hollowing out genuine rapport |
| **Recommended Mode II Circuit Breaker** | Vesting/cliff clauses + milestone audits + pre-agreed buyout formula | Private audit ($\phi \approx 0$) + bounded Voice window + zero-base exit | Separate drift from extraction; quietly taper $I_{i,t}$ on extractive ties |

---

**[中文 · 6.4.3]**

横向比较表 4 可提炼出一条核心跨场景规律：**关系的情感纯度越深、沉没成本 $SC_t$ 越高、对共同体共享（CS）越敏感，日常允许的外显暴露度上限 $\phi_{\max}$ 应越低，而内心预留的事前安全缓冲阈值 $\underline{HF}$ 反倒应越高。** 这种“低暴露—高缓冲”的治理结构，正是深度关系兼得信任复利与底线安全的底层逻辑。

**[English · 6.4.3]**

A striking cross-context regularity emerges from Table 4: **the deeper a relationship's affective purity, the higher its sunk costs $SC_t$, and the greater its sensitivity to Communal Sharing norms, the lower the permissible daily visibility ceiling $\phi_{\max}$ should be—yet the higher the private pre-committed safety buffer $\underline{HF}$ must be set.** This seemingly paradoxical "low-visibility, high-buffer" architecture underpins durable trust across high-stakes human relationships.

---

## 7 结论、反思与未来研究展望 | 7. Conclusion and Testable Experimental Predictions

### 7.1 核心结论总结 | 7.1 Summary of Core Findings

**[中文 · 7.1.1]**

回到开篇之问：**人际关系可以被最优定价吗？** 综合全文的文献批判、数理建模、数值仿真、伦理建构与案例剖析，本文给出辩证而确切的回答：**人际关系既不能在日常互动中被连续“最优定价”，也不应在底线失守时放弃理性风控；经济学理性框架并非无界适用的万能优化器，而是存在严格内生反噬边界的“状态依赖型护栏”。** 核心结论归纳为四点：

**[English · 7.1.1]**

Returning to our opening question—**can interpersonal relationships be optimally priced?**—our literature synthesis, unified dynamic modeling, numerical simulations, normative framework, and cross-context applications yield a precise, dialectical answer: **interpersonal relationships can neither be continuously "optimally priced" in routine interaction nor safely governed without rational downside boundaries. Economic rationality is not a universally valid optimizer for human intimacy, but a state-contingent guardrail bounded by strict endogenous reflexivity.** Four core findings summarize this argument:

---

**[中文 · 7.1.2]**

第一，**散落的关系隐喻可收敛为统一的双边动态风控系统**。整合时间预算（$T = 24$）、凸成本、调和平均流动性 $L_t$、衰减率 $\lambda$、情绪敞口 $E_{\text{act},t}$ 与健康因子 $HF_t$ 后，系统刻画了单边加码的调和平均天花板 $2 L_B$（命题 1）与沉没成本（$SC_t$）引发的 $HF_t < 1$ 断崖清算陷阱（命题 2），确立了经济学工具在诊断关系病理上的有效适用域。

**[English · 7.1.2]**

First, **fragmented economic metaphors of relationships converge into a unified dyadic risk system.** Integrating fixed time budgets ($T = 24$), convex effort costs, harmonic-mean bidirectional liquidity $L_t$, natural decay $\lambda$, emotional risk exposure $E_{\text{act},t}$, and the health factor $HF_t$ formalizes both the harmonic ceiling of unilateral escalation ($2L_B$, Proposition 1) and sunk-cost-induced nonlinear liquidation cliffs at $HF_t < 1$ (Proposition 2), validating the diagnostic power of economic risk tools.

---

**[中文 · 7.1.3]**

第二，**“外显量化程度 $m_t = \kappa_t \phi_t$”的内生化揭示了人际定价的反身性悖论**。在健康关系中高频暴露理性计算会同时触发**古德哈特信号退化（条件熵 $\Delta H(m_t)$ 攀升）**与**动机挤出（$\mu(m_t)$ 萎缩）**，经由双向互补性进一步放大，甚至在 $m_t > \bar{m}$ 时引发自证预言式清算（命题 3）。

**[English · 7.1.3]**

Second, **endogenizing exposed quantification ($m_t = \kappa_t \phi_t$) formalizes the Quantification Paradox.** Departing from neoclassical models that treat evaluation as frictionless, we show that exposing rational scorekeeping in healthy ties simultaneously triggers **Goodhart signal degradation** (rising excess conditional entropy $\Delta H(m_t)$) and **motivational crowding-out** (declining $\mu(m_t)$), amplified by strategic complementarity—potentially precipitating self-fulfilling liquidation whenever $m_t > \bar{m}$ (Proposition 3).

---

**[中文 · 7.1.4]**

第三，**事前承诺下的状态依赖双模式治理在跨期福利上严格占优**。命题 4 证明，只要日常信任溢价与尾部清算风险并存，在健康区关闭计算（Mode I：$\kappa_t=0, \phi_t=0$）、触及客观底线熔断后切入隐私审计与零基退出（Mode II：$\kappa_t=1, \phi_t \approx 0$）的双模式策略，严格优于纯盲目信任与全天候定价；且必须依托 Elster (1979)式事前承诺，方能克服临场沉没成本拖延。

**[English · 7.1.4]**

Third, **pre-committed state-contingent dual-mode governance achieves strict welfare dominance.** Whenever daily trust premia and tail liquidation losses are both salient, switching off calculation in the safe zone (Mode I: $\kappa_t = 0, \phi_t = 0$) while triggering private auditing and zero-base exit upon objective threshold breaches (Mode II: $\kappa_t = 1, \phi_t \approx 0$) strictly dominates both blind trust and continuous pricing (Proposition 4); moreover, ex-ante pre-commitment (Elster, 1979) is essential to overcome crisis-time dynamic inconsistency.

---

**[中文 · 7.1.5]**

第四，**理性边界的落地依赖规范准则与场景参数校准**。工具理性须从“日常优化与操控”转向“底线防线与自我保全”，恪守默认关闭、事前熔断、非对称透明度（$\phi$-Control）与退出尊严四项准则，并依职场合伙、亲密关系与长期友情的场景特征动态配置暴露度上限 $\phi_{\max}$ 与预警阈值 $\underline{HF}$。

**[English · 7.1.5]**

Fourth, **operationalizing rational boundaries requires normative discipline and context-specific calibration.** Instrumental rationality must pivot from daily optimization to downside protection via four principles—Default-Off Rationality, Ex-Ante Circuit Breakers, Asymmetric Visibility ($\phi$-Control), and Dignified Exit—calibrated to the heterogeneous contractibility and emotional exposure profiles of workplace partnerships, intimate relationships, and friendships.

---

### 7.2 实证与实验检验路径展望 | 7.2 Empirically Testable Hypotheses and Experimental Designs

**[中文 · 7.2.1]**

本文作为理论建模与规范伦理交叉研究，仍有若干局限有待后续拓展：一方面，当前数理模型聚焦于双边对称基准与外生恶化概率 $q$ 的马尔可夫切换，未来可将其延伸至多方网络声誉溢出与内生贝叶斯学习的非对称动态博弈；另一方面，模型导出的核心因果机制尚需接受严格的经验与实验检验。围绕后者，后续研究可沿三条可操作路径推进：

**[English · 7.2.1]**

As a theoretical and normative study, our benchmark model abstracts from multi-party network reputation spillovers and fully endogenous Bayesian learning over asymmetric partner types—promising directions for future formal extensions. Crucially, the causal mechanisms isolated by Propositions 2–4 yield three crisp, empirically testable hypotheses amenable to behavioral laboratory experiments, longitudinal field interventions, and psychometric validation:

---

**[中文 · 7.2.2]**

**第一，双边重复信任博弈的显性评分面板实验室实验（检验命题 3）。** 借鉴 Fehr & Falk (2002)、Heyman & Ariely (2004)与 Gneezy & Rustichini (2000)的实验范式，可设计多期双边合作与信号传递博弈，将受试者随机分入三组：（1）**对照组（$m_t = 0$）**：无量化面板，仅依据自然互动决策；（2）**隐私审计组（$\kappa_t = 1, \phi_t = 0$）**：仅向单方私密呈现投入比、边际回报与风险预警，对手不可见；（3）**公开显性计价组（$\kappa_t = 1, \phi_t = 1$）**：向双方实时公开基于易测度代理指标（如响应延迟、单期对等分）计算的互动评分面板，且允许参与者以低成本刷高代理分而不增加真实利他投入。核心待验假说在于：公开计价组是否显著出现**代理分上升而真实合作盈余下降**（古德哈特退化）、**对手真实承诺判断准确率下降**（条件熵 $\Delta H$ 上升），以及撤除面板后合作水平呈现类似罚款实验的**滞后不可逆折损**（动机挤出）；而隐私审计组是否在维持日常合作水平的同时，显著压缩了面对低诚意对手时的滞留损失。

**[English · 7.2.2]**

**Hypothesis 1 (H1 — Dual-Channel Reflexivity and $\phi$-Separation in Laboratory Trust Games).** *Introducing an overt real-time performance dashboard ($\kappa_t = 1, \phi_t = 1$) into a repeated dyadic cooperation game increases observable proxy scores while strictly reducing genuine cooperative surplus (Goodhart signal degradation), raises subjects' belief-prediction errors regarding partner altruism (higher $\Delta H$), and leaves a persistent post-removal drop in cooperation (motivational crowding-out); by contrast, a private one-sided risk dashboard ($\kappa_t = 1, \phi_t = 0$) preserves cooperative surplus against reciprocal partners while significantly reducing retention losses against low-commitment partners.* *Experimental Design:* Building on Fehr and Falk (2002), Heyman and Ariely (2004), and Gneezy and Rustichini (2000), randomly assign dyads in a multi-period repeated cooperation-and-signaling game across three treatments: (1) **Control ($m_t = 0$)** with natural interaction feedback only; (2) **Private Audit ($\kappa_t = 1, \phi_t = 0$)** providing one player private summary diagnostics on partner effort ratios and downside alerts unseen by the partner; and (3) **Overt Scoreboard ($\kappa_t = 1, \phi_t = 1$)** displaying a mutually visible dashboard of easily measurable proxy metrics (e.g., response speed, nominal parity score) that subjects can inflate at low cost without raising true cooperative transfers, followed by an unexpected dashboard-removal phase to isolate hysteretic crowding-out.

---

**[中文 · 7.2.3]**

**第二，事前承诺底线干预的纵向田野实验（检验命题 2 与命题 4）。** 在早期创业孵化器联合创始人团队、长期科研合作小组或亲密关系咨询辅助场景中开展随机对照田野实验（RCT）：于关系平稳期引导干预组完成**“双模式事前承诺工作坊”**（明确日常非记账共识，同时私密或书面锁定客观底线熔断器与有限期 Hirschman 沟通程序），对照组接受常规关系沟通培训。通过 12 至 24 个月的纵向追踪，比较两组在日常感知信任度、冲突修复效率以及遭遇实质违约时的止损延迟与心理耗竭差异，在真实场景中直接检验双模式治理的净福利优势。

**[English · 7.2.3]**

**Hypothesis 2 (H2 — Welfare Gains of Ex-Ante Pre-Commitment Circuit Breakers in Field RCTs).** *Dyads receiving structured ex-ante dual-mode pre-commitment training during stable relationship phases exhibit both higher routine perceived trust and significantly shorter exit delays (and lower psychological exhaustion) following substantive partner defection or structural mismatch than control dyads.* *Experimental Design:* Conduct a 12-to-24-month longitudinal randomized controlled trial (RCT) among startup incubator co-founder cohorts, academic research collaborations, or relationship-counseling cohorts. Treatment participants complete a structured **Dual-Mode Pre-Commitment Workshop** establishing explicit non-accounting norms for routine interaction alongside private or written objective circuit-breaker thresholds and a bounded Hirschman Voice protocol; control participants receive standard communication-skills training. Longitudinal tracking directly tests the intertemporal welfare dominance of Policy C (Propositions 2 and 4).

---

**[中文 · 7.2.4]**

**第三，关键构念的心理测量量表与面板实证。** 未来可跨学科开发并验证衡量“外显量化暴露度（$\phi$）”“感知古德哈特表演”“情感资本缓冲（$C_{\text{emo}}$）”与“沉没成本锚定倾向（$\theta_{SC}$）”的多维量表，借助大样本追踪数据识别不同文化与关系类型下临界阈值 $\bar{m}$ 与 $HF_t$ 断崖相变的经验分布。归根结底，经济学理性真正的成熟，不在于把人间一切温情都塞进效用函数的标尺，而在于用最严密的理性去证明——**在何处应当收起标尺，又在何处必须守住底线**。

**[English · 7.2.4]**

**Hypothesis 3 (H3 — Empirical Thresholds and Psychometric Scale Validation).** *Cross-context survey and panel data will reveal a strictly negative empirical correlation between relational Communal Sharing intensity and the critical exposed-quantification threshold $\bar{m}$ at which trust destabilizes, alongside discontinuous welfare drops when perceived relational health factors breach baseline solvency ($HF_t < 1$).* *Experimental Design:* Partner with social psychologists and organizational scholars to develop and validate multi-item psychometric scales measuring exposed quantification ($\phi$), perceived performative compliance (Goodhart distortion), emotional capital buffers ($C_{\text{emo}}$), and sunk-cost anchoring propensity ($\theta_{SC}$), mapping empirical phase-transition distributions across cultures and relationship types. Ultimately, the true maturity of economic rationality lies not in forcing every human bond onto a pricing ledger, but in deploying rigorous analysis to establish precisely **where the measuring rod must be laid aside, and where the boundary line must hold.**

---

## 参考文献（References） | References

**[中文 · references.1]**

Anderson, E. (1993). *Value in Ethics and Economics*. Cambridge, MA: Harvard University Press.

**[English · references.1]**

Anderson, E. (1993). *Value in Ethics and Economics*. Cambridge, MA: Harvard University Press.

---

**[中文 · references.2]**

Arkes, H. R., & Blumer, C. (1985). The Psychology of Sunk Cost. *Organizational Behavior and Human Decision Processes*, *35*(1), 124–140.

**[English · references.2]**

Arkes, H. R., & Blumer, C. (1985). The Psychology of Sunk Cost. *Organizational Behavior and Human Decision Processes*, *35*(1), 124–140.

---

**[中文 · references.3]**

Baker, G., Gibbons, R., & Murphy, K. J. (2002). Relational Contracts and the Theory of the Firm. *The Quarterly Journal of Economics*, *117*(1), 39–84.

**[English · references.3]**

Baker, G., Gibbons, R., & Murphy, K. J. (2002). Relational Contracts and the Theory of the Firm. *The Quarterly Journal of Economics*, *117*(1), 39–84.

---

**[中文 · references.4]**

Becker, G. S. (1976). *The Economic Approach to Human Behavior*. Chicago: University of Chicago Press.

**[English · references.4]**

Becker, G. S. (1976). *The Economic Approach to Human Behavior*. Chicago: University of Chicago Press.

---

**[中文 · references.5]**

Becker, G. S. (1981). *A Treatise on the Family*. Cambridge, MA: Harvard University Press.

**[English · references.5]**

Becker, G. S. (1981). *A Treatise on the Family*. Cambridge, MA: Harvard University Press.

---

**[中文 · references.6]**

Bénabou, R., & Tirole, J. (2006). Incentives and Prosocial Behavior. *American Economic Review*, *96*(5), 1652–1678.

**[English · references.6]**

Bénabou, R., & Tirole, J. (2006). Incentives and Prosocial Behavior. *American Economic Review*, *96*(5), 1652–1678.

---

**[中文 · references.7]**

Bowles, S. (2016). *The Moral Economy: Why Good Incentives Are No Substitute for Good Citizens*. New Haven, CT: Yale University Press.

**[English · references.7]**

Bowles, S. (2016). *The Moral Economy: Why Good Incentives Are No Substitute for Good Citizens*. New Haven, CT: Yale University Press.

---

**[中文 · references.8]**

Bowles, S., & Polanía-Reyes, S. (2012). Economic Incentives and Social Preferences: Substitutes or Complements? *Journal of Economic Literature*, *50*(2), 368–425.

**[English · references.8]**

Bowles, S., & Polanía-Reyes, S. (2012). Economic Incentives and Social Preferences: Substitutes or Complements? *Journal of Economic Literature*, *50*(2), 368–425.

---

**[中文 · references.9]**

Campbell, D. T. (1979). Assessing the Impact of Planned Social Change. *Evaluation and Program Planning*, *2*(1), 67–90.

**[English · references.9]**

Campbell, D. T. (1979). Assessing the Impact of Planned Social Change. *Evaluation and Program Planning*, *2*(1), 67–90.

---

**[中文 · references.10]**

Crawford, V. P., & Sobel, J. (1982). Strategic Information Transmission. *Econometrica*, *50*(6), 1431–1451.

**[English · references.10]**

Crawford, V. P., & Sobel, J. (1982). Strategic Information Transmission. *Econometrica*, *50*(6), 1431–1451.

---

**[中文 · references.11]**

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton, NJ: Princeton University Press.

**[English · references.11]**

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton, NJ: Princeton University Press.

---

**[中文 · references.12]**

Elster, J. (1979). *Ulysses and the Sirens: Studies in Rationality and Irrationality*. Cambridge: Cambridge University Press.

**[English · references.12]**

Elster, J. (1979). *Ulysses and the Sirens: Studies in Rationality and Irrationality*. Cambridge: Cambridge University Press.

---

**[中文 · references.13]**

Fehr, E., & Falk, A. (2002). Psychological Foundations of Incentives. *European Economic Review*, *46*(4–5), 687–724.

**[English · references.13]**

Fehr, E., & Falk, A. (2002). Psychological Foundations of Incentives. *European Economic Review*, *46*(4–5), 687–724.

---

**[中文 · references.14]**

Fine, B., & Milonakis, D. (2009). *From Economics Imperialism to Freakonomics: The Shifting Boundaries between Economics and Other Social Sciences*. London: Routledge.

**[English · references.14]**

Fine, B., & Milonakis, D. (2009). *From Economics Imperialism to Freakonomics: The Shifting Boundaries between Economics and Other Social Sciences*. London: Routledge.

---

**[中文 · references.15]**

Fiske, A. P. (1991). *Structures of Social Life: The Four Elementary Forms of Human Relations*. New York: Free Press.

**[English · references.15]**

Fiske, A. P. (1991). *Structures of Social Life: The Four Elementary Forms of Human Relations*. New York: Free Press.

---

**[中文 · references.16]**

Fiske, A. P., & Tetlock, P. E. (1997). Taboo Trade-Offs: Reactions to Transactions That Transgress the Spheres of Justice. *Political Psychology*, *18*(2), 255–297.

**[English · references.16]**

Fiske, A. P., & Tetlock, P. E. (1997). Taboo Trade-Offs: Reactions to Transactions That Transgress the Spheres of Justice. *Political Psychology*, *18*(2), 255–297.

---

**[中文 · references.17]**

Frey, B. S., & Jegen, R. (2001). Motivation Crowding Theory. *Journal of Economic Surveys*, *15*(5), 589–611.

**[English · references.17]**

Frey, B. S., & Jegen, R. (2001). Motivation Crowding Theory. *Journal of Economic Surveys*, *15*(5), 589–611.

---

**[中文 · references.18]**

Gneezy, U., & Rustichini, A. (2000). A Fine is a Price. *The Journal of Legal Studies*, *29*(1), 1–17.

**[English · references.18]**

Gneezy, U., & Rustichini, A. (2000). A Fine is a Price. *The Journal of Legal Studies*, *29*(1), 1–17.

---

**[中文 · references.19]**

Goodhart, C. A. E. (1975). Problems of Monetary Management: The UK Experience. In *Papers in Monetary Economics* (Vol. 1). Sydney: Reserve Bank of Australia.

**[English · references.19]**

Goodhart, C. A. E. (1975). Problems of Monetary Management: The UK Experience. In *Papers in Monetary Economics* (Vol. 1). Sydney: Reserve Bank of Australia.

---

**[中文 · references.20]**

Granovetter, M. (1985). Economic Action and Social Structure: The Problem of Embeddedness. *American Journal of Sociology*, *91*(3), 481–510.

**[English · references.20]**

Granovetter, M. (1985). Economic Action and Social Structure: The Problem of Embeddedness. *American Journal of Sociology*, *91*(3), 481–510.

---

**[中文 · references.21]**

Heyman, J., & Ariely, D. (2004). Effort for Payment: A Tale of Two Markets. *Psychological Science*, *15*(11), 787–793. https://doi.org/10.1111/j.0956-7976.2004.00757.x

**[English · references.21]**

Heyman, J., & Ariely, D. (2004). Effort for Payment: A Tale of Two Markets. *Psychological Science*, *15*(11), 787–793. https://doi.org/10.1111/j.0956-7976.2004.00757.x

---

**[中文 · references.22]**

Hirschman, A. O. (1970). *Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States*. Cambridge, MA: Harvard University Press.

**[English · references.22]**

Hirschman, A. O. (1970). *Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States*. Cambridge, MA: Harvard University Press.

---

**[中文 · references.23]**

Holmstrom, B., & Milgrom, P. (1991). Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design. *Journal of Law, Economics, & Organization*, *7*(Special Issue), 24–52.

**[English · references.23]**

Holmstrom, B., & Milgrom, P. (1991). Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design. *Journal of Law, Economics, & Organization*, *7*(Special Issue), 24–52.

---

**[中文 · references.24]**

Kahneman, D., & Tversky, A. (1979). Prospect Theory: An Analysis of Decision under Risk. *Econometrica*, *47*(2), 263–291.

**[English · references.24]**

Kahneman, D., & Tversky, A. (1979). Prospect Theory: An Analysis of Decision under Risk. *Econometrica*, *47*(2), 263–291.

---

**[中文 · references.25]**

Lazear, E. P. (2000). Economic Imperialism. *The Quarterly Journal of Economics*, *115*(1), 99–146.

**[English · references.25]**

Lazear, E. P. (2000). Economic Imperialism. *The Quarterly Journal of Economics*, *115*(1), 99–146.

---

**[中文 · references.26]**

Mäki, U. (2009). Economics Imperialism: Concept and Constraints. *Philosophy of the Social Sciences*, *39*(3), 351–380.

**[English · references.26]**

Mäki, U. (2009). Economics Imperialism: Concept and Constraints. *Philosophy of the Social Sciences*, *39*(3), 351–380.

---

**[中文 · references.27]**

Manheim, D., & Garrabrant, S. (2018). *Categorizing Variants of Goodhart's Law*. arXiv preprint arXiv:1803.04585.

**[English · references.27]**

Manheim, D., & Garrabrant, S. (2018). *Categorizing Variants of Goodhart's Law*. arXiv preprint arXiv:1803.04585.

---

**[中文 · references.28]**

Muller, J. Z. (2018). *The Tyranny of Metrics*. Princeton, NJ: Princeton University Press.

**[English · references.28]**

Muller, J. Z. (2018). *The Tyranny of Metrics*. Princeton, NJ: Princeton University Press.

---

**[中文 · references.29]**

Sandel, M. J. (2012). *What Money Can't Buy: The Moral Limits of Markets*. New York: Farrar, Straus and Giroux.

**[English · references.29]**

Sandel, M. J. (2012). *What Money Can't Buy: The Moral Limits of Markets*. New York: Farrar, Straus and Giroux.

---

**[中文 · references.30]**

Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal*, *27*(3), 379–423.

**[English · references.30]**

Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal*, *27*(3), 379–423.

---

**[中文 · references.31]**

Spence, M. (1973). Job Market Signaling. *The Quarterly Journal of Economics*, *87*(3), 355–374.

**[English · references.31]**

Spence, M. (1973). Job Market Signaling. *The Quarterly Journal of Economics*, *87*(3), 355–374.

---

**[中文 · references.32]**

Strathern, M. (1997). ‘Improving Ratings’: Audit in the British University System. *European Review*, *5*(3), 305–321.

**[English · references.32]**

Strathern, M. (1997). ‘Improving Ratings’: Audit in the British University System. *European Review*, *5*(3), 305–321.

---

**[中文 · references.33]**

Tetlock, P. E. (2003). Thinking the Unthinkable: Sacred Values and Taboo Cognitions. *Trends in Cognitive Sciences*, *7*(7), 320–324.

**[English · references.33]**

Tetlock, P. E. (2003). Thinking the Unthinkable: Sacred Values and Taboo Cognitions. *Trends in Cognitive Sciences*, *7*(7), 320–324.

---

**[中文 · references.34]**

Zelizer, V. A. (2005). *The Purchase of Intimacy*. Princeton, NJ: Princeton University Press.

**[English · references.34]**

Zelizer, V. A. (2005). *The Purchase of Intimacy*. Princeton, NJ: Princeton University Press.

---

## 数学附录（Mathematical Appendix） | Mathematical Appendix

**[中文 · appendix.1]**

本附录给出正文第 3.3 节中命题 1 至命题 4 的完整解析证明。所有符号定义均与正文第 3.2 节保持严格一致。

**[English · appendix.1]**

This appendix provides complete formal proofs for Propositions 1 through 4 stated in Section 3.3. All notation conforms strictly to Section 3.2.

---

### 附录 A.1：命题 1 的证明 | A.1 Proof of Proposition 1

**[中文 · A.1.1]**

**（1）流动性上界与二阶凹性**：固定对方有效响应度 $L_B > 0$，将 $L(L_A, L_B) = 2 L_A L_B (L_A + L_B)^{-1}$ 关于 $L_A > 0$ 求一阶与二阶偏导数：

**[English · A.1.1]**

**(1) Liquidity Upper Bound and Strict Concavity.** Fixing $L_B > 0$, differentiate $L(L_A, L_B) = 2 L_A L_B (L_A + L_B)^{-1}$ twice with respect to $L_A > 0$:

---

**[中文 · A.1.2]**

$$\frac{\partial L}{\partial L_A} = \frac{2 L_B (L_A + L_B) - 2 L_A L_B}{(L_A + L_B)^2} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0$$

**[English · A.1.2]**

$$\frac{\partial L}{\partial L_A} = \frac{2 L_B (L_A + L_B) - 2 L_A L_B}{(L_A + L_B)^2} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0$$

---

**[中文 · A.1.3]**

$$\frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$

**[English · A.1.3]**

$$\frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$

---

**[中文 · A.1.4]**

当单边响应度 $L_A \to \infty$ 时，取极限得：

**[English · A.1.4]**

Taking the limit as $L_A \to \infty$ yields:

---

**[中文 · A.1.5]**

$$\lim_{L_A \to \infty} L(L_A, L_B) = \lim_{L_A \to \infty} \frac{2 L_B}{1 + L_B / L_A} = 2 L_B$$

**[English · A.1.5]**

$$\lim_{L_A \to \infty} L(L_A, L_B) = \lim_{L_A \to \infty} \frac{2 L_B}{1 + L_B / L_A} = 2 L_B$$

---

**[中文 · A.1.6]**

这表明无论行动者 $A$ 单边投入多大，双边有效流动性严格受制于 $2 L_B$ 的天花板，且边际流动性贡献按 $(L_A + L_B)^{-2}$ 的平方阶急速衰减。

**[English · A.1.6]**

Thus bidirectional liquidity is strictly bounded above by $2 L_B$, and marginal liquidity decays quadratically in $(L_A + L_B)^{-2}$.

---

**[中文 · A.1.7]**

**（2）唯一最优反应投入与过载负边际效用**：标准化 $\psi_A = 1$，故 $L_A = I_A$。在给定 $L_B > 0$ 与 $m \in [0, 1]$ 下，行动者 $A$ 的单期净效用为 $U_A(I_A) = \mu(m) R_A(L(I_A, L_B)) - \gamma_A \Delta H(m) - C_A(I_A)$。对其求一阶与二阶导数：

**[English · A.1.7]**

**(2) Unique Best-Response Effort and Overload Disutility.** Normalizing $\psi_A = 1$ gives $L_A = I_A$. For fixed $L_B > 0$ and $m \in [0, 1]$, agent $A$'s single-period net utility is $U_A(I_A) = \mu(m) R_A(L(I_A, L_B)) - \gamma_A \Delta H(m) - C_A(I_A)$. Differentiating once and twice with respect to $I_A$:

---

**[中文 · A.1.8]**

$$\frac{\partial U_A}{\partial I_A} = \mu(m)\, R_A'(L)\frac{\partial L}{\partial I_A} - C_A'(I_A) = \mu(m)\, R_A'\!\left(\frac{2 I_A L_B}{I_A + L_B}\right)\frac{2 L_B^2}{(I_A + L_B)^2} - C_A'(I_A)$$

**[English · A.1.8]**

$$\frac{\partial U_A}{\partial I_A} = \mu(m)\, R_A'(L)\frac{\partial L}{\partial I_A} - C_A'(I_A) = \mu(m)\, R_A'\!\left(\frac{2 I_A L_B}{I_A + L_B}\right)\frac{2 L_B^2}{(I_A + L_B)^2} - C_A'(I_A)$$

---

**[中文 · A.1.9]**

$$\frac{\partial^2 U_A}{\partial I_A^2} = \mu(m)\left[R_A''(L)\left(\frac{\partial L}{\partial I_A}\right)^2 + R_A'(L)\frac{\partial^2 L}{\partial I_A^2}\right] - C_A''(I_A)$$

**[English · A.1.9]**

$$\frac{\partial^2 U_A}{\partial I_A^2} = \mu(m)\left[R_A''(L)\left(\frac{\partial L}{\partial I_A}\right)^2 + R_A'(L)\frac{\partial^2 L}{\partial I_A^2}\right] - C_A''(I_A)$$

---

**[中文 · A.1.10]**

由基本设定，$\mu(m) > 0$、$R_A'(L) > 0$、$R_A''(L) < 0$、$\frac{\partial^2 L}{\partial I_A^2} < 0$ 且 $C_A''(I_A) > 0$，故对一切 $I_A > 0$ 严格满足 $\frac{\partial^2 U_A}{\partial I_A^2} < 0$，即 $U_A(I_A)$ 为全局严格凹函数。考察边界斜率：在 $I_A = 0$ 处，有 $\left.\frac{\partial L}{\partial I_A}\right|_{0} = 2$ 与 $C_A'(0) = 0$，故 $\left.\frac{\partial U_A}{\partial I_A}\right|_{0} = 2\mu(m) R_A'(0) > 0$；而在 $I_A \to \infty$ 时，$\frac{\partial L}{\partial I_A} \to 0$ 且 $C_A'(I_A) \to +\infty$，故 $\lim_{I_A \to \infty}\frac{\partial U_A}{\partial I_A} = -\infty$。由连续函数介值定理与严格凹性，存在唯一内点最优反应解 $I_A^*(L_B, m) > 0$ 满足一阶条件 $\frac{\partial U_A}{\partial I_A} = 0$，且对所有单边加码区 $I_A > I_A^*$ 严格有 $\frac{\partial U_A}{\partial I_A} < 0$。

**[English · A.1.10]**

Since $\mu(m) > 0$, $R_A'(L) > 0$, $R_A''(L) < 0$, $\frac{\partial^2 L}{\partial I_A^2} < 0$, and $C_A''(I_A) > 0$, we obtain $\frac{\partial^2 U_A}{\partial I_A^2} < 0$ globally on $(0, \infty)$; hence $U_A(I_A)$ is strictly concave. At the boundary $I_A = 0$, $\left.\frac{\partial L}{\partial I_A}\right|_0 = 2$ and $C_A'(0) = 0$, giving $\left.\frac{\partial U_A}{\partial I_A}\right|_0 = 2\mu(m) R_A'(0) > 0$. Conversely, as $I_A \to \infty$, $\frac{\partial L}{\partial I_A} \to 0$ while $C_A'(I_A) \to +\infty$, so $\lim_{I_A \to \infty}\frac{\partial U_A}{\partial I_A} = -\infty$. By the Intermediate Value Theorem and strict concavity, there exists a unique interior best-response effort $I_A^*(L_B, m) > 0$ satisfying $\frac{\partial U_A}{\partial I_A} = 0$, with $\frac{\partial U_A}{\partial I_A} < 0$ for every $I_A > I_A^*$.

---

**[中文 · A.1.11]**

**（3）稳态健康因子的内生击穿**：考察处于可修复区间（$HF \ge 1$）时的稳态情感资本存量。令 $C_{\text{emo}, A, t+1} = C_{\text{emo}, A, t} = C_{\text{emo}, A}^{\text{ss}}$，解得：

**[English · A.1.11]**

**(3) Endogenous Breach of Steady-State Solvency.** In the repairable regime ($HF \ge 1$), setting $C_{\text{emo}, A, t+1} = C_{\text{emo}, A, t} = C_{\text{emo}, A}^{\text{ss}}$ yields:

---

**[中文 · A.1.12]**

$$C_{\text{emo}, A}^{\text{ss}}(I_A) = \frac{\rho_c \mu(m)\max\big(0, L(I_A, L_B) - \underline{L}\big)}{1 - e^{-\lambda}}$$

**[English · A.1.12]**

$$C_{\text{emo}, A}^{\text{ss}}(I_A) = \frac{\rho_c \mu(m)\max\big(0, L(I_A, L_B) - \underline{L}\big)}{1 - e^{-\lambda}}$$

---

**[中文 · A.1.13]**

因 $L(I_A, L_B) < 2 L_B$ 对所有有限 $I_A$ 严格成立，故稳态情感资本存在与 $I_A$ 无关的有限上界：

**[English · A.1.13]**

Because $L(I_A, L_B) < 2 L_B$ strictly for all finite $I_A$, steady-state emotional capital admits an $I_A$-independent finite upper bound:

---

**[中文 · A.1.14]**

$$C_{\text{emo}, A}^{\text{ss}}(I_A) < \frac{\rho_c \mu(m)\max(0, 2 L_B - \underline{L})}{1 - e^{-\lambda}} \equiv \overline{C}(L_B)$$

**[English · A.1.14]**

$$C_{\text{emo}, A}^{\text{ss}}(I_A) < \frac{\rho_c \mu(m)\max(0, 2 L_B - \underline{L})}{1 - e^{-\lambda}} \equiv \overline{C}(L_B)$$

---

**[中文 · A.1.15]**

另一方面，在单边超额投入区 $I_A > L_B$，情绪风险敞口为：

**[English · A.1.15]**

Meanwhile, for all $I_A > L_B$, emotional risk exposure evolves as:

---

**[中文 · A.1.16]**

$$E_{\text{act}, A}(I_A) = \underline{e} + S D F + \omega_u (I_A - L_B) + \omega_m m$$

**[English · A.1.16]**

$$E_{\text{act}, A}(I_A) = \underline{e} + S D F + \omega_u (I_A - L_B) + \omega_m m$$

---

**[中文 · A.1.17]**

其随 $I_A$ 以恒定正斜率 $\omega_u > 0$ 线性无界增长。定义充分临界阈值：

**[English · A.1.17]**

which grows linearly without bound at constant slope $\omega_u > 0$. Defining the sufficient threshold:

---

**[中文 · A.1.18]**

$$\bar{I}_A^{\text{sup}} \equiv \max\left\{L_B,\; L_B + \frac{\overline{C}(L_B) - (\underline{e} + S D F + \omega_m m)}{\omega_u}\right\}$$

**[English · A.1.18]**

$$\bar{I}_A^{\text{sup}} \equiv \max\left\{L_B,\; L_B + \frac{\overline{C}(L_B) - (\underline{e} + S D F + \omega_m m)}{\omega_u}\right\}$$

---

**[中文 · A.1.19]**

由于 $C_{\text{emo}, A}^{\text{ss}}(I_A)$ 严格低于 $\overline{C}(L_B)$ 且 $HF_A^{\text{ss}}(I_A) = C_{\text{emo}, A}^{\text{ss}}(I_A) / E_{\text{act}, A}(I_A)$ 在 $I_A$ 足够大时严格趋近于 $0$，必存在唯一临界加码点 $\bar{I}_A(L_B) \le \bar{I}_A^{\text{sup}}$，使得对所有 $I_A > \bar{I}_A(L_B)$ 均有 $HF_A^{\text{ss}}(I_A) < 1$，系统不可避免地被推入清算区间。$\blacksquare$

**[English · A.1.19]**

it follows that $HF_A^{\text{ss}}(I_A) = C_{\text{emo}, A}^{\text{ss}}(I_A) / E_{\text{act}, A}(I_A) \to 0$ as $I_A \to \infty$ and strictly lies below $1$ for all $I_A \ge \bar{I}_A^{\text{sup}}$. Hence there exists a critical overload threshold $\bar{I}_A(L_B) \le \bar{I}_A^{\text{sup}}$ such that $HF_A^{\text{ss}}(I_A) < 1$ for every $I_A > \bar{I}_A(L_B)$, driving the system into liquidation in finite time. $\blacksquare$

---

### 附录 A.2：命题 2 的证明 | A.2 Proof of Proposition 2

**[中文 · A.2.1]**

**（1）有限时间击穿与相变断崖**：在 $t \ge t_0$ 后的持续冲击期，记恒定单期情感补给为 $B \equiv \rho_c \mu(m)\max(0, L - \underline{L}) \ge 0$，对应的可修复区稳态情感资本为 $C_{\text{ss}} \equiv \frac{B}{1 - e^{-\lambda}}$。依命题条件，有 $C_{t_0} > E_{\text{act}} > C_{\text{ss}}$。在 $HF_t \ge 1$ 的任意期内，情感资本满足一阶常系数线性差分方程：

**[English · A.2.1]**

**(1) Finite-Time Breach and Phase-Transition Cliff.** Under the persistent post-shock environment ($t \ge t_0$), denote constant per-period replenishment by $B \equiv \rho_c \mu(m)\max(0, L - \underline{L}) \ge 0$ and the corresponding repairable steady state by $C_{\text{ss}} \equiv \frac{B}{1 - e^{-\lambda}}$. By hypothesis, $C_{t_0} > E_{\text{act}} > C_{\text{ss}}$. While $HF_t \ge 1$, emotional capital follows the first-order linear difference equation:

---

**[中文 · A.2.2]**

$$C_{t+1} = e^{-\lambda} C_t + B \implies C_{t+1} - C_{\text{ss}} = e^{-\lambda}(C_t - C_{\text{ss}})$$

**[English · A.2.2]**

$$C_{t+1} = e^{-\lambda} C_t + B \implies C_{t+1} - C_{\text{ss}} = e^{-\lambda}(C_t - C_{\text{ss}})$$

---

**[中文 · A.2.3]**

迭代求解可得精确解析轨迹：

**[English · A.2.3]**

Iterating forward yields the exact closed-form trajectory:

---

**[中文 · A.2.4]**

$$C_t = C_{\text{ss}} + (C_{t_0} - C_{\text{ss}}) e^{-\lambda (t - t_0)}$$

**[English · A.2.4]**

$$C_t = C_{\text{ss}} + (C_{t_0} - C_{\text{ss}}) e^{-\lambda (t - t_0)}$$

---

**[中文 · A.2.5]**

因 $C_{t_0} - C_{\text{ss}} > 0$ 且 $\lambda > 0$，$C_t$ 关于 $t$ 严格单调递减并渐近收敛至 $C_{\text{ss}} < E_{\text{act}}$。解不等式 $C_t < E_{\text{act}}$：

**[English · A.2.5]**

Since $C_{t_0} - C_{\text{ss}} > 0$ and $\lambda > 0$, $C_t$ declines strictly monotonically toward $C_{\text{ss}} < E_{\text{act}}$. Solving $C_t < E_{\text{act}}$:

---

**[中文 · A.2.6]**

$$(C_{t_0} - C_{\text{ss}}) e^{-\lambda(t - t_0)} < E_{\text{act}} - C_{\text{ss}} \iff t - t_0 > \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)$$

**[English · A.2.6]**

$$(C_{t_0} - C_{\text{ss}}) e^{-\lambda(t - t_0)} < E_{\text{act}} - C_{\text{ss}} \iff t - t_0 > \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)$$

---

**[中文 · A.2.7]**

故在离散时间上存在唯一有限首次击穿时刻：

**[English · A.2.7]**

establishes the unique finite discrete breach period:

---

**[中文 · A.2.8]**

$$t^* = t_0 + \left\lceil \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)\right\rceil < \infty$$

**[English · A.2.8]**

$$t^* = t_0 + \left\lceil \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)\right\rceil < \infty$$

---

**[中文 · A.2.9]**

（若对数项恰为整数，则取下一整期使 $HF_{t^*} < 1$ 严格成立）。在 $t = t^*$ 击穿 $HF_{t^*} < 1$ 后，状态转移方程切换为清算坍塌分支 $C_{t^*+1} = \xi e^{-\lambda} C_{t^*}$。相较于未发生相变的延续路径 $\widetilde{C}_{t^*+1} = e^{-\lambda} C_{t^*} + B$，次期情感资本发生负向不连续跳跃：

**[English · A.2.9]**

(taking the next integer if the logarithmic expression is exact so that $HF_{t^*} < 1$ holds strictly). Upon crossing $HF_{t^*} < 1$, the state equation switches to the collapse branch $C_{t^*+1} = \xi e^{-\lambda} C_{t^*}$. Relative to the counterfactual non-liquidation continuation $\widetilde{C}_{t^*+1} = e^{-\lambda} C_{t^*} + B$, next-period capital experiences a discrete downward jump:

---

**[中文 · A.2.10]**

$$\Delta C_{\text{jump}} = C_{t^*+1} - \widetilde{C}_{t^*+1} = -(1 - \xi)e^{-\lambda} C_{t^*} - B < 0$$

**[English · A.2.10]**

$$\Delta C_{\text{jump}} = C_{t^*+1} - \widetilde{C}_{t^*+1} = -(1 - \xi)e^{-\lambda} C_{t^*} - B < 0$$

---

**[中文 · A.2.11]**

由此导致的次期健康因子满足 $HF_{t^*+1} = \xi e^{-\lambda} HF_{t^*} < \xi e^{-\lambda} < 1$，系统被自我锁定于清算坍塌态，除非外生注入规模超过 $(1 - \xi e^{-\lambda}) E_{\text{act}}$ 的巨额修复资本，否则无法自行恢复。

**[English · A.2.11]**

Consequently, $HF_{t^*+1} = \xi e^{-\lambda} HF_{t^*} < \xi e^{-\lambda} < 1$, locking the system into a self-reinforcing collapse unless an exogenous repair injection exceeding $(1 - \xi e^{-\lambda}) E_{\text{act}}$ intervenes.

---

**[中文 · A.2.12]**

**（2）沉没成本滞留福利损失**：令 $t_{\text{ZB}} \le t^*$ 表示理性零基测试首次判定 $V_{\text{cont}, t} < 0$ 的最优止损时刻。理性退出者在 $t_{\text{ZB}}$ 终止关系，其自 $t_{\text{ZB}}$ 起的继续贴现价值为 $0$。反观处于盲目信任（$\kappa = 0$）且存在沉没成本偏差（$\theta_{SC} > 0$）的行动者，其主观留存判据为：

**[English · A.2.12]**

**(2) Sunk-Cost Entrapment Welfare Loss.** Let $t_{\text{ZB}} \le t^*$ denote the first period at which the rational Zero-Base Test indicates $V_{\text{cont}, t} < 0$. A rational agent exits at $t_{\text{ZB}}$, obtaining zero continuation value thereafter. By contrast, an agent operating under blind trust ($\kappa = 0$) with sunk-cost bias ($\theta_{SC} > 0$) evaluates:

---

**[中文 · A.2.13]**

$$\widehat{V}_{\text{cont}, t}(0) = V_{\text{cont}, t} + \theta_{SC}\ln(1 + SC_t)$$

**[English · A.2.13]**

$$\widehat{V}_{\text{cont}, t}(0) = V_{\text{cont}, t} + \theta_{SC}\ln(1 + SC_t)$$

---

**[中文 · A.2.14]**

在 $t = t_{\text{ZB}}$ 时，尽管真实继续价值 $V_{\text{cont}, t_{\text{ZB}}} < 0$，但只要初始历史沉没成本 $SC_{t_0}$ 足够显著使得 $\theta_{SC}\ln(1 + SC_{t_{\text{ZB}}}) > -V_{\text{cont}, t_{\text{ZB}}}$，则主观判据仍为正，行动者拒绝退出并继续投入。进一步地，滞留期间的每期投入使累计沉没成本继续严格递增（$SC_t = SC_{t_0} + \sum_{s=t_0}^{t-1} C_A(I_{A,s})$），从而强化滞留惯性，直至关系跌破断崖并承受剧烈清算惩罚，才在延迟时刻 $t_{\text{delay}} > t^*$ 被迫离场。以 $t_{\text{ZB}}$ 为折现基准，滞留行动者相对于零基止损者多承受的累计贴现净福利损失为：

**[English · A.2.14]**

Whenever historical sunk costs $SC_{t_0}$ are large enough that $\theta_{SC}\ln(1 + SC_{t_{\text{ZB}}}) > -V_{\text{cont}, t_{\text{ZB}}}$, the distorted criterion remains positive and the agent refuses to exit. Moreover, each additional period of stay strictly expands cumulative sunk costs ($SC_t = SC_{t_0} + \sum_{s=t_0}^{t-1} C_A(I_{A,s})$), reinforcing inertia until post-cliff liquidation penalties finally force exit at $t_{\text{delay}} > t^*$. Discounted back to $t_{\text{ZB}}$, the excess net welfare loss relative to timely Zero-Base exit is:

---

**[中文 · A.2.15]**

$$\mathcal{L}_{\text{trap}} = 0 - \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(U_{A,\tau} - \Psi \max(0, 1 - HF_\tau)\Big) = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big)$$

**[English · A.2.15]**

$$\mathcal{L}_{\text{trap}} = 0 - \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(U_{A,\tau} - \Psi \max(0, 1 - HF_\tau)\Big) = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big)$$

---

**[中文 · A.2.16]**

在冲击恶化与清算区间内，每期净流 $U_{A,\tau} - \Psi\max(0, 1 - HF_\tau) < 0$（或整体滞留段贴现和严格为负），故 $\mathcal{L}_{\text{trap}} > 0$。且因 $\theta_{SC}\ln(1 + SC_t)$ 关于 $SC_{t_0}$ 严格递增，更高的历史沉没成本将使 $\widehat{V}_{\text{cont}, t}(0) \ge 0$ 维持更长时间，从而 $\frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$。$\blacksquare$

**[English · A.2.16]**

Because the distressed continuation segment generates strictly negative net discounted payoffs (and positive liquidation penalties after $t^*$), $\mathcal{L}_{\text{trap}} > 0$. Since $\theta_{SC}\ln(1 + SC_t)$ is strictly increasing in $SC_{t_0}$, larger initial sunk costs sustain $\widehat{V}_{\text{cont}, t}(0) \ge 0$ for at least as many periods, implying $\frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$. $\blacksquare$

---

### 附录 A.3：命题 3 的证明 | A.3 Proof of Proposition 3

**[中文 · A.3.1]**

**（1）古德哈特信息退化**：对有效信噪比 $\text{SNR}(m) = \frac{(1 - \alpha m)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2}$ 关于 $m \in [0, 1]$ 应用商的求导法则：

**[English · A.3.1]**

**(1) Goodhart Information Degradation.** Applying the quotient rule to $\text{SNR}(m) = \frac{(1 - \alpha m)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2}$ over $m \in [0, 1]$ yields:

---

**[中文 · A.3.2]**

$$\begin{aligned}
\text{SNR}'(m) &= \frac{-2\alpha(1 - \alpha m)\sigma_\theta^2(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2) - (1 - \alpha m)^2 \sigma_\theta^2 (2\beta m \sigma_g^2)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2} \\
&= -\frac{2\sigma_\theta^2 (1 - \alpha m)\Big[\alpha \sigma_\varepsilon^2 + \alpha \beta m^2 \sigma_g^2 + (1 - \alpha m)\beta m \sigma_g^2\Big]}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2} \\
&= -\frac{2\sigma_\theta^2 (1 - \alpha m)\big(\alpha \sigma_\varepsilon^2 + \beta m \sigma_g^2\big)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2}
\end{aligned}$$

**[English · A.3.2]**

$$\begin{aligned}
\text{SNR}'(m) &= \frac{-2\alpha(1 - \alpha m)\sigma_\theta^2(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2) - (1 - \alpha m)^2 \sigma_\theta^2 (2\beta m \sigma_g^2)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2} \\
&= -\frac{2\sigma_\theta^2 (1 - \alpha m)\Big[\alpha \sigma_\varepsilon^2 + \alpha \beta m^2 \sigma_g^2 + (1 - \alpha m)\beta m \sigma_g^2\Big]}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2} \\
&= -\frac{2\sigma_\theta^2 (1 - \alpha m)\big(\alpha \sigma_\varepsilon^2 + \beta m \sigma_g^2\big)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2}
\end{aligned}$$

---

**[中文 · A.3.3]**

因 $\alpha \in (0, 1)$ 且 $m \in [0, 1]$，故 $1 - \alpha m > 0$；同时 $\sigma_\theta^2 > 0$、$\alpha \sigma_\varepsilon^2 > 0$、$\beta m \sigma_g^2 \ge 0$，从而分子括号内各项严格为正，严格证得 $\text{SNR}'(m) < 0$。由链式法则立得互信息与超额条件熵的导数符号：

**[English · A.3.3]**

Because $\alpha \in (0, 1)$ and $m \in [0, 1]$, we have $1 - \alpha m > 0$, $\sigma_\theta^2 > 0$, $\alpha \sigma_\varepsilon^2 > 0$, and $\beta m \sigma_g^2 \ge 0$, confirming $\text{SNR}'(m) < 0$ everywhere on $[0, 1]$. By the chain rule:

---

**[中文 · A.3.4]**

$$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} = \frac{\text{SNR}'(m)}{2\big(1 + \text{SNR}(m)\big)} < 0, \qquad \frac{\partial \Delta H(m)}{\partial m} = \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = -\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} > 0$$

**[English · A.3.4]**

$$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} = \frac{\text{SNR}'(m)}{2\big(1 + \text{SNR}(m)\big)} < 0, \qquad \frac{\partial \Delta H(m)}{\partial m} = \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = -\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} > 0$$

---

**[中文 · A.3.5]**

**（2）动机挤出与均衡福利坍塌**：考虑对称行动者（$R_A = R_B = R,\; C_A = C_B = C,\; \gamma_A = \gamma_B = \gamma$）的对称纳什均衡 $I_A = I_B = I^*(m)$。在对称点上，双向流动性满足 $L(I^*, I^*) = I^*$，且由命题 1 知私人边际流动性为：

**[English · A.3.5]**

**(2) Motivational Crowding-Out and Equilibrium Welfare Collapse.** Consider symmetric agents ($R_A = R_B = R$, $C_A = C_B = C$, $\gamma_A = \gamma_B = \gamma$) in a symmetric Nash equilibrium $I_A = I_B = I^*(m)$. At symmetry, $L(I^*, I^*) = I^*$ and by Proposition 1 private marginal liquidity evaluates to:

---

**[中文 · A.3.6]**

$$\left.\frac{\partial L}{\partial I_A}\right|_{I_A = I_B = I^*} = \frac{2 (I^*)^2}{(2 I^*)^2} = \frac{1}{2}$$

**[English · A.3.6]**

$$\left.\frac{\partial L}{\partial I_A}\right|_{I_A = I_B = I^*} = \frac{2 (I^*)^2}{(2 I^*)^2} = \frac{1}{2}$$

---

**[中文 · A.3.7]**

由此，对称纳什均衡由隐函数一阶条件唯一确定：

**[English · A.3.7]**

Hence $I^*(m)$ is uniquely pinned down by the implicit equilibrium condition:

---

**[中文 · A.3.8]**

$$G(I^*, m) \equiv \frac{1}{2}\mu(m)\, R'(I^*) - C'(I^*) = 0$$

**[English · A.3.8]**

$$G(I^*, m) \equiv \frac{1}{2}\mu(m)\, R'(I^*) - C'(I^*) = 0$$

---

**[中文 · A.3.9]**

对 $G(I^*, m) = 0$ 关于 $m$ 应用隐函数定理：

**[English · A.3.9]**

Applying the Implicit Function Theorem with respect to $m$:

---

**[中文 · A.3.10]**

$$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} = -\frac{\partial G / \partial m}{\partial G / \partial I^*} = -\frac{\frac{1}{2}\mu'(m)\, R'(I^*)}{\frac{1}{2}\mu(m)\, R''(I^*) - C''(I^*)}$$

**[English · A.3.10]**

$$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} = -\frac{\partial G / \partial m}{\partial G / \partial I^*} = -\frac{\frac{1}{2}\mu'(m)\, R'(I^*)}{\frac{1}{2}\mu(m)\, R''(I^*) - C''(I^*)}$$

---

**[中文 · A.3.11]**

因 $\mu'(m) < 0$、$R'(I^*) > 0$，分子严格为负；又因 $\mu(m) > 0$、$R''(I^*) < 0$ 且 $C''(I^*) > 0$，分母亦严格为负。负号抵消后保留前置负号，故严格成立 $\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0$（从而均衡流动性 $L^*(m) = I^*(m)$ 同步严格递减）。

**[English · A.3.11]**

Since $\mu'(m) < 0$ and $R'(I^*) > 0$, the numerator is strictly negative; since $\mu(m) > 0$, $R''(I^*) < 0$, and $C''(I^*) > 0$, the denominator is also strictly negative. Thus $\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0$ (and equilibrium liquidity $L^*(m) = I^*(m)$ strictly contracts).

---

**[中文 · A.3.12]**

进而对对称均衡单期福利 $U^*(m) = \mu(m) R(I^*(m)) - \gamma \Delta H(m) - C(I^*(m))$ 关于 $m$ 求全导数：

**[English · A.3.12]**

Differentiating equilibrium single-period welfare $U^*(m) = \mu(m) R(I^*(m)) - \gamma \Delta H(m) - C(I^*(m))$ totally with respect to $m$:

---

**[中文 · A.3.13]**

$$\frac{\mathrm{d} U^*(m)}{\mathrm{d} m} = \mu'(m) R(I^*) - \gamma \Delta H'(m) + \big[\mu(m) R'(I^*) - C'(I^*)\big]\frac{\mathrm{d} I^*(m)}{\mathrm{d} m}$$

**[English · A.3.13]**

$$\frac{\mathrm{d} U^*(m)}{\mathrm{d} m} = \mu'(m) R(I^*) - \gamma \Delta H'(m) + \big[\mu(m) R'(I^*) - C'(I^*)\big]\frac{\mathrm{d} I^*(m)}{\mathrm{d} m}$$

---

**[中文 · A.3.14]**

将均衡一阶条件 $C'(I^*) = \frac{1}{2}\mu(m) R'(I^*)$ 代入第三项括号内，化简得：

**[English · A.3.14]**

Substituting the equilibrium first-order condition $C'(I^*) = \frac{1}{2}\mu(m) R'(I^*)$ into the bracketed term yields:

---

**[中文 · A.3.15]**

$$\frac{\mathrm{d} U^*(m)}{\mathrm{d} m} = \underbrace{\mu'(m) R(I^*)}_{< 0 \text{（动机挤出）}} - \underbrace{\gamma \Delta H'(m)}_{> 0 \text{（古德哈特熵增）}} + \underbrace{\frac{1}{2}\mu(m) R'(I^*)}_{> 0}\cdot \underbrace{\frac{\mathrm{d} I^*(m)}{\mathrm{d} m}}_{< 0 \text{（互补外部性萎缩）}} < 0$$

**[English · A.3.15]**

$$\frac{\mathrm{d} U^*(m)}{\mathrm{d} m} = \underbrace{\mu'(m) R(I^*)}_{< 0 \text{ (crowding-out)}} - \underbrace{\gamma \Delta H'(m)}_{> 0 \text{ (Goodhart entropy)}} + \underbrace{\frac{1}{2}\mu(m) R'(I^*)}_{> 0}\cdot \underbrace{\frac{\mathrm{d} I^*(m)}{\mathrm{d} m}}_{< 0 \text{ (externality contraction)}} < 0$$

---

**[中文 · A.3.16]**

三项全部严格为负，证明了外显量化通过偏好、信息与战略互补缩水三重机制导致均衡福利严格单调坍塌。

**[English · A.3.16]**

All three terms are strictly negative, establishing strict monotonic welfare collapse.

---

**[中文 · A.3.17]**

**（3）自证预言式清算阈值 $\bar{m}$ 的存在唯一性**：对称均衡下的稳态健康因子为：

**[English · A.3.17]**

**(3) Existence and Uniqueness of the Self-Fulfilling Liquidation Threshold $\bar{m}$.** The symmetric steady-state health factor is:

---

**[中文 · A.3.18]**

$$HF^{\text{ss}}(m) = \frac{\rho_c \mu(m)\max\big(0, I^*(m) - \underline{L}\big)}{(1 - e^{-\lambda})(\underline{e} + S D F + \omega_m m)}$$

**[English · A.3.18]**

$$HF^{\text{ss}}(m) = \frac{\rho_c \mu(m)\max\big(0, I^*(m) - \underline{L}\big)}{(1 - e^{-\lambda})(\underline{e} + S D F + \omega_m m)}$$

---

**[中文 · A.3.19]**

当 $I^*(m) > \underline{L}$ 时，分子中 $\mu(m) > 0$ 与 $I^*(m) - \underline{L} > 0$ 均关于 $m$ 连续且严格单调递减，而分母中 $\underline{e} + S D F + \omega_m m > 0$ 关于 $m$ 连续且严格单调递增（因 $\omega_m > 0$）。由此，$HF^{\text{ss}}(m)$ 在 $[0, 1]$ 上连续，且在其大于零的区间上严格单调递减。给定边界条件 $HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$，由闭区间连续函数的介值定理与严格单调性，存在唯一的临界暴露阈值 $\bar{m} \in (0, 1)$ 满足 $HF^{\text{ss}}(\bar{m}) = 1$；对一切 $m \in (\bar{m}, 1]$，均有 $HF^{\text{ss}}(m) < 1$，原本健康的关系仅因过度外显量化即被内生推入清算崩塌区。$\blacksquare$

**[English · A.3.19]**

Whenever $I^*(m) > \underline{L}$, both $\mu(m) > 0$ and $I^*(m) - \underline{L} > 0$ in the numerator are continuous and strictly decreasing in $m$, whereas the denominator $\underline{e} + S D F + \omega_m m > 0$ is continuous and strictly increasing in $m$ (as $\omega_m > 0$). Thus $HF^{\text{ss}}(m)$ is continuous on $[0, 1]$ and strictly decreasing wherever positive. Given $HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$, the Intermediate Value Theorem and strict monotonicity guarantee a unique critical exposure threshold $\bar{m} \in (0, 1)$ satisfying $HF^{\text{ss}}(\bar{m}) = 1$, with $HF^{\text{ss}}(m) < 1$ for every $m \in (\bar{m}, 1]$. $\blacksquare$

---

### 附录 A.4：命题 4 的证明 | A.4 Proof of Proposition 4

**[中文 · A.4.1]**

在平稳马尔可夫随机切换环境中，设初始处于健康态 $\mathcal{S}_G$ 的跨期期望贴现福利值函数分别为 $W_A$（纯盲目信任）、$W_B$（全天候显性定价）与 $W_C$（事前承诺双模式治理）。每期保持健康态的概率为 $1 - q$，跃迁至吸收有毒态 $\mathcal{S}_B$ 的概率为 $q$，退出关系后的外生保留效用标准化为 $0$。

**[English · A.4.1]**

In the stationary two-state Markov environment, let $W_A$, $W_B$, and $W_C$ denote expected discounted intertemporal welfare starting from the healthy state $\mathcal{S}_G$ under Pure Blind Trust, Continuous Explicit Pricing, and Pre-Committed Dual-Mode Governance, respectively. The relationship stays in $\mathcal{S}_G$ with probability $1 - q$, transitions to the absorbing toxic state $\mathcal{S}_B$ with probability $q$, and yields normalized reservation utility $0$ upon exit.

---

**[中文 · A.4.2]**

**（1）策略 A（纯盲目信任）的值函数**：日常保持 $m = 0$，享有完整健康期效用 $U_G(0)$。一旦于某期转入 $\mathcal{S}_B$，受沉没成本偏差影响需滞留 $\tau_{\text{blind}} \ge 2$ 期方可离场，自跃迁当期起折现的累计尾部损失为：

**[English · A.4.2]**

**(1) Value Function under Policy A (Pure Blind Trust).** Maintaining $m = 0$ yields full healthy utility $U_G(0)$ in $\mathcal{S}_G$. Upon transitioning to $\mathcal{S}_B$, sunk-cost delay forces $\tau_{\text{blind}} \ge 2$ periods of stay with discounted cumulative loss:

---

**[中文 · A.4.3]**

$$L_A \equiv \sum_{s=0}^{\tau_{\text{blind}}-1} \delta^s D_B = \frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} D_B$$

**[English · A.4.3]**

$$L_A \equiv \sum_{s=0}^{\tau_{\text{blind}}-1} \delta^s D_B = \frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} D_B$$

---

**[中文 · A.4.4]**

写出对应的贝尔曼方程并求解 $W_A$：

**[English · A.4.4]**

The Bellman equation solves cleanly to:

---

**[中文 · A.4.5]**

$$W_A = U_G(0) + \delta(1 - q) W_A - \delta q L_A \implies W_A = \frac{U_G(0) - \delta q L_A}{1 - \delta(1 - q)}$$

**[English · A.4.5]**

$$W_A = U_G(0) + \delta(1 - q) W_A - \delta q L_A \implies W_A = \frac{U_G(0) - \delta q L_A}{1 - \delta(1 - q)}$$

---

**[中文 · A.4.6]**

**（2）策略 B（全天候显性定价）的值函数**：先考察最有利于策略 B 的保守情形，即固定暴露度 $\bar{\phi} \le \bar{m}$ 尚未直接触发自证预言式提前崩溃（若 $\bar{\phi} > \bar{m}$ 或伴随内生瓦解风险，策略 B 的真实福利将更低）。在健康期内每期净效用为 $U_G(\bar{\phi}) = U_G(0) - \Delta U_{\text{tax}}(\bar{\phi})$（由命题 3 知 $\Delta U_{\text{tax}}(\bar{\phi}) > 0$）；转入 $\mathcal{S}_B$ 后于 $\tau_{\text{price}} = 1$ 期立即退出，仅承受单期冲击损失 $D_B$。由贝尔曼方程：

**[English · A.4.6]**

**(2) Value Function under Policy B (Continuous Explicit Pricing).** Consider the conservative case most favorable to Policy B in which fixed visibility $\bar{\phi} \le \bar{m}$ avoids immediate self-fulfilling collapse (if $\bar{\phi} > \bar{m}$ or carries endogenous breakdown hazard, $W_B$ is strictly lower). Each healthy period delivers $U_G(\bar{\phi}) = U_G(0) - \Delta U_{\text{tax}}(\bar{\phi})$ (with $\Delta U_{\text{tax}}(\bar{\phi}) > 0$ by Proposition 3), while entering $\mathcal{S}_B$ leads to immediate exit after one period at loss $D_B$:

---

**[中文 · A.4.7]**

$$W_B = U_G(\bar{\phi}) + \delta(1 - q) W_B - \delta q D_B \implies W_B = \frac{U_G(0) - \Delta U_{\text{tax}}(\bar{\phi}) - \delta q D_B}{1 - \delta(1 - q)}$$

**[English · A.4.7]**

$$W_B = U_G(\bar{\phi}) + \delta(1 - q) W_B - \delta q D_B \implies W_B = \frac{U_G(0) - \Delta U_{\text{tax}}(\bar{\phi}) - \delta q D_B}{1 - \delta(1 - q)}$$

---

**[中文 · A.4.8]**

**（3）策略 C（事前承诺双模式治理）的值函数**：在健康区主动关闭外显计算（$m = 0$），享有完整日常效用 $U_G(0)$；一旦跃迁至 $\mathcal{S}_B$ 触发事前承诺熔断器，立即切换至内部风控模式（$\kappa = 1, \phi \approx 0$），支付一次性切换审计成本 $k_{\text{sw}}$（若存在极低概率的偶发误报自检成本，亦可等价并入 $k_{\text{sw}}$ 的期望项）并承受当期冲击 $D_B$ 后迅速执行零基退出。其贝尔曼方程与解为：

**[English · A.4.8]**

**(3) Value Function under Policy C (Pre-Committed Dual-Mode Governance).** In $\mathcal{S}_G$, calculation stays dormant ($m = 0$), capturing full utility $U_G(0)$. Upon transitioning to $\mathcal{S}_B$, the pre-committed objective circuit breaker immediately activates private auditing ($\kappa = 1, \phi \approx 0$), incurring one-time switching/auditing cost $k_{\text{sw}}$ (into which any rare false-positive internal check cost can be folded in expectation) plus the single-period shock $D_B$ before executing Zero-Base exit:

---

**[中文 · A.4.9]**

$$W_C = U_G(0) + \delta(1 - q) W_C - \delta q (D_B + k_{\text{sw}}) \implies W_C = \frac{U_G(0) - \delta q (D_B + k_{\text{sw}})}{1 - \delta(1 - q)}$$

**[English · A.4.9]**

$$W_C = U_G(0) + \delta(1 - q) W_C - \delta q (D_B + k_{\text{sw}}) \implies W_C = \frac{U_G(0) - \delta q (D_B + k_{\text{sw}})}{1 - \delta(1 - q)}$$

---

**[中文 · A.4.10]**

**（4）两两比较与严格占优条件**：注意到三者具有相同的严格正分母 $1 - \delta(1 - q) > 0$。作差得：

**[English · A.4.10]**

**(4) Pairwise Dominance Conditions.** Noting the identical strictly positive denominator $1 - \delta(1 - q) > 0$, taking pairwise differences yields:

---

**[中文 · A.4.11]**

$$W_C - W_A = \frac{\delta q \big[(L_A - D_B) - k_{\text{sw}}\big]}{1 - \delta(1 - q)} = \frac{\delta q \left[\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B - k_{\text{sw}}\right]}{1 - \delta(1 - q)}$$

**[English · A.4.11]**

$$W_C - W_A = \frac{\delta q \big[(L_A - D_B) - k_{\text{sw}}\big]}{1 - \delta(1 - q)} = \frac{\delta q \left[\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B - k_{\text{sw}}\right]}{1 - \delta(1 - q)}$$

---

**[中文 · A.4.12]**

$$W_C - W_B = \frac{\Delta U_{\text{tax}}(\bar{\phi}) - \delta q k_{\text{sw}}}{1 - \delta(1 - q)}$$

**[English · A.4.12]**

$$W_C - W_B = \frac{\Delta U_{\text{tax}}(\bar{\phi}) - \delta q k_{\text{sw}}}{1 - \delta(1 - q)}$$

---

**[中文 · A.4.13]**

因 $\delta \in (0, 1)$ 与 $q \in (0, 1)$，故 $W_C > W_A$ 当且仅当尾部风险显著性条件 $\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B > k_{\text{sw}}$ 成立；且 $W_C > W_B$ 当且仅当日常信任溢价条件 $\Delta U_{\text{tax}}(\bar{\phi}) > \delta q k_{\text{sw}}$ 成立。当上述两条件同时满足时，严格成立 $W_C > \max\{W_A, W_B\}$。

**[English · A.4.13]**

Since $\delta \in (0, 1)$ and $q \in (0, 1)$, $W_C > W_A$ holds if and only if Condition (1) holds, and $W_C > W_B$ holds if and only if Condition (2) holds. When both hold simultaneously, $W_C > \max\{W_A, W_B\}$ strictly.

---

**[中文 · A.4.14]**

**（5）事前承诺的必要性（克服动态不一致）**：若不通过事前承诺锁定客观熔断规则 $\underline{HF}$，而是在 $t$ 期临场决定是否启用 $\kappa_t = 1$，则当关系在冲击期面临高额累计沉没成本 $SC_t$ 时，临场主观估值 $\widehat{V}_{\text{cont}, t}(0) = V_{\text{cont}, t} + \theta_{SC}\ln(1 + SC_t)$ 严格高于客观审计后的真实估值 $V_{\text{cont}, t}$。回避痛苦真相的激励将诱使决策者在危机临场推迟启动 $\kappa_t = 1$，使策略退化为策略 A；反之，若为规避临场拖延而在日常持续保持高强度外显监督（$\kappa_t > 0, \phi_t > 0$），则系统退化为策略 B。唯有在健康清醒期预先设定客观、低频的事前熔断阈值（Pre-commitment），方能同时锁定日常零摩擦信任与危机零延迟风控。$\blacksquare$

**[English · A.4.14]**

**(5) Necessity of Ex-Ante Pre-Commitment (Overcoming Dynamic Inconsistency).** Suppose instead that the decision to activate $\kappa_t = 1$ is left to ex-post discretion rather than locked in via an objective pre-committed threshold $\underline{HF}$. When a crisis arrives after substantial historical investment $SC_t$, the agent's ex-post distorted valuation $\widehat{V}_{\text{cont}, t}(0) = V_{\text{cont}, t} + \theta_{SC}\ln(1 + SC_t)$ strictly exceeds the true audited continuation value $V_{\text{cont}, t}$. Information-avoidance incentives then induce the agent to postpone activating $\kappa_t = 1$, degenerating into Policy A. Conversely, maintaining continuous overt vigilance ($\kappa_t > 0, \phi_t > 0$) to prevent ex-post procrastination degenerates into Policy B. Only an objective, low-frequency **ex-ante pre-commitment** established during healthy periods simultaneously secures zero-friction daily trust and zero-delay crisis risk control. $\blacksquare$

---
