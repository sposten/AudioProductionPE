"""Checks for the processors and meters. Run: uv run --with numpy --with scipy --with pyloudnorm python tests.py"""
import numpy as np
import pyloudnorm
import scipy.signal as sig
import dsp
import meters
from dsp import SR, db

t = np.arange(SR * 5) / SR
sine = np.sin(2 * np.pi * 997 * t)
noise = np.random.default_rng(0).standard_normal((SR * 5, 2)) * 0.1
done = []


def check(name, value, target, tol):
    assert abs(value - target) <= tol, f"{name}: got {value}, wanted {target} +/- {tol}"
    done.append(name)
    print(f"ok  {name:<46} {value:9.3f}  (target {target:g})")


# filters: our loop against scipy, and against the designed response
b, a = dsp.design("peak", 320, 2, -6)
check("biquad vs scipy.lfilter, max error", np.abs(dsp.run_biquad(b, a, noise[:, 0]) - sig.lfilter(b, a, noise[:, 0])).max(), 0, 1e-12)
check("peak EQ gain at its center", dsp.response([("peak", 320, 2, -6)], [320])[0], -6, 1e-6)
check("high-pass is -3 dB at its corner", dsp.response([("hp", 90)], [90])[0], -3.01, 0.01)
check("low shelf, far below its corner", dsp.response([("lowshelf", 200, .7071, 5)], [5])[0], 5, 0.02)
check("high shelf, far above its corner", dsp.response([("highshelf", 4000, .7071, -4)], [20000])[0], -4, 0.1)

# meters
check("997 Hz full-scale sine, one channel, LUFS", meters.lufs(sine), -3.01, 0.02)
check("same sine in both channels, LUFS", meters.lufs(np.stack([sine, sine], 1)), 0.0, 0.02)
check("noise LUFS vs pyloudnorm", meters.lufs(noise), pyloudnorm.Meter(SR).integrated_loudness(noise), 0.05)
quarter = np.sin(2 * np.pi * SR / 4 * t + np.pi / 4)
check("fs/4 sine at 45 degrees, sample peak", meters.sample_peak(quarter), -3.01, 0.01)
check("fs/4 sine at 45 degrees, true peak", meters.true_peak(quarter), 0.0, 0.01)
check("correlation of a polarity-flipped copy", meters.correlation(np.stack([sine, -sine], 1)), -1, 1e-9)

# dynamics
check("4:1 above -20, input -8: gain change", float(dsp.gain_curve(-8, -20, 4, 0)), -9, 1e-9)
loud = 10 ** (-8 / 20) * np.sign(sine)                       # a square wave: its level is constant
y, g = dsp.compress(loud, -20, 4, knee=0)
check("compressor settles at the curve", g[-1], -9, 0.01)
idle, _ = dsp.deess(noise[:, 0], threshold=20)
check("de-esser below threshold changes nothing", np.abs(idle - noise[:, 0]).max(), 0, 1e-12)
hot = noise * 8
over = max(0.0, meters.true_peak(dsp.limit(hot)[0]) + 1)
check("limiter: true peak above a -1 dBTP ceiling, dB", over, 0, 1e-9)
burst = np.concatenate([np.zeros(SR), 0.5 * sine[:SR], np.zeros(SR)])
gated = dsp.gate(burst + 0.001, -20, depth=-30)
check("gate: closed part turned down by", float(db(gated[SR // 2]) - db(0.001)), -30, 0.1)

# space
check("constant-power pan: L^2 + R^2", float((dsp.pan(np.ones(1), 0.37) ** 2).sum()), 1, 1e-12)
check("center pan is -3 dB per side", float(db(dsp.pan(np.ones(1), 0)[0, 0])), -3.01, 0.01)
ir = dsp.room_ir(1.0, 0)
edc = 10 * np.log10(np.cumsum(ir[::-1] ** 2)[::-1])
i5, i25 = np.argmax(edc < -5), np.argmax(edc < -25)
check("reverb RT60 measured from its decay, s", 3 * (i25 - i5) / SR, 1.0, 0.05)
print(len(done), "checks passed")

# spatial
import spatial as sp
check("ITD at 90 degrees, ms", sp.itd_ms(90), 0.656, 0.001)
click = np.zeros(4096); click[100] = 1
smooth = dsp.eq(click, ("lp", 900))
b2 = dsp.resample(sp.binaural(smooth, 90), 8)
lag = (np.argmax(np.correlate(b2[:, 1], b2[:, 0], "full")) - (len(b2) - 1)) / (8 * SR) * 1000
print(f"    (measured from the audio, below 900 Hz: the right ear is {lag:.2f} ms later)")
assert 0.5 < lag < 1.0
b0 = sp.binaural(noise[:, 0], 0)
check("source in front: both ears identical", np.abs(b0[:, 0] - b0[:, 1]).max(), 0, 1e-12)
front, back = sp.binaural(noise[:, 0], 30), sp.binaural(noise[:, 0], 150)
check("30 and 150 degrees are identical on a sphere", np.abs(front - back).max(), 0, 1e-9)
turned = sp.rotate(sp.encode(noise[:, 0], 20), 30)
check("ambisonics: rotate(encode(20), 30) = encode(50)", np.abs(turned - sp.encode(noise[:, 0], 50)).max(), 0, 1e-12)
for az in range(0, 360, 7):
    assert abs(sum(g * g for g in sp.ring_gains(az, ["L", "R", "C", "Lss", "Rss", "Lrs", "Rrs"]).values()) - 1) < 1e-9
print("ok  7.1 ring panner keeps constant power at every angle")
print(len(done) + 1, "checks passed in total")
