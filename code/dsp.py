"""Plain NumPy audio processors for the "Pro Enough" recording guide.

Signals are float arrays shaped (samples,) or (samples, channels), full scale = 1.0.
Written to be read, not to be fast.
"""
import numpy as np

SR = 48000


def db(x):
    """Amplitude ratio -> decibels."""
    return 20 * np.log10(np.maximum(np.abs(x), 1e-12))


def lin(d):
    """Decibels -> amplitude ratio."""
    return 10 ** (np.asarray(d) / 20)


def each_channel(fn, x):
    """Run a mono function on every channel."""
    if x.ndim == 1:
        return fn(x)
    return np.stack([fn(x[:, c]) for c in range(x.shape[1])], axis=1)


# ---------------------------------------------------------------- filters / EQ

def design(kind, freq, q=0.7071, gain_db=0.0, sr=SR):
    """Second-order filter ("biquad") coefficients: hp, lp, bp, peak, lowshelf, highshelf."""
    w = 2 * np.pi * freq / sr
    cw, alpha, A = np.cos(w), np.sin(w) / (2 * q), 10 ** (gain_db / 40)
    if kind == "hp":
        b, a = [(1 + cw) / 2, -(1 + cw), (1 + cw) / 2], [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "lp":
        b, a = [(1 - cw) / 2, 1 - cw, (1 - cw) / 2], [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "bp":
        b, a = [alpha, 0, -alpha], [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "peak":
        b = [1 + alpha * A, -2 * cw, 1 - alpha * A]
        a = [1 + alpha / A, -2 * cw, 1 - alpha / A]
    elif kind in ("lowshelf", "highshelf"):
        s = 1 if kind == "lowshelf" else -1
        r = 2 * np.sqrt(A) * alpha
        b = [A * ((A + 1) - s * (A - 1) * cw + r), s * 2 * A * ((A - 1) - s * (A + 1) * cw),
             A * ((A + 1) - s * (A - 1) * cw - r)]
        a = [(A + 1) + s * (A - 1) * cw + r, -s * 2 * ((A - 1) + s * (A + 1) * cw),
             (A + 1) + s * (A - 1) * cw - r]
    else:
        raise ValueError(kind)
    return np.array(b) / a[0], np.array(a) / a[0]


def run_biquad(b, a, x):
    """Direct form II transposed, one sample at a time."""
    b0, b1, b2 = map(float, b)
    a1, a2 = float(a[1]), float(a[2])
    z1 = z2 = 0.0
    out = []
    for s in x.tolist():
        y = b0 * s + z1
        z1 = b1 * s - a1 * y + z2
        z2 = b2 * s - a2 * y
        out.append(y)
    return np.array(out)


def eq(x, *bands):
    """eq(x, ("hp", 90), ("peak", 320, 2, -4)): bands are (kind, freq, q, gain_db)."""
    for band in bands:
        b, a = design(*band)
        x = each_channel(lambda ch: run_biquad(b, a, ch), x)
    return x


def response(bands, freqs, sr=SR):
    """Gain in dB of a chain of bands at the given frequencies."""
    z = np.exp(-2j * np.pi * np.asarray(freqs) / sr)
    h = np.ones(len(z), complex)
    for band in bands:
        b, a = design(*band)
        h = h * (b[0] + b[1] * z + b[2] * z**2) / (a[0] + a[1] * z + a[2] * z**2)
    return db(h)


# ---------------------------------------------------------------- dynamics

def gain_curve(level_db, threshold, ratio, knee=6.0):
    """Static compressor curve: input level in dB -> gain change in dB (<= 0)."""
    over = np.asarray(level_db, float) - threshold
    slope = 1 / ratio - 1
    soft = slope * (over + knee / 2) ** 2 / (2 * knee) if knee > 0 else 0.0
    return np.where(over <= -knee / 2, 0.0, np.where(over >= knee / 2, slope * over, soft))


def smooth_gain(target_db, attack_ms, release_ms, sr=SR):
    """Fall toward more gain reduction at the attack speed, recover at the release speed."""
    att = float(np.exp(-1 / (attack_ms * 0.001 * sr)))
    rel = float(np.exp(-1 / (release_ms * 0.001 * sr)))
    g, out = 0.0, []
    for t in target_db.tolist():
        k = att if t < g else rel
        g = k * g + (1 - k) * t
        out.append(g)
    return np.array(out)


def compress(x, threshold, ratio, attack=10, release=120, knee=6, makeup=0, key=None):
    """Compressor. `key` is an optional sidechain signal. Returns (audio, gain_db)."""
    det = x if key is None else key
    level = np.abs(det) if det.ndim == 1 else np.abs(det).max(axis=1)
    g = smooth_gain(gain_curve(db(level), threshold, ratio, knee), attack, release)
    amp = lin(g + makeup)
    return (x * amp if x.ndim == 1 else x * amp[:, None]), g


def gate(x, threshold, depth=-30, attack=1, hold=60, release=120, sr=SR):
    """Turn the signal down by `depth` dB whenever it stays under the threshold."""
    level = np.abs(x) if x.ndim == 1 else np.abs(x).max(axis=1)
    is_open = np.convolve(level > lin(threshold), np.ones(int(hold * sr / 1000)))[:len(level)] > 0.5
    att = float(np.exp(-1 / (attack * 0.001 * sr)))
    rel = float(np.exp(-1 / (release * 0.001 * sr)))
    g, out = float(depth), []
    for o in is_open.tolist():
        t = 0.0 if o else float(depth)
        k = att if t > g else rel
        g = k * g + (1 - k) * t
        out.append(g)
    amp = lin(np.array(out))
    return x * amp if x.ndim == 1 else x * amp[:, None]


def deess(x, freq=5500, threshold=-30, ratio=4):
    """Split-band de-esser: compress only what is above `freq`, then add it back."""
    low = eq(x, ("lp", freq, 0.7071))
    high = x - low                       # the two bands add back to the original exactly
    squashed, g = compress(high, threshold, ratio, attack=1, release=60)
    return low + squashed, g


def saturate(x, drive_db=6.0, over=4):
    """tanh soft clipping at 4x the sample rate (so new harmonics don't alias), level matched."""
    def one(ch):
        up = resample(ch, over) * lin(drive_db)
        return resample(np.tanh(up), 1 / over)[:len(ch)]
    y = each_channel(one, x)
    return y * (rms(x) / max(rms(y), 1e-12))


def limit(x, ceiling=-1.0, lookahead_ms=5, sr=SR):
    """Look-ahead limiter driven by true peaks. Returns (audio, gain_db)."""
    st = x[:, None] if x.ndim == 1 else x
    up = np.abs(resample(st, 4)).max(axis=1)
    peak = up[:len(st) * 4].reshape(-1, 4).max(axis=1)
    peak = np.maximum(peak, np.roll(peak, 1))
    need = np.minimum(1.0, lin(ceiling - 0.1) / np.maximum(peak, 1e-9))
    n = int(lookahead_ms * sr / 1000) | 1
    pad = np.pad(need, n - 1, constant_values=1.0)
    held = np.lib.stride_tricks.sliding_window_view(pad, n).min(axis=1)
    win = np.hanning(n + 2)[1:-1]
    g = np.convolve(held, win / win.sum(), "valid")
    y = st * g[:, None]
    return (y[:, 0] if x.ndim == 1 else y), db(g)


# ---------------------------------------------------------------- space

def convolve(x, ir):
    """FFT convolution, trimmed to the input length."""
    n = 1 << int(np.ceil(np.log2(len(x) + len(ir))))
    return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)]


def room_ir(rt60=1.2, predelay_ms=20, damping=5000, seed=1, sr=SR):
    """A reverb impulse response: decaying noise that is 60 dB down after rt60 seconds."""
    n = int(sr * rt60 * 1.2)
    t = np.arange(n) / sr
    noise = np.random.default_rng(seed).standard_normal(n) * 10 ** (-3 * t / rt60)
    noise = eq(noise, ("hp", 250), ("lp", damping))
    ir = np.concatenate([np.zeros(int(sr * predelay_ms / 1000)), noise])
    return ir / np.sqrt((ir**2).sum())


def echo(x, time_s, feedback=0.35, repeats=6, tone=3500, sr=SR):
    """Feedback delay written as a sum of quieter, darker repeats."""
    out, tap, n = np.zeros_like(x), x, int(time_s * sr)
    for _ in range(repeats):
        tap = np.concatenate([np.zeros(n), tap])[:len(x)]
        tap = eq(tap, ("lp", tone))
        out += tap
        tap = tap * feedback
    return out


def pan(x, position):
    """Constant-power pan. -1 = left, 0 = center (-3 dB each side), +1 = right."""
    angle = (position + 1) * np.pi / 4
    return np.stack([x * np.cos(angle), x * np.sin(angle)], axis=1)


def width(st, amount):
    """Scale the side signal: 0 = mono, 1 = unchanged."""
    mid, side = (st[:, 0] + st[:, 1]) / 2, (st[:, 0] - st[:, 1]) / 2
    return np.stack([mid + side * amount, mid - side * amount], axis=1)


# ---------------------------------------------------------------- helpers

def rms(x):
    return float(np.sqrt(np.mean(np.square(x))))


def resample(x, factor):
    """Band-limited resampling with one big FFT (offline only)."""
    n, m = len(x), int(round(len(x) * factor))
    spec = np.fft.rfft(x, axis=0)
    keep = np.zeros((m // 2 + 1,) + x.shape[1:], complex)
    k = min(len(spec), len(keep))
    keep[:k] = spec[:k]
    return np.fft.irfft(keep, m, axis=0) * (m / n)
