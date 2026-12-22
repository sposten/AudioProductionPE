"""Draw every figure in the guide.
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "code"))
import dsp
import meters
import mix_stereo
import spatial
from dsp import SR, db

BLUE, ORANGE, INK, GRAY, LIGHT = "#2563eb", "#ea580c", "#0f172a", "#64748b", "#e2e8f0"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
                     "font.size": 10.5, "axes.edgecolor": GRAY, "axes.labelcolor": INK, "text.color": INK, "xtick.color": INK,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": LIGHT, "grid.linewidth": 0.8, "axes.axisbelow": True})


def save(fig, name):
    fig.savefig(HERE / f"{name}.svg", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(name)


def freq_axis(ax, lo=20, hi=20000):
    ax.set_xscale("log")
    ax.set_xlim(lo, hi)
    ticks = [t for t in (20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000) if lo <= t <= hi]
    ax.set_xticks(ticks, [f"{t // 1000}k" if t >= 1000 else str(t) for t in ticks])
    ax.minorticks_off()
    ax.set_xlabel("Frequency (Hz)")


def exposure():
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    level = np.linspace(80, 115, 200)
    ax.plot(level, 8 * 60 / 2 ** ((level - 85) / 3), color=BLUE, lw=2.4)
    keep = level >= 80
    ax.plot(level[keep], 8 * 60 / 2 ** ((level[keep] - 90) / 5), color=ORANGE, lw=2.4, ls="--")
    ax.set_yscale("log")
    ax.set_ylim(0.4, 2000)
    ax.set_yticks([0.5, 1, 5, 15, 60, 240, 480, 1440], ["30 s", "1 min", "5 min", "15 min", "1 h", "4 h", "8 h", "24 h"])
    ax.minorticks_off()
    ax.set_xlabel("Average level (dBA)")
    ax.set_ylabel("Time to a full daily dose")
    ax.text(86, 1.6, "NIOSH advice (solid)", color=BLUE, ha="left", va="center")
    ax.text(103, 160, "OSHA legal limit\n(dashed)", color=ORANGE, ha="left", va="center")
    for lv in (85, 94, 100):
        m = 480 / 2 ** ((lv - 85) / 3)
        ax.plot(lv, m, "o", color=BLUE, ms=6)
        ax.annotate(f"{lv} dBA: {m / 60:.0f} h" if m >= 60 else f"{lv} dBA: {m:.0f} min", (lv, m), xytext=(-8, -15), textcoords="offset points", ha="right", fontsize=9)
    save(fig, "exposure-time")


def room_plan():
    fig, ax = plt.subplots(figsize=(6.5, 4.3))
    ax.set_aspect("equal"); ax.axis("off")
    W, L = 3.0, 4.2                                   # drawn with the length running left to right
    ax.add_patch(plt.Rectangle((0, 0), L, W, fill=False, ec=INK, lw=2.5))
    ear = (0.38 * L, W / 2)
    h = 1.05
    spk = [(ear[0] - h * np.cos(np.radians(30)), W / 2 + s * h * np.sin(np.radians(30))) for s in (1, -1)]
    for (x, y), n in zip(spk, "LR"):
        ax.add_patch(plt.Rectangle((x - .13, y - .1), .26, .2, fc=BLUE, ec=INK))
        ax.text(x, y, n, color="white", ha="center", va="center", weight="bold")
        ax.plot([x, ear[0]], [y, ear[1]], color=BLUE, lw=1.6)
    ax.plot([spk[0][0]] * 2, [spk[0][1], spk[1][1]], color=BLUE, lw=1.6)
    ax.plot(*ear, "o", ms=13, mfc="white", mec=INK, mew=2)
    ax.text(ear[0] + .13, ear[1], "you, 38% of the\nway back (1.6 m)", va="center", fontsize=9.5)
    for s, wall in ((0, W), (1, 0)):                   # mirror point on each side wall
        x, y = spk[s]
        d1, d2 = abs(wall - y), abs(wall - ear[1])
        px = x + (ear[0] - x) * d1 / (d1 + d2)
        ax.plot([x, px, ear[0]], [y, wall, ear[1]], color=ORANGE, ls="--", lw=1.6)
        ax.add_patch(plt.Rectangle((px - .3, wall - (.1 if wall else 0)), .6, .1, fc=ORANGE, ec=INK, hatch="//"))
    ax.text(1.28, W - .23, "first-reflection panel", fontsize=9.5, ha="left")
    ax.text(1.28, .17, "first-reflection panel", fontsize=9.5, ha="left")
    for cx, cy in ((0, 0), (0, W), (L, 0), (L, W)):
        sx, sy = (1 if cx == 0 else -1), (1 if cy == 0 else -1)
        ax.add_patch(plt.Polygon([(cx, cy), (cx + .4 * sx, cy), (cx, cy + .4 * sy)], fc=GRAY, ec=INK, hatch="xx"))
    ax.annotate("bass trap in\nevery corner", (L - .25, W - .25), (L - 1.0, W - .75), fontsize=9.5, ha="center", va="top", arrowprops=dict(arrowstyle="-", color=INK))
    ax.add_patch(plt.Rectangle((L - .14, .75), .14, 1.5, fc="#cbd5e1", ec=INK, hatch=".."))
    ax.text(L - .22, 1.2, "bookshelf or\nthick panel", ha="right", va="center", fontsize=9.5)
    ax.text(L / 2, -.18, "room length 4.2 m", ha="center", va="top", fontsize=9.5)
    ax.text(L + .1, W / 2, "3.0 m", va="center", fontsize=9.5)
    save(fig, "room-plan")


def polar():
    fig, axes = plt.subplots(1, 4, figsize=(6.8, 2.35), subplot_kw={"projection": "polar"})
    th = np.linspace(0, 2 * np.pi, 720)
    for ax, (name, a) in zip(axes, (("Omni", 1), ("Cardioid", .5), ("Hypercardioid", .25), ("Figure-8", 0))):
        v = a + (1 - a) * np.cos(th)
        r = np.maximum(db(v) + 25, 0)
        for sign, color, ls in ((1, BLUE, "-"), (-1, ORANGE, "--")):
            seg = np.where(np.sign(v) == sign, r, np.nan)
            ax.plot(th, seg, color=color, ls=ls, lw=2)
        ax.set_theta_zero_location("N")
        ax.set_ylim(0, 26)
        ax.set_yticks([5, 15, 25], []); ax.set_xticks(np.radians([0, 90, 180, 270]), ["front", "", "rear", ""], fontsize=9)
        ax.set_title(name, fontsize=10.5, pad=8)
    fig.tight_layout(w_pad=0.6)
    save(fig, "polar-patterns")


def intersample():
    fig, ax = plt.subplots(figsize=(6.5, 3))
    n = np.arange(0, 9)
    t = np.linspace(0, 8, 800)
    f = lambda t: np.sin(np.pi / 2 * t + np.pi / 4)
    ax.plot(t, f(t), color=BLUE, lw=2.2)
    m, s, b = ax.stem(n, f(n), linefmt=ORANGE, markerfmt="s", basefmt=" ")
    plt.setp(m, color=ORANGE, ms=7); plt.setp(s, lw=1.4)
    ax.axhline(1, color=INK, lw=1, ls=":"); ax.axhline(.7071, color=ORANGE, lw=1, ls="--")
    ax.set_ylim(-1.15, 1.45); ax.set_xlim(-.2, 9.9)
    ax.text(8.2, 1.22, "true peak\n0.0 dBTP", color=BLUE, va="center", fontsize=9.5)
    ax.text(8.2, .48, "sample peak\n−3.0 dBFS", color=ORANGE, va="center", fontsize=9.5)
    ax.text(.1, 1.2, "line = the waveform the converter rebuilds; ■ = stored samples", fontsize=9.5)
    ax.set_xlabel("Sample number"); ax.set_ylabel("Level (1 = full scale)")
    save(fig, "intersample-peak")


def eq_shapes():
    f = np.geomspace(20, 20000, 700)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    for bands, c, ls, lw in (([("hp", 90)], BLUE, "-", 2.4), ([("peak", 320, 4, -6)], ORANGE, "--", 2.4),
                             ([("peak", 2000, .7, 3)], BLUE, "-.", 2.2), ([("highshelf", 9000, .7071, 2)], INK, ":", 2.6)):
        ax.plot(f, dsp.response(bands, f), color=c, ls=ls, lw=lw)
    freq_axis(ax); ax.set_ylim(-15, 6); ax.set_ylabel("Gain (dB)")
    ax.text(60, -12, "high-pass, 90 Hz", color=BLUE)
    ax.text(390, -5.6, "narrow cut, −6 dB at 320 Hz, Q 4", color=ORANGE, va="center")
    ax.text(1900, 3.5, "wide boost, +3 dB, Q 0.7", color=BLUE, ha="center")
    ax.text(19000, -1.4, "high shelf,\n+2 dB at 9 kHz", ha="right", va="center")
    save(fig, "eq-shapes")


def compression():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.8, 3.1))
    x = np.linspace(-50, 0, 300)
    a.plot(x, x, color=GRAY, lw=1.2, ls=":")
    for ratio, c, ls in ((2, BLUE, "-"), (4, ORANGE, "--"), (20, INK, "-.")):
        y = x + dsp.gain_curve(x, -24, ratio, 6)
        a.plot(x, y, color=c, ls=ls, lw=2.2)
        a.text(.6, y[-1], f"{ratio}:1", color=c, va="center")
    a.axvline(-24, color=GRAY, lw=1); a.text(-25, -47, "threshold\n−24 dB", ha="right", fontsize=9.5)
    a.set_xlabel("Input level (dB)"); a.set_ylabel("Output level (dB)"); a.set_xlim(-50, 0); a.set_ylim(-50, 0)
    n = int(.6 * SR); t = np.arange(n) / SR
    level = np.where((t > .1) & (t < .3), -12.0, -36.0)
    for att, c, ls in ((3, BLUE, "-"), (30, ORANGE, "--")):
        g = dsp.smooth_gain(dsp.gain_curve(level, -24, 4, 0), att, 80)
        b.plot(t * 1000, g, color=c, ls=ls, lw=2.2)
    b.axvspan(100, 300, color=LIGHT, alpha=.7, lw=0); b.text(200, 1.0, "loud part", ha="center", fontsize=9.5)
    b.annotate("3 ms\nattack", (106, -7.6), (82, -7.6), color=BLUE, fontsize=9.5, va="center", ha="right", arrowprops=dict(arrowstyle="-", color=BLUE))
    b.annotate("30 ms\nattack", (131, -5.8), (150, -4.0), color=ORANGE, fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", color=ORANGE))
    b.text(385, -6.2, "80 ms release", fontsize=9.5)
    b.set_ylim(-10, 2); b.set_xlabel("Time (ms)"); b.set_ylabel("Gain change (dB)")
    fig.tight_layout(w_pad=2.2)
    save(fig, "compression")


def comb():
    fig, ax = plt.subplots(figsize=(6.5, 3.1))
    f = np.geomspace(20, 20000, 6000)
    z = np.exp(-2j * np.pi * f * .001)
    ax.plot(f, np.maximum(db(1 + z), -30), color=BLUE, lw=1.9)
    ax.plot(f, db(1 + dsp.lin(-10) * z), color=ORANGE, lw=2.2, ls="--")
    freq_axis(ax); ax.set_ylim(-30, 11); ax.set_ylabel("Change (dB)")
    ax.text(120, 7.4, "equal copies: deep notches (solid)", color=BLUE)
    ax.text(24, -6, "copy 10 dB quieter:\nsmall ripple (dashed)", color=ORANGE, va="center")
    ax.annotate("first notch 500 Hz", (500, -27), (60, -24), va="center", arrowprops=dict(arrowstyle="-", color=INK))
    save(fig, "comb-filter")


def cues():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.8, 3))
    az = np.linspace(0, 90, 91)
    a.plot(az, [spatial.itd_ms(x) for x in az], color=BLUE, lw=2.4)
    a.set_xlabel("Angle to the side (degrees)"); a.set_ylabel("Time difference (ms)"); a.set_xticks([0, 30, 60, 90]); a.set_ylim(0, .75)
    a.annotate("0.66 ms at 90°", (90, .656), (32, .66), va="center", fontsize=9.5, arrowprops=dict(arrowstyle="-", color=INK))
    f = np.geomspace(100, 16000, 200)
    for ang, c, ls in ((90, BLUE, "-"), (30, ORANGE, "--")):
        l, r = spatial.head(ang, 0, f)
        b.plot(f, db(l) - db(r), color=c, ls=ls, lw=2.4)
    freq_axis(b, 100, 16000); b.set_ylabel("Level difference (dB)"); b.set_ylim(0, 26)
    b.text(170, 9.5, "90° (solid)", color=BLUE); b.text(2300, 5, "30° (dashed)", color=ORANGE)
    fig.tight_layout(w_pad=2)
    save(fig, "itd-ild")


def layout():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.8, 3.7), gridspec_kw={"width_ratios": [1.25, 1]})
    for ax in (a, b):
        ax.set_aspect("equal"); ax.axis("off")
    a.add_patch(plt.Circle((0, 0), 1, fill=False, ec=GRAY, lw=1))
    a.plot(0, 0, "o", ms=12, mfc="white", mec=INK, mew=2); a.text(0, -.17, "you", ha="center", fontsize=9.5)
    for n, (az, el) in spatial.SPEAKERS.items():
        p = np.radians(90 + az)
        if el == 0:
            a.plot(np.cos(p), np.sin(p), "s", ms=11, color=BLUE, mec=INK)
            a.text(1.24 * np.cos(p), 1.2 * np.sin(p), f"{n}\n{abs(az)}°", ha="center", va="center", fontsize=9.5)
        else:
            a.plot(.62 * np.cos(p), .62 * np.sin(p), "o", ms=11, mfc="white", mec=ORANGE, mew=2.4)
            a.text(.62 * np.cos(p), .62 * np.sin(p) - .17, n, ha="center", va="center", fontsize=9.5, color=ORANGE)
    a.text(0, -1.45, "from above: ■ ear level, ○ overhead", ha="center", fontsize=9.5)
    a.set_xlim(-1.5, 1.5); a.set_ylim(-1.55, 1.4)
    b.plot([-1.35, 1.35], [0, 0], color=GRAY, lw=1)
    b.plot(0, 0, "o", ms=12, mfc="white", mec=INK, mew=2)
    for ang, n in ((45, "top front\n45°"), (135, "top rear\n135°")):
        p = np.radians(180 - ang)
        b.plot([0, np.cos(p)], [0, np.sin(p)], color=ORANGE, lw=1.6, ls="--")
        b.plot(np.cos(p), np.sin(p), "o", ms=11, mfc="white", mec=ORANGE, mew=2.4)
        b.text(1.1 * np.cos(p), 1.0 * np.sin(p) + .3, n, ha="center", va="center", fontsize=9.5)
    for x, n in ((-1.2, "front"), (1.2, "rear")):
        b.plot(x, 0, "s", ms=11, color=BLUE, mec=INK); b.text(x, -.2, n, ha="center", fontsize=9.5)
    b.text(0, -.62, "from the side", ha="center", fontsize=9.5)
    b.set_xlim(-1.5, 1.5); b.set_ylim(-1.55, 1.4)
    fig.tight_layout()
    save(fig, "layout-714")


def smooth_spectrum(x):
    """1/6-octave band levels in dB."""
    x = meters.as2d(x).mean(axis=1)
    p = np.abs(np.fft.rfft(x)) ** 2
    f = np.fft.rfftfreq(len(x), 1 / SR)
    c = np.cumsum(np.r_[0, p])
    centers = np.geomspace(25, 16000, 130)
    i = np.searchsorted(f, [centers / 2 ** (1 / 12), centers * 2 ** (1 / 12)])
    return centers, 10 * np.log10((c[i[1]] - c[i[0]]) / len(x) ** 2 * 2 + 1e-20)


def scenario(s):
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    f, raw = smooth_spectrum(s["raw"]["lead"]); _, new = smooth_spectrum(s["cleaned"]["lead"])
    ax.plot(f, raw, color=ORANGE, ls="--", lw=2); ax.plot(f, new, color=BLUE, lw=2)
    freq_axis(ax, 25, 16000); ax.set_ylabel("Level per 1/6 octave (dB)"); ax.set_ylim(-85, -25)
    ax.text(29, -34, "raw (dashed): rumble\nand hum on the left", color=ORANGE, va="center")
    ax.text(400, -76, "after high-pass and 320 Hz cut (solid)", color=BLUE, va="center")
    ax.annotate("320 Hz ring", (320, raw[np.argmin(abs(f - 320))]), (900, -31), va="center", arrowprops=dict(arrowstyle="-", color=INK))
    save(fig, "scenario-lead-eq")
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    for key, c, ls, lab in (("raw", ORANGE, "--", "raw take (dashed)"), ("leveled", BLUE, "-", "after ride, de-esser and compressor (solid)")):
        x = s[key]["lead"]; x = x * dsp.lin(-21 - meters.lufs(x))
        t, p = meters.block_power(x, block=.4)
        v = meters.loudness(p); v = np.where(v < -44, np.nan, v)
        ax.plot(t + .2, v, color=c, ls=ls, lw=1.9)
        ax.text(5, -3.6 if key == "raw" else -6.2, lab, color=c)
    for beat, n in ((8, "phrase 1"), (16, "phrase 2"), (24, "phrase 3"), (32, "phrase 4")):
        ax.axvline(beat * .6, color=GRAY, lw=.9, ls=":"); ax.text(beat * .6 + .15, -42.5, n, fontsize=9.5)
    ax.set_xlim(4, 25); ax.set_ylim(-44, -1); ax.set_xlabel("Time (s)"); ax.set_ylabel("Momentary loudness (LUFS)")
    save(fig, "scenario-lead-level")


if __name__ == "__main__":
    for fn in (exposure, room_plan, polar, intersample, eq_shapes, compression, comb, cues, layout):
        fn()
    scenario(mix_stereo.stages())
