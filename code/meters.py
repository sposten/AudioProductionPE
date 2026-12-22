"""Peak, true peak, RMS, LUFS (ITU-R BS.1770 method) and correlation meters."""
import numpy as np
from dsp import SR, db, resample, rms, run_biquad


def as2d(x):
    return x[:, None] if x.ndim == 1 else x


def sample_peak(x):
    return float(db(np.abs(x).max()))


def true_peak(x):
    """Peak of the 4x oversampled waveform, in dBTP."""
    return float(db(np.abs(resample(as2d(x), 4)).max()))


# K-weighting at 48 kHz: a treble shelf (the head) and a high-pass, as tabulated in BS.1770
SHELF = ([1.53512485958697, -2.69169618940638, 1.19839281085285],
         [1.0, -1.69065929318241, 0.73248077421585])
RLB = ([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621])


def block_power(x, weights=None, block=0.4, hop=0.1):
    """Channel-weighted mean square of K-weighted audio in overlapping blocks."""
    x = as2d(x)
    weights = np.ones(x.shape[1]) if weights is None else np.asarray(weights, float)
    total = np.zeros(len(x) + 1)
    for c, w in enumerate(weights):
        if w > 0:
            k = run_biquad(*RLB, run_biquad(*SHELF, x[:, c]))
            total[1:] += w * np.cumsum(k**2)
    n, h = int(block * SR), int(hop * SR)
    starts = np.arange(0, len(x) - n + 1, h)
    return starts / SR, (total[starts + n] - total[starts]) / n


def loudness(power):
    return -0.691 + 10 * np.log10(np.maximum(power, 1e-20))


def lufs(x, weights=None):
    """Integrated loudness with the -70 LUFS and -10 LU gates."""
    _, p = block_power(x, weights)
    p = p[loudness(p) > -70]
    if len(p) == 0:
        return -np.inf
    return float(loudness(p[loudness(p) > loudness(p.mean()) - 10].mean()))


def short_term(x):
    """3-second loudness over time: (seconds, LUFS)."""
    t, p = block_power(x, block=3.0)
    return t, loudness(p)


def correlation(st):
    """+1 = mono, 0 = unrelated, below 0 = cancels in mono."""
    left, right = st[:, 0], st[:, 1]
    return float((left * right).sum() / np.sqrt((left**2).sum() * (right**2).sum() + 1e-20))


def mono_change(st):
    """Loudness change in LU when a stereo mix is folded to mono, 0.5*(L+R) on both sides."""
    mono = st.mean(axis=1)
    return lufs(np.stack([mono, mono], axis=1)) - lufs(st)


def band_db(x, lo, hi):
    """RMS level in dB of the part of the signal between two frequencies."""
    x = as2d(x)
    spec = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    keep = (f >= lo) & (f < hi)
    return float(10 * np.log10(2 * (np.abs(spec[keep]) ** 2).sum() / len(x) ** 2 / x.shape[1] + 1e-20))


def report(name, x):
    x2 = as2d(x)
    line = (f"{name:<22} peak {sample_peak(x):6.1f}  true {true_peak(x):6.1f}  "
            f"LUFS {lufs(x):6.1f}  crest {sample_peak(x) - float(db(rms(x))):5.1f}")
    if x2.shape[1] == 2:
        line += f"  corr {correlation(x):+5.2f}  mono {mono_change(x):+5.1f} LU"
    print(line)
