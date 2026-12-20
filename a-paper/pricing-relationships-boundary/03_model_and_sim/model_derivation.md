# 统一动态关系模型的数理推导与核心命题证明

本文档给出论文《人际关系可以被最优定价吗？——经济学理性框架的适用边界、古德哈特定律与关系异化》的完整形式化模型与四个核心命题（Propositions 1–4）的解析证明。所有关键导数与符号判定均已通过符号计算核验，并与同目录数值仿真脚本 `sim_relational_dynamics.py` 保持完全一致的参数定义。

---

## 一、模型公理化设定与变量定义

考虑离散时间 $t = 0, 1, 2, \dots$ 上两个理性有限的行动者 $i \in \{A, B\}$（对方记为 $-i$）构成的双边关系系统，共同折现因子为 $\delta \in (0, 1)$。

### 1.1 时间稀缺、投入与双向流动性
- **时间预算与机会成本**：行动者 $i$ 每日/每期受固定时间预算 $T = 24$ 约束，在关系中投入有效精力 $I_{i,t} \in [0, T_{\max}]$（$T_{\max} < T$ 为扣除基本生存需求后的可支配上限）。投入的边际机会成本严格递增且凸：
  $$C_i(I_{i,t}) = \frac{c_i}{2} I_{i,t}^2, \qquad C_i'(I) = c_i I > 0,\quad C_i''(I) = c_i > 0$$
  （一般化结论仅依赖 $C_i(0)=0, C_i' > 0, C_i'' > 0$）。
- **个人响应度与双向流动性（短板互补技术）**：设行动者 $i$ 的内在承诺/诚意类型为私人信息 $\theta_i \sim \mathcal{N}(\bar{\theta}, \sigma_\theta^2)$，其单期有效响应度记为 $L_{i,t} = \psi_i I_{i,t} > 0$（基准情形可标准化 $\psi_i = 1$）。双边关系的**有效流动性（Bidirectional Liquidity）**由调和平均给出：
  $$L_t(L_{A,t}, L_{B,t}) = \frac{2 L_{A,t} L_{B,t}}{L_{A,t} + L_{B,t}}$$
  该形式对应替代弹性 $\sigma = 1/2$（即 CES 参数 $\rho = -1$）的强互补关系产出函数，刻画“任何一方单边撤退都将锁死整体关系质量”的短板约束。

### 1.2 外显量化程度 $m_t = \kappa_t \phi_t$ 与双通道反身性
设 $\kappa_t \in [0, 1]$ 表示行动者在第 $t$ 期启动理性计量、打分与收益核算的强度，$\phi_t \in [0, 1]$ 表示该核算行为在双边互动中的暴露度（可观测性）。定义**外显量化程度（Exposed Quantification）**：
$$m_t \equiv \kappa_t \phi_t \in [0, 1]$$

$m_t$ 通过两个相互独立但同向叠加的负向通道内生反噬关系，同时 $\kappa_t$ 通过认知降噪通道提供风控收益：

1. **偏好通道——动机挤出乘数（Motivational Crowding-Out）**  
   借鉴 Frey & Jegen (2001)、Fiske & Tetlock (1997) 与 Bowles (2016)，外显定价将互动框架从“共同体共享（CS）”推向“市场定价（MP）”，对关系内在收益施加折损因子：
   $$\mu(m_t) = \mu_{\min} + (1 - \mu_{\min}) e^{-\eta m_t}, \qquad \mu_{\min} \in (0, 1),\; \eta > 0$$
   显然满足：
   $$\mu(0) = 1, \qquad \mu'(m) = -\eta(1 - \mu_{\min}) e^{-\eta m} < 0, \qquad \mu''(m) = \eta^2(1 - \mu_{\min}) e^{-\eta m} > 0$$
   凸性 $\mu''(m) > 0$ 捕捉了 Gneezy & Rustichini (2000) 揭示的“框架初启即剧烈折损”特征：从无计价（$m=0$）跨入显性计价（$m > 0$）的初期，信任损失边际斜率最大。

2. **信息通道——古德哈特信号退化（Goodhart Signal Degradation）**  
   依据 Goodhart (1975)、Holmstrom & Milgrom (1991) 与 Manheim & Garrabrant (2018)，当代理指标被显性考核（$m_t > 0$）时，对手可将精力由真实承诺 $\theta_{-i}$ 转向低成本的表演性迎合/指标粉饰 $g_{-i,t} \sim \mathcal{N}(0, \sigma_g^2)$（Cheap Talk 噪声），使得行动者 $i$ 观测到的行为信号退化为：
   $$Y_{-i,t}(m_t) = (1 - \alpha m_t)\,\theta_{-i} + \sqrt{\beta}\, m_t\, g_{-i,t} + \varepsilon_t$$
   其中 $\alpha \in (0, 1)$ 衡量信号权重转移强度，$\beta > 0$ 衡量对抗性指标博弈方差系数，$\varepsilon_t \sim \mathcal{N}(0, \sigma_\varepsilon^2)$ 为独立自然沟通噪声。  
   由此定义有效信噪比（Signal-to-Noise Ratio）：
   $$\text{SNR}(m_t) \equiv \frac{(1 - \alpha m_t)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m_t^2 \sigma_g^2}$$
   由 Shannon (1948) 高斯信道定理，对手真实承诺类型 $\theta_{-i}$ 与观测信号 $Y_{-i,t}(m_t)$ 之间的**互信息（Mutual Information）**与**条件微分熵（Conditional Entropy）**具有精确解析解：
   $$I\big(\theta_{-i}; Y_{-i,t}(m_t)\big) = \frac{1}{2} \ln\!\big(1 + \text{SNR}(m_t)\big)$$
   $$H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) = \frac{1}{2}\ln\!\left(\frac{2\pi e\,\sigma_\theta^2}{1 + \text{SNR}(m_t)}\right)$$
   记由外显量化引发的**超额信息不对称（Excess Conditional Entropy）**为：
   $$\Delta H(m_t) \equiv H\big(\theta_{-i} \mid Y_{-i,t}(m_t)\big) - H\big(\theta_{-i} \mid Y_{-i,t}(0)\big) = \frac{1}{2}\ln\!\left(\frac{1 + \text{SNR}(0)}{1 + \text{SNR}(m_t)}\right) \ge 0$$

### 1.3 单期关系净效用、情感资本衰减与关系健康因子（$HF_t$）
- **单期即时净效用**：设基础关系回报函数为严格递增凹函数 $R_i(L) = r_i \ln(1 + L)$（满足 $R_i' > 0, R_i'' < 0$），则单期净效用为：
  $$U_{i,t} = \mu(m_t)\, R_i(L_t) - \gamma_i\, \Delta H(m_t) - C_i(I_{i,t})$$
  其中 $\gamma_i > 0$ 衡量信息猜忌与信任不确定性带来的心理折价。
- **情绪风险敞口（Emotional Exposure）**：整合冲击严重度 $S_t$、持续时长 $D_t$ 与发生频率 $F_t$，以及单边失衡耗损与显性计价摩擦：
  $$E_{\text{act}, i, t} = \underline{e} + S_t \cdot D_t \cdot F_t + \omega_u \max(0, L_{i,t} - L_{-i,t}) + \omega_m m_t$$
  其中 $\underline{e} > 0$ 为常规互动基线摩擦，$\omega_u > 0$ 为单边付出未被回应的情感透支系数，$\omega_m > 0$ 为外显核算引发的互动摩擦系数。
- **情感资本存量与关系健康因子（Health Factor）**：
  定义关系健康因子为当前情感资本缓冲 $C_{\text{emo}, i, t} > 0$ 与情绪风险敞口之比：
  $$HF_{i,t} \equiv \frac{C_{\text{emo}, i, t}}{E_{\text{act}, i, t}}$$
  情感资本按自然时间衰减率 $\lambda > 0$（对应 $V(t) = V_0 e^{-\lambda t}$）演化，并在清算阈值 $HF = 1$ 处发生**非线性相变（断崖式归零）**：
  $$C_{\text{emo}, i, t+1} = \begin{cases}
  e^{-\lambda} C_{\text{emo}, i, t} + \rho_c\, \mu(m_t)\,\max(0, L_t - \underline{L}), & \text{若 } HF_{i,t} \ge 1 \text{（可修复区间）} \\[6pt]
  \xi\, e^{-\lambda} C_{\text{emo}, i, t}, & \text{若 } HF_{i,t} < 1 \text{（非线性清算坍塌）}
  \end{cases}$$
  其中 $\rho_c > 0$ 为有效正向互动对信任存量的补给率，$\underline{L} \ge 0$ 为维持关系存量不萎缩的最低流动性门槛，$\xi \in (0, 1)$（如 $\xi = 0.2$）表征一旦跌破底线 $HF < 1$ 后情感信任锚点断裂引发的不可逆坍塌。同时，在 $HF_{i,t} < 1$ 区间仍滞留关系将承受额外情绪枯竭/清算惩罚 $-\Psi \cdot (1 - HF_{i,t})$（$\Psi > 0$）。

### 1.4 零基测试、沉没成本滞留与实物期权判定
- **理性零基测试（Zero-Base Test）**：剥离历史沉没成本 $SC_{i,t} = \sum_{s=0}^{t-1} C_i(I_{i,s})$，仅依据前瞻期望继续价值决定是否留存：
  $$V_{\text{cont}, i, t} = \mathbb{E}_t\left[\sum_{\tau=t}^{\infty} \delta^{\tau-t}\Big(U_{i,\tau} - \Psi \max(0, 1 - HF_{i,\tau})\Big)\right]$$
  若采用简化单步实物期权视角（Dixit & Pindyck, 1994），在关系陷入预警区时“继续持有等待改善”的期权净值为：
  $$V_{\text{option}, t} = p_t V_{\text{future}} - C_{\text{holding}, t}$$
  理性退出条件为 $V_{\text{cont}, i, t} < 0$（简化为 $V_{\text{option}, t} < 0$）。
- **行为偏差下的滞留决策**：受沉没成本效应（Arkes & Blumer, 1985）与未启动风控审计（$\kappa_t = 0$）导致的认知盲区影响，行动者主观感知的留存判据被扭曲为：
  $$\widehat{V}_{\text{cont}, i, t}(\kappa_t) = V_{\text{cont}, i, t} + (1 - \kappa_t)\,\theta_{SC} \ln(1 + SC_{i,t}) + \varepsilon_{\text{est}}(\kappa_t)$$
  其中 $\theta_{SC} > 0$ 刻画沉没成本锚定强度，估算误差方差 $\sigma_{\text{est}}^2(\kappa_t)$ 随 $\kappa_t$ 严格递减。

---

## 二、四个核心命题的严格陈述与证明

### 命题 1（单边加码的调和平均天花板与非对称耗竭）
> **命题 1**：固定对方响应度 $L_B > 0$，令 $L_A = \psi_A I_A$（标准化 $\psi_A = 1$）。则：
> 1. **流动性上界与二阶减速**：双向流动性满足 $\lim_{L_A \to \infty} L(L_A, L_B) = 2 L_B$，且边际流动性贡献按平方阶塌缩：
>    $$\frac{\partial L}{\partial L_A} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0, \qquad \frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$
> 2. **唯一最优投入与过载耗竭**：在任意给定的 $L_B > 0$ 与 $m \in [0,1]$ 下，存在唯一的纳什最优反应投入 $I_A^*(L_B, m) > 0$ 满足一阶条件：
>    $$\mu(m)\, R_A'\!\left(\frac{2 I_A^* L_B}{I_A^* + L_B}\right)\frac{2 L_B^2}{(I_A^* + L_B)^2} = C_A'(I_A^*)$$
>    当行动者 $A$ 偏离激励相容条件进行单边加码（$I_A > I_A^*$）时，不仅单期边际净效用严格为负（$\partial U_A / \partial I_A < 0$），而且当 $I_A > L_B$ 时，情感资本补给有界（$\le \rho_c \mu(m) \max(0, 2L_B - \underline{L})$）而情绪风险敞口 $E_{\text{act}, A}$ 随 $I_A$ 线性发散（斜率为 $\omega_u > 0$），必然存在临界加码水平 $\bar{I}_A(L_B)$，使得对所有 $I_A > \bar{I}_A$，长期稳态健康因子严格跌破清算线：$HF_{A}^{\text{ss}}(I_A) < 1$。

**证明**：
1. 直接对 $L(L_A, L_B) = 2 L_A L_B (L_A + L_B)^{-1}$ 求偏导：
   $$\frac{\partial L}{\partial L_A} = \frac{2 L_B (L_A + L_B) - 2 L_A L_B}{(L_A + L_B)^2} = \frac{2 L_B^2}{(L_A + L_B)^2} > 0$$
   再求二阶偏导：
   $$\frac{\partial^2 L}{\partial L_A^2} = -\frac{4 L_B^2}{(L_A + L_B)^3} < 0$$
   且 $\lim_{L_A \to \infty} \frac{2 L_A L_B}{L_A + L_B} = \lim_{L_A \to \infty} \frac{2 L_B}{1 + L_B/L_A} = 2 L_B$。
2. 对单期效用 $U_A(I_A) = \mu(m) R_A(L(I_A, L_B)) - \gamma_A \Delta H(m) - C_A(I_A)$ 求二阶导：
   $$\frac{\partial^2 U_A}{\partial I_A^2} = \mu(m)\left[ R_A''(L)\left(\frac{\partial L}{\partial I_A}\right)^2 + R_A'(L)\frac{\partial^2 L}{\partial I_A^2} \right] - C_A''(I_A)$$
   由于 $\mu(m) > 0, R_A' > 0, R_A'' < 0, \partial^2 L / \partial I_A^2 < 0, C_A'' > 0$，故 $\frac{\partial^2 U_A}{\partial I_A^2} < 0$ 全局严格成立，$U_A(I_A)$ 为严格凹函数。在 $I_A = 0$ 处有 $\left.\frac{\partial U_A}{\partial I_A}\right|_{0} = 2\mu(m) R_A'(0) > 0 = C_A'(0)$，而在 $I_A \to \infty$ 时 $\frac{\partial U_A}{\partial I_A} \to -\infty$。由中值定理与严格凹性，存在唯一内点最优解 $I_A^*$，且对一切 $I_A > I_A^*$ 均有 $\frac{\partial U_A}{\partial I_A} < 0$。
3. 考察稳态情感资本与健康因子：在 $HF \ge 1$ 的可修复区间，若恒定单边投入 $I_A > L_B$，则 $C_{\text{emo}, A}$ 的稳态上界满足：
   $$C_{\text{emo}, A}^{\text{ss}} = \frac{\rho_c \mu(m) \max(0, L(I_A, L_B) - \underline{L})}{1 - e^{-\lambda}} < \frac{\rho_c \mu(m) \max(0, 2 L_B - \underline{L})}{1 - e^{-\lambda}} \equiv \overline{C}(L_B)$$
   而情绪风险敞口满足 $E_{\text{act}, A}(I_A) = \underline{e} + S D F + \omega_u (I_A - L_B) + \omega_m m$，其关于 $I_A$ 无界线性增长。令 $\bar{I}_A \equiv L_B + \frac{\overline{C}(L_B) - (\underline{e} + S D F + \omega_m m)}{\omega_u}$，则当 $I_A > \bar{I}_A$ 时必有 $C_{\text{emo}, A}^{\text{ss}} / E_{\text{act}, A}(I_A) < 1$，从而迫使系统在有限期内跌破 $HF = 1$ 清算线。$\blacksquare$

---

### 命题 2（非线性断崖清算与沉没成本滞留陷阱）
> **命题 2**：设在 $t = t_0$ 时刻关系遭受持续负向冲击（或对方退缩），使得稳态条件满足 $C_{\text{emo}, t_0} / E_{\text{act}} > 1$ 但长期稳态 $\frac{\rho_c \mu(m) \max(0, L - \underline{L})}{(1 - e^{-\lambda}) E_{\text{act}}} < 1$。则：
> 1. **有限时间清算与相变断崖**：存在唯一临界击穿时刻 $t^* < \infty$，在 $t < t^*$ 期间 $HF_t$ 平滑递减，而在 $t = t^*$ 跌破 $HF_{t^*} < 1$ 后，次期情感资本发生向下跳跃 $\Delta C_{\text{jump}} = -(1 - \xi) e^{-\lambda} C_{\text{emo}, t^*} - \rho_c \mu(m) \max(0, L - \underline{L}) < 0$，形成“断崖式归零”。
> 2. **沉没成本滞留福利损失**：相比于依据零基测试在 $t_{\text{ZB}} \le t^*$ 及时止损，存在沉没成本偏差（$\theta_{SC} > 0$）且处于盲目信任状态（$\kappa = 0$）的行动者将退出推迟至 $t_{\text{delay}} > t^*$，其额外承受的净福利损失严格为正，且随历史沉没成本 $SC_{t_0}$ 单调递增：
>    $$\mathcal{L}_{\text{trap}} = \sum_{\tau = t_{\text{ZB}}}^{t_{\text{delay}}-1} \delta^{\tau - t_{\text{ZB}}} \Big(\Psi \max(0, 1 - HF_\tau) - U_{A,\tau}\Big) > 0, \qquad \frac{\partial t_{\text{delay}}}{\partial SC_{t_0}} \ge 0$$

**证明**：
1. 在 $HF_t \ge 1$ 区间，记 $B \equiv \rho_c \mu(m) \max(0, L - \underline{L}) \ge 0$，$C_{\text{ss}} \equiv \frac{B}{1 - e^{-\lambda}} < E_{\text{act}}$。情感资本满足一阶线性差分方程 $C_{t+1} = e^{-\lambda} C_t + B$，其解析轨迹为：
   $$C_t = C_{\text{ss}} + (C_{t_0} - C_{\text{ss}}) e^{-\lambda (t - t_0)}$$
   因为 $C_{t_0} > E_{\text{act}} > C_{\text{ss}}$ 且 $\lambda > 0$，$C_t$ 随 $t$ 严格单调递减并收敛于 $C_{\text{ss}} < E_{\text{act}}$。因此存在有限时间：
   $$t^* = t_0 + \left\lceil \frac{1}{\lambda} \ln\!\left(\frac{C_{t_0} - C_{\text{ss}}}{E_{\text{act}} - C_{\text{ss}}}\right) \right\rceil < \infty$$
   在 $t = t^*$ 首次满足 $HF_{t^*} = C_{t^*} / E_{\text{act}} < 1$。在 $t^*$ 之后，演化方程切换为 $C_{t^*+1} = \xi e^{-\lambda} C_{t^*}$，相较未击穿情形的轨迹落差为 $(1 - \xi) e^{-\lambda} C_{t^*} + B > 0$，导致 $HF_{t^*+1} < \xi e^{-\lambda} < 1$，系统锁定于清算坍塌态（除非外生注入规模超过 $(1 - \xi e^{-\lambda}) E_{\text{act}}$ 的巨额修复资本）。
2. 当 $t \ge t_{\text{ZB}}$ 时，零基前瞻继续价值 $V_{\text{cont}, t} < 0$（每期净效用为负或伴随清算罚项 $\Psi(1 - HF_t) > 0$）。理性零基退出者在 $t_{\text{ZB}}$ 止损，继续福利为 $0$。而 $\kappa = 0$ 的沉没成本偏差行动者需等到 $V_{\text{cont}, t} + \theta_{SC} \ln(1 + SC_t) < 0$ 才退出；由于 $\theta_{SC} \ln(1 + SC_t) > 0$ 且随持续投入 $SC_t = SC_{t_0} + \sum_{s=t_0}^{t-1} C_A(I_{A,s})$ 进一步累积，退出时刻 $t_{\text{delay}} \ge t_{\text{ZB}}$ 严格延迟，期间每一期均贡献负净收益，故累计陷阱损失 $\mathcal{L}_{\text{trap}} > 0$ 且关于 $SC_{t_0}$ 单调非减。$\blacksquare$

---

### 命题 3（量化悖论：古德哈特信号退化、动机挤出与自证预言式清算）
> **命题 3**：考虑处于健康稳态的关系（初始 $HF_0 \gg 1$ 且双方在 $m = 0$ 时具备正净效用）。当外显量化程度 $m = \kappa\phi \in [0, 1]$ 提升时：
> 1. **古德哈特信息退化**：对任意 $m \in [0, 1]$，观测信号对对手真实承诺的互信息严格递减、条件熵严格递增：
>    $$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} < 0, \qquad \frac{\partial H(\theta_{-i} \mid Y_{-i}(m))}{\partial m} = \frac{\partial \Delta H(m)}{\partial m} > 0$$
> 2. **动机挤出与均衡福利坍塌**：在对称博弈纳什均衡 $(I^*(m), I^*(m))$ 下，均衡投入 $I^*(m)$、均衡流动性 $L^*(m)$ 与均衡单期福利 $U^*(m)$ 均随 $m$ 严格单调递减：
>    $$\frac{\mathrm{d} I^*(m)}{\mathrm{d} m} < 0, \qquad \frac{\mathrm{d} U^*(m)}{\mathrm{d} m} < 0$$
> 3. **自证预言式清算（Self-Fulfilling Liquidation）**：记均衡稳态健康因子为 $HF^{\text{ss}}(m) = \frac{C_{\text{emo}}^{\text{ss}}(m)}{E_{\text{act}}(m)}$，其关于 $m$ 严格递减。若完全暴露定价下的稳态健康因子满足 $HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$，则存在唯一临界暴露阈值 $\bar{m} \in (0, 1)$，使得当 $m > \bar{m}$ 时，**原本健康的关系会仅因高频显性计价本身而被内生推入 $HF < 1$ 的清算崩溃区**。

**证明**：
1. 对信噪比 $\text{SNR}(m) = \frac{(1 - \alpha m)^2 \sigma_\theta^2}{\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2}$ 求导（已由 SymPy 符号验证）：
   $$\text{SNR}'(m) = -\frac{2\sigma_\theta^2 (1 - \alpha m)(\alpha \sigma_\varepsilon^2 + \beta m \sigma_g^2)}{(\sigma_\varepsilon^2 + \beta m^2 \sigma_g^2)^2}$$
   因 $\alpha \in (0, 1)$、$m \in [0, 1]$，故 $1 - \alpha m > 0$ 且 $\alpha \sigma_\varepsilon^2 + \beta m \sigma_g^2 > 0$，于是 $\text{SNR}'(m) < 0$ 严格成立。由复合函数求导：
   $$\frac{\partial I(\theta_{-i}; Y_{-i}(m))}{\partial m} = \frac{\text{SNR}'(m)}{2\big(1 + \text{SNR}(m)\big)} < 0, \qquad \frac{\partial \Delta H(m)}{\partial m} = -\frac{\partial I}{\partial m} > 0$$
2. 在对称纳什均衡中，$I_A = I_B = I^*(m)$，此时 $L = I^*(m)$ 且 $\left.\frac{\partial L}{\partial I_A}\right|_{I_A=I_B} = \frac{2 I^2}{(2I)^2} = \frac{1}{2}$。均衡一阶条件简化为：
   $$G(I^*, m) \equiv \frac{1}{2} \mu(m) R'(I^*) - C'(I^*) = 0$$
   对 $m$ 隐函数求导：
   $$\frac{\mathrm{d} I^*}{\mathrm{d} m} = -\frac{\partial G / \partial m}{\partial G / \partial I^*} = -\frac{\frac{1}{2}\mu'(m) R'(I^*)}{\frac{1}{2}\mu(m) R''(I^*) - C''(I^*)}$$
   因分子中 $\mu'(m) < 0, R'(I^*) > 0$（整体为负），分母中 $\mu(m) R''(I^*) < 0, -C''(I^*) < 0$（整体为负），故 $\frac{\mathrm{d} I^*}{\mathrm{d} m} < 0$。  
   进一步对均衡福利 $U^*(m) = \mu(m) R(I^*(m)) - \gamma \Delta H(m) - C(I^*(m))$ 求全导数：
   $$\frac{\mathrm{d} U^*}{\mathrm{d} m} = \underbrace{\mu'(m) R(I^*)}_{< 0 \text{ (动机挤出)}} - \underbrace{\gamma \Delta H'(m)}_{> 0 \text{ (古德哈特熵增)}} + \underbrace{\big[\mu(m) R'(I^*) - C'(I^*)\big]}_{= \frac{1}{2}\mu(m) R'(I^*) > 0} \cdot \underbrace{\frac{\mathrm{d} I^*}{\mathrm{d} m}}_{< 0 \text{ (双向互补缩水)}}$$
   三项全部严格为负！注意第三项揭示了**战略互补放大效应**：由于调和平均均衡中私人边际回报仅为社会边际回报的一半（$\frac{1}{2}\mu R' = C'$），外显量化诱发的双方同步减投带来额外的正外部性损失。
3. 考察稳态健康因子：
   $$HF^{\text{ss}}(m) = \frac{\rho_c \mu(m) \max(0, I^*(m) - \underline{L})}{(1 - e^{-\lambda})(\underline{e} + S D F + \omega_m m)}$$
   因为分子中 $\mu(m)$ 与 $I^*(m)$ 均随 $m$ 严格递减（当 $I^*(m) > \underline{L}$ 时），而分母随 $\omega_m m$ 严格递增，故 $HF^{\text{ss}}(m)$ 在 $[0, 1]$ 上连续且严格单调递减。当 $HF^{\text{ss}}(1) < 1 < HF^{\text{ss}}(0)$ 时，由介值定理必存在唯一临界暴露度 $\bar{m} \in (0, 1)$，使得 $HF^{\text{ss}}(\bar{m}) = 1$，且对任意 $m > \bar{m}$ 均有 $HF^{\text{ss}}(m) < 1$。$\blacksquare$

---

### 命题 4（事前承诺下状态依赖双模式治理的最优性）
> **命题 4**：考虑随机状态切换环境：关系初始处于健康状态 $\mathcal{S}_G$（每期净效用 $U_G(m)$，健康因子稳态 $HF_G(m)$），每期以独立风险概率 $q \in (0, 1)$ 发生外生结构性恶化（如对手激励背离或高强度负向冲击持续爆发）而进入吸收态/有毒状态 $\mathcal{S}_B$（若不退出，将跌破 $HF < 1$ 并产生单期净损耗 $-D_B < 0$，含情感清算惩罚）。比较三种治理策略的跨期期望贴现福利 $W$：
> - **策略 A（纯盲目信任，$\kappa_t \equiv 0, \phi_t = 0$）**：日常零量化损耗（$m = 0$），但在进入 $\mathcal{S}_B$ 后受沉没成本滞留影响，需延迟 $\tau_{\text{blind}} \ge 2$ 期方能止损退出；
> - **策略 B（全天候显性定价，$\kappa_t \equiv 1, \phi_t = \bar{\phi} > 0$）**：进入 $\mathcal{S}_B$ 后可于 $\tau_{\text{price}} = 1$ 期迅速识别并退出，但在全部健康期内持续支付外显量化税 $\Delta U_{\text{tax}}(\bar{\phi}) \equiv U_G(0) - U_G(\bar{\phi}) > 0$（且若 $\bar{\phi} > \bar{m}$ 还将诱发自证预言式提前瓦解）；
> - **策略 C（事前承诺双模式治理，Dual-Mode）**：在健康区（$HF_t \ge \underline{HF} > 1$）主动关闭理性计算（$\kappa_t = 0, \phi_t = 0$），仅当客观底线熔断器触发（$HF_t < \underline{HF}$）时自动切换至底线风控模式（$\kappa_t = 1$ 且内部隐私审计 $\phi_t = \phi_{\text{low}} \approx 0$），以极小切换成本 $k_{\text{sw}} \ge 0$ 在 $\tau_{\text{dual}} = 1$（或经 1 期 Hirschman 呼吁验证后）果断执行零基退出。
>
> **结论**：只要满足以下两个自然条件：
> 1. **尾部风险显著性条件**：$q\,\delta \left(\sum_{s=0}^{\tau_{\text{blind}}-1} \delta^s - 1\right) D_B > q\,\delta\, k_{\text{sw}}$（即沉没成本延迟止损的期望尾部损失大于一次性风控切换成本）；
> 2. **日常信任溢价条件**：$\Delta U_{\text{tax}}(\bar{\phi}) > q\,\delta\, k_{\text{sw}}$（即全天候显性计价的日常福利损耗大于按需触发风控的期望切换成本）；
>
> 则**事前承诺双模式治理（策略 C）在跨期期望福利上严格占优于策略 A 与策略 B**：
> $$W(\text{Dual-Mode}) > \max\big\{W(\text{Blind Trust}),\; W(\text{Continuous Pricing})\big\}$$

**证明**：
利用马尔可夫状态值函数求解三类策略在初始健康态 $\mathcal{S}_G$ 下的精确跨期贴现福利：

1. **策略 A（纯盲目信任）**：进入 $\mathcal{S}_B$ 后的累计滞留损失为 $L_A \equiv \sum_{s=0}^{\tau_{\text{blind}}-1} \delta^s D_B = \frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} D_B$。由贝尔曼方程：
   $$W_A = U_G(0) + \delta(1 - q) W_A - \delta q L_A \implies W_A = \frac{U_G(0) - \delta q L_A}{1 - \delta(1 - q)}$$
2. **策略 B（全天候显性定价）**：先考察最有利于策略 B 的情形（即 $\bar{\phi} \le \bar{m}$，尚未引发自证预言式崩溃；若 $\bar{\phi} > \bar{m}$ 则 $W_B$ 更低）。进入 $\mathcal{S}_B$ 后仅承受 1 期冲击即退出，损失为 $L_B = D_B$：
   $$W_B = U_G(\bar{\phi}) + \delta(1 - q) W_B - \delta q D_B \implies W_B = \frac{U_G(0) - \Delta U_{\text{tax}}(\bar{\phi}) - \delta q D_B}{1 - \delta(1 - q)}$$
3. **策略 C（事前承诺双模式）**：在 $\mathcal{S}_G$ 保持 $m = 0$，享有完整日常信任福利 $U_G(0)$；一旦跃迁至 $\mathcal{S}_B$ 触发底线熔断器，支付一次性审计/切换成本 $k_{\text{sw}}$ 并承受当期冲击 $D_B$ 后执行零基退出（若包含偶发误报概率 $\varepsilon_{\text{fp}}$，亦可并入 $k_{\text{sw}}$ 的期望成本项）：
   $$W_C = U_G(0) + \delta(1 - q) W_C - \delta q (D_B + k_{\text{sw}}) \implies W_C = \frac{U_G(0) - \delta q (D_B + k_{\text{sw}})}{1 - \delta(1 - q)}$$

两两作差（分母 $1 - \delta(1 - q) > 0$ 相同）：
- 比较 $W_C$ 与 $W_A$：
  $$W_C - W_A = \frac{\delta q \left[(L_A - D_B) - k_{\text{sw}}\right]}{1 - \delta(1 - q)} = \frac{\delta q \left[\left(\frac{1 - \delta^{\tau_{\text{blind}}}}{1 - \delta} - 1\right) D_B - k_{\text{sw}}\right]}{1 - \delta(1 - q)} > 0$$
  当且仅当条件（1）成立。
- 比较 $W_C$ 与 $W_B$：
  $$W_C - W_B = \frac{\Delta U_{\text{tax}}(\bar{\phi}) - \delta q k_{\text{sw}}}{1 - \delta(1 - q)} > 0$$
  当且仅当条件（2）成立。

此外，为何触发规则必须采取**事前承诺（Pre-commitment）**而非“临场相机抉择”？因为在 $t$ 期临场决定是否启动 $\kappa_t = 1$ 时，行动者面临动态不一致问题：当沉没成本 $SC_t$ 已高度累积，临场主观效用偏向回避痛苦真相（选择继续维持 $\kappa_t = 0$），从而退化为策略 A；而若为防拖延而在日常保持高警觉（$\kappa_t > 0, \phi_t > 0$），则退化为策略 B。唯有在健康清醒期预先设定**客观、低频、不可轻易讨价还价的事前熔断阈值** $\underline{HF}$，才能同时锁定日常零摩擦信任与危机零延迟风控。$\blacksquare$

---

## 三、基准仿真参数标定表（衔接 `sim_relational_dynamics.py`）

为在阶段 4b 通过数值仿真直观展示命题 1–4 的动态机制与稳健性，设定如下具有明确经济学含义的无量纲基准参数：

| 参数符号 | 经济学含义 | 基准取值 | 对应模型模块 |
| :---: | :--- | :---: | :--- |
| $r_A, r_B$ | 关系效用收益系数（$R(L) = r\ln(1+L)$） | $6.0$ | 关系净效用与边际递减 |
| $c_A, c_B$ | 时间投入凸成本系数（$C(I) = \frac{c}{2} I^2$） | $0.25$ | 时间稀缺（$T=24$）与凸成本 |
| $\mu_{\min}, \eta$ | 动机挤出底线与衰减速率 | $0.40,\; 2.8$ | 动机挤出效应（Frey & Jegen） |
| $\alpha, \beta$ | 古德哈特权重转移与对抗博弈方差系数 | $0.70,\; 3.5$ | 古德哈特定律信号退化 |
| $\sigma_\theta, \sigma_\varepsilon, \sigma_g$ | 真实承诺先验标准差、自然噪声、粉饰噪声 | $1.0,\; 0.45,\; 1.0$ | 信息论条件熵与互信息 |
| $\gamma_i$ | 信息不确定性/猜忌心理折价系数 | $1.6$ | 信息不对称折价 |
| $\lambda$ | 情感资本自然时间衰减率 | $0.12$ | 时间衰减（$V(t)=V_0 e^{-\lambda t}$） |
| $\rho_c, \underline{L}$ | 情感资本补给率与最低维持流动性 | $0.85,\; 1.2$ | 情感资本存量动态 |
| $\underline{e}, \omega_u, \omega_m$ | 基线摩擦、单边透支系数、外显计价摩擦系数 | $0.8,\; 0.65,\; 1.4$ | 情绪风险敞口 $E_{\text{act}}$ |
| $\xi, \Psi$ | 清算击穿留存系数、清算区单期惩罚斜率 | $0.20,\; 6.0$ | $HF < 1$ 非线性断崖清算 |
| $\delta, q, \theta_{SC}$ | 跨期折现因子、外生恶化概率、沉没成本偏差系数 | $0.95,\; 0.05,\; 1.5$ | 零基测试与双模式蒙特卡洛比较 |
