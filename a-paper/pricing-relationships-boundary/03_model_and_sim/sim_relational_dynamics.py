"""
Numerical Simulations and Publication-Grade Figure Generator for:
"Can Interpersonal Relationships Be Optimally Priced?
 The Applicability Boundaries of Economic Rationality, Goodhart's Law, and Relational Alienation"

Dependencies: numpy, scipy, pillow (no matplotlib required).
All equations strictly match 03_model_and_sim/model_derivation.md.
"""

import json
import math
import os
from dataclasses import dataclass
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from PIL import Image, ImageDraw, ImageFont

# ==============================================================================
# 1. Model Parameters & Core Equations
# ==============================================================================

@dataclass
class ModelParams:
    r: float = 6.0          # Utility return scale: R(L) = r * ln(1 + L)
    c: float = 0.25         # Convex time cost: C(I) = 0.5 * c * I^2
    mu_min: float = 0.40    # Floor of motivational crowding-out multiplier
    eta: float = 2.8        # Crowding-out decay speed
    alpha: float = 0.70     # Goodhart signal weight shift
    beta: float = 3.5       # Adversarial gaming noise variance factor
    sigma_theta: float = 1.0
    sigma_eps: float = 0.45
    sigma_g: float = 1.0
    gamma: float = 1.6      # Psychological cost of excess conditional entropy
    lam: float = 0.12       # Emotional capital natural decay rate
    rho_c: float = 0.85     # Emotional capital replenishment rate
    L_floor: float = 1.2    # Minimum liquidity to generate net positive replenishment
    e_base: float = 0.8     # Baseline relational friction
    omega_u: float = 0.65   # Unilateral over-investment drain weight
    omega_m: float = 1.4    # Exposed quantification relational friction weight
    xi: float = 0.20        # Liquidation cliff survival ratio when HF < 1
    psi_pen: float = 6.0    # Per-period liquidation/burnout penalty slope
    delta: float = 0.95     # Discount factor
    q_shock: float = 0.05   # Benchmark exogenous shock probability per period
    theta_sc: float = 1.5   # Sunk-cost anchoring bias weight


P = ModelParams()


def harmonic_liquidity(LA, LB):
    return 2.0 * LA * LB / np.maximum(LA + LB, 1e-12)


def mu_crowding(m, p=P):
    return p.mu_min + (1.0 - p.mu_min) * np.exp(-p.eta * m)


def snr_goodhart(m, p=P):
    w = 1.0 - p.alpha * m
    return (w ** 2 * p.sigma_theta ** 2) / (p.sigma_eps ** 2 + p.beta * (m ** 2) * p.sigma_g ** 2)


def mutual_info(m, p=P):
    return 0.5 * np.log(1.0 + snr_goodhart(m, p))


def excess_cond_entropy(m, p=P):
    return 0.5 * np.log((1.0 + snr_goodhart(0.0, p)) / (1.0 + snr_goodhart(m, p)))


def utility_single(IA, LB, m, p=P):
    L = harmonic_liquidity(IA, LB)
    return mu_crowding(m, p) * p.r * np.log(1.0 + L) - p.gamma * excess_cond_entropy(m, p) - 0.5 * p.c * (IA ** 2)


def symmetric_nash_effort(m, p=P):
    # FOC: 0.5 * mu(m) * r / (1 + I) - c * I = 0  =>  c*I^2 + c*I - 0.5*mu(m)*r = 0
    rhs = 0.5 * mu_crowding(m, p) * p.r
    return (-p.c + math.sqrt(p.c ** 2 + 4.0 * p.c * rhs)) / (2.0 * p.c)


def steady_state_hf_unilateral(IA, LB, m=0.0, sdf=0.2, p=P):
    L = harmonic_liquidity(IA, LB)
    C_ss = p.rho_c * mu_crowding(m, p) * max(0.0, L - p.L_floor) / (1.0 - math.exp(-p.lam))
    E_act = p.e_base + sdf + p.omega_u * max(0.0, IA - LB) + p.omega_m * m
    return C_ss / E_act


def steady_state_hf_symmetric(m, sdf=0.2, p=P):
    I_star = symmetric_nash_effort(m, p)
    C_ss = p.rho_c * mu_crowding(m, p) * max(0.0, I_star - p.L_floor) / (1.0 - math.exp(-p.lam))
    E_act = p.e_base + sdf + p.omega_m * m
    return C_ss / E_act


# ==============================================================================
# 2. High-DPI Supersampled Academic Plot Engine (Pillow)
# ==============================================================================

FONT_ZH_PATH = r"C:\Windows\Fonts\msyh.ttc"
FONT_EN_PATH = r"C:\Windows\Fonts\arial.ttf"

# Academic Okabe-Ito / Nature-inspired colorblind-safe palette
PALETTE = {
    "navy": (27, 54, 93),
    "blue": (0, 114, 178),
    "teal": (0, 158, 115),
    "orange": (213, 94, 0),
    "amber": (230, 159, 0),
    "crimson": (185, 38, 48),
    "purple": (122, 81, 149),
    "gray_dark": (55, 65, 81),
    "gray_mid": (120, 130, 145),
    "gray_grid": (226, 232, 240),
    "bg_panel": (252, 253, 255),
    "white": (255, 255, 255),
}


def load_font(size, bold=False):
    # Use Microsoft YaHei (index 1 is bold in msyh.ttc if available, index 0 regular)
    try:
        idx = 1 if bold else 0
        return ImageFont.truetype(FONT_ZH_PATH, size=size, index=idx)
    except Exception:
        try:
            return ImageFont.truetype(FONT_ZH_PATH, size=size)
        except Exception:
            return ImageFont.truetype(FONT_EN_PATH, size=size)


class AcademicFigure:
    """2x supersampled crisp two-panel academic figure builder."""

    def __init__(self, width=1500, height=680, suptitle="", scale=2):
        self.W = width * scale
        self.H = height * scale
        self.S = scale
        # RGB base + RGBA draw enables true native Pillow alpha compositing!
        self.img = Image.new("RGB", (self.W, self.H), (255, 255, 255))
        self.draw = ImageDraw.Draw(self.img, "RGBA")
        self.f_super = load_font(22 * scale, bold=True)
        self.f_title = load_font(16 * scale, bold=True)
        self.f_label = load_font(13 * scale, bold=False)
        self.f_tick = load_font(11 * scale, bold=False)
        self.f_legend = load_font(11 * scale, bold=False)
        self.f_annot = load_font(11 * scale, bold=True)

        if suptitle:
            self._draw_text_centered(self.W // 2, int(28 * scale), suptitle, self.f_super, PALETTE["navy"])

    def _measure_text(self, text, font):
        clean = text.replace("\u0304", "")
        bbox = self.draw.textbbox((0, 0), clean, font=font)
        return bbox[2] - bbox[0], bbox[3] - bbox[1], bbox

    def _draw_text_rich(self, x, y, text, font, color):
        """Draw text supporting combining macron (\u0304) as a crisp vector overbar."""
        if "\u0304" not in text:
            self.draw.text((x, y), text, font=font, fill=color)
            return
        cur_x = x
        i = 0
        while i < len(text):
            ch = text[i]
            has_bar = (i + 1 < len(text) and text[i + 1] == "\u0304")
            self.draw.text((cur_x, y), ch, font=font, fill=color)
            ch_bb = self.draw.textbbox((cur_x, y), ch, font=font)
            adv = self.draw.textlength(ch, font=font)
            if has_bar:
                bar_y = ch_bb[1] - max(2, int(2.2 * self.S))
                bar_w = max(1, int(1.5 * self.S))
                self.draw.line([(ch_bb[0], bar_y), (ch_bb[2], bar_y)], fill=color, width=bar_w)
                i += 2
            else:
                i += 1
            cur_x += adv

    def _draw_text_centered(self, cx, cy, text, font, color):
        tw, th, bbox = self._measure_text(text, font)
        self._draw_text_rich(cx - tw / 2, cy - th / 2 - bbox[1] * 0.25, text, font, color)

    def _draw_text_right(self, rx, cy, text, font, color):
        tw, th, bbox = self._measure_text(text, font)
        self._draw_text_rich(rx - tw, cy - th / 2 - bbox[1] * 0.25, text, font, color)

    def _draw_rotated_ylabel(self, x_center, y_center, text, font, color):
        bbox = self.draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0] + 16, bbox[3] - bbox[1] + 16
        txt_img = Image.new("RGBA", (tw, th), (255, 255, 255, 0))
        d = ImageDraw.Draw(txt_img)
        d.text((8, 8 - bbox[1]), text, font=font, fill=color)
        rot = txt_img.rotate(90, expand=True)
        self.img.paste(rot, (int(x_center - rot.width / 2), int(y_center - rot.height / 2)), rot)

    def create_panel(self, box, xlim, ylim, title="", xlabel="", ylabel="", xticks=None, yticks=None,
                     xfmt="{:.1f}", yfmt="{:.1f}", xtick_labels=None):
        # box = (x0, y0, x1, y1) in 1x coords
        S = self.S
        pbox = (int(box[0] * S), int(box[1] * S), int(box[2] * S), int(box[3] * S))
        return Panel(self, pbox, xlim, ylim, title, xlabel, ylabel, xticks, yticks, xfmt, yfmt, xtick_labels)

    def save(self, path):
        out = self.img.resize((self.W // self.S, self.H // self.S), Image.Resampling.LANCZOS)
        out.save(path, dpi=(300, 300))


class Panel:
    def __init__(self, fig: AcademicFigure, box, xlim, ylim, title, xlabel, ylabel, xticks, yticks, xfmt, yfmt,
                 xtick_labels=None):
        self.fig = fig
        self.draw = fig.draw
        self.S = fig.S
        self.x0, self.y0, self.x1, self.y1 = box
        self.xlim = xlim
        self.ylim = ylim
        self.xfmt = xfmt
        self.yfmt = yfmt

        # Panel background
        self.draw.rectangle([self.x0, self.y0, self.x1, self.y1], fill=PALETTE["bg_panel"])

        # Grid and ticks
        if xticks is None:
            xticks = np.linspace(xlim[0], xlim[1], 6)
        if yticks is None:
            yticks = np.linspace(ylim[0], ylim[1], 6)
        self.xticks = xticks
        self.yticks = yticks

        for idx_x, xt in enumerate(xticks):
            px = self.mx(xt)
            self.draw.line([(px, self.y0), (px, self.y1)], fill=PALETTE["gray_grid"], width=max(1, self.S))
            self.draw.line([(px, self.y1), (px, self.y1 + 5 * self.S)], fill=PALETTE["gray_dark"], width=max(1, self.S))
            lbl = xtick_labels[idx_x] if xtick_labels is not None else xfmt.format(xt)
            fig._draw_text_centered(px, self.y1 + 18 * self.S, lbl, fig.f_tick, PALETTE["gray_dark"])

        for yt in yticks:
            py = self.my(yt)
            self.draw.line([(self.x0, py), (self.x1, py)], fill=PALETTE["gray_grid"], width=max(1, self.S))
            self.draw.line([(self.x0 - 5 * self.S, py), (self.x0, py)], fill=PALETTE["gray_dark"], width=max(1, self.S))
            fig._draw_text_right(self.x0 - 10 * self.S, py, yfmt.format(yt), fig.f_tick, PALETTE["gray_dark"])

        # Spines (left + bottom bold, top + right subtle)
        self.draw.line([(self.x0, self.y0), (self.x1, self.y0)], fill=(200, 208, 218), width=max(1, self.S))
        self.draw.line([(self.x1, self.y0), (self.x1, self.y1)], fill=(200, 208, 218), width=max(1, self.S))
        self.draw.line([(self.x0, self.y0), (self.x0, self.y1)], fill=PALETTE["gray_dark"], width=int(1.8 * self.S))
        self.draw.line([(self.x0, self.y1), (self.x1, self.y1)], fill=PALETTE["gray_dark"], width=int(1.8 * self.S))

        if title:
            fig._draw_text_centered((self.x0 + self.x1) // 2, self.y0 - 20 * self.S, title, fig.f_title, PALETTE["navy"])
        if xlabel:
            fig._draw_text_centered((self.x0 + self.x1) // 2, self.y1 + 44 * self.S, xlabel, fig.f_label, PALETTE["gray_dark"])
        if ylabel:
            fig._draw_rotated_ylabel(self.x0 - 56 * self.S, (self.y0 + self.y1) // 2, ylabel, fig.f_label, PALETTE["gray_dark"])

    def mx(self, x):
        return self.x0 + (x - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.x1 - self.x0)

    def my(self, y):
        return self.y1 - (y - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.y1 - self.y0)

    def clip_pt(self, x, y):
        return (
            max(self.x0, min(self.x1, self.mx(x))),
            max(self.y0, min(self.y1, self.my(y))),
        )

    def shade_x(self, x_start, x_end, rgba):
        px0 = max(self.x0, self.mx(x_start))
        px1 = min(self.x1, self.mx(x_end))
        if px1 > px0:
            self.draw.rectangle([px0, self.y0, px1, self.y1], fill=rgba)

    def shade_y(self, y_start, y_end, rgba):
        py0 = max(self.y0, self.my(y_end))
        py1 = min(self.y1, self.my(y_start))
        if py1 > py0:
            self.draw.rectangle([self.x0, py0, self.x1, py1], fill=rgba)

    def fill_between(self, xs, y1s, y2s, rgba):
        pts_top = [self.clip_pt(x, y) for x, y in zip(xs, y1s)]
        pts_bot = [self.clip_pt(x, y) for x, y in zip(reversed(xs), reversed(y2s))]
        self.draw.polygon(pts_top + pts_bot, fill=rgba)

    def hline(self, y, color, width=1.6, dashed=True):
        py = self.my(y)
        if py < self.y0 or py > self.y1:
            return
        self._draw_segment(self.x0, py, self.x1, py, color, width, dashed)

    def vline(self, x, color, width=1.6, dashed=True):
        px = self.mx(x)
        if px < self.x0 or px > self.x1:
            return
        self._draw_segment(px, self.y0, px, self.y1, color, width, dashed)

    def _draw_segment(self, x0, y0, x1, y1, color, width, dashed):
        w = max(1, int(width * self.S))
        if not dashed:
            self.draw.line([(x0, y0), (x1, y1)], fill=color, width=w)
            return
        dist = math.hypot(x1 - x0, y1 - y0)
        if dist < 1e-6:
            return
        dash_len = 8 * self.S
        gap_len = 5 * self.S
        step = dash_len + gap_len
        n = int(dist / step) + 1
        ux, uy = (x1 - x0) / dist, (y1 - y0) / dist
        for k in range(n):
            s0 = k * step
            s1 = min(dist, s0 + dash_len)
            if s1 > s0:
                self.draw.line([(x0 + ux * s0, y0 + uy * s0), (x0 + ux * s1, y0 + uy * s1)], fill=color, width=w)

    def plot(self, xs, ys, color, width=2.8, dashed=False, marker_every=None):
        # Split into contiguous in-range segments with exact y-boundary interpolation
        # so out-of-range curves exit cleanly instead of dragging flat along the axis spine.
        ylo, yhi = self.ylim[0], self.ylim[1]
        xlo, xhi = self.xlim[0], self.xlim[1]
        segments = []
        cur_seg = []

        def _interp_y(x0, y0, x1, y1, yb):
            t = (yb - y0) / (y1 - y0) if abs(y1 - y0) > 1e-12 else 0.0
            return x0 + t * (x1 - x0), yb

        pairs = [(float(x), float(y)) for x, y in zip(xs, ys) if xlo <= x <= xhi and not np.isnan(y)]
        for i, (x, y) in enumerate(pairs):
            in_y = (ylo <= y <= yhi)
            if i > 0:
                px, py = pairs[i - 1]
                prev_in = (ylo <= py <= yhi)
                if prev_in and not in_y:
                    yb = ylo if y < ylo else yhi
                    ix, iy = _interp_y(px, py, x, y, yb)
                    cur_seg.append((self.mx(ix), self.my(iy)))
                    segments.append(cur_seg)
                    cur_seg = []
                    continue
                elif not prev_in and in_y:
                    yb = ylo if py < ylo else yhi
                    ix, iy = _interp_y(px, py, x, y, yb)
                    cur_seg = [(self.mx(ix), self.my(iy)), (self.mx(x), self.my(y))]
                    continue
            if in_y:
                cur_seg.append((self.mx(x), self.my(y)))
        if cur_seg:
            segments.append(cur_seg)

        w = max(1, int(width * self.S))
        for pts in segments:
            if not dashed:
                if len(pts) >= 2:
                    self.draw.line(pts, fill=color, width=w, joint="curve")
            else:
                dash_len = 9 * self.S
                gap_len = 5 * self.S
                draw_on = True
                rem = dash_len
                for i in range(len(pts) - 1):
                    x0, y0 = pts[i]
                    x1, y1 = pts[i + 1]
                    seg_len = math.hypot(x1 - x0, y1 - y0)
                    if seg_len < 1e-6:
                        continue
                    ux, uy = (x1 - x0) / seg_len, (y1 - y0) / seg_len
                    pos = 0.0
                    while pos < seg_len:
                        take = min(rem, seg_len - pos)
                        if draw_on:
                            self.draw.line(
                                [(x0 + ux * pos, y0 + uy * pos), (x0 + ux * (pos + take), y0 + uy * (pos + take))],
                                fill=color, width=w
                            )
                        pos += take
                        rem -= take
                        if rem <= 1e-6:
                            draw_on = not draw_on
                            rem = dash_len if draw_on else gap_len

            if marker_every:
                r = int(4.2 * self.S)
                for idx in range(0, len(pts), marker_every):
                    cx, cy = pts[idx]
                    self.draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color, outline=PALETTE["white"], width=int(1.2 * self.S))

    def scatter_point(self, x, y, color, radius=5.5):
        cx, cy = self.mx(x), self.my(y)
        r = radius * self.S
        self.draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color, outline=PALETTE["white"], width=int(1.6 * self.S))

    def annotate(self, x, y, text, color, dx=8, dy=-18, anchor="left", leader=False):
        px, py = self.mx(x), self.my(y)
        cx, cy = px + dx * self.S, py + dy * self.S
        lines = text.split("\n")
        line_metrics = [self.fig._measure_text(ln, self.fig.f_annot) for ln in lines]
        tw = max(m[0] for m in line_metrics)
        line_h = max(m[1] for m in line_metrics) + int(4 * self.S)
        th = line_h * len(lines) - int(4 * self.S)
        if anchor == "right":
            tx = cx - tw
        elif anchor == "center":
            tx = cx - tw / 2
        else:
            tx = cx
        ty = cy - th / 2
        pad_x = 5 * self.S
        pad_y = 4 * self.S
        bx0, by0, bx1, by1 = tx - pad_x, ty - pad_y, tx + tw + pad_x, ty + th + pad_y
        if leader:
            # Connect closest horizontal/vertical edge midpoint of label box to target point
            lx = max(bx0, min(bx1, px))
            ly = max(by0, min(by1, py))
            self.draw.line([(px, py), (lx, ly)], fill=color, width=max(1, int(1.3 * self.S)))
        self.draw.rounded_rectangle(
            [bx0, by0, bx1, by1],
            radius=4 * self.S,
            fill=(255, 255, 255, 232),
            outline=(205, 214, 224, 235),
            width=max(1, self.S // 2),
        )
        for idx_l, (ln, (lw, lh, bb)) in enumerate(zip(lines, line_metrics)):
            ltx = tx + (tw - lw) / 2 if anchor == "center" else tx
            lty = ty + idx_l * line_h - bb[1] * 0.25
            self.fig._draw_text_rich(ltx, lty, ln, self.fig.f_annot, color)

    def legend(self, items, loc="upper right"):
        # items: list of (label, color, dashed)
        S = self.S
        f = self.fig.f_legend
        line_h = int(20 * S)
        pad_x = int(10 * S)
        pad_y = int(8 * S)
        swatch_w = int(24 * S)
        max_tw = 0
        for label, _, _ in items:
            bb = self.draw.textbbox((0, 0), label, font=f)
            max_tw = max(max_tw, bb[2] - bb[0])
        box_w = pad_x * 2 + swatch_w + int(8 * S) + max_tw
        box_h = pad_y * 2 + line_h * len(items)
        margin = int(12 * S)
        if loc == "upper right":
            bx0, by0 = self.x1 - box_w - margin, self.y0 + margin
        elif loc == "upper left":
            bx0, by0 = self.x0 + margin, self.y0 + margin
        elif loc == "lower right":
            bx0, by0 = self.x1 - box_w - margin, self.y1 - box_h - margin
        elif loc == "lower left":
            bx0, by0 = self.x0 + margin, self.y1 - box_h - margin
        else:
            bx0, by0 = self.x1 - box_w - margin, self.y0 + margin

        self.draw.rounded_rectangle(
            [bx0, by0, bx0 + box_w, by0 + box_h],
            radius=5 * S,
            fill=(255, 255, 255, 236),
            outline=(195, 205, 218, 255),
            width=max(1, S),
        )
        for idx, (label, color, dashed) in enumerate(items):
            cy = by0 + pad_y + idx * line_h + line_h // 2
            sx0 = bx0 + pad_x
            sx1 = sx0 + swatch_w
            self._draw_segment(sx0, cy, sx1, cy, color, width=2.8, dashed=dashed)
            bb = self.draw.textbbox((0, 0), label, font=f)
            th = bb[3] - bb[1]
            self.draw.text((sx1 + 8 * S, cy - th / 2 - bb[1] * 0.25), label, font=f, fill=PALETTE["gray_dark"])

    def bar(self, x_center, width_data, y_val, color, err=None, label_top=None):
        S = self.S
        px0 = self.mx(x_center - width_data / 2)
        px1 = self.mx(x_center + width_data / 2)
        py_zero = self.my(max(self.ylim[0], 0.0))
        py_top = self.my(y_val)
        y_lo, y_hi = min(py_zero, py_top), max(py_zero, py_top)
        self.draw.rectangle([px0, y_lo, px1, y_hi], fill=color, outline=PALETTE["navy"], width=max(1, S))
        if err is not None:
            cx = (px0 + px1) / 2
            ey0 = self.my(y_val + err)
            ey1 = self.my(y_val - err)
            cap = int(7 * S)
            self.draw.line([(cx, ey0), (cx, ey1)], fill=PALETTE["navy"], width=int(2 * S))
            self.draw.line([(cx - cap, ey0), (cx + cap, ey0)], fill=PALETTE["navy"], width=int(2 * S))
            self.draw.line([(cx - cap, ey1), (cx + cap, ey1)], fill=PALETTE["navy"], width=int(2 * S))
        if label_top:
            cx = (px0 + px1) / 2
            ty = (self.my(y_val + (err or 0)) - 14 * S) if y_val >= 0 else (self.my(y_val - (err or 0)) + 14 * S)
            self.fig._draw_text_centered(cx, ty, label_top, self.fig.f_annot, PALETTE["navy"])


# ==============================================================================
# 3. Four Simulation Experiments & Figures
# ==============================================================================

def run_all_simulations(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    results = {}

    # --------------------------------------------------------------------------
    # Experiment 1: Proposition 1 — Harmonic Ceiling & Asymmetric Exhaustion
    # --------------------------------------------------------------------------
    IAs = np.linspace(0.05, 12.0, 400)
    lb_low = 1.15
    lb_bench = 3.0
    lb_high = 5.0
    LBs = [lb_low, lb_bench, lb_high]
    sdf_p1 = 0.2

    res_opt = minimize_scalar(lambda x: -utility_single(x, lb_bench, 0.0), bounds=(0.05, 12.0), method="bounded")
    IA_opt = float(res_opt.x)
    U_opt = float(-res_opt.fun)
    # Critical IA_bar where steady_state_hf_unilateral(IA, lb_bench) == 1.0
    IA_bar = float(brentq(lambda x: steady_state_hf_unilateral(x, lb_bench, 0.0, sdf=sdf_p1) - 1.0, lb_bench, 150.0))

    # Asymmetric low-responsiveness partner LB_low = 1.15 (baseline friction sdf = 0.2)
    res_opt_low = minimize_scalar(lambda x: -utility_single(x, lb_low, 0.0), bounds=(0.05, 12.0), method="bounded")
    IA_opt_low = float(res_opt_low.x)
    U_opt_low = float(-res_opt_low.fun)
    hf_scan_x = np.linspace(0.5, 12.0, 400)
    hf_scan_v = [steady_state_hf_unilateral(x, lb_low, 0.0, sdf=sdf_p1) for x in hf_scan_x]
    ia_hf_peak = float(hf_scan_x[int(np.argmax(hf_scan_v))])
    hf_peak_low = float(max(hf_scan_v))
    IA_bar_low = float(brentq(lambda x: steady_state_hf_unilateral(x, lb_low, 0.0, sdf=sdf_p1) - 1.0, ia_hf_peak, 150.0))

    results["prop1"] = {
        "sdf_p1": sdf_p1,
        "LB_bench": lb_bench,
        "IA_opt_bench": round(IA_opt, 4),
        "U_opt_bench": round(U_opt, 4),
        "harmonic_ceiling_bench": 2.0 * lb_bench,
        "IA_bar_liquidation_bench": round(IA_bar, 4),
        "LB_low": lb_low,
        "IA_opt_low": round(IA_opt_low, 4),
        "U_opt_low": round(U_opt_low, 4),
        "harmonic_ceiling_low": round(2.0 * lb_low, 4),
        "HF_peak_low": round(hf_peak_low, 4),
        "IA_bar_liquidation_low": round(IA_bar_low, 4),
    }

    fig1 = AcademicFigure(1520, 680, suptitle="图 1  命题 1 仿真：单边加码的调和平均天花板与非对称耗竭机制")
    p1 = fig1.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0, 12), ylim=(0, 11),
        title="(a) 双向流动性 L(I_A, L_B) 的调和平均上界",
        xlabel="行动者 A 单边投入 I_A",
        ylabel="双向有效流动性 L",
        xticks=[0, 2, 4, 6, 8, 10, 12],
        yticks=[0, 2, 4, 6, 8, 10],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    cols1 = [PALETTE["crimson"], PALETTE["blue"], PALETTE["teal"]]
    for lb, col in zip(LBs, cols1):
        Ls = harmonic_liquidity(IAs, lb)
        p1.plot(IAs, Ls, col, width=2.8)
        p1.hline(2.0 * lb, col, width=1.4, dashed=True)
    p1.annotate(11.6, 10.0, "上界 2L_B = 10.0", PALETTE["teal"], dx=-4, dy=-15, anchor="right")
    p1.annotate(11.6, 6.0, "上界 2L_B = 6.0", PALETTE["blue"], dx=-4, dy=-15, anchor="right")
    p1.annotate(11.6, 2.0 * lb_low, f"上界 2L_B = {2.0 * lb_low:.1f}", PALETTE["crimson"], dx=-4, dy=-15, anchor="right")
    p1.legend([
        (f"对方高响应 L_B = {lb_high:.1f}", PALETTE["teal"], False),
        (f"对方中响应 L_B = {lb_bench:.1f}", PALETTE["blue"], False),
        (f"对方低响应 L_B = {lb_low:.2f}", PALETTE["crimson"], False),
        ("调和平均极限 2L_B", PALETTE["gray_mid"], True),
    ], loc="upper left")

    # Right panel: Net utility and HF for LB_low = 1.15 (toxic asymmetry) vs LB_bench = 3.0
    p2 = fig1.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0, 12), ylim=(-4, 9),
        title="(b) 单边过载的净效用塌缩与稳态健康因子击穿",
        xlabel="行动者 A 单边投入 I_A",
        ylabel="单期净效用 U_A / 稳态健康因子 HF_A",
        xticks=[0, 2, 4, 6, 8, 10, 12],
        yticks=[-4, -2, 0, 2, 4, 6, 8],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    p2.shade_y(-4, 1.0, (185, 38, 48, 30))
    p2.hline(1.0, PALETTE["crimson"], width=1.8, dashed=True)
    p2.hline(0.0, PALETTE["gray_mid"], width=1.2, dashed=True)

    U_low = [utility_single(x, lb_low, 0.0) for x in IAs]
    HF_low = [steady_state_hf_unilateral(x, lb_low, 0.0, sdf=sdf_p1) for x in IAs]
    U_mid = [utility_single(x, lb_bench, 0.0) for x in IAs]
    p2.plot(IAs, U_mid, PALETTE["blue"], width=2.8)
    p2.plot(IAs, U_low, PALETTE["orange"], width=2.8)
    p2.plot(IAs, HF_low, PALETTE["crimson"], width=2.6, dashed=True)

    p2.scatter_point(IA_opt, U_opt, PALETTE["blue"])
    p2.annotate(IA_opt, U_opt, f"最优反应 I_A*={IA_opt:.2f}", PALETTE["blue"], dx=12, dy=-16, leader=True)
    p2.scatter_point(IA_opt_low, U_opt_low, PALETTE["orange"])
    p2.annotate(IA_opt_low, U_opt_low, f"低响应最优 I_A*={IA_opt_low:.2f}", PALETTE["orange"], dx=20, dy=46, anchor="center", leader=True)
    p2.scatter_point(IA_bar_low, 1.0, PALETTE["crimson"])
    p2.annotate(IA_bar_low, 1.0, f"HF=1 击穿点 (I_A={IA_bar_low:.2f})", PALETTE["crimson"], dx=20, dy=-52, anchor="center", leader=True)
    p2.annotate(3.6, -2.5, "单边耗竭与清算区 (HF < 1)", PALETTE["crimson"], dx=0, dy=0, anchor="center")
    p2.legend([
        (f"净效用 U_A (L_B={lb_bench:.1f})", PALETTE["blue"], False),
        (f"净效用 U_A (L_B={lb_low:.2f})", PALETTE["orange"], False),
        (f"稳态健康因子 HF_A (L_B={lb_low:.2f})", PALETTE["crimson"], True),
    ], loc="upper right")
    fig1.save(os.path.join(out_dir, "fig1_harmonic_ceiling.png"))

    # --------------------------------------------------------------------------
    # Experiment 2: Proposition 2 — Nonlinear Liquidation Cliff & Sunk-Cost Trap
    # --------------------------------------------------------------------------
    T_sim = 26
    t_shock = 6
    LB_shock = 0.50
    IA_shock = 6.0   # Sunk-cost anxious over-investment
    sdf_shock = 2.8

    I_healthy = symmetric_nash_effort(0.0)
    C_init = P.rho_c * max(0.0, I_healthy - P.L_floor) / (1.0 - math.exp(-P.lam))
    E_healthy = P.e_base + 0.2
    u_single_shock = utility_single(IA_shock, LB_shock, 0.0)

    # Simulate 3 paths:
    # (1) Healthy baseline
    # (2) Shock at t=6, Sunk-Cost Trap stays through cliff
    # (3) Shock at t=6, Zero-Base Exit triggers at warning threshold HF < 1.25
    hf_healthy, hf_trap, hf_zb = [], [], []
    cum_w_healthy, cum_w_trap, cum_w_zb = [], [], []

    C_h, C_tr, C_z = C_init, C_init, C_init
    w_h, w_tr, w_z = 0.0, 0.0, 0.0
    zb_exited = False
    t_zb_exit = None
    t_cliff = None

    for t in range(T_sim):
        # Healthy path
        hf_h = C_h / E_healthy
        u_h = utility_single(I_healthy, I_healthy, 0.0)
        hf_healthy.append(hf_h)
        w_h += (P.delta ** t) * u_h
        cum_w_healthy.append(w_h)
        C_h = math.exp(-P.lam) * C_h + P.rho_c * max(0.0, I_healthy - P.L_floor)

        # Shocked environment after t_shock
        if t < t_shock:
            LB_cur, IA_cur, sdf_cur = I_healthy, I_healthy, 0.2
        else:
            LB_cur, IA_cur, sdf_cur = LB_shock, IA_shock, sdf_shock

        L_cur = harmonic_liquidity(IA_cur, LB_cur)
        E_cur = P.e_base + sdf_cur + P.omega_u * max(0.0, IA_cur - LB_cur)

        # Sunk-Cost Trap path
        hf_t = C_tr / E_cur
        hf_trap.append(hf_t)
        if t_cliff is None and hf_t < 1.0:
            t_cliff = t
        u_t = utility_single(IA_cur, LB_cur, 0.0) - P.psi_pen * max(0.0, 1.0 - hf_t)
        w_tr += (P.delta ** t) * u_t
        cum_w_trap.append(w_tr)
        if hf_t >= 1.0:
            C_tr = math.exp(-P.lam) * C_tr + P.rho_c * max(0.0, L_cur - P.L_floor)
        else:
            C_tr = P.xi * math.exp(-P.lam) * C_tr

        # Zero-Base Exit path (exits when HF < 1.25 after shock)
        if not zb_exited:
            hf_zv = C_z / E_cur
            hf_zb.append(hf_zv)
            u_z = utility_single(IA_cur, LB_cur, 0.0) - P.psi_pen * max(0.0, 1.0 - hf_zv)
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
            cum_w_zb.append(w_z)  # Post-exit continuation = 0

    trap_loss = cum_w_zb[-1] - cum_w_trap[-1]
    results["prop2"] = {
        "t_shock": t_shock,
        "LB_shock": LB_shock,
        "IA_shock": IA_shock,
        "sdf_shock": sdf_shock,
        "u_single_shock": round(float(u_single_shock), 4),
        "t_zb_exit": t_zb_exit,
        "t_cliff_breach": t_cliff,
        "HF_before_shock": round(hf_healthy[0], 4),
        "HF_at_shock": round(hf_trap[t_shock], 4),
        "HF_at_zb_exit": round(hf_zb[t_zb_exit], 4) if t_zb_exit is not None else None,
        "HF_at_cliff": round(hf_trap[t_cliff], 4) if t_cliff is not None else None,
        "HF_post_cliff": round(hf_trap[t_cliff + 1], 4) if t_cliff is not None else None,
        "cum_welfare_healthy": round(cum_w_healthy[-1], 4),
        "cum_welfare_zb_exit": round(cum_w_zb[-1], 4),
        "cum_welfare_sunk_cost_trap": round(cum_w_trap[-1], 4),
        "trap_welfare_loss": round(trap_loss, 4),
    }

    ts = np.arange(T_sim)
    fig2 = AcademicFigure(1520, 680, suptitle="图 2  命题 2 仿真：健康因子 HF 的非线性断崖清算与沉没成本陷阱")
    p3 = fig2.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0, 25), ylim=(0, 16),
        title="(a) 冲击后健康因子 HF_t 的平滑滑落与断崖归零",
        xlabel="互动期数 t",
        ylabel="关系健康因子 HF_t",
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
    p3.annotate(t_zb_exit, hf_zb[t_zb_exit], f"零基止损退出 (t={t_zb_exit}, HF={hf_zb[t_zb_exit]:.2f})",
                PALETTE["blue"], dx=10, dy=-82, anchor="left", leader=True)
    p3.scatter_point(t_cliff, hf_trap[t_cliff], PALETTE["crimson"])
    p3.annotate(t_cliff, hf_trap[t_cliff], f"击穿 HF=1 触发断崖 (t={t_cliff})\n次期骤降至 HF={hf_trap[t_cliff+1]:.2f}",
                PALETTE["crimson"], dx=38, dy=-42, anchor="left", leader=True)
    p3.annotate(t_shock, 14.8, "t=6 冲击爆发", PALETTE["gray_dark"], dx=6, dy=0)
    p3.legend([
        ("健康基线轨迹", PALETTE["teal"], True),
        ("零基测试止损路径", PALETTE["blue"], False),
        ("沉没成本滞留与断崖清算", PALETTE["crimson"], False),
    ], loc="upper right")

    p4 = fig2.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0, 25), ylim=(-10, 115),
        title="(b) 累计贴现福利演化与沉没成本滞留损失 L_trap",
        xlabel="互动期数 t",
        ylabel="累计贴现净福利 W_t",
        xticks=[0, 5, 10, 15, 20, 25],
        yticks=[0, 20, 40, 60, 80, 100],
        xfmt="{:.0f}", yfmt="{:.0f}",
    )
    p4.hline(0.0, PALETTE["gray_mid"], width=1.2, dashed=True)
    p4.vline(t_shock, PALETTE["gray_mid"], width=1.4, dashed=True)
    # Shade trap loss region for t >= t_zb_exit
    idx_s = t_zb_exit
    p4.fill_between(ts[idx_s:], cum_w_zb[idx_s:], cum_w_trap[idx_s:], (185, 38, 48, 42))
    p4.plot(ts, cum_w_healthy, PALETTE["teal"], width=2.4, dashed=True)
    p4.plot(ts, cum_w_zb, PALETTE["blue"], width=3.0)
    p4.plot(ts, cum_w_trap, PALETTE["crimson"], width=3.0)
    p4.annotate(t_shock, 10.0, "t=6 冲击爆发", PALETTE["gray_dark"], dx=8, dy=0)
    p4.annotate(20.0, (cum_w_zb[20] + cum_w_trap[20]) / 2,
                f"沉没成本滞留净损失\nΔW = {trap_loss:.1f}", PALETTE["crimson"], dx=0, dy=0, anchor="center")
    p4.legend([
        ("无冲击健康基线", PALETTE["teal"], True),
        ("零基测试及时止损", PALETTE["blue"], False),
        ("沉没成本拖延路径", PALETTE["crimson"], False),
    ], loc="upper left")
    fig2.save(os.path.join(out_dir, "fig2_liquidation_cliff.png"))

    # --------------------------------------------------------------------------
    # Experiment 3: Proposition 3 — Quantification Paradox (Goodhart + Crowding)
    # --------------------------------------------------------------------------
    ms = np.linspace(0.0, 1.0, 300)
    I_info = np.array([mutual_info(m) for m in ms])
    dH_vals = np.array([excess_cond_entropy(m) for m in ms])
    mu_vals = np.array([mu_crowding(m) for m in ms])

    I_stars = np.array([symmetric_nash_effort(m) for m in ms])
    U_stars = np.array([utility_single(symmetric_nash_effort(m), symmetric_nash_effort(m), m) for m in ms])
    HF_stars = np.array([steady_state_hf_symmetric(m, sdf=0.2) for m in ms])

    # Notice: in healthy benchmark sdf=0.2, check HF_ss(1.0) vs 1.0!
    # For Proposition 3 self-fulfilling liquidation illustration, let's check moderate baseline friction sdf=1.4
    # (still very healthy at m=0: HF(0) >> 1, but drops below 1 at m_bar!)
    sdf_p3 = 1.6
    HF_stars_p3 = np.array([steady_state_hf_symmetric(m, sdf=sdf_p3) for m in ms])
    m_bar = float(brentq(lambda m: steady_state_hf_symmetric(m, sdf=sdf_p3) - 1.0, 0.0, 1.0))

    results["prop3"] = {
        "mutual_info_m0": round(float(I_info[0]), 4),
        "mutual_info_m1": round(float(I_info[-1]), 4),
        "excess_entropy_m1": round(float(dH_vals[-1]), 4),
        "mu_m0": 1.0,
        "mu_m1": round(float(mu_vals[-1]), 4),
        "I_star_m0": round(float(I_stars[0]), 4),
        "I_star_m1": round(float(I_stars[-1]), 4),
        "U_star_m0": round(float(U_stars[0]), 4),
        "U_star_m1": round(float(U_stars[-1]), 4),
        "sdf_p3": sdf_p3,
        "HF_ss_m0": round(float(HF_stars_p3[0]), 4),
        "HF_ss_m1": round(float(HF_stars_p3[-1]), 4),
        "m_bar_self_fulfilling": round(m_bar, 4),
    }

    fig3 = AcademicFigure(1520, 680, suptitle="图 3  命题 3 仿真：量化悖论——古德哈特信号退化、动机挤出与自证预言式清算")
    p5 = fig3.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0.0, 1.0), ylim=(0.0, 1.25),
        title="(a) 信息通道（古德哈特）与偏好通道（动机挤出）",
        xlabel="外显量化程度 m = κ·φ",
        ylabel="无量纲指标值",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.25, 0.50, 0.75, 1.00, 1.25],
        xfmt="{:.1f}", yfmt="{:.2f}",
    )
    p5.plot(ms, mu_vals, PALETTE["blue"], width=3.0)
    p5.plot(ms, I_info, PALETTE["teal"], width=3.0)
    p5.plot(ms, dH_vals, PALETTE["crimson"], width=3.0, dashed=True)
    p5.annotate(0.75, mutual_info(0.75), "互信息 I(θ;Y) 塌缩", PALETTE["teal"], dx=0, dy=-28, anchor="center", leader=True)
    p5.annotate(0.72, excess_cond_entropy(0.72), "超额条件熵 ΔH 上升", PALETTE["crimson"], dx=0, dy=-24, anchor="center")
    p5.annotate(0.22, mu_crowding(0.22), "动机挤出 μ(m) 急剧折损", PALETTE["blue"], dx=14, dy=-20)
    p5.legend([
        ("内在温情乘数 μ(m)", PALETTE["blue"], False),
        ("信号互信息 I(θ; Y(m))", PALETTE["teal"], False),
        ("超额条件熵 ΔH(m)", PALETTE["crimson"], True),
    ], loc="upper right")

    p6 = fig3.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0.0, 1.0), ylim=(-1.0, 7.5),
        title="(b) 均衡福利坍塌与自证预言式清算阈值 m\u0304",
        xlabel="外显量化程度 m = κ·φ",
        ylabel="均衡单期福利 U*(m) / 稳态健康因子 HF_ss(m)",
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
    p6.annotate(m_bar, 1.0, f"临界暴露度 m\u0304 = {m_bar:.2f}", PALETTE["crimson"], dx=-14, dy=36, anchor="right", leader=True)
    p6.annotate((m_bar + 1.0) / 2, 4.8, "自证预言式\n清算区\n(HF < 1)", PALETTE["crimson"], dx=0, dy=0, anchor="center")
    p6.legend([
        ("对称纳什均衡福利 U*(m)", PALETTE["navy"], False),
        ("稳态健康因子 HF_ss(m)", PALETTE["orange"], True),
        ("清算阈值 HF = 1", PALETTE["crimson"], True),
    ], loc="lower left")
    fig3.save(os.path.join(out_dir, "fig3_quantification_paradox.png"))

    # --------------------------------------------------------------------------
    # Experiment 4: Proposition 4 — Stochastic Monte Carlo Governance Comparison
    # --------------------------------------------------------------------------
    rng = np.random.default_rng(20261219)
    N_mc = 2500
    T_mc = 60

    U_G0 = utility_single(symmetric_nash_effort(0.0), symmetric_nash_effort(0.0), 0.0)
    phi_cont = 0.65
    U_G_cont = utility_single(symmetric_nash_effort(phi_cont), symmetric_nash_effort(phi_cont), phi_cont)
    tax_cont = U_G0 - U_G_cont

    # Toxic state per-period loss D_B (shock + asymmetric drain + liquidation penalty)
    D_B = 7.8
    tau_blind = 7     # Sunk-cost delayed stay before finally breaking down
    k_sw = 1.2        # One-time pre-committed audit & switch cost (including rare false-alarm buffer)
    fp_rate = 0.015   # Small false-positive internal audit rate in healthy periods (costs 0.5 internal friction)

    def simulate_mc(q_val, seed_offset=0):
        local_rng = np.random.default_rng(20261219 + seed_offset)
        # Random onset time of exogenous toxic regime shift (Geometric with prob q_val)
        # Draw uniform matrix (N_mc, T_mc)
        shocks = local_rng.random((N_mc, T_mc)) < q_val
        # Also mild idiosyncratic noise in healthy periods
        noise_g = local_rng.normal(0.0, 0.35, size=(N_mc, T_mc))
        fp_mat = local_rng.random((N_mc, T_mc)) < fp_rate

        # Find first shock period for each path (T_mc if never)
        has_shock = shocks.any(axis=1)
        first_shock = np.where(has_shock, shocks.argmax(axis=1), T_mc)

        disc = P.delta ** np.arange(T_mc)
        w_blind = np.zeros(N_mc)
        w_cont = np.zeros(N_mc)
        w_dual = np.zeros(N_mc)

        # Continuous pricing also suffers small endogenous collapse risk when phi_cont is high
        endo_q = 0.018  # Endogenous alienation breakdown hazard from continuous metering
        endo_shocks = local_rng.random((N_mc, T_mc)) < endo_q
        endo_first = np.where(endo_shocks.any(axis=1), endo_shocks.argmax(axis=1), T_mc)

        for i in range(N_mc):
            ts_i = first_shock[i]
            # Policy A: Blind Trust
            if ts_i > 0:
                w_blind[i] += np.sum(disc[:ts_i] * (U_G0 + noise_g[i, :ts_i]))
            if ts_i < T_mc:
                end_b = min(T_mc, ts_i + tau_blind)
                # Escalating burnout across delayed stay
                delays = np.arange(end_b - ts_i)
                losses = D_B * (1.0 + 0.12 * delays)
                w_blind[i] -= np.sum(disc[ts_i:end_b] * losses)

            # Policy B: Continuous Explicit Pricing
            eff_stop = min(ts_i, endo_first[i])
            if eff_stop > 0:
                w_cont[i] += np.sum(disc[:eff_stop] * (U_G_cont + noise_g[i, :eff_stop]))
            if ts_i < T_mc and ts_i <= endo_first[i]:
                # Exits after 1 period of shock
                w_cont[i] -= disc[ts_i] * D_B

            # Policy C: Pre-Committed State-Contingent Dual-Mode
            if ts_i > 0:
                # Healthy period: m=0, occasional silent internal check cost 0.35 if fp triggers
                fp_costs = fp_mat[i, :ts_i].astype(float) * 0.35
                w_dual[i] += np.sum(disc[:ts_i] * (U_G0 + noise_g[i, :ts_i] - fp_costs))
            if ts_i < T_mc:
                # Triggers Mode II immediately on shock: incurs 1 period shock + switch cost k_sw, then Zero-Base Exit
                w_dual[i] -= disc[ts_i] * (D_B + k_sw)

        return w_blind, w_cont, w_dual

    qs = np.linspace(0.005, 0.15, 16)
    mean_blind, mean_cont, mean_dual = [], [], []
    for idx_q, qv in enumerate(qs):
        wb, wc, wd = simulate_mc(qv, seed_offset=idx_q * 17)
        mean_blind.append(float(np.mean(wb)))
        mean_cont.append(float(np.mean(wc)))
        mean_dual.append(float(np.mean(wd)))

    # Benchmark q = 0.05 detailed stats
    wb5, wc5, wd5 = simulate_mc(P.q_shock, seed_offset=999)
    results["prop4"] = {
        "N_mc": N_mc,
        "T_mc": T_mc,
        "U_G0": round(float(U_G0), 4),
        "U_G_cont_phi065": round(float(U_G_cont), 4),
        "daily_quantification_tax": round(float(tax_cont), 4),
        "q_bench": P.q_shock,
        "mean_blind": round(float(np.mean(wb5)), 2),
        "std_blind": round(float(np.std(wb5)), 2),
        "p10_blind": round(float(np.percentile(wb5, 10)), 2),
        "mean_cont": round(float(np.mean(wc5)), 2),
        "std_cont": round(float(np.std(wc5)), 2),
        "p10_cont": round(float(np.percentile(wc5, 10)), 2),
        "mean_dual": round(float(np.mean(wd5)), 2),
        "std_dual": round(float(np.std(wd5)), 2),
        "p10_dual": round(float(np.percentile(wd5, 10)), 2),
        "gain_dual_vs_blind_pct": round(float((np.mean(wd5) - np.mean(wb5)) / abs(np.mean(wb5)) * 100), 2),
        "gain_dual_vs_cont_pct": round(float((np.mean(wd5) - np.mean(wc5)) / abs(np.mean(wc5)) * 100), 2),
    }

    fig4 = AcademicFigure(1520, 680, suptitle="图 4  命题 4 仿真：三种关系治理机制的跨期期望福利与尾部风险对比（N=2500）")
    p7 = fig4.create_panel(
        box=(100, 105, 720, 595),
        xlim=(0.0, 0.16), ylim=(-25, 134),
        title="(a) 不同外生恶化风险 q 下的跨期期望福利 E[W]",
        xlabel="单期关系恶化风险概率 q",
        ylabel="跨期期望贴现福利 E[W]",
        xticks=[0.00, 0.03, 0.06, 0.09, 0.12, 0.15],
        yticks=[-20, 0, 20, 40, 60, 80, 100, 120],
        xfmt="{:.2f}", yfmt="{:.0f}",
    )
    p7.hline(0.0, PALETTE["gray_mid"], width=1.2, dashed=True)
    p7.vline(P.q_shock, PALETTE["gray_mid"], width=1.3, dashed=True)
    p7.plot(qs, mean_dual, PALETTE["teal"], width=3.2, marker_every=3)
    p7.plot(qs, mean_blind, PALETTE["crimson"], width=2.8, dashed=True)
    p7.plot(qs, mean_cont, PALETTE["orange"], width=2.8)
    p7.annotate(P.q_shock, 114, "基准风险 q=0.05", PALETTE["gray_dark"], dx=6, dy=0)
    p7.annotate(0.11, mean_dual[11], "双模式严格占优", PALETTE["teal"], dx=0, dy=-28, anchor="center", leader=True)
    p7.legend([
        ("策略 C：事前承诺双模式治理", PALETTE["teal"], False),
        ("策略 B：全天候显性定价 (φ=0.65)", PALETTE["orange"], False),
        ("策略 A：纯盲目信任 (κ≡0)", PALETTE["crimson"], True),
    ], loc="upper right")

    p8 = fig4.create_panel(
        box=(855, 105, 1475, 595),
        xlim=(0.3, 3.7), ylim=(-58, 88),
        title="(b) 基准情景 (q=0.05)：期望福利 vs. 10% 尾部风险分位",
        xlabel="治理策略类型（左柱=期望均值，右柱=10% 尾部风险分位 P10）",
        ylabel="跨期贴现福利 W",
        xticks=[1.0, 2.0, 3.0],
        yticks=[-40, -20, 0, 20, 40, 60, 80],
        xfmt="{:.0f}", yfmt="{:.0f}",
        xtick_labels=["策略 A：盲目信任", "策略 B：连续定价", "策略 C：双模式治理"],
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
        (f"策略 C：高均值 + 截断尾部 (P10={np.percentile(wd5, 10):.1f})", PALETTE["teal"], False),
        (f"策略 B：日常税高 (P10={np.percentile(wc5, 10):.1f})", PALETTE["orange"], False),
        (f"策略 A：尾部崩溃 (P10={np.percentile(wb5, 10):.1f})", PALETTE["crimson"], False),
    ], loc="upper left")
    fig4.save(os.path.join(out_dir, "fig4_dual_mode_comparison.png"))

    # Write exact JSON summary
    json_path = os.path.join(os.path.dirname(out_dir), "simulation_results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    run_all_simulations(os.path.join(base, "figures"))
