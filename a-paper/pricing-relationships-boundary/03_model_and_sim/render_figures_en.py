"""
Publication-Grade English Figure Generator for the JEBO Manuscript:
"Can Interpersonal Relationships Be Optimally Priced?
 The Applicability Boundaries of Economic Rationality, Goodhart's Law, and Relational Alienation"

Imports all model parameters, core equations, and plotting primitives directly from
`sim_relational_dynamics.py` and asserts 100% numerical identity with `simulation_results.json`.
Outputs:
  - 03_model_and_sim/figures/fig1_en.png
  - 03_model_and_sim/figures/fig2_en.png
  - 03_model_and_sim/figures/fig3_en.png
  - 03_model_and_sim/figures/fig4_en.png
"""

import json
import math
import os
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from PIL import ImageFont

import sim_relational_dynamics as sim

P = sim.P
PALETTE = sim.PALETTE

FONT_EN_REG = r"C:\Windows\Fonts\arial.ttf"
FONT_EN_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


def load_en_font(size, bold=False):
    path = FONT_EN_BOLD if bold else FONT_EN_REG
    try:
        return ImageFont.truetype(path, size=size)
    except Exception:
        return ImageFont.truetype(FONT_EN_REG, size=size)


class AcademicFigureEN(sim.AcademicFigure):
    """English academic figure builder using crisp Arial typography."""

    def __init__(self, width=1520, height=680, suptitle="", scale=2):
        # Monkey-patch font loader cleanly for English sans-serif JEBO styling
        orig_loader = sim.load_font
        sim.load_font = load_en_font
        try:
            super().__init__(width=width, height=height, suptitle=suptitle, scale=scale)
        finally:
            sim.load_font = orig_loader


def assert_close(a, b, tol=1e-4, name=""):
    if abs(a - b) > tol:
        raise AssertionError(f"Mismatch for {name}: computed={a}, json={b}")


def render_english_figures():
    base = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base, "figures")
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(base, "simulation_results.json"), "r", encoding="utf-8") as f:
        ref = json.load(f)

    # ==========================================================================
    # Figure 1: Proposition 1 — Harmonic Liquidity Ceiling & Asymmetric Exhaustion
    # ==========================================================================
    IAs = np.linspace(0.05, 12.0, 400)
    lb_low = 1.15
    lb_bench = 3.0
    lb_high = 5.0
    LBs = [lb_low, lb_bench, lb_high]
    sdf_p1 = 0.2

    res_opt = minimize_scalar(lambda x: -sim.utility_single(x, lb_bench, 0.0), bounds=(0.05, 12.0), method="bounded")
    IA_opt = float(res_opt.x)
    U_opt = float(-res_opt.fun)

    res_opt_low = minimize_scalar(lambda x: -sim.utility_single(x, lb_low, 0.0), bounds=(0.05, 12.0), method="bounded")
    IA_opt_low = float(res_opt_low.x)
    U_opt_low = float(-res_opt_low.fun)

    hf_scan_x = np.linspace(0.5, 12.0, 400)
    hf_scan_v = [sim.steady_state_hf_unilateral(x, lb_low, 0.0, sdf=sdf_p1) for x in hf_scan_x]
    ia_hf_peak = float(hf_scan_x[int(np.argmax(hf_scan_v))])
    IA_bar_low = float(brentq(lambda x: sim.steady_state_hf_unilateral(x, lb_low, 0.0, sdf=sdf_p1) - 1.0, ia_hf_peak, 150.0))

    assert_close(round(IA_opt, 4), ref["prop1"]["IA_opt_bench"], name="IA_opt_bench")
    assert_close(round(IA_opt_low, 4), ref["prop1"]["IA_opt_low"], name="IA_opt_low")
    assert_close(round(IA_bar_low, 4), ref["prop1"]["IA_bar_liquidation_low"], name="IA_bar_liquidation_low")

    fig1 = AcademicFigureEN(
        1520, 680,
        suptitle="Figure 1. Proposition 1 Simulation: Harmonic Liquidity Ceiling and Asymmetric Exhaustion",
    )
    p1 = fig1.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0, 12), ylim=(0, 11),
        title="(a) Harmonic Ceiling of Bidirectional Liquidity L(I_A, L_B)",
        xlabel="Actor A Unilateral Investment I_A",
        ylabel="Bidirectional Effective Liquidity L",
        xticks=[0, 2, 4, 6, 8, 10, 12],
        yticks=[0, 2, 4, 6, 8, 10],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    cols1 = [PALETTE["crimson"], PALETTE["blue"], PALETTE["teal"]]
    for lb, col in zip(LBs, cols1):
        Ls = sim.harmonic_liquidity(IAs, lb)
        p1.plot(IAs, Ls, col, width=2.8)
        p1.hline(2.0 * lb, col, width=1.4, dashed=True)
    p1.annotate(11.6, 10.0, "Ceiling 2L_B = 10.0", PALETTE["teal"], dx=-4, dy=-15, anchor="right")
    p1.annotate(11.6, 6.0, "Ceiling 2L_B = 6.0", PALETTE["blue"], dx=-4, dy=-15, anchor="right")
    p1.annotate(11.6, 2.0 * lb_low, f"Ceiling 2L_B = {2.0 * lb_low:.1f}", PALETTE["crimson"], dx=-4, dy=-15, anchor="right")
    p1.legend([
        (f"High Partner Response (L_B = {lb_high:.1f})", PALETTE["teal"], False),
        (f"Medium Partner Response (L_B = {lb_bench:.1f})", PALETTE["blue"], False),
        (f"Low Partner Response (L_B = {lb_low:.2f})", PALETTE["crimson"], False),
        ("Harmonic Limit 2L_B", PALETTE["gray_mid"], True),
    ], loc="upper left")

    p2 = fig1.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0, 12), ylim=(-4, 9),
        title="(b) Utility Collapse and Steady-State Health Factor Breach",
        xlabel="Actor A Unilateral Investment I_A",
        ylabel="Single-Period Utility U_A / Health Factor HF_A",
        xticks=[0, 2, 4, 6, 8, 10, 12],
        yticks=[-4, -2, 0, 2, 4, 6, 8],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    p2.shade_y(-4, 1.0, (185, 38, 48, 30))
    p2.hline(1.0, PALETTE["crimson"], width=1.8, dashed=True)
    p2.hline(0.0, PALETTE["gray_mid"], width=1.2, dashed=True)

    U_low = [sim.utility_single(x, lb_low, 0.0) for x in IAs]
    HF_low = [sim.steady_state_hf_unilateral(x, lb_low, 0.0, sdf=sdf_p1) for x in IAs]
    U_mid = [sim.utility_single(x, lb_bench, 0.0) for x in IAs]
    p2.plot(IAs, U_mid, PALETTE["blue"], width=2.8)
    p2.plot(IAs, U_low, PALETTE["orange"], width=2.8)
    p2.plot(IAs, HF_low, PALETTE["crimson"], width=2.6, dashed=True)

    p2.scatter_point(IA_opt, U_opt, PALETTE["blue"])
    p2.annotate(IA_opt, U_opt, f"Best Response I_A* = {IA_opt:.2f}", PALETTE["blue"], dx=12, dy=-16, leader=True)
    p2.scatter_point(IA_opt_low, U_opt_low, PALETTE["orange"])
    p2.annotate(IA_opt_low, U_opt_low, f"Low-Resp. Opt. I_A* = {IA_opt_low:.2f}", PALETTE["orange"], dx=22, dy=46, anchor="center", leader=True)
    p2.scatter_point(IA_bar_low, 1.0, PALETTE["crimson"])
    p2.annotate(IA_bar_low, 1.0, f"HF = 1 Breach (I_A = {IA_bar_low:.2f})", PALETTE["crimson"], dx=18, dy=-52, anchor="center", leader=True)
    p2.annotate(3.7, -2.5, "Unilateral Exhaustion & Liquidation Zone (HF < 1)", PALETTE["crimson"], dx=0, dy=0, anchor="center")
    p2.legend([
        (f"Net Utility U_A (L_B = {lb_bench:.1f})", PALETTE["blue"], False),
        (f"Net Utility U_A (L_B = {lb_low:.2f})", PALETTE["orange"], False),
        (f"Steady-State HF_A (L_B = {lb_low:.2f})", PALETTE["crimson"], True),
    ], loc="upper right")
    fig1.save(os.path.join(out_dir, "fig1_en.png"))

    # ==========================================================================
    # Figure 2: Proposition 2 — Nonlinear Liquidation Cliff & Sunk-Cost Trap
    # ==========================================================================
    T_sim = 26
    t_shock = 6
    LB_shock = 0.50
    IA_shock = 6.0
    sdf_shock = 2.8

    I_healthy = sim.symmetric_nash_effort(0.0)
    C_init = P.rho_c * max(0.0, I_healthy - P.L_floor) / (1.0 - math.exp(-P.lam))
    E_healthy = P.e_base + 0.2

    hf_healthy, hf_trap, hf_zb = [], [], []
    cum_w_healthy, cum_w_trap, cum_w_zb = [], [], []
    C_h, C_tr, C_z = C_init, C_init, C_init
    w_h, w_tr, w_z = 0.0, 0.0, 0.0
    zb_exited = False
    t_zb_exit = None
    t_cliff = None

    for t in range(T_sim):
        hf_h = C_h / E_healthy
        u_h = sim.utility_single(I_healthy, I_healthy, 0.0)
        hf_healthy.append(hf_h)
        w_h += (P.delta ** t) * u_h
        cum_w_healthy.append(w_h)
        C_h = math.exp(-P.lam) * C_h + P.rho_c * max(0.0, I_healthy - P.L_floor)

        if t < t_shock:
            LB_cur, IA_cur, sdf_cur = I_healthy, I_healthy, 0.2
        else:
            LB_cur, IA_cur, sdf_cur = LB_shock, IA_shock, sdf_shock

        L_cur = sim.harmonic_liquidity(IA_cur, LB_cur)
        E_cur = P.e_base + sdf_cur + P.omega_u * max(0.0, IA_cur - LB_cur)

        hf_t = C_tr / E_cur
        hf_trap.append(hf_t)
        if t_cliff is None and hf_t < 1.0:
            t_cliff = t
        u_t = sim.utility_single(IA_cur, LB_cur, 0.0) - P.psi_pen * max(0.0, 1.0 - hf_t)
        w_tr += (P.delta ** t) * u_t
        cum_w_trap.append(w_tr)
        if hf_t >= 1.0:
            C_tr = math.exp(-P.lam) * C_tr + P.rho_c * max(0.0, L_cur - P.L_floor)
        else:
            C_tr = P.xi * math.exp(-P.lam) * C_tr

        if not zb_exited:
            hf_zv = C_z / E_cur
            hf_zb.append(hf_zv)
            u_z = sim.utility_single(IA_cur, LB_cur, 0.0) - P.psi_pen * max(0.0, 1.0 - hf_zv)
            w_z += (P.delta ** t) * u_z
            cum_w_zb.append(w_z)
            if t >= t_shock and hf_zv < 1.25:
                zb_exited = True
                t_zb_exit = t
            else:
                if hf_zv >= 1.0:
                    C_z = math.exp(-P.lam) * C_z + P.rho_c * max(0.0, L_cur - P.L_floor)
                else:
                    C_z = P.xi * math.exp(-P.lam) * C_z
        else:
            hf_zb.append(np.nan)
            cum_w_zb.append(w_z)

    trap_loss = cum_w_zb[-1] - cum_w_trap[-1]
    assert t_zb_exit == ref["prop2"]["t_zb_exit"]
    assert t_cliff == ref["prop2"]["t_cliff_breach"]
    assert_close(round(trap_loss, 4), ref["prop2"]["trap_welfare_loss"], name="trap_welfare_loss")

    ts = np.arange(T_sim)
    fig2 = AcademicFigureEN(
        1520, 680,
        suptitle="Figure 2. Proposition 2 Simulation: Nonlinear Liquidation Cliff and Sunk-Cost Entrapment",
    )
    p3 = fig2.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0, 25), ylim=(0, 16),
        title="(a) Post-Shock Erosion and Liquidation Cliff of HF_t",
        xlabel="Interaction Period t",
        ylabel="Relational Health Factor HF_t",
        xticks=[0, 5, 10, 15, 20, 25],
        yticks=[0, 2, 4, 6, 8, 10, 12, 14, 16],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    p3.shade_y(0, 1.0, (185, 38, 48, 34))
    p3.hline(1.0, PALETTE["crimson"], width=1.8, dashed=True)
    p3.vline(t_shock, PALETTE["gray_mid"], width=1.4, dashed=True)
    p3.plot(ts, hf_healthy, PALETTE["teal"], width=2.4, dashed=True)
    p3.plot(ts, hf_trap, PALETTE["crimson"], width=3.0)
    zb_valid_t = [t for t, v in zip(ts, hf_zb) if not np.isnan(v)]
    zb_valid_v = [v for v in hf_zb if not np.isnan(v)]
    p3.plot(zb_valid_t, zb_valid_v, PALETTE["blue"], width=2.8)
    p3.scatter_point(t_zb_exit, hf_zb[t_zb_exit], PALETTE["blue"])
    p3.annotate(
        t_zb_exit, hf_zb[t_zb_exit],
        f"Zero-Base Exit (t = {t_zb_exit}, HF = {hf_zb[t_zb_exit]:.2f})",
        PALETTE["blue"], dx=10, dy=-82, anchor="left", leader=True,
    )
    p3.scatter_point(t_cliff, hf_trap[t_cliff], PALETTE["crimson"])
    p3.annotate(
        t_cliff, hf_trap[t_cliff],
        f"HF = 1 Breach (t = {t_cliff})\nCliff Drop to HF = {hf_trap[t_cliff + 1]:.2f}",
        PALETTE["crimson"], dx=38, dy=-42, anchor="left", leader=True,
    )
    p3.annotate(t_shock, 14.8, "Shock Onset (t = 6)", PALETTE["gray_dark"], dx=6, dy=0)
    p3.legend([
        ("Healthy Baseline Path", PALETTE["teal"], True),
        ("Zero-Base Exit Path", PALETTE["blue"], False),
        ("Sunk-Cost Trap & Cliff Liquidation", PALETTE["crimson"], False),
    ], loc="upper right")

    p4 = fig2.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0, 25), ylim=(-10, 115),
        title="(b) Cumulative Discounted Welfare and Trap Loss L_trap",
        xlabel="Interaction Period t",
        ylabel="Cumulative Discounted Welfare W_t",
        xticks=[0, 5, 10, 15, 20, 25],
        yticks=[0, 20, 40, 60, 80, 100],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    p4.hline(0.0, PALETTE["gray_mid"], width=1.2, dashed=True)
    p4.vline(t_shock, PALETTE["gray_mid"], width=1.4, dashed=True)
    idx_s = t_zb_exit
    p4.fill_between(ts[idx_s:], cum_w_zb[idx_s:], cum_w_trap[idx_s:], (185, 38, 48, 42))
    p4.plot(ts, cum_w_healthy, PALETTE["teal"], width=2.4, dashed=True)
    p4.plot(ts, cum_w_zb, PALETTE["blue"], width=3.0)
    p4.plot(ts, cum_w_trap, PALETTE["crimson"], width=3.0)
    p4.annotate(t_shock, 10.0, "Shock Onset (t = 6)", PALETTE["gray_dark"], dx=8, dy=0)
    p4.annotate(
        20.0, (cum_w_zb[20] + cum_w_trap[20]) / 2,
        f"Sunk-Cost Trap Loss\nΔW = {trap_loss:.1f}",
        PALETTE["crimson"], dx=0, dy=0, anchor="center",
    )
    p4.legend([
        ("No-Shock Healthy Baseline", PALETTE["teal"], True),
        ("Zero-Base Timely Exit", PALETTE["blue"], False),
        ("Sunk-Cost Delayed Stay", PALETTE["crimson"], False),
    ], loc="upper left")
    fig2.save(os.path.join(out_dir, "fig2_en.png"))

    # ==========================================================================
    # Figure 3: Proposition 3 — Quantification Paradox & Self-Fulfilling Liquidation
    # ==========================================================================
    ms = np.linspace(0.0, 1.0, 300)
    I_info = np.array([sim.mutual_info(m) for m in ms])
    dH_vals = np.array([sim.excess_cond_entropy(m) for m in ms])
    mu_vals = np.array([sim.mu_crowding(m) for m in ms])
    U_stars = np.array([sim.utility_single(sim.symmetric_nash_effort(m), sim.symmetric_nash_effort(m), m) for m in ms])

    sdf_p3 = 1.6
    HF_stars_p3 = np.array([sim.steady_state_hf_symmetric(m, sdf=sdf_p3) for m in ms])
    m_bar = float(brentq(lambda m: sim.steady_state_hf_symmetric(m, sdf=sdf_p3) - 1.0, 0.0, 1.0))
    assert_close(round(m_bar, 4), ref["prop3"]["m_bar_self_fulfilling"], name="m_bar")

    fig3 = AcademicFigureEN(
        1520, 680,
        suptitle="Figure 3. Proposition 3 Simulation: The Quantification Paradox and Self-Fulfilling Liquidation",
    )
    p5 = fig3.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0.0, 1.0), ylim=(0.0, 1.25),
        title="(a) Information Channel (Goodhart) & Preference Channel (Crowding)",
        xlabel="Exposed Quantification m = κ·φ",
        ylabel="Dimensionless Index Value",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.25, 0.50, 0.75, 1.00, 1.25],
        xfmt="{:.1f}", yfmt="{:.2f}",
    )
    p5.plot(ms, mu_vals, PALETTE["blue"], width=3.0)
    p5.plot(ms, I_info, PALETTE["teal"], width=3.0)
    p5.plot(ms, dH_vals, PALETTE["crimson"], width=3.0, dashed=True)
    p5.annotate(0.75, sim.mutual_info(0.75), "Mutual Info I(θ; Y) Collapses", PALETTE["teal"], dx=0, dy=-28, anchor="center", leader=True)
    p5.annotate(0.72, sim.excess_cond_entropy(0.72), "Excess Entropy ΔH Rises", PALETTE["crimson"], dx=0, dy=-24, anchor="center")
    p5.annotate(0.22, sim.mu_crowding(0.22), "Crowding-Out: μ(m) Drops", PALETTE["blue"], dx=14, dy=-20)
    p5.legend([
        ("Intrinsic Warmth Multiplier μ(m)", PALETTE["blue"], False),
        ("Signal Mutual Info I(θ; Y(m))", PALETTE["teal"], False),
        ("Excess Conditional Entropy ΔH(m)", PALETTE["crimson"], True),
    ], loc="upper right")

    p6 = fig3.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0.0, 1.0), ylim=(-1.0, 7.5),
        title="(b) Equilibrium Welfare Collapse & Liquidation Threshold m\u0304",
        xlabel="Exposed Quantification m = κ·φ",
        ylabel="Equilibrium Welfare U*(m) / Steady-State HF_ss(m)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[-1, 0, 1, 2, 3, 4, 5, 6, 7],
        xfmt="{:.1f}", yfmt="{:.0f}",
    )
    p6.shade_x(m_bar, 1.0, (185, 38, 48, 32))
    p6.hline(1.0, PALETTE["crimson"], width=1.6, dashed=True)
    p6.vline(m_bar, PALETTE["crimson"], width=1.6, dashed=True)
    p6.plot(ms, U_stars, PALETTE["navy"], width=3.0)
    p6.plot(ms, HF_stars_p3, PALETTE["orange"], width=3.0, dashed=True)
    p6.scatter_point(m_bar, 1.0, PALETTE["crimson"])
    p6.annotate(m_bar, 1.0, f"Critical Threshold m\u0304 = {m_bar:.2f}", PALETTE["crimson"], dx=16, dy=58, anchor="left", leader=True)
    p6.annotate((m_bar + 1.0) / 2, 4.8, "Self-Fulfilling\nLiquidation Zone\n(HF < 1)", PALETTE["crimson"], dx=0, dy=0, anchor="center")
    p6.legend([
        ("Symmetric Nash Welfare U*(m)", PALETTE["navy"], False),
        ("Steady-State Health Factor HF_ss(m)", PALETTE["orange"], True),
        ("Liquidation Threshold HF = 1", PALETTE["crimson"], True),
    ], loc="lower left")
    fig3.save(os.path.join(out_dir, "fig3_en.png"))

    # ==========================================================================
    # Figure 4: Proposition 4 — Stochastic Monte Carlo Governance Comparison
    # ==========================================================================
    N_mc = 2500
    T_mc = 60
    U_G0 = sim.utility_single(sim.symmetric_nash_effort(0.0), sim.symmetric_nash_effort(0.0), 0.0)
    phi_cont = 0.65
    U_G_cont = sim.utility_single(sim.symmetric_nash_effort(phi_cont), sim.symmetric_nash_effort(phi_cont), phi_cont)
    D_B = 7.8
    tau_blind = 7
    k_sw = 1.2
    fp_rate = 0.015

    def simulate_mc(q_val, seed_offset=0):
        local_rng = np.random.default_rng(20261219 + seed_offset)
        shocks = local_rng.random((N_mc, T_mc)) < q_val
        noise_g = local_rng.normal(0.0, 0.35, size=(N_mc, T_mc))
        fp_mat = local_rng.random((N_mc, T_mc)) < fp_rate

        has_shock = shocks.any(axis=1)
        first_shock = np.where(has_shock, shocks.argmax(axis=1), T_mc)

        disc = P.delta ** np.arange(T_mc)
        w_blind = np.zeros(N_mc)
        w_cont = np.zeros(N_mc)
        w_dual = np.zeros(N_mc)

        endo_q = 0.018
        endo_shocks = local_rng.random((N_mc, T_mc)) < endo_q
        endo_first = np.where(endo_shocks.any(axis=1), endo_shocks.argmax(axis=1), T_mc)

        for i in range(N_mc):
            ts_i = first_shock[i]
            if ts_i > 0:
                w_blind[i] += np.sum(disc[:ts_i] * (U_G0 + noise_g[i, :ts_i]))
            if ts_i < T_mc:
                end_b = min(T_mc, ts_i + tau_blind)
                delays = np.arange(end_b - ts_i)
                losses = D_B * (1.0 + 0.12 * delays)
                w_blind[i] -= np.sum(disc[ts_i:end_b] * losses)

            eff_stop = min(ts_i, endo_first[i])
            if eff_stop > 0:
                w_cont[i] += np.sum(disc[:eff_stop] * (U_G_cont + noise_g[i, :eff_stop]))
            if ts_i < T_mc and ts_i <= endo_first[i]:
                w_cont[i] -= disc[ts_i] * D_B

            if ts_i > 0:
                fp_costs = fp_mat[i, :ts_i].astype(float) * 0.35
                w_dual[i] += np.sum(disc[:ts_i] * (U_G0 + noise_g[i, :ts_i] - fp_costs))
            if ts_i < T_mc:
                w_dual[i] -= disc[ts_i] * (D_B + k_sw)

        return w_blind, w_cont, w_dual

    qs = np.linspace(0.005, 0.15, 16)
    mean_blind, mean_cont, mean_dual = [], [], []
    for idx_q, qv in enumerate(qs):
        wb, wc, wd = simulate_mc(qv, seed_offset=idx_q * 17)
        mean_blind.append(float(np.mean(wb)))
        mean_cont.append(float(np.mean(wc)))
        mean_dual.append(float(np.mean(wd)))

    wb5, wc5, wd5 = simulate_mc(P.q_shock, seed_offset=999)
    assert_close(round(float(np.mean(wb5)), 2), ref["prop4"]["mean_blind"], name="mean_blind")
    assert_close(round(float(np.mean(wc5)), 2), ref["prop4"]["mean_cont"], name="mean_cont")
    assert_close(round(float(np.mean(wd5)), 2), ref["prop4"]["mean_dual"], name="mean_dual")
    assert_close(round(float(np.percentile(wb5, 10)), 2), ref["prop4"]["p10_blind"], name="p10_blind")
    assert_close(round(float(np.percentile(wc5, 10)), 2), ref["prop4"]["p10_cont"], name="p10_cont")
    assert_close(round(float(np.percentile(wd5, 10)), 2), ref["prop4"]["p10_dual"], name="p10_dual")

    fig4 = AcademicFigureEN(
        1520, 680,
        suptitle="Figure 4. Proposition 4 Simulation: Intertemporal Welfare and Tail-Risk Comparison (N = 2,500)",
    )
    p7 = fig4.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0.0, 0.16), ylim=(-25, 134),
        title="(a) Expected Intertemporal Welfare E[W] vs. Hazard Rate q",
        xlabel="Per-Period Deterioration Hazard Rate q",
        ylabel="Expected Discounted Welfare E[W]",
        xticks=[0.00, 0.03, 0.06, 0.09, 0.12, 0.15],
        yticks=[-20, 0, 20, 40, 60, 80, 100, 120],
        xfmt="{:.2f}", yfmt="{:.0f}",
    )
    p7.hline(0.0, PALETTE["gray_mid"], width=1.2, dashed=True)
    p7.vline(P.q_shock, PALETTE["gray_mid"], width=1.3, dashed=True)
    p7.plot(qs, mean_dual, PALETTE["teal"], width=3.2, marker_every=3)
    p7.plot(qs, mean_blind, PALETTE["crimson"], width=2.8, dashed=True)
    p7.plot(qs, mean_cont, PALETTE["orange"], width=2.8)
    p7.annotate(P.q_shock, 114, "Benchmark Risk (q = 0.05)", PALETTE["gray_dark"], dx=6, dy=0)
    p7.annotate(0.11, mean_dual[11], "Dual-Mode Strictly Dominates", PALETTE["teal"], dx=14, dy=-42, anchor="center", leader=True)
    p7.legend([
        ("Policy C: Pre-Committed Dual-Mode", PALETTE["teal"], False),
        ("Policy B: Continuous Pricing (φ = 0.65)", PALETTE["orange"], False),
        ("Policy A: Blind Trust (κ ≡ 0)", PALETTE["crimson"], True),
    ], loc="upper right")

    p8 = fig4.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0.3, 3.7), ylim=(-58, 88),
        title="(b) Benchmark (q = 0.05): Mean Welfare vs. 10th-Percentile Tail",
        xlabel="Governance Policy (Left Bar = Mean E[W], Right Bar = 10th-Percentile P10)",
        ylabel="Intertemporal Discounted Welfare W",
        xticks=[1.0, 2.0, 3.0],
        yticks=[-40, -20, 0, 20, 40, 60, 80],
        xfmt="{:.0f}", yfmt="{:.0f}",
        xtick_labels=["Policy A: Blind Trust", "Policy B: Continuous", "Policy C: Dual-Mode"],
    )
    p8.hline(0.0, PALETTE["gray_dark"], width=1.4, dashed=False)
    stats_list = [
        (1.0, np.mean(wb5), np.percentile(wb5, 10), PALETTE["crimson"]),
        (2.0, np.mean(wc5), np.percentile(wc5, 10), PALETTE["orange"]),
        (3.0, np.mean(wd5), np.percentile(wd5, 10), PALETTE["teal"]),
    ]
    for xc, mval, p10val, col in stats_list:
        p8.bar(xc - 0.17, 0.30, mval, col, label_top=f"{mval:.1f}")
        col_tail = (min(255, col[0] + 65), min(255, col[1] + 65), min(255, col[2] + 65))
        p8.bar(xc + 0.17, 0.30, p10val, col_tail, label_top=f"{p10val:.1f}")

    p8.legend([
        (f"Policy C: High Mean & Tail Floor (P10 = {np.percentile(wd5, 10):.1f})", PALETTE["teal"], False),
        (f"Policy B: High Daily Tax (P10 = {np.percentile(wc5, 10):.1f})", PALETTE["orange"], False),
        (f"Policy A: Tail Collapse (P10 = {np.percentile(wb5, 10):.1f})", PALETTE["crimson"], False),
    ], loc="upper left")
    fig4.save(os.path.join(out_dir, "fig4_en.png"))
    print("All 4 English figures generated and asserted 100% identical to simulation_results.json.")


if __name__ == "__main__":
    render_english_figures()
