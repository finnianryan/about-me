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

Rational exit is optimal whenever $V_{\text{cont}, i, t} < 0$ (which reduces in a simplified single-step real-option framing to the Dixit and Pindyck, 1994 criterion $V_{\text{option}, t} = p_t V_{\text{future}} - C_{\text{holding}, t} < 0$, where $p_t$ is the probability of relational recovery and $C_{\text{holding}, t}$ is the holding cost of waiting). However, consistent with prospect theory (Kahneman and Tversky, 1979) and the psychology of sunk costs (Arkes and Blumer, 1985), when rational auditing is dormant ($\kappa_t = 0$), an agent's perceived continuation criterion is distorted by historical sunk-cost anchoring and cognitive estimation noise:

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

Panel (a) of Figure 1 vividly demonstrates the bottleneck constraint of the harmonic mean: regardless of how aggressively agent $A$ escalates effort, bidirectional liquidity $L(I_A, L_B)$ remains strictly capped by the horizontal asymptote $2 L_B$. Under a balanced benchmark partner ($L_B = 3.0$), the liquidity ceiling is $2 L_B = 6.0$, agent $A$'s unique Nash best response is $I_A^* = 3.0$ yielding maximum net utility $U_A^* = 7.1928$, and steady-state solvency remains remote from breakdown (crossing $HF = 1$ only at an extreme $I_A = 53.2713$). By contrast, when the partner drops into low responsiveness or free-riding ($L_B = 1.15$), the theoretical liquidity ceiling collapses to $2 L_B = 2.3$. As Panel (b) shows, agent $A$'s optimal response contracts to $I_A^* = 2.2209$ (with maximum net utility falling to $U_A^* = 4.9179$), and peak steady-state health factor reaches only $HF_{\text{peak}} = 1.5856$. If agent $A$ violates incentive compatibility by unilaterally escalating effort beyond $I_A = 2.2209$ to salvage the relationship, net utility drops sharply into negative territory while unreciprocated exposure grows linearly with $(I_A - L_B)$, breaching the liquidation threshold $HF_A = 1$ at the critical overload point $\bar{I}_A = 9.4455$. In low-reciprocity relationships, unilateral over-investment beyond the optimum not only yields negative marginal utility but endogenously precipitates relational insolvency.

#### (2) Experiment 2: Nonlinear Liquidation Cliff and the Sunk-Cost Trap (Proposition 2)

To examine post-shock nonlinear phase transitions and quantify the value of Zero-Base exit, Experiment 2 simulates three contrasting trajectories over a 26-period horizon ($t = 0, \dots, 25$). During the initial healthy phase ($t < 6$), abundant emotional capital sustains a high health factor of $HF = 13.5303$ (yielding cumulative discounted welfare of $105.9466$ over the full horizon in the absence of shocks). At period $t = 6$, an exogenous structural deterioration erupts: partner responsiveness plunges to $L_B = 0.5$, the anxious agent over-invests at $I_A = 6.0$, and conflict friction spikes to $S_t D_t F_t = 2.8$, immediately turning single-period net utility negative ($U_{A,t} = -0.5764$). Figure 2 presents the dynamic paths.

![Figure 2. Proposition 2 Simulation: Nonlinear Liquidation Cliff and Sunk-Cost Entrapment](../03_model_and_sim/figures/fig2_en.png)

Panel (a) of Figure 2 highlights the strongly nonlinear nature of relational breakdown. Although single-period net utility turns negative immediately at $t = 6$, previously accumulated emotional capital buffers the shock so that solvency remains temporarily above unity at $HF_6 = 1.8858$. Under natural decay ($\lambda = 0.12$) and persistent high exposure, however, the health factor slides smoothly downward: the Zero-Base exit policy triggers its pre-committed warning line ($HF < 1.25$) at $t = 10$ ($HF_{10} = 1.1669$) and exits cleanly, preserving cumulative discounted welfare of $36.1913$. Conversely, the sunk-cost trapped agent ($\theta_{SC} = 1.5$) continues staying until breaching liquidation at $t = 12$ ($HF_{12} = 0.9179 < 1$). Once the threshold is crossed, the trust-anchor collapse ($\xi = 0.20$) drives next-period solvency plummeting from $0.9179$ to $HF_{13} = 0.1628$—a single-period drop exceeding $82\%$—locking the relationship into irreversible collapse. Panel (b) quantifies the entrapment cost: cumulative discounted welfare along the sunk-cost path erodes down to $3.0301$, incurring an avoidable net welfare loss of $\Delta W = \mathcal{L}_{\text{trap}} = 33.1612$—erasing $91.63\%$ of the welfare that timely Zero-Base exit would have preserved.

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
