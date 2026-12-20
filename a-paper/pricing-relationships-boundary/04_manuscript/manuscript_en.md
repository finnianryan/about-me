# Can Interpersonal Relationships Be Optimally Priced? The Applicability Boundaries of Economic Rationality, Goodhart's Law, and Relational Alienation

---

## Abstract

Extending neoclassical economic analysis and financial risk-management tools to intimate and interpersonal relationships confronts a fundamental *quantification paradox*: whereas rational evaluation sharply diagnoses unilateral exhaustion, incentive misalignment, and sunk-cost entrapment, embedding explicit scorekeeping into everyday interaction undermines the trust that generates relational surplus. We develop a unified discrete-time dyadic dynamic model integrating time scarcity ($T = 24$), harmonic-mean bidirectional liquidity ($L_t$), emotional capital depreciation ($\lambda$), and a relational health factor ($HF_t$). Crucially, we endogenize *exposed quantification* ($m_t = \kappa_t \phi_t$)—the product of internal calculative intensity ($\kappa_t$) and interactional visibility ($\phi_t$)—to formalize the reflexivity of measurement. Analytical proofs and numerical simulations establish four core propositions: (1) unilateral investment encounters a strict harmonic-mean ceiling and drives asymmetric exhaustion; (2) emotional depreciation and multiplicative conflict shocks generate a discontinuous liquidation cliff at $HF_t = 1$, where sunk-cost bias severely amplifies exit-delay losses; (3) elevating $m_t$ within healthy relationships erodes equilibrium welfare simultaneously through *Goodhart signal degradation* (rising conditional entropy $\Delta H(m_t)$) and *motivational crowding-out* (declining relational multiplier $\mu(m_t)$), potentially triggering self-fulfilling liquidation; and (4) a pre-committed *state-contingent dual-mode governance* regime strictly dominates both blind trust and continuous explicit pricing—raising intertemporal expected welfare by $+69.64\%$ over blind trust and $+653.74\%$ over continuous pricing in Monte Carlo simulations. Drawing on these results, we derive four normative principles that delineate when everyday trust should prevail and when bottom-line risk controls must activate.

**Keywords**: Economics Imperialism; Goodhart's Law; Motivational Crowding-Out; Relational Alienation; Health Factor; Dual-Mode Governance

**JEL Classification**: D01, D82, D83, D91, Z13

---

## 1. Introduction

### 1.1 The Empirical Paradox and Research Motivation

Since Becker (1976, 1981) extended stable preferences, constrained optimization, and equilibrium analysis to marriage, household allocation, and altruism, what Lazear (2000) termed "economics imperialism" has reshaped how the social sciences study interpersonal behavior. Under binding time scarcity ($T = 24$), individuals across intimate partnerships, workplace collaborations, and long-term friendships routinely face emotional exhaustion, asymmetric effort, and cliff-edge relational breakdown. In such distressed ties, tools from microeconomics and financial risk management—diminishing marginal returns, incentive compatibility, sunk-cost separation, real options, and solvency thresholds—offer sharp diagnostic leverage, helping trapped actors recognize irrational persistence and execute timely stop-loss exits.

Yet instrumental rationality confronts a pervasive *quantification paradox*: why do individuals well-versed in game theory and cost-benefit accounting often accelerate alienation once they embed explicit scorekeeping into daily interaction? Tracking response latency, auditing reciprocity ratios, or imposing explicit benchmarks on affection rarely optimizes relational surplus. Instead, overt measurement tends to push ties toward one of two pathologies: either counterparts engage in performative gaming—hitting observable metrics while withdrawing genuine care—or long-horizon reciprocity unravels into short-horizon spot exchange. The underlying mechanism is the *reflexivity of measurement* inherent in social life. Unlike physical systems or standardized commodity markets where observation approximates a frictionless, neutral gauge, explicit valuation in trust-intensive ties endogenously alters both the strategic game and its psychological framing. Along the information channel, elevating proxy indicators into explicit control targets triggers *Goodhart's Law* (Goodhart, 1975; Strathern, 1997; Manheim and Garrabrant, 2018), inducing counterparts to divert effort from unobservable commitment toward low-cost signal jamming and performative compliance. Along the preference channel, overt pricing triggers *motivational crowding-out* (Frey and Jegen, 2001; Bowles, 2016), shifting the interactional grammar from "communal sharing" to "market pricing" (Fiske, 1991) and corroding intrinsic relational value (Anderson, 1993; Sandel, 2012). The central scientific question is therefore not whether economics *can* model interpersonal ties, but *where the legitimate applicability boundaries of economic rationality lie*.

### 1.2 Core Thesis and Research Questions

Our central thesis is straightforward: *in interpersonal relationships, economic rationality functions legitimately not as an everyday pricing engine, but as a crisis-boundary risk monitor.* In healthy steady states, continuous explicit pricing imposes a strictly positive crowding-out and signal-degradation tax and can even induce *self-fulfilling liquidation*. Conversely, under structural deterioration, blind trust that categorically rejects rational auditing exposes actors to severe sunk-cost entrapment and emotional insolvency. Optimal intertemporal governance therefore consists not of a static compromise ("moderate ongoing calculation"), but of a *state-contingent dual-mode governance* regime anchored in *pre-commitment* (Elster, 1979): actors deliberately deactivate explicit calculation within the safety zone—preserving deliberate relational slack—and switch decisively to private risk auditing and zero-base exit only when ex-ante objective circuit breakers are tripped.

Three progressive research questions structure our analysis. First, *unified diagnostic modeling*: can ad hoc economic and financial metaphors—bidirectional liquidity, health factors, incentive compatibility, zero-base testing, emotional exposure, and capital depreciation—be consolidated into an axiomatic discrete-time dynamic system that explains unilateral exhaustion and discontinuous cliff-edge liquidation? Second, *dual-channel measurement reflexivity*: how does endogenizing exposed quantification ($m_t = \kappa_t \phi_t$) jointly generate rising conditional entropy and motivational crowding-out, and when does overt scorekeeping trigger self-fulfilling collapse? Third, *normative boundaries and optimal switching*: under what conditions does pre-committed state-contingent dual-mode governance strictly dominate both blind trust and continuous explicit pricing in intertemporal expected welfare, and what operational rules should govern mode transitions?

### 1.3 Methodology, Marginal Contributions, and Paper Structure

Methodologically, this paper integrates four complementary pillars: interdisciplinary literature synthesis, dynamic game-theoretic and Gaussian-channel information-theoretic modeling (Shannon, 1948), numerical simulations with Monte Carlo policy comparisons, and structured cross-context applications. We first distill the theoretical blind spots across three scholarly traditions, then derive closed-form proofs for four propositions via Nash equilibrium analysis, discrete-time dynamics, and Bellman value equations, verify nonlinear phase transitions and comparative statics numerically, and translate our formal findings into actionable governance rules across heterogeneous relational settings.

The paper offers three marginal contributions to behavioral economics and economic philosophy. First, *modeling innovation*: by decomposing rational auditing into internal calculative intensity ($\kappa_t$) and interactional visibility ($\phi_t$), and coupling their product $m_t = \kappa_t \phi_t$ simultaneously to Gaussian-channel excess conditional entropy $\Delta H(m_t)$ and a convex crowding-out multiplier $\mu(m_t)$, we relax the standard premise that observation and valuation are frictionless exogenous instruments. Second, *interdisciplinary bridging*: our model supplies a formal microfoundation for philosophical and sociological critiques of market encroachment on intimacy while addressing their practical blind spot—unilateral exploitation and sunk-cost entrapment in deteriorating ties. Third, *governance design*: we formally prove the intertemporal welfare dominance of pre-committed dual-mode governance and articulate four operational normative rules—*Default-Off Rationality*, *Ex-Ante Circuit Breakers*, *Asymmetric Visibility ($\phi$-Control)*, and *Dignified Exit*.

The remainder of the paper proceeds as follows. Section 2 reviews three core scholarly lineages and pinpoints existing research gaps. Section 3 constructs the unified dynamic model and states Propositions 1–4 alongside their economic intuition and proof sketches (full formal proofs appear in the Mathematical Appendix). Section 4 presents benchmark parameter calibration and four numerical simulation experiments. Section 5 develops the normative dual-mode governance framework and addresses four methodological and ethical objections. Section 6 evaluates boundary heterogeneity across workplace co-founding partnerships, long-term intimate relationships, and long-term friendships. Section 7 concludes and outlines testable experimental designs.

---

## 2. Literature Review and Conceptual Positioning

To anchor our analytical framework, this section critically synthesizes three intersecting scholarly lineages—(i) economics imperialism and the ethical boundaries of intimacy, (ii) motivational crowding-out and Goodhart's Law, and (iii) information economics, relational contracts, and behavioral stop-loss decisions—before mapping their respective contributions and blind spots in Table 1.

### 2.1 Economics Imperialism and the Ethical Boundaries of Intimacy

The systematic extension of rational-choice theory to family and intimate life began with Becker (1976, 1981), who contended that economics is defined not by monetary subject matter but by a unified analytical approach grounded in stable preferences, resource scarcity, and equilibrium behavior. Within this paradigm, mate selection, household production, and altruism are analyzed through shadow prices and comparative advantage. Lazear (2000) characterized this expansion across the social sciences as "economics imperialism," emphasizing its analytical precision in exposing hidden opportunity costs, free-riding, and incentive misalignment. For individuals trapped in chronically depleting ties, constraints such as fixed daily time budgets ($T = 24$) and diminishing marginal returns indeed supply liberating diagnostic clarity.

Nevertheless, philosophers of science, normative ethicists, and economic sociologists have articulated incisive constraints on this expansion. Methodologically, Mäki (2009) argued that economics imperialism is legitimate only when it satisfies both *ontological* constraints (respecting the constitutive nature of the target domain) and *epistemological* constraints (yielding genuine explanatory gain), failing which it degenerates into unreflective model hegemony (Fine and Milonakis, 2009). In normative ethics, Anderson (1993) advanced an *expressive theory of value*, maintaining that relational goods such as love, friendship, and loyalty cannot be reduced to a single commensurable scalar utility because their value is constituted by non-instrumental modes of respect and valuation. Sandel (2012) sharpened this critique by distinguishing the *fairness objection* to commodification from the *corruption objection*: even under equal bargaining power, pricing certain non-market goods alters their intrinsic meaning and degrades the very practice being valued.

Cognitive psychology and economic sociology substantiate these philosophical insights. Fiske (1991) proposed *Relational Models Theory*, classifying human social coordination into four elementary grammars: *Communal Sharing* (CS), *Authority Ranking*, *Equality Matching*, and *Market Pricing* (MP). Experimental studies of *taboo trade-offs* by Fiske and Tetlock (1997) and Tetlock (2003) demonstrate that applying MP metrics to sacred values or intimate loyalties governed by CS rules provokes acute moral outrage and trust collapse. Crucially, however, economic sociology rejects a naive dichotomy separating affection from calculation. Granovetter (1985) established that economic action is continuously embedded in networks of interpersonal trust, and Zelizer (2005) dismantled the "hostile worlds" doctrine by documenting how actors perform ongoing *relational work*—deploying differentiated media, symbols, and boundaries so that economic accounting and intimate ties coexist legitimately. Yet philosophical and sociological scholarship largely focuses on curbing market encroachment or describing boundary negotiation qualitatively, leaving an equally urgent question unanswered: *when communal sharing norms are persistently exploited by one party, how can pure relational ethics protect the generous actor from asymmetric exhaustion without a formalized stop-loss boundary?*

### 2.2 Motivational Crowding-Out, Goodhart's Law, and Metric Alienation

Behavioral economics and governance scholarship unpack the micro-level channels—operating through preferences and information—through which explicit quantification endogenously undermines cooperation.

Along the preference channel, *Motivation Crowding Theory* (Frey and Jegen, 2001) demonstrates that external incentives, auditing, or monitoring erode intrinsic prosocial motivation whenever they are perceived as *controlling* rather than supportive. Reviewing extensive experimental evidence, Bowles and Polanía-Reyes (2012) and Bowles (2016) refuted the standard *separability assumption* between economic incentives and moral preferences: explicit incentive or scoring schemes convey framing signals about the governing social norm, frequently displacing civic and altruistic motives. In a landmark field study, Gneezy and Rustichini (2000) showed that introducing a modest monetary fine for late daycare pickups *increased* tardiness ("a fine is a price") by replacing parental guilt with a market transaction—and crucially, removing the fine did not restore prior compliance, revealing sharp hysteresis in frame switching. Similarly, Heyman and Ariely (2004) contrasted "social markets" with "monetary markets," demonstrating that unpaid or non-monetarily thanked participants exerted greater effort than those offered small cash payments. Micro-theoretically, Fehr and Falk (2002) analyzed how perceived control interacts with reciprocity, while Bénabou and Tirole (2006) formalized *signal dilution* (overjustification): attaching explicit rewards or scores to prosocial acts contaminates the reputational signal of pure goodwill, discouraging genuinely altruistic types from contributing.

Along the information channel, metric-driven distortion is epitomized by *Goodhart's Law*. Observing UK monetary policy, Goodhart (1975) warned that any observed statistical regularity tends to collapse once pressure is placed upon it for control purposes. Independently, Campbell (1979) formulated Campbell's Law in program evaluation, noting that the more a quantitative social indicator is used for high-stakes decision-making, the more it is subject to corruption pressures and distorts the underlying social process. Strathern (1997) distilled the principle into its canonical formulation—"when a measure becomes a target, it ceases to be a good measure"—while Muller (2018) documented across healthcare, education, and corporate management how the "tyranny of metrics" fosters gaming, short-termism, and goal displacement. Advancing formal taxonomy, Manheim and Garrabrant (2018) categorized Goodhart failure into four mechanisms: *regressional*, *extremal*, *causal*, and *adversarial*. Translated to dyadic relationships, elevating observable proxies (such as message frequency, gift expenditure, or scripted reassurance) into explicit evaluation targets activates both causal and adversarial Goodhart effects: counterparts reallocate limited effort away from unobservable true commitment ($\theta_i$) toward low-cost performative compliance, severing the statistical link between observed behavior and underlying reliability. Yet motivational crowding-out studies center predominantly on *monetary* incentives in organizational or public settings, while Goodhart analyses focus on macro policy, institutional KPIs, and AI alignment; integrating both mechanisms into non-monetary cognitive pricing within private dyadic ties remains unexplored.

### 2.3 Information Economics, Relational Contracts, and Behavioral Stop-Loss Decisions

Our third scholarly lineage highlights why abandoning rational boundaries altogether is equally untenable in the presence of asymmetric information, incomplete contracting, and behavioral exit biases. Because a partner's true commitment type is unobservable, Spence (1973) established that credible signaling requires actions carrying differential marginal costs. Conversely, Crawford and Sobel (1982) demonstrated in their *cheap talk* framework that when parties' preferences diverge significantly, costless verbal assurances convey no credible information—leaving the receiver's Bayesian uncertainty, formally measured by Shannon (1948) conditional entropy $H(\theta \mid Y)$, unresolved. Moreover, Holmstrom and Milgrom (1991) showed in their multitask principal–agent model that when cooperation blends easily measurable tasks (surface compliance) with hard-to-measure dimensions (genuine empathy and long-run loyalty), high-powered monitoring of measurable proxies systematically crowds out effort on unmeasurable core dimensions. Accordingly, *relational contract theory* (Baker, Gibbons, and Murphy, 2002) demonstrates that under severe contractual incompleteness, durable cooperation relies on self-enforcing informal agreements sustained by the future continuation value ("shadow of the future") rather than continuous formal settlement.

Informal relational contracts, however, are vulnerable to structural decay. Hirschman (1970) framed responses to relational or organizational decline through *Exit, Voice, and Loyalty*: loyalty encourages actors to invest in *voice* (constructive repair) before abandoning a tie, yet without a credible *exit* boundary, voice loses its disciplining force and degenerates into unilateral absorption of mistreatment. Behavioral decision research documents why timely exit routinely fails: under Prospect Theory (Kahneman and Tversky, 1979), loss aversion and risk-seeking in the loss domain drive actors to gamble on recovery rather than realize emotional losses, while the *sunk cost effect* (Arkes and Blumer, 1985) traps individuals into escalating commitment to justify irrecoverable past investments, violating forward-looking real-options stop-loss rules (Dixit and Pindyck, 1994). To resolve this intertemporal inconsistency between sober ex-ante judgment and emotionally hijacked ex-post hesitation, Elster (1979) analyzed *pre-commitment* (illustrated by Ulysses binding himself to the mast before hearing the Sirens): boundedly rational agents preserve autonomy by binding themselves to objective decision rules while still clear-headed.

**Table 1: Core Literature Lineages and Marginal Contributions of This Study**

| Academic Lineage | Representative Studies | Core Mechanisms and Findings | Theoretical Foundation for This Study | Remaining Blind Spots and Our Entry Point |
| :--- | :--- | :--- | :--- | :--- |
| **1. Economics Imperialism & Ethical Boundaries** | Becker (1976, 1981); Lazear (2000); Mäki (2009); Fine and Milonakis (2009) | Constrained utility maximization, household production, shadow prices; methodological limits of imperialism | Provides formal entry point for time scarcity ($T = 24$), diminishing returns, and rational exit | Treats measurement as a frictionless, neutral observer, omitting endogenous feedback of pricing on preferences |
| **1. Economics Imperialism & Ethical Boundaries** | Anderson (1993); Sandel (2012); Fiske (1991); Fiske and Tetlock (1997); Tetlock (2003); Zelizer (2005); Granovetter (1985) | Expressive valuation and corruption objection; CS/MP relational grammars and taboo trade-offs; embeddedness and relational work | Microfounds the crowding-out multiplier $\mu(m_t)$ and moves beyond static "hostile worlds" dualism | Largely normative or qualitative; neglects asymmetric exploitation under unguarded CS norms and lacks formal switching rules |
| **2. Motivational Crowding-Out & Goodhart's Law** | Frey and Jegen (2001); Bowles and Polanía-Reyes (2012); Bowles (2016); Gneezy and Rustichini (2000); Heyman and Ariely (2004); Fehr and Falk (2002); Bénabou and Tirole (2006) | External control crowds out intrinsic motivation; incentive–morality non-separability; social vs. monetary market shifts; signal dilution | Establishes the preference channel of Proposition 3, explaining steep initial trust loss as $m_t$ turns positive | Focuses on overt monetary incentives and static experiments; omits private psychological pricing and dynamic emotional capital |
| **2. Motivational Crowding-Out & Goodhart's Law** | Goodhart (1975); Campbell (1979); Strathern (1997); Muller (2018); Manheim and Garrabrant (2018) | Measures fail when targeted; metric tyranny; regressional, extremal, causal, and adversarial Goodhart variants | Establishes the information channel of Proposition 3, modeling proxy gaming and mutual-information decay | Centered on macro policy, institutional audits, and AI alignment; uncoupled from conditional entropy in dyadic trust |
| **3. Information Economics, Relational Contracts & Stop-Loss** | Spence (1973); Crawford and Sobel (1982); Shannon (1948); Holmstrom and Milgrom (1991); Baker, Gibbons, and Murphy (2002) | Costly signaling and cheap talk; conditional entropy; multitask distortion; self-enforcing relational contracts | Explains why cheap talk fails under divergence, strong auditing drains care, and everyday non-calculation acts as a costly signal | Assumes observer decoding does not reactively alter counterpart motivation; lacks nonlinear emotional liquidation |
| **3. Information Economics, Relational Contracts & Stop-Loss** | Hirschman (1970); Kahneman and Tversky (1979); Arkes and Blumer (1985); Dixit and Pindyck (1994); Elster (1979) | Exit–voice–loyalty; prospect theory and sunk-cost bias; real-options exit; Ulysses pre-commitment | Underpins Proposition 2 sunk-cost entrapment and Proposition 4 ex-ante circuit-breaker + voice-before-exit architecture | Mechanisms remain fragmented across disciplines without a unified anti-Goodhart dual-mode welfare proof |

### 2.4 Research Gaps and Theoretical Positioning

Synthesizing these three traditions and Table 1 exposes three structural *research gaps* concerning whether interpersonal relationships can be optimally priced.

First, *existing dynamic models rarely endogenize the reflexivity of measurement*. Neoclassical family economics and relational-contract models routinely treat information gathering and payoff evaluation as frictionless exogenous instruments, leaving calculative intensity ($\kappa_t$) and interactional visibility ($\phi_t$) outside the strategic choice set. Meanwhile, motivational crowding-out and Goodhart's Law have evolved along separate tracks without being integrated into a multi-period dyadic game capable of jointly tracking rising excess conditional entropy $\Delta H(m_t)$, falling relational warmth $\mu(m_t)$, and depleting emotional capital $C_{\text{emo},t}$.

Second, *dynamic risk diagnosis and anti-alienation ethics remain disconnected*. Proponents of economics imperialism understate how corrosive everyday explicit scorekeeping is for relational trust, whereas philosophical and sociological critics pay insufficient attention to the asymmetric exhaustion and emotional insolvency suffered when communal norms are exploited without stop-loss protection. Bridging these two camps requires a unified analytical system capable of simultaneously generating unilateral effort ceilings, discontinuous health-factor liquidation, and endogenous quantification backlash.

Third, *the literature lacks a welfare-proven, operational state-switching governance mechanism*. Even where scholars intuitively acknowledge the need to balance communal trust against protective boundaries, existing work offers no formal proof establishing why a state-contingent dual-mode policy ("default-off in safety, immediate switch at threshold") strictly dominates constant moderate calculation, why triggers must rely on ex-ante pre-commitment rather than ad hoc discretion, or how separating internal intensity ($\kappa_t$) from external visibility ($\phi_t$) prevents risk controls from degenerating into instruments of emotional manipulation. Section 3 develops our unified dynamic model directly to close these three gaps.

---

## 3. A Unified Dynamic Model of Interpersonal Relationships

Having mapped the theoretical divide between economics imperialism and relational sociology, we now formulate a discrete-time dyadic dynamic model that endogenizes the **reflexivity of rational calculation**. Rather than substituting formal equations for lived affective experience, the model serves two analytical purposes: first, it unifies disparate economic and financial intuitions commonly invoked in relational diagnostics into a single internally consistent, falsifiable dynamic system capturing unilateral over-investment and discontinuous breakdown; second, it embeds the endogenous corrosive effect of explicit metering directly into the equilibrium structure, establishing a formal boundary for economic rationality.

### 3.1 From Ad Hoc Metaphorical Patchwork to a Unified System: Structural Mapping of Eleven Economic Concepts

Interdisciplinary applications of economics and finance to interpersonal life often remain an *ad hoc metaphorical patchwork*—invoking "emotional stop-loss," "sunk costs," or "reciprocal effort" in isolation without shared budget constraints, state-transition laws, or game-theoretic equilibria to discipline their interaction. To resolve this fragmentation, we integrate eleven analytical modules from economics, information theory, and financial engineering (four core operational modules and seven on-demand diagnostic modules) into a unified **dyadic dynamic relational system** over discrete time $t = 0, 1, 2, \dots$. Table 2 maps each module's structural role and mathematical form within the system.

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

Through the structural integration in Table 2, previously isolated intuitions are bound to a shared set of state variables and optimal decision rules: time scarcity generates convex effort costs; harmonic-mean liquidity governs the strategic complementarity of single-period payoffs; emotional capital stocks and emotional risk exposures jointly drive the evolution and nonlinear phase transition of the health factor; and "exposed quantification" serves as the central endogenous governance variable coupling institutional rules directly to the preference and information structure of the relationship.

---

### 3.2 Baseline Setup: Time Scarcity, Dual-Channel Reflexivity, and Nonlinear Liquidation

Consider a long-term dyadic relational system over discrete periods $t = 0, 1, 2, \dots$ populated by two boundedly rational agents $i \in \{A, B\}$ (with partner denoted $-i$) who share a common intertemporal discount factor $\delta \in (0, 1)$.

#### (1) Time Scarcity and Bidirectional Liquidity Technology

Subject to the physical scarcity of time, each agent $i$ faces a fixed per-period time and attention budget $T = 24$, allocating effective effort $I_{i,t} \in [0, T_{\max}]$ (where $T_{\max} < T$ denotes disposable capacity after basic subsistence and rest) between the relationship and alternative professional, personal, or social pursuits $I_{i,t}^{\text{alt}}$ subject to $I_{i,t} + I_{i,t}^{\text{alt}} \le T$. Because time is non-expandable and the marginal value of displaced alternatives rises with crowding out, the opportunity cost function is strictly increasing and strictly convex ($C_i(0) = 0,\; C_i' > 0,\; C_i'' > 0$). In our benchmark analytical and numerical specification, we adopt the quadratic form:

$$C_i(I_{i,t}) = \frac{c_i}{2} I_{i,t}^2, \qquad c_i > 0$$

Let agent $i$'s intrinsic commitment and sincerity type be private information drawn from $\theta_i \sim \mathcal{N}(\bar{\theta}, \sigma_\theta^2)$, and let her effective single-period responsiveness be $L_{i,t} = \psi_i I_{i,t} > 0$ (normalized to $\psi_i = 1$ in the benchmark). Drawing on cooperative production theory, the **bidirectional effective liquidity** of the relationship is governed by the harmonic mean of both partners' responsiveness:

$$L_t(L_{A,t}, L_{B,t}) = \frac{2 L_{A,t} L_{B,t}}{L_{A,t} + L_{B,t}}$$

Within the constant elasticity of substitution (CES) family, the harmonic mean corresponds exactly to an elasticity of substitution $\sigma = 1/2$ (i.e., $\rho = -1$), capturing strong complementarity. This functional form reflects a defining structural property that distinguishes interpersonal relationships from standard market consumption—the **bottleneck constraint**: emotional withdrawal or apathy by either partner ($L_{-i,t} \to 0$) structurally caps aggregate relational output and cannot be linearly substituted by unbounded unilateral sacrifice from the other.

#### (2) Exposed Quantification ($m_t = \kappa_t \phi_t$) and Dual-Channel Reflexivity

The central theoretical innovation of this paper is to transform the act of rational calculation from an exogenous, costless observational lens into an endogenous control variable that alters relational states. Let $\kappa_t \in [0, 1]$ denote the intensity with which an agent activates economic metering, payoff accounting, and stop-loss auditing in period $t$, and let $\phi_t \in [0, 1]$ denote the observability or visibility of such accounting within dyadic interaction (e.g., externalizing private reflection into overt scorekeeping, explicit ledger comparisons, or high-frequency conditional bargaining). We define **exposed quantification** as their product:

$$m_t \equiv \kappa_t \phi_t \in [0, 1]$$

Whenever calculation is turned off ($\kappa_t = 0$) or strictly confined to private internal reflection ($\phi_t = 0$), exposed quantification vanishes ($m_t = 0$). Conversely, when $m_t > 0$, although higher $\kappa_t$ reduces cognitive estimation errors in exit decisions (detailed below), exposed quantification simultaneously erodes the relationship through two independent, mutually reinforcing negative channels:

1. **Preference Channel—Motivational Crowding-Out Multiplier**: Grounded in relational models theory and motivation crowding theory (Fiske, 1991; Fiske and Tetlock, 1997; Frey and Jegen, 2001; Bowles, 2016), overt pricing shifts the framing of interaction from *Communal Sharing* toward *Market Pricing*, applying a discount multiplier $\mu(m_t)$ to intrinsic relational warmth and unconditional goodwill:

$$\mu(m_t) = \mu_{\min} + (1 - \mu_{\min}) e^{-\eta m_t}, \qquad \mu_{\min} \in (0, 1),\; \eta > 0$$

This specification satisfies $\mu(0) = 1$, $\mu'(m) = -\eta(1 - \mu_{\min})e^{-\eta m} < 0$, and strict convexity $\mu''(m) = \eta^2(1 - \mu_{\min})e^{-\eta m} > 0$. Strict convexity echoes the experimental findings of Gneezy and Rustichini (2000) and Heyman and Ariely (2004): the marginal erosion of trust is steepest at the very threshold where an interaction crosses from non-metered social norms ($m = 0$) into explicit pricing ($m > 0$).

2. **Information Channel—Goodhart Signal Degradation**: Synthesizing Goodhart's Law (Goodhart, 1975; Manheim and Garrabrant, 2018), multitask agency distortion (Holmstrom and Milgrom, 1991), and strategic cheap talk (Crawford and Sobel, 1982), making observable proxies (such as response latency, ritualized gestures, or logged shared time) explicit evaluation targets under $m_t > 0$ induces the counterpart to divert effort from genuine long-term commitment $\theta_{-i}$ toward low-cost signal jamming and performative gaming $g_{-i,t} \sim \mathcal{N}(0, \sigma_g^2)$. The behavioral signal observed by agent $i$ consequently degrades to:

$$Y_{-i,t}(m_t) = (1 - \alpha m_t)\,\theta_{-i} + \sqrt{\beta}\, m_t\, g_{-i,t} + \varepsilon_t$$

where $\alpha \in (0, 1)$ captures the rate at which genuine commitment weight is diluted, $\beta > 0$ governs the variance amplification of adversarial metric gaming, and $\varepsilon_t \sim \mathcal{N}(0, \sigma_\varepsilon^2)$ is exogenous natural communication noise independent of type and strategy. Define the effective signal-to-noise ratio (SNR) of the behavioral channel as:

$$\text{SNR}(m_t) \equiv \frac{(1 - \alpha m_t)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m_t^2 \sigma_g^2}$$

By the Gaussian channel theorem of Shannon (1948), the **mutual information** and **conditional differential entropy** between the partner's true commitment type $\theta_{-i}$ and the observed signal $Y_{-i,t}(m_t)$ admit exact closed-form expressions:

$$I\big(\theta_{-i}; Y_{-i,t}(m_t)\big) = \frac{1}{2} \ln\!\big(1 + \text{SNR}(m_t)\big), \qquad H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) = \frac{1}{2}\ln\!\left(\frac{2\pi e\,\sigma_\theta^2}{1 + \text{SNR}(m_t)}\right)$$

Define the **excess conditional entropy** (incremental information asymmetry) induced by exposed quantification as:

$$\Delta H(m_t) \equiv H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) - H\big(\theta_{-i} \mid Y_{-i,t}(0)\big) = \frac{1}{2}\ln\!\left(\frac{1 + \text{SNR}(0)}{1 + \text{SNR}(m_t)}\right) \ge 0$$

Thus, although measurement is ostensibly intended to reduce informational uncertainty, overt proxy auditing in a strategic dyadic setting perversely raises conditional entropy regarding genuine sincerity via signal dilution.

#### (3) Single-Period Net Utility, Emotional Capital Decay, and the Health Factor ($HF_{i,t}$)

Let the baseline relational return function be strictly increasing and strictly concave, $R_i(L) = r_i \ln(1 + L)$ ($r_i > 0$, satisfying $R_i' > 0, R_i'' < 0$ to reflect diminishing marginal returns to interaction). Combining motivational crowding-out, the psychological disutility of suspicion and uncertainty (weighted by $\gamma_i > 0$), and convex effort costs yields agent $i$'s single-period net utility:

$$U_{i,t} = \mu(m_t)\, R_i(L_t) - \gamma_i\, \Delta H(m_t) - C_i(I_{i,t})$$

At the dynamic stock level, agent $i$ holds a positive stock of **emotional capital** $C_{\text{emo}, i, t} > 0$, representing accumulated trust, mutual understanding, and tolerance built through past positive interaction. Simultaneously, per-period **emotional risk exposure** $E_{\text{act}, i, t}$ aggregates four sources of relational strain: unavoidable baseline friction $\underline{e} > 0$, multiplicative conflict shocks $S_t \cdot D_t \cdot F_t$ (severity, duration, and frequency), unreciprocated unilateral over-investment drain $\omega_u \max(0, L_{i,t} - L_{-i,t})$ ($\omega_u > 0$), and interactive friction generated by overt scorekeeping $\omega_m m_t$ ($\omega_m > 0$):

$$E_{\text{act}, i, t} = \underline{e} + S_t \cdot D_t \cdot F_t + \omega_u \max(0, L_{i,t} - L_{-i,t}) + \omega_m m_t$$

Analogous to solvency ratios in financial risk management, we define the **relational health factor** as the ratio of emotional capital buffer to current emotional risk exposure:

$$HF_{i,t} \equiv \frac{C_{\text{emo}, i, t}}{E_{\text{act}, i, t}}$$

Emotional capital depreciates naturally at rate $\lambda > 0$ (corresponding to exponential decay $e^{-\lambda}$ without active maintenance) and undergoes a **nonlinear liquidation phase transition** at the threshold $HF_{i,t} = 1$:

$$C_{\text{emo}, i, t+1} = \begin{cases}
e^{-\lambda} C_{\text{emo}, i, t} + \rho_c\, \mu(m_t)\,\max(0, L_t - \underline{L}), & \text{if } HF_{i,t} \ge 1 \text{ (repairable regime)} \\[6pt]
\xi\, e^{-\lambda} C_{\text{emo}, i, t}, & \text{if } HF_{i,t} < 1 \text{ (nonlinear liquidation collapse)}
\end{cases}$$

Here $\rho_c > 0$ denotes the replenishment efficiency of positive interaction, $\underline{L} \ge 0$ is the minimum liquidity floor required to generate net positive trust accumulation, and $\xi \in (0, 1)$ captures the abrupt severance of the trust anchor once emotional exposure breaches the capital buffer ($HF_{i,t} < 1$)—formalizing the discontinuous threshold collapse (cliff-edge breakdown) widely observed in relational dissolution. Remaining trapped in the liquidation regime ($HF_{i,t} < 1$) also imposes an additional per-period emotional burnout penalty $-\Psi \max(0, 1 - HF_{i,t})$ ($\Psi > 0$).

#### (4) Forward-Looking Zero-Base Test and Sunk-Cost Behavioral Bias

Under the rational exit benchmark, an agent applies the **Zero-Base Test**: completely stripping away historical cumulative sunk costs $SC_{i,t} = \sum_{s=0}^{t-1} C_i(I_{i,s})$ and deciding whether to continue strictly on the basis of expected discounted continuation value:

$$V_{\text{cont}, i, t} = \mathbb{E}_t\left[\sum_{\tau=t}^{\infty} \delta^{\tau-t}\Big(U_{i,\tau} - \Psi \max(0, 1 - HF_{i,\tau})\Big)\right]$$

Rational exit is optimal whenever $V_{\text{cont}, i, t} < 0$ (which reduces in a simplified single-step real-option framing to the real-option exit criterion of Dixit and Pindyck (1994) $V_{\text{option}, t} = p_t V_{\text{future}} - C_{\text{holding}, t} < 0$, where $p_t$ is the probability of relational recovery and $C_{\text{holding}, t}$ is the holding cost of waiting). However, consistent with prospect theory (Kahneman and Tversky, 1979) and the psychology of sunk costs (Arkes and Blumer, 1985), when rational auditing is dormant ($\kappa_t = 0$), an agent's perceived continuation criterion is distorted by historical sunk-cost anchoring and cognitive estimation noise:

$$\widehat{V}_{\text{cont}, i, t}(\kappa_t) = V_{\text{cont}, i, t} + (1 - \kappa_t)\,\theta_{SC} \ln(1 + SC_{i,t}) + \varepsilon_{\text{est}}(\kappa_t)$$

where $\theta_{SC} > 0$ measures sunk-cost anchoring intensity and the variance of estimation error $\sigma_{\text{est}}^2(\kappa_t)$ strictly decreases in $\kappa_t$. This equation distills the core tension of the entire paper: raising $\kappa_t$ guards the downside by suppressing sunk-cost bias and estimation blind spots, yet allowing visibility $\phi_t > 0$ to push $m_t = \kappa_t \phi_t$ upward simultaneously destroys healthy trust equilibria through $\mu(m_t)$ and $\Delta H(m_t)$.

---

### 3.3 Core Propositions, Economic Intuition, and Proof Sketches

From the unified dynamic system in Section 3.2, we derive four core propositions characterizing the harmonic liquidity ceiling under unilateral over-investment (Proposition 1), nonlinear cliff liquidation and sunk-cost entrapment (Proposition 2), the quantification paradox in healthy relationships (Proposition 3), and the optimality of pre-committed state-contingent dual-mode governance (Proposition 4). Complete step-by-step formal proofs appear in the **Mathematical Appendix**; the main text presents formal statements, economic intuition, and proof sketches.

> **Proposition 1 (Harmonic Liquidity Ceiling and Asymmetric Exhaustion).** Fix the partner's effective responsiveness at $L_B > 0$ and set $L_A = \psi_A I_A$ (normalized $\psi_A = 1$). Then:
> 1. **Liquidity Upper Bound and Quadratic Decay**: Bidirectional liquidity obeys the strict ceiling $\lim_{L_A \to \infty} L(L_A, L_B) = 2 L_B$, with marginal liquidity collapsing at a quadratic rate:
>    $$\frac{\partial L}{\partial L_A} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0, \qquad \frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$
> 2. **Unique Best Response and Overload Exhaustion**: For any $L_B > 0$ and $m \in [0, 1]$, there exists a unique Nash best-response effort $I_A^*(L_B, m) > 0$ characterized by the first-order condition:
>    $$\mu(m)\, R_A'\!\left(\frac{2 I_A^* L_B}{I_A^* + L_B}\right)\frac{2 L_B^2}{(I_A^* + L_B)^2} = C_A'(I_A^*)$$
>    When agent $A$ violates incentive compatibility by unilaterally escalating effort ($I_A > I_A^*$), single-period marginal net utility turns strictly negative ($\partial U_A / \partial I_A < 0$). Moreover, for $I_A > L_B$, steady-state emotional capital is bounded above by $\overline{C}(L_B) = \frac{\rho_c \mu(m)\max(0, 2L_B - \underline{L})}{1 - e^{-\lambda}}$ whereas emotional risk exposure $E_{\text{act}, A}$ diverges linearly in $I_A$ with slope $\omega_u > 0$. Hence there exists a critical overload threshold $\bar{I}_A(L_B)$ such that for all $I_A > \bar{I}_A$, the long-run steady-state health factor falls strictly below the liquidation line: $HF_A^{\text{ss}}(I_A) < 1$.

**Economic Intuition and Proof Sketch.** Proposition 1 formalizes the structural fallacy of believing that sufficient unilateral devotion can single-handedly revive an unresponsive relationship. Strict concavity of the harmonic mean compounded with $R_A'' < 0$ and $C_A'' > 0$ ensures global strict concavity of $U_A(I_A)$ and thus a unique interior optimum $I_A^*$. When the partner stagnates at a low $L_B$, agent $A$'s extra effort runs into the hard return ceiling $2L_B$ while linearly expanding unreciprocated emotional drain $\omega_u(I_A - L_B)$ in the denominator of $HF_A$. This "bounded numerator, diverging denominator" asymmetry inevitably drives $HF_A$ below unity, turning unilateral rescue efforts into self-inflicted exhaustion.

> **Proposition 2 (Nonlinear Cliff Liquidation and the Sunk-Cost Entrapment Trap).** Suppose that at period $t = t_0$ a relationship suffers a persistent negative shock (or severe partner withdrawal) such that initial solvency holds ($C_{\text{emo}, t_0} / E_{\text{act}} > 1$) while long-run steady-state emotional capital falls short of emotional exposure: $\frac{\rho_c \mu(m)\max(0, L - \underline{L})}{(1 - e^{-\lambda})E_{\text{act}}} < 1$. Then:
> 1. **Finite-Time Breach and Phase-Transition Cliff**: There exists a unique finite breach period $t^* = t_0 + \left\lceil \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)\right\rceil < \infty$. Whereas $HF_t$ declines smoothly along an exponential path for $t < t^*$, breaching $HF_{t^*} < 1$ triggers an irreversible downward jump in next-period emotional capital, $\Delta C_{\text{jump}} = -(1 - \xi)e^{-\lambda} C_{\text{emo}, t^*} - \rho_c\mu(m)\max(0, L - \underline{L}) < 0$, producing a discontinuous threshold collapse.
> 2. **Sunk-Cost Entrapment Welfare Loss**: Relative to exiting via the Zero-Base Test at $t_{\text{ZB}} \le t^*$, an agent with sunk-cost bias ($\theta_{SC} > 0$) operating under blind trust ($\kappa = 0$) delays exit until $t_{\text{delay}} > t^*$, incurring a strictly positive discounted trap welfare loss with exit delay monotonically non-decreasing in historical sunk costs $SC_{t_0}$:
>    $$\mathcal{L}_{\text{trap}} = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big) > 0, \qquad \frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$$

**Economic Intuition and Proof Sketch.** Proposition 2 explains the pervasive real-world pattern of relationships appearing stable for long stretches before collapsing overnight. Historical emotional capital $C_{t_0}$ acts as a shock absorber that temporarily keeps $HF_t > 1$ after structural deterioration begins, fostering cognitive complacency; yet under natural decay $\lambda > 0$ and elevated exposure $E_{\text{act}}$, the linear difference trajectory inevitably crosses unity in finite time $t^*$. Worse still, deeper historical investment ($SC_{t_0}$) amplifies the behavioral distortion $\theta_{SC}\ln(1 + SC_t)$ under $\kappa = 0$, causing the agent to reject the Zero-Base Test precisely when exit is most urgent and forcing her to endure post-cliff liquidation penalties $\Psi(1 - HF_\tau)$. Together, Propositions 1 and 2 establish the substantial **diagnostic utility** of economic rationality in identifying asymmetric drain and overcoming sunk-cost procrastination.

> **Proposition 3 (The Quantification Paradox: Goodhart Signal Degradation, Motivational Crowding-Out, and Self-Fulfilling Liquidation).** Consider a relationship initially in a healthy steady state ($HF_0 \gg 1$ with strictly positive net utility at $m = 0$). As exposed quantification $m = \kappa\phi \in [0, 1]$ increases:
> 1. **Goodhart Information Degradation**: For all $m \in [0, 1]$, mutual information between observed behavior and true commitment strictly declines while excess conditional entropy strictly rises:
>    $$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} < 0, \qquad \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = \frac{\partial \Delta H(m)}{\partial m} > 0$$
> 2. **Motivational Crowding-Out and Equilibrium Welfare Collapse**: In the symmetric Nash equilibrium $(I^*(m), I^*(m))$, equilibrium effort $I^*(m)$, equilibrium liquidity $L^*(m)$, and single-period equilibrium net welfare $U^*(m)$ all strictly decrease in $m$:
>    $$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0, \qquad \frac{\mathrm{d} U^*(m)}{\mathrm{d} m} < 0$$
> 3. **Self-Fulfilling Liquidation**: The steady-state equilibrium health factor $HF^{\text{ss}}(m) = \frac{C_{\text{emo}}^{\text{ss}}(m)}{E_{\text{act}}(m)}$ strictly decreases in $m$. Whenever full exposed pricing drives steady-state solvency below unity ($HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$), there exists a unique critical exposure threshold $\bar{m} \in (0, 1)$ such that for all $m > \bar{m}$, **an initially healthy relationship is endogenously pushed into the liquidation collapse zone ($HF < 1$) solely by high-frequency explicit metering itself**.

**Economic Intuition and Proof Sketch.** Proposition 3 marks the theoretical pivot of the paper, formally refuting the feasibility of continuously "optimally pricing" interpersonal relationships. Differentiating equilibrium welfare $U^*(m)$ totally with respect to $m$ (see Appendix A.3) decomposes the welfare loss into three strictly negative effects operating in unison: first, motivational crowding-out directly discounts intrinsic relational warmth ($\mu'(m) R(I^*) < 0$); second, Goodhart signal distortion drives $\text{SNR}'(m) < 0$ and inflates suspicion costs ($-\gamma \Delta H'(m) < 0$); and third—a subtle general-equilibrium effect—because private marginal liquidity equals only $\frac{1}{2}$ at a symmetric harmonic-mean equilibrium (half the social marginal return of $1$), mutual effort retrenchment ($\mathrm{d}I^*/\mathrm{d}m < 0$) inflicts an additional **strategic-complementarity externality loss**. As shrinking emotional replenishment in the numerator collides with rising scorekeeping friction $\omega_m m$ in the denominator, $HF^{\text{ss}}(m)$ crosses unity: the harder an agent tries to verify a partner's reliability through overt surveillance, the more she induces defensive performative compliance, manufacturing the very relational collapse she sought to prevent.

> **Proposition 4 (Optimality of Pre-Committed State-Contingent Dual-Mode Governance).** Consider a stochastic regime-switching environment in which a relationship begins in a healthy state $\mathcal{S}_G$ (per-period net utility $U_G(m)$) and transitions each period with independent hazard probability $q \in (0, 1)$ to an absorbing toxic state $\mathcal{S}_B$ (where remaining incurs a per-period net loss $-D_B < 0$, inclusive of liquidation burnout). Compare the expected discounted intertemporal welfare $W$ of three governance regimes:
> - **Policy A (Pure Blind Trust, $\kappa_t \equiv 0, \phi_t = 0$)**: Incurs zero daily quantification tax ($m = 0$), but upon entering $\mathcal{S}_B$, sunk-cost anchoring delays exit for $\tau_{\text{blind}} \ge 2$ periods;
> - **Policy B (Continuous Explicit Pricing, $\kappa_t \equiv 1, \phi_t = \bar{\phi} > 0$)**: Detects $\mathcal{S}_B$ and exits rapidly after $\tau_{\text{price}} = 1$ period, but pays a continuous daily quantification tax $\Delta U_{\text{tax}}(\bar{\phi}) \equiv U_G(0) - U_G(\bar{\phi}) > 0$ in every healthy period;
> - **Policy C (Pre-Committed Dual-Mode Governance)**: Keeps rational calculation switched off ($\kappa_t = 0, \phi_t = 0$) inside the safe zone ($HF_t \ge \underline{HF} > 1$) and switches to downside risk control ($\kappa_t = 1$ with private internal auditing $\phi_t = \phi_{\text{low}} \approx 0$) exclusively when a pre-committed objective circuit breaker triggers ($HF_t < \underline{HF}$), paying a one-time switching/auditing cost $k_{\text{sw}} \ge 0$ to execute Zero-Base exit at $\tau_{\text{dual}} = 1$.
>
> Whenever two mild conditions hold—(1) **Tail-Risk Significance**: $\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B > k_{\text{sw}}$; and (2) **Daily Trust Premium**: $\Delta U_{\text{tax}}(\bar{\phi}) > \delta q k_{\text{sw}}$—pre-committed dual-mode governance strictly dominates both single-regime extremes in expected intertemporal welfare:
> $$W(\text{Dual-Mode}) > \max\big\{W(\text{Blind Trust}),\; W(\text{Continuous Pricing})\big\}$$

**Economic Intuition and Proof Sketch.** Solving the Markov Bellman value equations in Appendix A.4 establishes the exact **optimal applicability boundary** of economic rationality in interpersonal life. Pure Blind Trust (Policy A) avoids everyday alienation but remains exposed to catastrophic left-tail losses from sunk-cost entrapment; Continuous Explicit Pricing (Policy B) truncates tail risk but drains relational surplus every healthy period through an exorbitant daily quantification tax. Only State-Contingent Dual-Mode Governance (Policy C) decouples daily trust ($m = 0$) from crisis risk control ($\kappa = 1, \phi \approx 0$). Crucially, following Elster's (1979) theory of "Ulysses pre-commitment," the trigger threshold $\underline{HF}$ must be anchored ex ante during calm, healthy periods: leaving the decision to activate $\kappa_t = 1$ to ex-post discretion invites severe **dynamic inconsistency**, as accumulated sunk costs $SC_t$ bias the distressed agent toward avoiding painful truth (collapsing back into Policy A), whereas maintaining constant vigilance to prevent procrastination collapses into Policy B.

---

## 4. Numerical Simulations and Comparative Statics

To illustrate the nonlinear dynamics, threshold sensitivities, and stochastic intertemporal welfare distributions of Propositions 1–4, we conduct four numerical and Monte Carlo comparative-statics experiments based on the exact closed-form equations of Section 3. All simulations run under a dimensionless standardized parameter system ensuring complete consistency between analytical proofs and quantitative outputs.

### 4.1 Benchmark Parameter Calibration

Table 3 reports the benchmark parameter values and their corresponding theoretical modules. The return and cost scales ($r_i = 6.0,\; c_i = 0.25$) anchor the unquantified ($m = 0$) symmetric Nash equilibrium cleanly at $I^*(0) = 3.0$; the motivational crowding-out parameters ($\mu_{\min} = 0.40,\; \eta = 2.8$) and Goodhart parameters ($\alpha = 0.70,\; \beta = 3.5$) reflect the empirical stylized facts of steep initial crowding-out upon introducing explicit pricing (Gneezy and Rustichini, 2000; Bowles and Polanía-Reyes, 2012) and high-variance performative gaming under explicit proxy targets (Manheim and Garrabrant, 2018); and the decay rate $\lambda = 0.12$ paired with cliff survival ratio $\xi = 0.20$ captures the asymmetry between gradual trust building and abrupt post-breach collapse.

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

### 4.2 Simulation Experiments and Comparative Statics Analysis

#### (1) Experiment 1: Harmonic Liquidity Ceiling and Asymmetric Exhaustion (Proposition 1)

Under baseline daily friction ($S_t D_t F_t = 0.2$) and zero exposed quantification ($m = 0$), Experiment 1 examines how agent $A$'s unilateral effort escalation over $I_A \in [0, 12]$ affects bidirectional liquidity, single-period net utility, and steady-state solvency across three partner responsiveness levels ($L_B \in \{1.15,\, 3.0,\, 5.0\}$). Figure 1 displays the results.

![Figure 1. Proposition 1 Simulation: Harmonic Liquidity Ceiling and Asymmetric Exhaustion](../03_model_and_sim/figures/fig1_en.png)

Panel (a) of Figure 1 illustrates the bottleneck constraint of the harmonic mean: regardless of how aggressively agent $A$ escalates effort, bidirectional liquidity $L(I_A, L_B)$ remains strictly capped by the horizontal asymptote $2 L_B$. Under a balanced benchmark partner ($L_B = 3.0$), the liquidity ceiling is $2 L_B = 6.0$, agent $A$'s unique Nash best response is $I_A^* = 3.0$ yielding maximum net utility $U_A^* = 7.1928$, and steady-state solvency remains remote from breakdown (crossing $HF = 1$ only at an extreme $I_A = 53.2713$). By contrast, when the partner drops into low responsiveness or free-riding ($L_B = 1.15$), the theoretical liquidity ceiling collapses to $2 L_B = 2.3$. As Panel (b) shows, agent $A$'s optimal response contracts to $I_A^* = 2.2209$ (with maximum net utility falling to $U_A^* = 4.9179$), and peak steady-state health factor reaches only $HF_{\text{peak}} = 1.5856$. If agent $A$ violates incentive compatibility by unilaterally escalating effort beyond $I_A = 2.2209$ to salvage the relationship, net utility drops sharply into negative territory while unreciprocated exposure grows linearly with $(I_A - L_B)$, breaching the liquidation threshold $HF_A = 1$ at the critical overload point $\bar{I}_A = 9.4455$. In low-reciprocity relationships, unilateral over-investment beyond the optimum not only yields negative marginal utility but endogenously precipitates relational insolvency.

#### (2) Experiment 2: Nonlinear Liquidation Cliff and the Sunk-Cost Trap (Proposition 2)

To examine post-shock nonlinear phase transitions and quantify the value of Zero-Base exit, Experiment 2 simulates three contrasting trajectories over a 26-period horizon ($t = 0, \dots, 25$). During the initial healthy phase ($t < 6$), abundant emotional capital sustains a high health factor of $HF = 13.5303$ (yielding cumulative discounted welfare of $105.9466$ over the full horizon in the absence of shocks). At period $t = 6$, an exogenous structural deterioration strikes: partner responsiveness plunges to $L_B = 0.5$, the anxious agent over-invests at $I_A = 6.0$, and conflict friction spikes to $S_t D_t F_t = 2.8$, immediately turning single-period net utility negative ($U_{A,t} = -0.5764$). Figure 2 presents the dynamic paths.

![Figure 2. Proposition 2 Simulation: Nonlinear Liquidation Cliff and Sunk-Cost Entrapment](../03_model_and_sim/figures/fig2_en.png)

Panel (a) of Figure 2 highlights the strongly nonlinear nature of relational breakdown. Although single-period net utility turns negative immediately at $t = 6$, previously accumulated emotional capital buffers the shock so that solvency remains temporarily above unity at $HF_6 = 1.8858$. Under natural decay ($\lambda = 0.12$) and persistent high exposure, however, the health factor slides smoothly downward: the Zero-Base exit policy triggers its pre-committed warning line ($HF < 1.25$) at $t = 10$ ($HF_{10} = 1.1669$) and exits cleanly, preserving cumulative discounted welfare of $36.1913$. Conversely, the sunk-cost trapped agent ($\theta_{SC} = 1.5$) continues staying until breaching liquidation at $t = 12$ ($HF_{12} = 0.9179 < 1$). Once the threshold is crossed, the trust-anchor collapse ($\xi = 0.20$) causes next-period solvency to plummet from $0.9179$ to $HF_{13} = 0.1628$—a single-period drop exceeding $82\%$—locking the relationship into irreversible collapse. Panel (b) quantifies the entrapment cost: cumulative discounted welfare along the sunk-cost path erodes down to $3.0301$, incurring an avoidable net welfare loss of $\Delta W = \mathcal{L}_{\text{trap}} = 33.1612$—erasing $91.63\%$ of the welfare that timely Zero-Base exit would have preserved.

#### (3) Experiment 3: The Quantification Paradox—Dual-Channel Degradation and Self-Fulfilling Liquidation (Proposition 3)

Experiment 3 sweeps exposed quantification $m = \kappa \phi$ continuously across $[0, 1]$ to dissect how the preference channel (motivational crowding-out) and the information channel (Goodhart signal degradation) jointly dismantle a healthy relational equilibrium. Figure 3 displays the results.

![Figure 3. Proposition 3 Simulation: The Quantification Paradox and Self-Fulfilling Liquidation](../03_model_and_sim/figures/fig3_en.png)

Panel (a) of Figure 3 illustrates the simultaneous breakdown across both reflexive channels. As $m$ rises from $0$ to $1$, the intrinsic warmth multiplier $\mu(m)$ drops convexly from $1.0000$ to $0.4365$ (a $56.35\%$ reduction), with the steepest slope occurring in the initial metering band $m \in [0, 0.3]$, confirming that the mere introduction of overt scorekeeping immediately damages the communal trust frame. Simultaneously, under adversarial Goodhart gaming, mutual information $I(\theta_{-i}; Y_{-i}(m))$ collapses from $0.8907$ to $0.0120$ (a $98.65\%$ loss of informative signal payload), driving excess conditional entropy $\Delta H(m)$ from $0$ up to $0.8787$. High-frequency explicit auditing thus fails to reveal true sincerity, replacing authentic signals with nearly pure performative noise.

Panel (b) traces how strategic-complementarity retrenchment amplifies these welfare losses. Symmetric Nash equilibrium effort $I^*(m)$ contracts from $3.0000$ to $1.8426$ (a $38.58\%$ decline), while single-period equilibrium net welfare $U^*(m)$ drops from $7.1928$ to $0.9057$ (an $87.41\%$ loss). Under moderate routine life friction ($S_t D_t F_t = 1.6$), an unmetered relationship enjoys robust steady-state solvency at $HF^{\text{ss}}(0) = 5.6376$; yet raising $m$ drives solvency monotonically downward until it breaches $HF = 1$ at the critical exposure threshold $\bar{m} = 0.5915$ (falling to $HF^{\text{ss}}(1) = 0.5548$ at $m = 1$). Beyond $\bar{m} = 0.5915$, an initially healthy relationship needs no external betrayal or exogenous shock to fail—explicit scorekeeping alone triggers **self-fulfilling liquidation**.

#### (4) Experiment 4: Monte Carlo Comparison of Relational Governance Regimes (Proposition 4)

To evaluate Proposition 4 in a fully stochastic environment, Experiment 4 simulates $N = 2500$ independent random trajectories over $T = 60$ periods across exogenous deterioration probabilities $q \in [0.005, 0.15]$, comparing Policy A (Pure Blind Trust, $\kappa_t \equiv 0$), Policy B (Continuous Explicit Pricing, $\kappa_t \equiv 1,\; \bar{\phi} = 0.65$), and Policy C (Pre-Committed State-Contingent Dual-Mode Governance). Figure 4 presents the comparative outcomes.

![Figure 4. Proposition 4 Simulation: Intertemporal Welfare and Tail-Risk Comparison](../03_model_and_sim/figures/fig4_en.png)

At the single-period level, although Policy B prevents sunk-cost delay, maintaining continuous visibility $\bar{\phi} = 0.65$ depresses healthy-period utility from $U_G(0) = 7.1928$ to $U_G(0.65) = 1.4792$—imposing a per-period "daily quantification tax" of $5.7136$ that dissipates $79.43\%$ of healthy relational surplus. Consequently, Panel (a) of Figure 4 demonstrates that Policy C strictly dominates both single-regime extremes across the entire hazard domain $q \in [0.005, 0.15]$. Meanwhile, Policies A and B exhibit a classic crossover trade-off: Policy A outperforms Policy B in low-hazard environments by avoiding the daily quantification tax, but as deterioration risk $q$ climbs, Policy A's sunk-cost delay losses overwhelm its everyday advantage.

Panel (b) details the expected mean and 10th-percentile left-tail risk ($P_{10}$) at the benchmark hazard rate $q = 0.05$:
- **Policy A (Pure Blind Trust)**: Achieves mean welfare of $38.99$ but suffers extreme volatility (SD $= 61.33$) and catastrophic left-tail exposure ($P_{10} = -43.30$), reflecting unprotected emotional ruin upon structural deterioration;
- **Policy B (Continuous Explicit Pricing)**: Contains extreme tail losses at $P_{10} = -4.77$ (SD $= 10.06$), but heavy everyday quantification taxes and endogenous alienation hazard reduce mean welfare to just $8.78$;
- **Policy C (Pre-Committed Dual-Mode Governance)**: Combines high expected returns with robust downside truncation, achieving mean discounted welfare of $66.14$ (SD $= 45.14$) and standing as the **only** regime with a strictly positive 10th-percentile tail outcome ($P_{10} = 5.29$). Relative to Pure Blind Trust and Continuous Explicit Pricing, Dual-Mode Governance delivers expected intertemporal welfare gains of $+69.64\%$ and $+653.74\%$, respectively.

Across static equilibria, nonlinear dynamics, and stochastic welfare distributions, the four numerical experiments converge on a single structural conclusion: economic rationality neither belongs outside interpersonal life altogether nor functions as an all-weather pricing engine for everyday intimacy. Its unique welfare-dominant role is that of an **ex-ante pre-committed, default-off, crisis-triggered circuit breaker**.

---

## 5. Normative Framework: State-Contingent Dual-Mode Governance

The analytical proofs in Section 3 and the numerical simulations in Section 4 converge on a central insight: embedding economic and financial-engineering metrics directly into routine interpersonal interaction is never a costless, neutral measurement act. Rather, it operates as a reflexive intervention that raises signal conditional entropy $\Delta H(m_t)$ and erodes the intrinsic motivation multiplier $\mu(m_t)$ (Proposition 3). Conversely, abandoning rational risk boundaries altogether exposes individuals to the harmonic-mean ceiling and sunk-cost entrapment under asymmetric withdrawal or persistent shocks, culminating in irreversible emotional liquidation (Propositions 1 and 2). Building on the intertemporal optimality of state-contingent dual-mode governance established in Proposition 4, this section translates our formal results into an actionable normative framework—delineating the legitimate domain of instrumental rationality, articulating four operational governance principles, and addressing key methodological and ethical objections.

### 5.1 The Legitimate Domain of Economic Rationality: From Optimal Pricing to Downside Protection

Normative debates over extending rational-choice theory to non-market domains have long divided along a sharp fault line. Neoclassical expansionists bring marriage, household production, and social exchange squarely under utility maximization and equilibrium analysis (Becker, 1976, 1981; Lazear, 2000). While incisive in diagnosing resource scarcity and incentive misalignment, this tradition implicitly treats evaluation itself as a frictionless, non-reactive observer. Moral philosophers and economic sociologists push back on constitutive grounds: under Anderson's (1993) expressive theory of value, love and loyalty depend on non-instrumental modes of regard that scalar pricing cannot represent, while Sandel's (2012) corruption objection argues that pricing non-market goods actively alters and degrades their meaning. From a cognitive perspective, Fiske (1991) distinguishes *Communal Sharing* (CS) from *Market Pricing* (MP) as structurally incompatible relational grammars; importing MP scorekeeping into CS commitments not only reduces efficiency but provokes taboo trade-off outrage and rapid relational unraveling (Fiske and Tetlock, 1997; Tetlock, 2003).

Yet banishing economic reasoning altogether leaves an equally acute normative blind spot. When a relationship deteriorates into chronic unilateral extraction, free-riding, or emotional depletion, unbounded communal sharing can trap the more committed partner in moral coercion and drive them into emotional insolvency ($HF_t < 1$). Rejecting this "hostile worlds" dichotomy, Zelizer (2005) shows that intimate ties and economic boundaries routinely coexist through deliberate *relational work*—the ongoing social practice of drawing appropriate symbolic lines around calculation and exchange.

We therefore advocate a structural reorientation of economic rationality in personal life: **its legitimate role is not continuous marginal pricing or tactical leverage in healthy ties, but downside protection and self-preservation under the binding daily time constraint ($T = 24$).** Within healthy interaction, explicit calculation steps aside to preserve the non-market norms articulated by Anderson (1993), Sandel (2012), and Fiske (1991). On the downside margin, however, actors rely on Elster's (1979) Ulysses pre-commitment logic, installing objective guardrails while clear-headed to forestall asymmetric exhaustion—reconciling formal decision theory with relational ethics.

### 5.2 Four Normative Principles of Dual-Mode Governance

To operationalize Policy C from Proposition 4, we partition relational governance into two discrete regimes—**Routine Trust Mode (Mode I: $\kappa_t = 0, \phi_t = 0$)** and **Downside Risk-Control Mode (Mode II: $\kappa_t = 1, \phi_t \approx 0$)**—governed by four normative principles.

#### Principle 1: Default-Off Rationality
Whenever a relationship operates safely above its warning threshold ($HF_t \ge \underline{HF} > 1$) without baseline violations, actors should leave explicit accounting switched off ($\kappa_t = 0$), preserving *deliberate relational slack* and *unmetered reciprocity*. Proposition 3 demonstrates that the crowding-out multiplier $\mu(m_t)$ is strictly convex ($\mu''(m) > 0$): trust erodes most steeply at the initial margin from zero accounting ($m_t = 0$) into even mild explicit scorekeeping ($m_t > 0$), mirroring the discontinuous shift from social to market norms documented by Gneezy and Rustichini (2000) and Heyman and Ariely (2004). Seen through costly signaling (Spence, 1973) and prosocial image models (Bénabou and Tirole, 2006), **voluntarily foregoing real-time scorekeeping—and absorbing modest short-run exposure to opportunism—serves as a credible costly signal** of high intrinsic commitment $\theta_i$. That signal dampens suspicion costs $\gamma_i \Delta H$ and sustains a high-reciprocity equilibrium.

#### Principle 2: Ex-Ante Circuit Breakers
Suspending routine scorekeeping does not imply unguarded passivity; rather, regime switching must rest on **ex-ante pre-committed circuit breakers** (Elster, 1979) instead of ad hoc judgment under emotional stress. As Proposition 4's dynamic-inconsistency analysis demonstrates, once a relationship slides into state $\mathcal{S}_B$ without a pre-set trigger $\underline{HF}$, accumulated sunk costs $SC_t$ inflate subjective continuation values through $\theta_{SC}\ln(1 + SC_t)$. Anchored by past investment, agents gamble for resurrection in the loss domain (Kahneman and Tversky, 1979; Arkes and Blumer, 1985) until $HF_t < 1$ precipitates a discontinuous threshold collapse. Ex-ante circuit breakers anchor Mode II activation to low-frequency, verifiable triggers agreed upon in calm states—non-negotiable behavioral red lines (deliberate deception, dignity violations, substantive betrayal), multi-period unilateral liquidity collapse ($L_{A,t} \gg L_{B,t}$), or persistent psychological depletion ($HF_t < \underline{HF}$)—disciplining both daily over-monitoring and crisis procrastination.

#### Principle 3: Asymmetric Visibility ($\phi$-Control)
Factoring exposed quantification into accounting intensity and observability ($m_t = \kappa_t \phi_t$) reveals a sharp operational boundary: **running a rational downside audit ($\kappa_t = 1$) does not require putting a scoreboard in front of one's partner ($\phi_t \to 1$).** This principle separates two fundamentally distinct practices:
1. **Private Downside Auditing ($\kappa_t = 1, \phi_t \approx 0$):** Once a circuit breaker trips, the actor privately assesses emotional exposure $E_{\text{act},t}$, emotional capital $C_{\text{emo},t}$, and forward-looking continuation value $V_{\text{cont},t}$ to debias personal judgment and guide exit or boundary decisions. Keeping $m_t \approx 0$ captures the full diagnostic gain without triggering signal jamming or a crowding-out tax.
2. **Overt Coercive Scorekeeping ($\kappa_t = 1, \phi_t \to 1$):** Externalizing private audits into grievance tallies, ledger confrontations, or punitive scorecards drives $m_t \to 1$. By Proposition 3, overt scoring backfires immediately—inducing low-cost performative gaming $g_{-i,t}$, eroding goodwill, and transforming a defensive safeguard into an instrument of interpersonal control. Outside formal commercial agreements, relational auditing requires private clarity paired with strict overt restraint ($\phi$-control).

#### Principle 4: Dignified Exit under Voice and the Zero-Base Test
Entering Mode II does not prescribe abrupt, mechanical abandonment. Integrating Hirschman's (1970) *Exit, Voice, and Loyalty* framework, exit should be preceded by a clearly bounded **Voice Window**: the actor communicates core boundaries and unmet needs candidly—without scorekeeping or coercive tallies—and evaluates whether the partner responds with costly, verifiable behavioral adjustment rather than costless promises (cheap talk; Crawford and Sobel, 1982). If bidirectional liquidity $L_t$ fails to recover by the end of the Voice window and the sunk-cost-free continuation value remains negative ($V_{\text{cont},t} < 0$, or in simplified real-options form $V_{\text{option},t} = p_t V_{\text{future}} - C_{\text{holding},t} < 0$; Dixit and Pindyck, 1994), the actor should execute a decisive, dignified exit. Under absolute time scarcity ($T = 24$), exiting a persistently value-destroying relationship is ethically legitimate: it preserves personal solvency while sparing both parties the corrosive hostility of deep insolvency ($HF_t \ll 1$).

### 5.3 Methodological Boundaries and Responses to Four Potential Objections

Any formal framework delineating relational governance boundaries must confront four central methodological and normative critiques:

**Objection 1: Subjective Coding Bias on Inputs.** Critics may argue that emotional capital $C_{\text{emo},t}$, exposure $E_{\text{act},t}$, and responsiveness $L_{i,t}$ lack objective market prices and rely on subjective encoding; hypersensitive individuals might therefore suffer frequent false-positive triggers into Mode II.  
*Response:* This limitation underscores rather than weakens the advantage of dual-mode governance over continuous pricing. Our framework does not require cardinal precision in scoring affection; operationally, $HF_t$ and $\underline{HF}$ function as **coarse, ordinal risk bands** (safe, alert, breach), which are far more noise-tolerant than continuous marginal-equality conditions. Anchoring triggers to low-frequency objective behavioral facts and confirming them through a bounded Hirschman Voice window keeps expected false-alarm costs within the minor switching-cost term $k_{\text{sw}}$ of Proposition 4.

**Objection 2: Non-Stationarity and Exogenous "Black Swan" Shocks.** When a partner or close friend suffers severe illness, job loss, or bereavement, their short-run responsiveness $L_{-i,t}$ inevitably drops. Does harmonic-mean complementarity imply abandoning loved ones at their most vulnerable moment?  
*Response:* In our model, $L_{-i,t} = \psi_{-i} I_{-i,t}$ reflects both intrinsic commitment $\theta_{-i}$ and exogenous constraints. Observable exogenous hardship does not signal deterioration in $\theta_{-i}$ and should not be coded as exploitative unilateral exposure $\omega_u \max(0, L_{i,t} - L_{-i,t})$. On the contrary, the substantial emotional capital stock $C_{\text{emo},t}$ accumulated during Mode I exists precisely as a **counter-cyclical buffer** to absorb rare exogenous shocks. Mode II circuit breakers target structural incentive betrayal and persistent unilateral extraction (transition into absorbing state $\mathcal{S}_B$), not temporary exogenous adversity.

**Objection 3: Heterogeneous Objective Functions Across Partners.** Real-world partners often differ markedly in time opportunity costs $c_i$, suspicion sensitivity $\gamma_i$, decay rates $\lambda_i$, and tolerance for explicit accounting; what one partner views as routine boundary-setting may be perceived by the other as high-exposure scorekeeping ($\phi_t$ spiking).  
*Response:* Preference heterogeneity reinforces the value of **healthy-state meta-communication** (Zelizer, 2005). Partners should align during Mode I on mutual red lines and acceptable conflict norms, while adopting a conservative visibility ceiling anchored to the more quantification-sensitive partner. Section 6 explores how governance parameters vary systematically across relational contexts.

**Objection 4: Weaponization of Rationality for Emotional Control.** Clinical concepts such as "health factor" and "zero-base exit" could be co-opted by manipulative or controlling actors to evade legitimate relational obligations, coerce compliance (deliberately pushing $\phi_t \to 1$), or rationalize emotional detachment.  
*Response:* This hazard demonstrates precisely why the formal model must be coupled with the four normative principles as binding ethical constraints. Principle 3 ($\phi \approx 0$) explicitly prohibits wielding exit evaluation as an overt bargaining threat; any actor who weaponizes $\phi_t \to 1$ violates our normative premise and, by Proposition 3, self-inflicts equilibrium welfare collapse. Likewise, the Voice window and mutual dignity requirements foreclose opportunistic abandonment disguised as rationality.

---

## 6. Structured Applications Across Relational Contexts

Although state-contingent dual-mode governance provides a general analytical architecture, its optimal calibration—specifically the permissible visibility ceiling $\phi_{\max}$, warning threshold $\underline{HF}$, natural decay rate $\lambda$, and primary Goodhart failure mode—varies systematically with **formal contractibility, exit costs, and emotional exposure**. Below we apply the framework to three canonical contexts spanning the Market Pricing (MP) to Communal Sharing (CS) spectrum.

### 6.1 Co-Founders and Deep Workplace Partnerships

**Context Profile: High Contractibility, High Exit Costs, and Deep Trust Interdependence.**  
Early-stage startup co-founders and closely knit professional partners operate under strong task complementarity (harmonic mean $L_t$) alongside pervasive contractual incompleteness (Baker, Gibbons, and Murphy, 2002). Equity splits, vesting schedules, and buyout clauses inhabit the formal MP layer, yet daily execution under acute operational uncertainty relies heavily on a *self-enforcing relational contract* sustained by the *shadow of the future*.

**Symmetric Failures of Extreme Strategies.** Co-founder breakdowns routinely mirror the two extreme failures in Proposition 4. Under **Policy A (uncontracted blind trust)**, founders avoid vesting or exit agreements early on for fear of signaling distrust. When one co-founder later shirks ($L_{B,t} \downarrow$), the committed founder hits the Proposition 1 harmonic ceiling while locked in by massive equity and reputational sunk costs $SC_t$, ending in destructive litigation once $HF_t < 1$ (Proposition 2). Under **Policy B (continuous micro-monitoring)**, partners audit contributions daily via logged hours or visible intermediate KPIs ($\kappa_t = 1, \phi_t \to 1$). Consistent with Holmstrom and Milgrom's (1991) multitask distortion and Proposition 3, overt scoring diverts effort away from hard-to-measure strategic stewardship toward easily verifiable performative reporting ($g_{-i,t}$ rises, $\Delta H$ widens) while crowding out shared entrepreneurial mission ($\mu(m_t)$ collapses).

**Dual-Mode Mapping: Hard Ex-Ante Charters Enabling Soft Daily Trust.** Mature startup governance exemplifies Proposition 4: during the calm founding window, partners negotiate transparent ex-ante agreements (initial $\phi \approx 0.6\text{--}0.8$) covering four-year equity vesting, a one-year cliff, milestone reviews, and pre-specified buyout formulas—serving as an **objective Mode II circuit breaker**. Once downside exit rules are locked in, daily operations shift smoothly into **Mode I** (low-frequency periodic review, $\phi \le 0.25$), tolerating short-term workload asymmetries. Clear ex-ante contracts do not erode everyday trust; by removing tail-liquidation anxiety, they create safe institutional space for uncalculated daily cooperation.

### 6.2 Long-Term Intimate Relationships

**Context Profile: Low Formal Contractibility, Extreme Emotional Exposure, and High Sunk-Cost Lock-In.**  
Romantic partnerships and marriages sit at the deepest core of Fiske's (1991) Communal Sharing (CS) domain, embodying highly incommensurable affective goods (Anderson, 1993; Sandel, 2012) alongside substantial exit costs and accumulated sunk costs $SC_t$ across shared years, attachment, and household assets.

**Pathology I: Routine Effort Scorekeeping and the Quantification Paradox (Proposition 3).** Contemporary relational distress frequently begins when one partner converts observable proxies—message reply latency, holiday spending, chore counts, or verbal affirmations—into an explicit daily scorecard (high $\kappa_t$, high $\phi_t$). Both channels of Proposition 3 fire simultaneously. Through the **information channel**, adversarial Goodhart incentives (Strathern, 1997; Manheim and Garrabrant, 2018) induce performative gaming $g_{-i,t}$—mechanical check-ins and formulaic gifts—jamming the signal of genuine care $\theta_{-i}$ and driving up $\Delta H(m_t)$. As noise rises, the monitor escalates scrutiny, locking the dyad into a "measure-more, trust-less" spiral. Through the **preference channel**, recasting spontaneous care as scorecard compliance imposes a steep crowding-out tax (Frey and Jegen, 2001; Bénabou and Tirole, 2006), while overt accounting friction $\omega_m m_t$ inflates $E_{\text{act},t}$—pushing even an initially healthy couple past $HF_t < 1$ into **self-fulfilling liquidation**.

**Pathology II: Prolonged Unilateral Depletion (Propositions 1 and 2).** The mirror failure reflects Policy A: facing sustained emotional withdrawal, stonewalling, or repeated betrayal (persistently low $L_{B,t}$ and elevated $S_t D_t F_t$), the committed partner often escalates unilateral sacrifice hoping to revive reciprocity. Yet Proposition 1 proves that liquidity can never exceed $2 L_B$, converting excess effort directly into unilateral exposure $\omega_u(L_{A,t} - L_{B,t})$. Meanwhile, vast historical $SC_t$ amplifies sunk-cost anchoring (Arkes and Blumer, 1985) and inflates subjective optimism about turnaround probability $p_t$, delaying exit until psychological breakdown.

**Dual-Mode Calibration.** Long-term intimacy demands the strictest "low-visibility, high-buffer" configuration: daily interaction must enforce Default-Off Rationality with minimal overt exposure ($\phi_{\max} \approx 0\text{--}0.1$), strictly banning public ledger confrontations, while maintaining clear private ex-ante circuit breakers (e.g., abuse, substantive infidelity, chronic unilateral depletion) and a generous safety buffer ($\underline{HF} \approx 1.3\text{--}1.5$). Once a private audit ($\kappa_t = 1, \phi_t \approx 0$) confirms a breach, the actor initiates a candid, non-accounting Voice window; if costly repair fails and zero-base value is negative, dignified exit prevents catastrophic insolvency.

### 6.3 Long-Term Friendships and Evolving Social Networks

**Context Profile: Low Exit Costs, Steep Time Opportunity Costs, and High Natural Decay $\lambda$.**  
Adult friendships and broader social circles face three structural constraints: the fixed $T = 24$ daily budget is tightly squeezed by career and family demands, making marginal opportunity cost $C_i'(I_{i,t})$ steep; the absence of daily cohabitation or formal project ties yields a markedly higher natural decay rate $\lambda$ (causing $C_{\text{emo},t}$ to depreciate along $e^{-\lambda t}$ whenever $L_t < \underline{L}$); yet relational downgrading or exit incurs very low friction.

**Core Diagnostic Distinction: Naturally Decaying Weak Ties vs. Unilateral Extraction.** Under $T = 24$ scarcity, social exhaustion frequently stems from conflating two fundamentally distinct low-activity ties:
1. **High-Decay, Low-Exposure Natural Drift:** Former close friends separated by geography or life stage interact infrequently, allowing $C_{\text{emo},t}$ to decay naturally with $\lambda$, while emotional exposure stays near baseline $\underline{e}$. Confronting such ties with overt scorekeeping (raising $m_t$ over slow holiday replies) needlessly destroys accumulated goodwill; optimal governance respects natural network embeddedness (Granovetter, 1985), allowing low-maintenance, benign weak ties to settle peacefully.
2. **High-Exposure, Short-Side Locked Extraction:** Nominally friendly ties who appear only to solicit favors or unload emotional distress exhibit $L_{B,t} \to 0$ alongside surging boundary-violation shocks $S_t D_t F_t$. Remaining bound by historical sunk costs ("years of acquaintance") yields strictly negative marginal utility (Proposition 1) while crowding out scarce time needed for high-reciprocity core ties.

**Dual-Mode Calibration.** Because exit costs are minimal, friendship governance centers on **low-friction quiet rebalancing**. In Mode I, actors remain relaxed about intermittent contact; during private auditing ($\phi \approx 0$), a tighter warning threshold ($\underline{HF} \approx 1.1\text{--}1.2$) suffices. Upon identifying persistent unilateral extraction, actors need not stage high-friction public confrontations (avoiding unnecessary $\phi_t$ spikes); quietly tapering effort $I_{i,t}$ and setting polite boundaries smoothly reallocates scarce time toward mutually nourishing relationships.

### 6.4 Cross-Context Comparative Governance Matrix

Table 4 synthesizes the structural contrasts in optimal governance calibration across the three relational contexts.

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

A striking cross-context regularity emerges from Table 4: **the deeper a relationship's affective purity, the higher its sunk costs $SC_t$, and the greater its sensitivity to Communal Sharing norms, the lower the permissible daily visibility ceiling $\phi_{\max}$ should be—yet the higher the private pre-committed safety buffer $\underline{HF}$ must be set.** This seemingly paradoxical "low-visibility, high-buffer" architecture underpins durable trust across high-stakes human relationships.

---

## 7. Conclusion and Testable Experimental Predictions

### 7.1 Summary of Core Findings

Returning to our opening question—**can interpersonal relationships be optimally priced?**—our literature synthesis, unified dynamic modeling, numerical simulations, normative framework, and cross-context applications yield a precise, dialectical answer: **interpersonal relationships can neither be continuously "optimally priced" in routine interaction nor safely governed without rational downside boundaries. Economic rationality is not a universally valid optimizer for human intimacy, but a state-contingent guardrail bounded by strict endogenous reflexivity.** Four core findings summarize this argument:

First, **fragmented economic metaphors of relationships converge into a unified dyadic risk system.** Integrating fixed time budgets ($T = 24$), convex effort costs, harmonic-mean bidirectional liquidity $L_t$, natural decay $\lambda$, emotional risk exposure $E_{\text{act},t}$, and the health factor $HF_t$ formalizes both the harmonic ceiling of unilateral escalation ($2L_B$, Proposition 1) and sunk-cost-induced nonlinear liquidation cliffs at $HF_t < 1$ (Proposition 2), validating the diagnostic power of economic risk tools.

Second, **endogenizing exposed quantification ($m_t = \kappa_t \phi_t$) formalizes the Quantification Paradox.** Departing from neoclassical models that treat evaluation as frictionless, we show that exposing rational scorekeeping in healthy ties simultaneously triggers **Goodhart signal degradation** (rising excess conditional entropy $\Delta H(m_t)$) and **motivational crowding-out** (declining $\mu(m_t)$), amplified by strategic complementarity—potentially precipitating self-fulfilling liquidation whenever $m_t > \bar{m}$ (Proposition 3).

Third, **pre-committed state-contingent dual-mode governance achieves strict welfare dominance.** Whenever daily trust premia and tail liquidation losses are both salient, switching off calculation in the safe zone (Mode I: $\kappa_t = 0, \phi_t = 0$) while triggering private auditing and zero-base exit upon objective threshold breaches (Mode II: $\kappa_t = 1, \phi_t \approx 0$) strictly dominates both blind trust and continuous pricing (Proposition 4); moreover, ex-ante pre-commitment (Elster, 1979) is essential to overcome crisis-time dynamic inconsistency.

Fourth, **operationalizing rational boundaries requires normative discipline and context-specific calibration.** Instrumental rationality must pivot from daily optimization to downside protection via four principles—Default-Off Rationality, Ex-Ante Circuit Breakers, Asymmetric Visibility ($\phi$-Control), and Dignified Exit—calibrated to the heterogeneous contractibility and emotional exposure profiles of workplace partnerships, intimate relationships, and friendships.

### 7.2 Empirically Testable Hypotheses and Experimental Designs

As a theoretical and normative study, our benchmark model abstracts from multi-party network reputation spillovers and fully endogenous Bayesian learning over asymmetric partner types—promising directions for future formal extensions. Crucially, the causal mechanisms isolated by Propositions 2–4 yield three crisp, empirically testable hypotheses amenable to behavioral laboratory experiments, longitudinal field interventions, and psychometric validation:

**Hypothesis 1 (H1 — Dual-Channel Reflexivity and $\phi$-Separation in Laboratory Trust Games).** *Introducing an overt real-time performance dashboard ($\kappa_t = 1, \phi_t = 1$) into a repeated dyadic cooperation game increases observable proxy scores while strictly reducing genuine cooperative surplus (Goodhart signal degradation), raises subjects' belief-prediction errors regarding partner altruism (higher $\Delta H$), and leaves a persistent post-removal drop in cooperation (motivational crowding-out); by contrast, a private one-sided risk dashboard ($\kappa_t = 1, \phi_t = 0$) preserves cooperative surplus against reciprocal partners while significantly reducing retention losses against low-commitment partners.*  
*Experimental Design:* Building on Fehr and Falk (2002), Heyman and Ariely (2004), and Gneezy and Rustichini (2000), randomly assign dyads in a multi-period repeated cooperation-and-signaling game across three treatments: (1) **Control ($m_t = 0$)** with natural interaction feedback only; (2) **Private Audit ($\kappa_t = 1, \phi_t = 0$)** providing one player private summary diagnostics on partner effort ratios and downside alerts unseen by the partner; and (3) **Overt Scoreboard ($\kappa_t = 1, \phi_t = 1$)** displaying a mutually visible dashboard of easily measurable proxy metrics (e.g., response speed, nominal parity score) that subjects can inflate at low cost without raising true cooperative transfers, followed by an unexpected dashboard-removal phase to isolate hysteretic crowding-out.

**Hypothesis 2 (H2 — Welfare Gains of Ex-Ante Pre-Commitment Circuit Breakers in Field RCTs).** *Dyads receiving structured ex-ante dual-mode pre-commitment training during stable relationship phases exhibit both higher routine perceived trust and significantly shorter exit delays (and lower psychological exhaustion) following substantive partner defection or structural mismatch than control dyads.*  
*Experimental Design:* Conduct a 12-to-24-month longitudinal randomized controlled trial (RCT) among startup incubator co-founder cohorts, academic research collaborations, or relationship-counseling cohorts. Treatment participants complete a structured **Dual-Mode Pre-Commitment Workshop** establishing explicit non-accounting norms for routine interaction alongside private or written objective circuit-breaker thresholds and a bounded Hirschman Voice protocol; control participants receive standard communication-skills training. Longitudinal tracking directly tests the intertemporal welfare dominance of Policy C (Propositions 2 and 4).

**Hypothesis 3 (H3 — Empirical Thresholds and Psychometric Scale Validation).** *Cross-context survey and panel data will reveal a strictly negative empirical correlation between relational Communal Sharing intensity and the critical exposed-quantification threshold $\bar{m}$ at which trust destabilizes, alongside discontinuous welfare drops when perceived relational health factors breach baseline solvency ($HF_t < 1$).*  
*Experimental Design:* Partner with social psychologists and organizational scholars to develop and validate multi-item psychometric scales measuring exposed quantification ($\phi$), perceived performative compliance (Goodhart distortion), emotional capital buffers ($C_{\text{emo}}$), and sunk-cost anchoring propensity ($\theta_{SC}$), mapping empirical phase-transition distributions across cultures and relationship types. Ultimately, the true maturity of economic rationality lies not in forcing every human bond onto a pricing ledger, but in deploying rigorous analysis to establish precisely **where the measuring rod must be laid aside, and where the boundary line must hold.**

---

## References



Anderson, E. (1993). *Value in Ethics and Economics*. Cambridge, MA: Harvard University Press.

Arkes, H. R., & Blumer, C. (1985). The Psychology of Sunk Cost. *Organizational Behavior and Human Decision Processes*, *35*(1), 124–140.

Baker, G., Gibbons, R., & Murphy, K. J. (2002). Relational Contracts and the Theory of the Firm. *The Quarterly Journal of Economics*, *117*(1), 39–84.

Becker, G. S. (1976). *The Economic Approach to Human Behavior*. Chicago: University of Chicago Press.

Becker, G. S. (1981). *A Treatise on the Family*. Cambridge, MA: Harvard University Press.

Bénabou, R., & Tirole, J. (2006). Incentives and Prosocial Behavior. *American Economic Review*, *96*(5), 1652–1678.

Bowles, S. (2016). *The Moral Economy: Why Good Incentives Are No Substitute for Good Citizens*. New Haven, CT: Yale University Press.

Bowles, S., & Polanía-Reyes, S. (2012). Economic Incentives and Social Preferences: Substitutes or Complements? *Journal of Economic Literature*, *50*(2), 368–425.

Campbell, D. T. (1979). Assessing the Impact of Planned Social Change. *Evaluation and Program Planning*, *2*(1), 67–90.

Crawford, V. P., & Sobel, J. (1982). Strategic Information Transmission. *Econometrica*, *50*(6), 1431–1451.

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton, NJ: Princeton University Press.

Elster, J. (1979). *Ulysses and the Sirens: Studies in Rationality and Irrationality*. Cambridge: Cambridge University Press.

Fehr, E., & Falk, A. (2002). Psychological Foundations of Incentives. *European Economic Review*, *46*(4–5), 687–724.

Fine, B., & Milonakis, D. (2009). *From Economics Imperialism to Freakonomics: The Shifting Boundaries between Economics and Other Social Sciences*. London: Routledge.

Fiske, A. P. (1991). *Structures of Social Life: The Four Elementary Forms of Human Relations*. New York: Free Press.

Fiske, A. P., & Tetlock, P. E. (1997). Taboo Trade-Offs: Reactions to Transactions That Transgress the Spheres of Justice. *Political Psychology*, *18*(2), 255–297.

Frey, B. S., & Jegen, R. (2001). Motivation Crowding Theory. *Journal of Economic Surveys*, *15*(5), 589–611.

Gneezy, U., & Rustichini, A. (2000). A Fine is a Price. *The Journal of Legal Studies*, *29*(1), 1–17.

Goodhart, C. A. E. (1975). Problems of Monetary Management: The UK Experience. In *Papers in Monetary Economics* (Vol. 1). Sydney: Reserve Bank of Australia.

Granovetter, M. (1985). Economic Action and Social Structure: The Problem of Embeddedness. *American Journal of Sociology*, *91*(3), 481–510.

Heyman, J., & Ariely, D. (2004). Effort for Payment: A Tale of Two Markets. *Psychological Science*, *15*(11), 787–793. https://doi.org/10.1111/j.0956-7976.2004.00757.x

Hirschman, A. O. (1970). *Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States*. Cambridge, MA: Harvard University Press.

Holmstrom, B., & Milgrom, P. (1991). Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design. *Journal of Law, Economics, & Organization*, *7*(Special Issue), 24–52.

Kahneman, D., & Tversky, A. (1979). Prospect Theory: An Analysis of Decision under Risk. *Econometrica*, *47*(2), 263–291.

Lazear, E. P. (2000). Economic Imperialism. *The Quarterly Journal of Economics*, *115*(1), 99–146.

Mäki, U. (2009). Economics Imperialism: Concept and Constraints. *Philosophy of the Social Sciences*, *39*(3), 351–380.

Manheim, D., & Garrabrant, S. (2018). *Categorizing Variants of Goodhart's Law*. arXiv preprint arXiv:1803.04585.

Muller, J. Z. (2018). *The Tyranny of Metrics*. Princeton, NJ: Princeton University Press.

Sandel, M. J. (2012). *What Money Can't Buy: The Moral Limits of Markets*. New York: Farrar, Straus and Giroux.

Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal*, *27*(3), 379–423.

Spence, M. (1973). Job Market Signaling. *The Quarterly Journal of Economics*, *87*(3), 355–374.

Strathern, M. (1997). ‘Improving Ratings’: Audit in the British University System. *European Review*, *5*(3), 305–321.

Tetlock, P. E. (2003). Thinking the Unthinkable: Sacred Values and Taboo Cognitions. *Trends in Cognitive Sciences*, *7*(7), 320–324.

Zelizer, V. A. (2005). *The Purchase of Intimacy*. Princeton, NJ: Princeton University Press.

---

## Mathematical Appendix

This appendix provides complete formal proofs for Propositions 1 through 4 stated in Section 3.3. All notation conforms strictly to Section 3.2.

### A.1 Proof of Proposition 1

**(1) Liquidity Upper Bound and Strict Concavity.** Fixing $L_B > 0$, differentiate $L(L_A, L_B) = 2 L_A L_B (L_A + L_B)^{-1}$ twice with respect to $L_A > 0$:

$$\frac{\partial L}{\partial L_A} = \frac{2 L_B (L_A + L_B) - 2 L_A L_B}{(L_A + L_B)^2} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0$$

$$\frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$

Taking the limit as $L_A \to \infty$ yields:

$$\lim_{L_A \to \infty} L(L_A, L_B) = \lim_{L_A \to \infty} \frac{2 L_B}{1 + L_B / L_A} = 2 L_B$$

Thus bidirectional liquidity is strictly bounded above by $2 L_B$, and marginal liquidity decays quadratically in $(L_A + L_B)^{-2}$.

**(2) Unique Best-Response Effort and Overload Disutility.** Normalizing $\psi_A = 1$ gives $L_A = I_A$. For fixed $L_B > 0$ and $m \in [0, 1]$, agent $A$'s single-period net utility is $U_A(I_A) = \mu(m) R_A(L(I_A, L_B)) - \gamma_A \Delta H(m) - C_A(I_A)$. Differentiating once and twice with respect to $I_A$:

$$\frac{\partial U_A}{\partial I_A} = \mu(m)\, R_A'(L)\frac{\partial L}{\partial I_A} - C_A'(I_A) = \mu(m)\, R_A'\!\left(\frac{2 I_A L_B}{I_A + L_B}\right)\frac{2 L_B^2}{(I_A + L_B)^2} - C_A'(I_A)$$

$$\frac{\partial^2 U_A}{\partial I_A^2} = \mu(m)\left[R_A''(L)\left(\frac{\partial L}{\partial I_A}\right)^2 + R_A'(L)\frac{\partial^2 L}{\partial I_A^2}\right] - C_A''(I_A)$$

Since $\mu(m) > 0$, $R_A'(L) > 0$, $R_A''(L) < 0$, $\frac{\partial^2 L}{\partial I_A^2} < 0$, and $C_A''(I_A) > 0$, we obtain $\frac{\partial^2 U_A}{\partial I_A^2} < 0$ globally on $(0, \infty)$; hence $U_A(I_A)$ is strictly concave. At the boundary $I_A = 0$, $\left.\frac{\partial L}{\partial I_A}\right|_0 = 2$ and $C_A'(0) = 0$, giving $\left.\frac{\partial U_A}{\partial I_A}\right|_0 = 2\mu(m) R_A'(0) > 0$. Conversely, as $I_A \to \infty$, $\frac{\partial L}{\partial I_A} \to 0$ while $C_A'(I_A) \to +\infty$, so $\lim_{I_A \to \infty}\frac{\partial U_A}{\partial I_A} = -\infty$. By the Intermediate Value Theorem and strict concavity, there exists a unique interior best-response effort $I_A^*(L_B, m) > 0$ satisfying $\frac{\partial U_A}{\partial I_A} = 0$, with $\frac{\partial U_A}{\partial I_A} < 0$ for every $I_A > I_A^*$.

**(3) Endogenous Breach of Steady-State Solvency.** In the repairable regime ($HF \ge 1$), setting $C_{\text{emo}, A, t+1} = C_{\text{emo}, A, t} = C_{\text{emo}, A}^{\text{ss}}$ yields:

$$C_{\text{emo}, A}^{\text{ss}}(I_A) = \frac{\rho_c \mu(m)\max\big(0, L(I_A, L_B) - \underline{L}\big)}{1 - e^{-\lambda}}$$

Because $L(I_A, L_B) < 2 L_B$ strictly for all finite $I_A$, steady-state emotional capital admits an $I_A$-independent finite upper bound:

$$C_{\text{emo}, A}^{\text{ss}}(I_A) < \frac{\rho_c \mu(m)\max(0, 2 L_B - \underline{L})}{1 - e^{-\lambda}} \equiv \overline{C}(L_B)$$

Meanwhile, for all $I_A > L_B$, emotional risk exposure evolves as:

$$E_{\text{act}, A}(I_A) = \underline{e} + S D F + \omega_u (I_A - L_B) + \omega_m m$$

which grows linearly without bound at constant slope $\omega_u > 0$. Defining the sufficient threshold:

$$\bar{I}_A^{\text{sup}} \equiv \max\left\{L_B,\; L_B + \frac{\overline{C}(L_B) - (\underline{e} + S D F + \omega_m m)}{\omega_u}\right\}$$

it follows that $HF_A^{\text{ss}}(I_A) = C_{\text{emo}, A}^{\text{ss}}(I_A) / E_{\text{act}, A}(I_A) \to 0$ as $I_A \to \infty$ and strictly lies below $1$ for all $I_A \ge \bar{I}_A^{\text{sup}}$. Hence there exists a critical overload threshold $\bar{I}_A(L_B) \le \bar{I}_A^{\text{sup}}$ such that $HF_A^{\text{ss}}(I_A) < 1$ for every $I_A > \bar{I}_A(L_B)$, driving the system into liquidation in finite time. $\blacksquare$

---

### A.2 Proof of Proposition 2

**(1) Finite-Time Breach and Phase-Transition Cliff.** Under the persistent post-shock environment ($t \ge t_0$), denote constant per-period replenishment by $B \equiv \rho_c \mu(m)\max(0, L - \underline{L}) \ge 0$ and the corresponding repairable steady state by $C_{\text{ss}} \equiv \frac{B}{1 - e^{-\lambda}}$. By hypothesis, $C_{t_0} > E_{\text{act}} > C_{\text{ss}}$. While $HF_t \ge 1$, emotional capital follows the first-order linear difference equation:

$$C_{t+1} = e^{-\lambda} C_t + B \implies C_{t+1} - C_{\text{ss}} = e^{-\lambda}(C_t - C_{\text{ss}})$$

Iterating forward yields the exact closed-form trajectory:

$$C_t = C_{\text{ss}} + (C_{t_0} - C_{\text{ss}}) e^{-\lambda (t - t_0)}$$

Since $C_{t_0} - C_{\text{ss}} > 0$ and $\lambda > 0$, $C_t$ declines strictly monotonically toward $C_{\text{ss}} < E_{\text{act}}$. Solving $C_t < E_{\text{act}}$:

$$(C_{t_0} - C_{\text{ss}}) e^{-\lambda(t - t_0)} < E_{\text{act}} - C_{\text{ss}} \iff t - t_0 > \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)$$

establishes the unique finite discrete breach period:

$$t^* = t_0 + \left\lceil \frac{1}{\lambda}\ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right)\right\rceil < \infty$$

(taking the next integer if the logarithmic expression is exact so that $HF_{t^*} < 1$ holds strictly). Upon crossing $HF_{t^*} < 1$, the state equation switches to the collapse branch $C_{t^*+1} = \xi e^{-\lambda} C_{t^*}$. Relative to the counterfactual non-liquidation continuation $\widetilde{C}_{t^*+1} = e^{-\lambda} C_{t^*} + B$, next-period capital experiences a discrete downward jump:

$$\Delta C_{\text{jump}} = C_{t^*+1} - \widetilde{C}_{t^*+1} = -(1 - \xi)e^{-\lambda} C_{t^*} - B < 0$$

Consequently, $HF_{t^*+1} = \xi e^{-\lambda} HF_{t^*} < \xi e^{-\lambda} < 1$, locking the system into a self-reinforcing collapse unless an exogenous repair injection exceeding $(1 - \xi e^{-\lambda}) E_{\text{act}}$ intervenes.

**(2) Sunk-Cost Entrapment Welfare Loss.** Let $t_{\text{ZB}} \le t^*$ denote the first period at which the rational Zero-Base Test indicates $V_{\text{cont}, t} < 0$. A rational agent exits at $t_{\text{ZB}}$, obtaining zero continuation value thereafter. By contrast, an agent operating under blind trust ($\kappa = 0$) with sunk-cost bias ($\theta_{SC} > 0$) evaluates:

$$\widehat{V}_{\text{cont}, t}(0) = V_{\text{cont}, t} + \theta_{SC}\ln(1 + SC_t)$$

Whenever historical sunk costs $SC_{t_0}$ are large enough that $\theta_{SC}\ln(1 + SC_{t_{\text{ZB}}}) > -V_{\text{cont}, t_{\text{ZB}}}$, the distorted criterion remains positive and the agent refuses to exit. Moreover, each additional period of stay strictly expands cumulative sunk costs ($SC_t = SC_{t_0} + \sum_{s=t_0}^{t-1} C_A(I_{A,s})$), reinforcing inertia until post-cliff liquidation penalties finally force exit at $t_{\text{delay}} > t^*$. Discounted back to $t_{\text{ZB}}$, the excess net welfare loss relative to timely Zero-Base exit is:

$$\mathcal{L}_{\text{trap}} = 0 - \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(U_{A,\tau} - \Psi \max(0, 1 - HF_\tau)\Big) = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big)$$

Because the distressed continuation segment generates strictly negative net discounted payoffs (and positive liquidation penalties after $t^*$), $\mathcal{L}_{\text{trap}} > 0$. Since $\theta_{SC}\ln(1 + SC_t)$ is strictly increasing in $SC_{t_0}$, larger initial sunk costs sustain $\widehat{V}_{\text{cont}, t}(0) \ge 0$ for at least as many periods, implying $\frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$. $\blacksquare$

---

### A.3 Proof of Proposition 3

**(1) Goodhart Information Degradation.** Applying the quotient rule to $\text{SNR}(m) = \frac{(1 - \alpha m)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2}$ over $m \in [0, 1]$ yields:

$$\begin{aligned}
\text{SNR}'(m) &= \frac{-2\alpha(1 - \alpha m)\sigma_\theta^2(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2) - (1 - \alpha m)^2 \sigma_\theta^2 (2\beta m \sigma_g^2)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2} \\
&= -\frac{2\sigma_\theta^2 (1 - \alpha m)\Big[\alpha \sigma_\varepsilon^2 + \alpha \beta m^2 \sigma_g^2 + (1 - \alpha m)\beta m \sigma_g^2\Big]}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2} \\
&= -\frac{2\sigma_\theta^2 (1 - \alpha m)\big(\alpha \sigma_\varepsilon^2 + \beta m \sigma_g^2\big)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2}
\end{aligned}$$

Because $\alpha \in (0, 1)$ and $m \in [0, 1]$, we have $1 - \alpha m > 0$, $\sigma_\theta^2 > 0$, $\alpha \sigma_\varepsilon^2 > 0$, and $\beta m \sigma_g^2 \ge 0$, confirming $\text{SNR}'(m) < 0$ everywhere on $[0, 1]$. By the chain rule:

$$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} = \frac{\text{SNR}'(m)}{2\big(1 + \text{SNR}(m)\big)} < 0, \qquad \frac{\partial \Delta H(m)}{\partial m} = \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = -\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} > 0$$

**(2) Motivational Crowding-Out and Equilibrium Welfare Collapse.** Consider symmetric agents ($R_A = R_B = R$, $C_A = C_B = C$, $\gamma_A = \gamma_B = \gamma$) in a symmetric Nash equilibrium $I_A = I_B = I^*(m)$. At symmetry, $L(I^*, I^*) = I^*$ and by Proposition 1 private marginal liquidity evaluates to:

$$\left.\frac{\partial L}{\partial I_A}\right|_{I_A = I_B = I^*} = \frac{2 (I^*)^2}{(2 I^*)^2} = \frac{1}{2}$$

Hence $I^*(m)$ is uniquely pinned down by the implicit equilibrium condition:

$$G(I^*, m) \equiv \frac{1}{2}\mu(m)\, R'(I^*) - C'(I^*) = 0$$

Applying the Implicit Function Theorem with respect to $m$:

$$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} = -\frac{\partial G / \partial m}{\partial G / \partial I^*} = -\frac{\frac{1}{2}\mu'(m)\, R'(I^*)}{\frac{1}{2}\mu(m)\, R''(I^*) - C''(I^*)}$$

Since $\mu'(m) < 0$ and $R'(I^*) > 0$, the numerator is strictly negative; since $\mu(m) > 0$, $R''(I^*) < 0$, and $C''(I^*) > 0$, the denominator is also strictly negative. Thus $\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0$ (and equilibrium liquidity $L^*(m) = I^*(m)$ strictly contracts).

Differentiating equilibrium single-period welfare $U^*(m) = \mu(m) R(I^*(m)) - \gamma \Delta H(m) - C(I^*(m))$ totally with respect to $m$:

$$\frac{\mathrm{d} U^*(m)}{\mathrm{d} m} = \mu'(m) R(I^*) - \gamma \Delta H'(m) + \big[\mu(m) R'(I^*) - C'(I^*)\big]\frac{\mathrm{d} I^*(m)}{\mathrm{d} m}$$

Substituting the equilibrium first-order condition $C'(I^*) = \frac{1}{2}\mu(m) R'(I^*)$ into the bracketed term yields:

$$\frac{\mathrm{d} U^*(m)}{\mathrm{d} m} = \underbrace{\mu'(m) R(I^*)}_{< 0 \text{ (crowding-out)}} - \underbrace{\gamma \Delta H'(m)}_{> 0 \text{ (Goodhart entropy)}} + \underbrace{\frac{1}{2}\mu(m) R'(I^*)}_{> 0}\cdot \underbrace{\frac{\mathrm{d} I^*(m)}{\mathrm{d} m}}_{< 0 \text{ (externality contraction)}} < 0$$

All three terms are strictly negative, establishing strict monotonic welfare collapse.

**(3) Existence and Uniqueness of the Self-Fulfilling Liquidation Threshold $\bar{m}$.** The symmetric steady-state health factor is:

$$HF^{\text{ss}}(m) = \frac{\rho_c \mu(m)\max\big(0, I^*(m) - \underline{L}\big)}{(1 - e^{-\lambda})(\underline{e} + S D F + \omega_m m)}$$

Whenever $I^*(m) > \underline{L}$, both $\mu(m) > 0$ and $I^*(m) - \underline{L} > 0$ in the numerator are continuous and strictly decreasing in $m$, whereas the denominator $\underline{e} + S D F + \omega_m m > 0$ is continuous and strictly increasing in $m$ (as $\omega_m > 0$). Thus $HF^{\text{ss}}(m)$ is continuous on $[0, 1]$ and strictly decreasing wherever positive. Given $HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$, the Intermediate Value Theorem and strict monotonicity guarantee a unique critical exposure threshold $\bar{m} \in (0, 1)$ satisfying $HF^{\text{ss}}(\bar{m}) = 1$, with $HF^{\text{ss}}(m) < 1$ for every $m \in (\bar{m}, 1]$. $\blacksquare$

---

### A.4 Proof of Proposition 4

In the stationary two-state Markov environment, let $W_A$, $W_B$, and $W_C$ denote expected discounted intertemporal welfare starting from the healthy state $\mathcal{S}_G$ under Pure Blind Trust, Continuous Explicit Pricing, and Pre-Committed Dual-Mode Governance, respectively. The relationship stays in $\mathcal{S}_G$ with probability $1 - q$, transitions to the absorbing toxic state $\mathcal{S}_B$ with probability $q$, and yields normalized reservation utility $0$ upon exit.

**(1) Value Function under Policy A (Pure Blind Trust).** Maintaining $m = 0$ yields full healthy utility $U_G(0)$ in $\mathcal{S}_G$. Upon transitioning to $\mathcal{S}_B$, sunk-cost delay forces $\tau_{\text{blind}} \ge 2$ periods of stay with discounted cumulative loss:

$$L_A \equiv \sum_{s=0}^{\tau_{\text{blind}}-1} \delta^s D_B = \frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} D_B$$

The Bellman equation solves cleanly to:

$$W_A = U_G(0) + \delta(1 - q) W_A - \delta q L_A \implies W_A = \frac{U_G(0) - \delta q L_A}{1 - \delta(1 - q)}$$

**(2) Value Function under Policy B (Continuous Explicit Pricing).** Consider the conservative case most favorable to Policy B in which fixed visibility $\bar{\phi} \le \bar{m}$ avoids immediate self-fulfilling collapse (if $\bar{\phi} > \bar{m}$ or carries endogenous breakdown hazard, $W_B$ is strictly lower). Each healthy period delivers $U_G(\bar{\phi}) = U_G(0) - \Delta U_{\text{tax}}(\bar{\phi})$ (with $\Delta U_{\text{tax}}(\bar{\phi}) > 0$ by Proposition 3), while entering $\mathcal{S}_B$ leads to immediate exit after one period at loss $D_B$:

$$W_B = U_G(\bar{\phi}) + \delta(1 - q) W_B - \delta q D_B \implies W_B = \frac{U_G(0) - \Delta U_{\text{tax}}(\bar{\phi}) - \delta q D_B}{1 - \delta(1 - q)}$$

**(3) Value Function under Policy C (Pre-Committed Dual-Mode Governance).** In $\mathcal{S}_G$, calculation stays dormant ($m = 0$), capturing full utility $U_G(0)$. Upon transitioning to $\mathcal{S}_B$, the pre-committed objective circuit breaker immediately activates private auditing ($\kappa = 1, \phi \approx 0$), incurring one-time switching/auditing cost $k_{\text{sw}}$ (into which any rare false-positive internal check cost can be folded in expectation) plus the single-period shock $D_B$ before executing Zero-Base exit:

$$W_C = U_G(0) + \delta(1 - q) W_C - \delta q (D_B + k_{\text{sw}}) \implies W_C = \frac{U_G(0) - \delta q (D_B + k_{\text{sw}})}{1 - \delta(1 - q)}$$

**(4) Pairwise Dominance Conditions.** Noting the identical strictly positive denominator $1 - \delta(1 - q) > 0$, taking pairwise differences yields:

$$W_C - W_A = \frac{\delta q \big[(L_A - D_B) - k_{\text{sw}}\big]}{1 - \delta(1 - q)} = \frac{\delta q \left[\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B - k_{\text{sw}}\right]}{1 - \delta(1 - q)}$$

$$W_C - W_B = \frac{\Delta U_{\text{tax}}(\bar{\phi}) - \delta q k_{\text{sw}}}{1 - \delta(1 - q)}$$

Since $\delta \in (0, 1)$ and $q \in (0, 1)$, $W_C > W_A$ holds if and only if Condition (1) holds, and $W_C > W_B$ holds if and only if Condition (2) holds. When both hold simultaneously, $W_C > \max\{W_A, W_B\}$ strictly.

**(5) Necessity of Ex-Ante Pre-Commitment (Overcoming Dynamic Inconsistency).** Suppose instead that the decision to activate $\kappa_t = 1$ is left to ex-post discretion rather than locked in via an objective pre-committed threshold $\underline{HF}$. When a crisis arrives after substantial historical investment $SC_t$, the agent's ex-post distorted valuation $\widehat{V}_{\text{cont}, t}(0) = V_{\text{cont}, t} + \theta_{SC}\ln(1 + SC_t)$ strictly exceeds the true audited continuation value $V_{\text{cont}, t}$. Information-avoidance incentives then induce the agent to postpone activating $\kappa_t = 1$, degenerating into Policy A. Conversely, maintaining continuous overt vigilance ($\kappa_t > 0, \phi_t > 0$) to prevent ex-post procrastination degenerates into Policy B. Only an objective, low-frequency **ex-ante pre-commitment** established during healthy periods simultaneously secures zero-friction daily trust and zero-delay crisis risk control. $\blacksquare$
