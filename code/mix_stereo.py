"""Mix "Low Tide Signal" in stages, measuring after every one. Run: python mix_stereo.py"""
import numpy as np
import dsp
from dsp import SR, compress, deess, echo, eq, lin, limit, pan, saturate, width
from make_tracks import BEAT, make_tracks
from meters import band_db, block_power, correlation, loudness, lufs, mono_change, report, short_term, true_peak

# position in the stereo field; stereo tracks keep their own width
PAN = {"kick": 0, "snare_top": 0, "snare_bot": 0, "bass": 0, "guitar_l": -0.8, "guitar_r": 0.8, "lead": 0}
# static balance, set once by meter: the target loudness of every track on its own
FADERS = {"kick": -23, "snare_top": -26, "snare_bot": -33, "overheads": -31, "bass": -25,
          "guitar_l": -30, "guitar_r": -30, "pad": -33, "lead": -21}


def place_in_stereo(name, x):
    return x if x.ndim == 2 else pan(x, PAN[name])


def balance(tracks):
    """Fader moves only: bring each track to its target loudness."""
    out = {}
    for name, x in tracks.items():
        st = place_in_stereo(name, x)
        out[name] = st * lin(FADERS[name] - lufs(st))
    return out


def total(stems):
    return sum(stems.values())


def phrase_range(x):
    """Loudest minus quietest sung phrase (8 beats each), in LU."""
    values = [lufs(x[int(b * BEAT * SR):int((b + 7.8) * BEAT * SR)]) for b in (8, 16, 24, 32)]
    return max(values) - min(values)


def ess_level(x):
    """Loudest 50 ms above 5 kHz compared with the loudness of the whole track, in dB."""
    hi = eq(x, ("hp", 5000))
    n = SR // 20
    blocks = hi[:len(hi) // n * n].reshape(-1, n)
    return 10 * np.log10((blocks**2).mean(axis=1).max()) - lufs(x)


# ---------------------------------------------------------------- stage 1: repairs and EQ

def clean(tracks):
    t = dict(tracks)
    t["snare_bot"] = -t["snare_bot"]                                       # polarity button
    early = int(0.002 * SR)
    t["overheads"] = np.concatenate([t["overheads"][early:], np.zeros((early, 2))])
    t["lead"] = eq(t["lead"], ("hp", 90), ("hp", 90), ("peak", 320, 4, -6),
                   ("highshelf", 9000, .7071, 2))
    t["bass"] = eq(t["bass"], ("hp", 35), ("peak", 60, 1.2, -3), ("peak", 750, 1, 3))
    t["kick"] = eq(t["kick"], ("peak", 60, 1.2, 2), ("peak", 300, 1.2, -3))
    t["pad"] = width(eq(t["pad"], ("hp", 150), ("peak", 270, 0.9, -7)), 0.45)
    for g in ("guitar_l", "guitar_r"):
        t[g] = eq(t[g], ("hp", 140), ("peak", 2600, 1.2, -3))              # room for the voice
    t["overheads"] = eq(t["overheads"], ("hp", 300))
    return t


# ---------------------------------------------------------------- stage 2: dynamics

def control(tracks):
    t, gains = dict(tracks), {}
    # ride the level first (automation), then compress what's left
    ride = np.ones(len(t["lead"]))
    for start, change in ((8, 6), (16, 0), (24, -2.5), (32, 2.5)):
        ride[int((start - 0.4) * BEAT * SR):] = lin(change)
    ride = np.convolve(np.pad(ride, 2400, mode="edge"), np.hanning(4801) / np.hanning(4801).sum(), "valid")
    x = t["lead"] * ride
    x, gains["deess"] = deess(x, 5000, -36, 4)
    x, gains["lead"] = compress(x, -24, 3, attack=8, release=120)
    t["lead"] = x
    t["bass"], gains["bass"] = compress(t["bass"], -20, 4, attack=20, release=150)
    t["bass"], gains["duck"] = compress(t["bass"], -30, 2, attack=2, release=90, key=t["kick"])   # sidechain
    t["bass"] = saturate(t["bass"], 6)
    t["snare_top"] = dsp.gate(t["snare_top"], -26, depth=-15, hold=80, release=100)
    t["snare_bot"] = dsp.gate(t["snare_bot"], -26, depth=-15, hold=80, release=100)
    return t, gains


# ---------------------------------------------------------------- stage 3: space and buses

def add_space(stems):
    """Two sends (a short room, a longer plate) and one timed echo, all on their own returns."""
    s = dict(stems)
    irs = [[dsp.room_ir(rt, pre, damp, seed) for seed in seeds] for rt, pre, damp, seeds in
           ((0.5, 5, 6500, (21, 22)), (1.6, 45, 5000, (31, 32)))]

    def send(sources, ir):
        mono = eq(sum(g * stems[n].mean(axis=1) for n, g in sources.items()), ("hp", 200))
        return np.stack([dsp.convolve(mono, k) for k in ir], axis=1)

    s["room"] = send({"snare_top": 0.35, "overheads": 0.3, "guitar_l": 0.25, "guitar_r": 0.25, "lead": 0.12}, irs[0])
    s["plate"] = send({"lead": 0.22, "snare_top": 0.2, "pad": 0.2}, irs[1])
    dotted = 0.75 * BEAT
    s["echo"] = pan(echo(eq(stems["lead"].mean(axis=1), ("hp", 300)), dotted), 0.35) * lin(-17)
    return s


SECTION_RIDES = ((0, 0.0), (8, -1.0), (24, 1.0))            # beats, dB on the music bus


def bus_mix(stems):
    drums = sum(stems[n] for n in ("kick", "snare_top", "snare_bot", "overheads"))
    drums, _ = compress(drums, -18, 2, attack=25, release=120)
    music = sum(stems[n] for n in ("guitar_l", "guitar_r", "pad"))
    ride = np.zeros(len(music))
    for beat, change in SECTION_RIDES:
        ride[int(beat * BEAT * SR):] = change
    music = music * lin(ride)[:, None]
    fx = stems["room"] + stems["plate"] + stems["echo"]
    mix = drums + stems["bass"] + music + stems["lead"] + fx
    mix, glue = compress(mix, -20, 1.5, attack=30, release=200)
    return mix, glue


# ---------------------------------------------------------------- stage 4: master

def master(mix, target=-14.0, ceiling=-1.0):
    x = eq(mix, ("hp", 28), ("highshelf", 8000, .7071, 1.5))
    gain = target - lufs(x)
    for _ in range(4):                                # limiting costs a little loudness: iterate
        y, g = limit(x * lin(gain), ceiling)
        gain += target - lufs(y)
    fade = np.ones(len(y))
    n = int(1.2 * SR)
    fade[-n:] = np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    return y * fade[:, None], g


def stages():
    raw = make_tracks()
    rough = balance(raw)
    cleaned = clean(raw)
    leveled, gains = control(cleaned)
    space = add_space(balance(leveled))
    mix, glue = bus_mix(space)
    final, lim = master(mix)
    return dict(raw=raw, rough=rough, cleaned=cleaned, clean_mix=balance(cleaned), leveled=leveled, gains=gains,
                dyn_mix=balance(leveled), space=space, mix=mix, glue=glue, final=final, lim=lim)


if __name__ == "__main__":
    s = stages()
    print("--- mixes")
    report("unity (faders at 0)", sum(place_in_stereo(n, x) for n, x in s["raw"].items()))
    report("1 static balance", total(s["rough"]))
    report("2 repairs + EQ", total(s["clean_mix"]))
    report("3 dynamics", total(s["dyn_mix"]))
    report("4 space + buses", s["mix"])
    report("5 master", s["final"])
    print("--- lead")
    for label, t in (("raw", s["raw"]), ("cleaned", s["cleaned"]), ("leveled", s["leveled"])):
        x = t["lead"]
        print(f"{label:<8} below 80 Hz {band_db(x, 20, 80) - band_db(x, 100, 5000):6.1f} dB   "
              f"280-360 Hz {band_db(x, 280, 360) - band_db(x, 100, 5000):6.1f} dB   "
              f"phrase range {phrase_range(x):4.1f} LU   ess {ess_level(x):+5.1f} dB")
    print("--- snare: top + bottom, 150-250 Hz")
    r, c = s["raw"], s["cleaned"]
    print(f"top alone {band_db(r['snare_top'], 150, 250):6.1f}   as recorded {band_db(r['snare_top'] + r['snare_bot'], 150, 250):6.1f}"
          f"   polarity flipped {band_db(c['snare_top'] + c['snare_bot'], 150, 250):6.1f} dB")
    print("--- pad:  corr / mono change")
    for label, t in (("raw", r), ("cleaned", c)):
        print(f"{label:<8} {correlation(t['pad']):+5.2f}  {mono_change(t['pad']):+6.1f} LU")
    print("--- gain reduction, most:", {k: round(float(v.min()), 1) for k, v in s["gains"].items()},
          "glue", round(float(s["glue"].min()), 1), "limiter", round(float(s["lim"].min()), 1))
    k, b = s["dyn_mix"]["kick"].mean(axis=1), s["dyn_mix"]["bass"].mean(axis=1)
    rk, rb = s["rough"]["kick"].mean(axis=1), s["rough"]["bass"].mean(axis=1)
    hits = [int((bar * 4 + 2.5) * BEAT * SR) for bar in range(2, 10)]
    ratio = lambda k, b: np.mean([dsp.db(dsp.rms(k[i:i + 4800])) - dsp.db(dsp.rms(b[i:i + 4800])) for i in hits])
    print(f"--- kick over bass, first 100 ms of a hit: rough {ratio(rk, rb):+.1f} dB, after ducking {ratio(k, b):+.1f} dB")
    for name in ("clean_mix", "dyn_mix"):
        lead = s[name]["lead"]
        rest = total(s[name]) - lead
        print(f"--- {name}: lead minus everything else, 1-4 kHz: {band_db(lead, 1000, 4000) - band_db(rest, 1000, 4000):+.1f} dB")
