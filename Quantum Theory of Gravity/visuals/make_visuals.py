"""
Discussion visuals for the QM-GR reconciliation debate (2026-06-23).
Generates three figures:
  1. convergence_map.png  - the whole discussion as a concept graph; exposes the gap
  2. i_seam.png           - Wick rotation: the imaginary unit as the quantum/classical seam
  3. cyclic_options.png   - entropy-vs-time for the cosmological resolutions
discussAS house style: diagrams to make an argument tangible (no production code).
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np
import os

OUT = os.path.dirname(os.path.abspath(__file__))

GREEN = "#1b7837"   # proven / empirical bedrock
BLUE  = "#2166ac"   # emerging synthesis
RED   = "#b2182b"   # the gap
GREY  = "#777777"


def box(ax, x, y, text, color, w=0.18, h=0.072, fs=8.2, fc=None):
    fc = fc or color
    p = FancyBboxPatch((x - w/2, y - h/2), w, h,
                       boxstyle="round,pad=0.012,rounding_size=0.014",
                       linewidth=1.4, edgecolor=color, facecolor=fc, alpha=0.13, zorder=2)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color="black", zorder=3, wrap=True)
    return (x, y)


def link(ax, a, b, color=GREY, ls="-", lw=1.0, alpha=0.55):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=color, ls=ls, lw=lw, alpha=alpha, zorder=1)


# ---------------------------------------------------------------- Figure 1
def fig_convergence():
    fig, ax = plt.subplots(figsize=(15.5, 9.5))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    ax.text(0.5, 0.975, "Where the discussion stands  \u2014  and what's missing",
            ha="center", fontsize=17, fontweight="bold")
    ax.text(0.5, 0.945,
            "green = PROVEN bedrock   \u00b7   blue = emerging synthesis   \u00b7   red = the under-developed region",
            ha="center", fontsize=10, color="#333333")

    # ---- LEFT / CENTER : densely developed QM-TIME-MEASUREMENT cluster
    ax.text(0.33, 0.905, "QM \u00b7 TIME \u00b7 MEASUREMENT   (richly developed)",
            ha="center", fontsize=12, fontweight="bold", color=BLUE)

    # proven anchors (green)
    wick   = box(ax, 0.13, 0.82, "Wick rotation:\nQM = thermo + i", GREEN)
    renou  = box(ax, 0.32, 0.85, "Renou 2021:\ni is NECESSARY", GREEN)
    hurw   = box(ax, 0.50, 0.82, "Hurwitz ladder:\nR < C < H < O", GREEN)
    wigner = box(ax, 0.13, 0.66, "Wigner:\nT-reversal = (i\u2192\u2212i)", GREEN)
    pagew  = box(ax, 0.50, 0.66, "Page\u2013Wootters:\ntime from entanglement", GREEN)
    hepp   = box(ax, 0.315, 0.585, "Hepp\u2013Bell:\nmeasurement \u2248 sym. breaking", GREEN)
    tolman = box(ax, 0.50, 0.50, "Tolman:\ncyclic entropy buildup", GREEN)

    # synthesis (blue)
    tinfo  = box(ax, 0.135, 0.50, "time = emergent, local\n= information", BLUE, w=0.20)
    mdeath = box(ax, 0.315, 0.715, "measurement =\nsym. breaking = death of i", BLUE, w=0.205)
    arrow  = box(ax, 0.135, 0.355, "arrow = one-wayness\n(entropy / grav. clumping)", BLUE, w=0.205)
    cyc    = box(ax, 0.35, 0.40, "cyclic reset\n(Penrose / Janus / dilute)", BLUE, w=0.205)

    # dense edges in the left cluster
    for a, b in [(wick, renou),(wick, wigner),(wick, mdeath),(renou, hurw),(hurw, pagew),
                 (wigner, mdeath),(mdeath, hepp),(hepp, cyc),(pagew, tinfo),(tinfo, arrow),
                 (arrow, cyc),(tolman, cyc),(pagew, tolman),(wick, tinfo),(mdeath, arrow),
                 (renou, mdeath),(hurw, mdeath)]:
        link(ax, a, b, color=BLUE, alpha=0.35)

    # ---- divider
    ax.plot([0.635, 0.635], [0.07, 0.90], color=GREY, ls=(0,(6,5)), lw=1.4, alpha=0.7)

    # ---- RIGHT : the GAP
    gap = Rectangle((0.66, 0.10), 0.32, 0.78, linewidth=2.2, edgecolor=RED,
                    facecolor=RED, alpha=0.05, ls=(0,(7,5)), zorder=0)
    ax.add_patch(gap)
    ax.text(0.82, 0.905, "GR \u00b7 SPACE \u00b7 GRAVITY   (barely touched)",
            ha="center", fontsize=12, fontweight="bold", color=RED)
    ax.text(0.82, 0.84, "THE GAP", ha="center", fontsize=22, fontweight="bold",
            color=RED, alpha=0.55)

    g1 = box(ax, 0.82, 0.74, "spatial geometry /\nthe metric  =  ?", RED, w=0.22)
    g2 = box(ax, 0.82, 0.62, "curvature / how\ngravity ARISES  =  ?", RED, w=0.22)
    g3 = box(ax, 0.82, 0.50, "equivalence\nprinciple  =  ?", RED, w=0.22)
    g4 = box(ax, 0.82, 0.38, "locality\n(Bell tension)  =  ?", RED, w=0.22)
    g5 = box(ax, 0.82, 0.26, "WHERE does SPACE\ncome from?", RED, w=0.22, fs=9)

    for a, b in [(g1,g2),(g2,g3),(g3,g4),(g4,g5)]:
        link(ax, a, b, color=RED, alpha=0.3, ls=(0,(2,2)))

    # the single thin bridge we DID build
    link(ax, arrow, g2, color="#999999", lw=1.2, alpha=0.6, ls=(0,(4,3)))
    ax.text(0.55, 0.30, "only bridge built:\ngrav. clumping \u2192 arrow",
            ha="center", fontsize=7.5, color="#666666", style="italic")

    ax.text(0.82, 0.15,
            "We built a rich theory of TIME, the i, and BECOMING.\n"
            "GR's actual content \u2014 SPACE, curvature, geometry \u2014\n"
            "has been a spectator. That may be the missing piece.",
            ha="center", fontsize=9.5, color=RED, fontweight="bold")

    fig.savefig(os.path.join(OUT, "convergence_map.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 2
def fig_i_seam():
    fig, ax = plt.subplots(figsize=(11, 9))
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-3.2, 3.4); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0, 3.2, "The imaginary unit as the quantum / classical seam",
            ha="center", fontsize=15, fontweight="bold")
    ax.text(0, 2.92, "Wick rotation  t \u2192 \u2212i\u03c4   rotates one regime into the other",
            ha="center", fontsize=10.5, color="#333333")

    # axes
    ax.annotate("", xy=(3.0, 0), xytext=(-3.0, 0), arrowprops=dict(arrowstyle="->", lw=1.6, color="black"))
    ax.annotate("", xy=(0, 2.7), xytext=(0, -2.7), arrowprops=dict(arrowstyle="->", lw=1.6, color="black"))
    ax.text(3.05, -0.22, "real-time axis", fontsize=10, ha="right")
    ax.text(0.12, 2.65, "imaginary-time axis", fontsize=10)

    # quantum oscillation along real axis
    th = np.linspace(0, 2*np.pi, 240)
    ax.plot(2.0*np.cos(th), 0.55*np.sin(th), color=BLUE, lw=2.2)
    ax.text(0, -1.05, "REAL TIME:  e$^{-iHt}$\noscillation \u00b7 interference \u00b7 UNITARY \u00b7 REVERSIBLE\n= QUANTUM",
            ha="center", fontsize=9.5, color=BLUE)

    # thermal decay along imaginary axis
    tt = np.linspace(0, 2.4, 120)
    xs = 0.9*np.exp(-1.1*tt)
    ax.plot(xs, tt, color=RED, lw=2.2)
    ax.plot(-xs, tt, color=RED, lw=2.2)
    ax.text(1.95, 2.05, "IMAGINARY TIME:  e$^{-H\\tau}$\ndecay \u00b7 no interference\nIRREVERSIBLE = THERMAL",
            ha="center", fontsize=9.5, color=RED)

    # rotation arrow (Wick)
    arc = FancyArrowPatch((1.7, 0.35), (0.35, 1.7), connectionstyle="arc3,rad=0.4",
                          arrowstyle="->", lw=2.0, color="#6a3d9a")
    ax.add_patch(arc)
    ax.text(1.55, 1.5, "Wick\nrotation", ha="center", fontsize=9.5, color="#6a3d9a", fontweight="bold")

    # measurement = death of i (downward, toward classical/real)
    ax.annotate("", xy=(2.0, -1.55), xytext=(2.0, -0.25),
                arrowprops=dict(arrowstyle="-|>", lw=2.0, color="#e08214"))
    ax.text(2.15, -1.0, "MEASUREMENT /\nDECOHERENCE\n= death of i\n(coherences die)",
            ha="left", fontsize=8.6, color="#b35806")

    # T-reversal = i -> -i (reflection across real axis)
    ax.annotate("", xy=(-2.2, -0.5), xytext=(-2.2, 0.5),
                arrowprops=dict(arrowstyle="<->", lw=1.8, color=GREEN))
    ax.text(-2.35, 0.0, "T-reversal\n= (i \u2192 \u2212i)\n[Wigner]", ha="right", fontsize=8.6, color=GREEN)

    ax.text(0, -2.95,
            "The i carries reversibility, interference, 'quantumness'.  Multiply time by i \u2192 thermodynamics.\n"
            "Measurement is where the complex (reversible) commits to the real (irreversible).",
            ha="center", fontsize=9.2, color="#222222")

    fig.savefig(os.path.join(OUT, "i_seam.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 3
def fig_cyclic():
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9))
    fig.suptitle("Entropy vs time: the cyclic-cosmology options for resolving the contradiction",
                 fontsize=14, fontweight="bold")

    # (a) Tolman naive cyclic - ratchets up
    ax = axes[0,0]
    xx = np.linspace(0, 4, 500)
    ax.plot(xx, xx, color=RED, lw=2.3)
    for k in range(4):
        seg = np.linspace(0, 1, 60)
        ax.plot(k + seg, k + seg, color=GREY, lw=0.0)
    ax.set_title("(a) Tolman naive cyclic  \u2014  FAILS", fontsize=11, color=RED)
    ax.annotate("entropy ratchets UP\nevery cycle", xy=(3, 3), xytext=(0.4, 3.3),
                fontsize=9, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlabel("time \u2192"); ax.set_ylabel("entropy"); ax.set_yticks([])

    # (b) Penrose forward reset
    ax = axes[0,1]
    for k in range(4):
        seg = np.linspace(0, 1, 120)
        ax.plot(k + seg, seg, color=BLUE, lw=2.2)
        if k < 3:
            ax.annotate("", xy=(k+1, 0.02), xytext=(k+1, 1.0),
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8))
    ax.set_title("(b) Penrose forward-reset  (info DESTROYED)", fontsize=11, color=BLUE)
    ax.text(0.25, 0.8, "arrow ALWAYS forward;\nentropy DUMPED at each\nconformal boundary",
            fontsize=8.6, color="#333333")
    ax.text(2.0, -0.2, "red = entropy reset (information loss)", fontsize=8, color=RED, ha="center")
    ax.set_xlabel("time \u2192"); ax.set_ylabel("entropy"); ax.set_yticks([])

    # (c) CPT / Janus mirror
    ax = axes[1,0]
    s = np.linspace(-2, 2, 500)
    ax.plot(s, np.abs(s), color="#6a3d9a", lw=2.4)
    ax.axvline(0, color=GREY, ls=":", lw=1.2)
    ax.annotate("", xy=(1.9, 1.9), xytext=(0.2, 0.2), arrowprops=dict(arrowstyle="-|>", color="#6a3d9a", lw=1.6))
    ax.annotate("", xy=(-1.9, 1.9), xytext=(-0.2, 0.2), arrowprops=dict(arrowstyle="-|>", color="#6a3d9a", lw=1.6))
    ax.text(0, -0.5, "bounce / mirror\n(entropy minimum)", ha="center", fontsize=8.6, color=GREY)
    ax.set_title("(c) CPT / Janus mirror  (two arrows)", fontsize=11, color="#6a3d9a")
    ax.text(-1.95, 1.55, "arrow", fontsize=8, color="#6a3d9a")
    ax.text(1.2, 1.55, "arrow", fontsize=8, color="#6a3d9a")
    ax.set_xlabel("time (both directions) \u2192"); ax.set_ylabel("entropy"); ax.set_yticks([])

    # (d) dilute / ekpyrotic
    ax = axes[1,1]
    for k in range(4):
        seg = np.linspace(0, 1, 120)
        ax.plot(k + seg, 0.4*seg, color=GREEN, lw=2.2)
        if k < 3:
            ax.annotate("", xy=(k+1, 0.02), xytext=(k+1, 0.4),
                        arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.6))
    ax.set_title("(d) Dilute / ekpyrotic  (unitary, no info loss)", fontsize=11, color=GREEN)
    ax.text(0.2, 0.3, "entropy DENSITY reset\nby expansion;\ncollapse stays emergent",
            fontsize=8.6, color="#333333")
    ax.set_xlabel("time \u2192"); ax.set_ylabel("entropy density"); ax.set_yticks([])

    for ax in axes.flat:
        ax.set_xticks([])

    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(os.path.join(OUT, "cyclic_options.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_convergence()
    fig_i_seam()
    fig_cyclic()
    print("wrote:", [f for f in os.listdir(OUT) if f.endswith(".png")])
