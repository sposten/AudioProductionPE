"""Synthesize "Low Tide Signal", a 26-second original piece, as nine raw tracks.

Everything is made from arithmetic: no samples, no recordings. The faults are deliberate and
listed in FAULTS so the mixing stages have something true to find.
"""
import numpy as np
from dsp import SR, convolve, eq, lin, room_ir

BPM = 100
BEAT = 60 / BPM
BARS = 10
N = int((BARS * 4 * BEAT + 2.0) * SR)
FAULTS = {
    "lead": "45 Hz rumble, 60 Hz hum, a 320 Hz room ring, harsh esses, uneven phrases",
    "snare_bot": "reversed polarity (the bottom mic faces the other way)",
    "overheads": "arrive 2.0 ms late (the mics are about 0.7 m farther away)",
    "pad": "too much 200-350 Hz, and a side signal so wide it cancels in mono",
    "bass": "long notes that sit on top of the kick",
}

rng = np.random.default_rng(7)


def hz(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def place(track, sound, beat, gain=1.0):
    i = max(0, int(round(beat * BEAT * SR)))
    n = min(len(sound), len(track) - i)
    if n > 0:
        track[i:i + n] += gain * sound[:n]


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / attack) * np.exp(-t / decay)


# ------------------------------------------------------------- drums

def kick():
    t = np.arange(int(0.35 * SR)) / SR
    phase = 2 * np.pi * np.cumsum(52 + 110 * np.exp(-t / 0.025)) / SR
    return np.sin(phase) * np.exp(-t / 0.11) + 0.25 * eq(rng.standard_normal(len(t)), ("hp", 2500)) * np.exp(-t / 0.004)


def snare():
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05) + 0.5 * np.sin(2 * np.pi * 331 * t) * np.exp(-t / 0.03)
    wires = eq(rng.standard_normal(n), ("hp", 1800)) * np.exp(-t / 0.07)
    return 0.8 * body + 0.35 * wires, -(0.45 * body + 0.8 * wires)     # top mic, bottom mic


def hat(length):
    n = int(0.25 * SR)
    return eq(rng.standard_normal(n), ("hp", 7500)) * np.exp(-np.arange(n) / SR / length)


def drums():
    k, st, sb, hh = (np.zeros(N) for _ in range(4))
    for bar in range(2, BARS):
        b = bar * 4
        hook = bar >= 6
        for beat in ([0, 1.5, 2.5] if hook else [0, 2.5]):
            place(k, kick(), b + beat, 0.9 + 0.1 * rng.random())
        for beat in (1, 3):
            top, bot = snare()
            g = 0.85 + 0.15 * rng.random()
            place(st, top, b + beat, g)
            place(sb, bot, b + beat, g)
        for step in range(8):
            open_hat = hook and step == 7
            place(hh, hat(0.09 if open_hat else 0.03), b + step / 2, (0.9 if step % 2 == 0 else 0.55) + 0.1 * rng.random())
    room = room_ir(0.35, 4, 7000, seed=11)
    kit = 0.45 * k + 0.7 * st + 0.9 * hh
    late = int(0.002 * SR)
    oh = np.stack([np.roll(0.45 * k + 0.7 * st + g * hh + 0.35 * convolve(kit, room), late) for g in (1.1, 0.7)], axis=1)
    return k + 0.05 * st, st + 0.12 * hh + 0.06 * k, sb + 0.08 * k, oh


# ------------------------------------------------------------- pitched parts

CHORDS = [(38, [62, 65, 69, 72]), (34, [62, 65, 69, 74]), (41, [60, 65, 67, 69]), (36, [60, 64, 67, 74])]  # Dm7 Bbmaj7 Fadd9 Cadd9


def bass():
    x = np.zeros(N)
    for bar in range(2, BARS):
        root = CHORDS[bar % 4][0]
        for beat, length, step in ((0, 1.4, 0), (1.5, 0.9, 0), (2.5, 0.9, 7), (3.5, 0.5, 0)):
            n = int((length * BEAT + 0.05) * SR)
            t = np.arange(n) / SR
            f = hz(root + step)
            tone = sum(np.sin(2 * np.pi * f * h * t) / h**1.4 for h in range(1, 9))
            shape = np.minimum(1, t / 0.008) * np.minimum(1, (n / SR - t) / 0.04) * np.exp(-t / 1.5)
            place(x, tone * shape, bar * 4 + beat, 0.8 + 0.2 * rng.random())
    return x


def pluck(freq, seconds, seed):
    """Karplus-Strong string: a noise burst going round a short, slightly lossy loop."""
    period = int(round(SR / freq))
    loop = np.random.default_rng(seed).uniform(-1, 1, period)
    laps = []
    for _ in range(int(seconds * SR / period) + 1):
        laps.append(loop)
        loop = 0.996 * (0.5 * loop + 0.5 * np.roll(loop, 1))
    return np.concatenate(laps)[:int(seconds * SR)]


def guitar(seed):
    x = np.zeros(N)
    r = np.random.default_rng(seed)
    for bar in range(BARS):
        notes = CHORDS[bar % 4][1]
        for i, beat in enumerate((0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5)):
            note = notes[(0, 2, 1, 3, 2, 1, 3, 2)[i]]
            place(x, pluck(hz(note), 1.4, int(r.integers(1e9))), bar * 4 + beat + r.normal(0, 0.012), 0.7 + 0.3 * r.random())
    return eq(x, ("hp", 90), ("peak", 2400, 1.2, 4), ("lp", 7500))


def pad():
    mid, side = np.zeros(N), np.zeros(N)
    for bar in range(BARS):
        n = int(4.4 * BEAT * SR)
        t = np.arange(n) / SR
        shape = np.minimum(1, t / 0.5) * np.minimum(1, (n / SR - t) / 0.35)
        for note in CHORDS[bar % 4][1]:
            f = hz(note - 12)
            for sign, cents in ((1, 5), (-1, -5)):
                tone = sum(np.sin(2 * np.pi * f * 2 ** (cents / 1200) * h * t + h) / h**1.7 for h in range(1, 12))
                place(mid, tone * shape, bar * 4, 0.6)
                place(side, tone * shape, bar * 4, 1.1 * sign)
    st = np.stack([mid + side, mid - side], axis=1)
    return eq(st, ("peak", 270, 0.9, 6))


VOWELS = {"ah": (730, 1090, 2440), "oh": (570, 840, 2410), "ee": (270, 2290, 3010), "eh": (530, 1840, 2480)}
# (beat, length, midi note, vowel, starts with an "s")
MELODY = [(8, 1.5, 69, "oh", 0), (9.5, .5, 67, "eh", 1), (10, 2, 65, "ah", 0), (13, 1, 64, "ee", 1), (14, 2, 67, "oh", 0),
          (16, 1.5, 69, "ah", 1), (17.5, .5, 72, "ee", 0), (18, 2.5, 69, "oh", 0), (21, 1, 67, "eh", 1), (22, 2, 65, "ah", 0),
          (24, 1, 74, "ah", 1), (25, 1, 72, "ee", 0), (26, 2, 69, "oh", 0), (28.5, .5, 69, "eh", 1), (29, 3, 72, "ah", 0),
          (32, 1, 74, "ah", 1), (33, 1, 77, "ee", 0), (34, 2, 72, "oh", 0), (36.5, .5, 69, "eh", 1), (37, 3, 65, "ah", 0)]
PHRASE_DB = {8: -7, 16: 0, 24: 3, 32: -3}      # the singer drifts around the microphone


def lead():
    x, ess_track = np.zeros(N), np.zeros(N)
    for beat, length, note, vowel, ess in MELODY:
        n = int(length * BEAT * SR)
        t = np.arange(n) / SR
        vibrato = 1 + 0.006 * np.sin(2 * np.pi * 5.3 * t) * np.minimum(1, t / 0.4)
        phase = 2 * np.pi * np.cumsum(hz(note - 12) * vibrato) / SR
        source = sum(np.sin(h * phase) / h for h in range(1, 31)) + 0.05 * rng.standard_normal(n)
        voice = sum(g * eq(source, ("bp", f, f / 90)) for f, g in zip(VOWELS[vowel], (1, .6, .35)))
        voice *= np.minimum(1, t / 0.04) * np.minimum(1, (n / SR - t) / 0.08)
        level = lin(PHRASE_DB[max(k for k in PHRASE_DB if k <= beat)])
        place(x, voice, beat, level)
        if ess:
            m = int(0.11 * SR)
            hiss = eq(rng.standard_normal(m), ("hp", 5200), ("lp", 9500)) * np.hanning(m)
            place(ess_track, hiss, beat - 0.15, 0.55 * level)
    t = np.arange(N) / SR
    x = eq(x + ess_track, ("peak", 320, 5, 7))
    x += 0.028 * np.sin(2 * np.pi * 45 * t) * (1 + 0.5 * np.sin(2 * np.pi * 0.3 * t))
    x += 0.012 * np.sin(2 * np.pi * 60 * t) + 0.0015 * rng.standard_normal(N)
    return x


PEAKS = {"kick": -8, "snare_top": -9, "snare_bot": -12, "overheads": -12, "bass": -12,
         "guitar_l": -14, "guitar_r": -14, "pad": -16, "lead": -8}


def make_tracks():
    global rng
    rng = np.random.default_rng(7)
    k, st, sb, oh = drums()
    tracks = {"kick": k, "snare_top": st, "snare_bot": sb, "overheads": oh, "bass": bass(),
              "guitar_l": guitar(101), "guitar_r": guitar(202), "pad": pad(), "lead": lead()}
    return {name: x * lin(PEAKS[name]) / np.abs(x).max() for name, x in tracks.items()}


if __name__ == "__main__":
    from meters import correlation, lufs, sample_peak
    for name, x in make_tracks().items():
        extra = f"  corr {correlation(x):+.2f}" if x.ndim == 2 else ""
        print(f"{name:<10} {'stereo' if x.ndim == 2 else 'mono':<6} peak {sample_peak(x):6.1f} dBFS   {lufs(x):6.1f} LUFS{extra}")
