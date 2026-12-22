"""Binaural, ambisonic and 7.1.4 versions of the mix, from formulas you can read.

The head is a rigid sphere: arrival times from Woodworth's formula, shadowing from the simple
one-pole one-zero filter of Brown and Duda (1998). A sphere has no outer ears, so this model
carries NO cue for up/down or front/back. Real renderers use measured HRTFs.

Azimuth: 0 = front, +90 = LEFT, -90 = right (the ambisonic convention). Elevation: + = up.
"""
import numpy as np
import dsp
from dsp import SR, db, eq, limit, lin
from meters import band_db, correlation, lufs, mono_change, report, true_peak

HEAD, C = 0.0875, 343.0


def direction(az, el=0.0):
    """Unit vector: x = front, y = left, z = up."""
    a, e = np.radians(az), np.radians(el)
    return np.array([np.cos(a) * np.cos(e), np.sin(a) * np.cos(e), np.sin(e)])


def ear_response(angle, f):
    """Delay and shadow for one ear. angle = radians between the source and that ear's axis."""
    delay = -HEAD / C * np.cos(angle) if angle < np.pi / 2 else HEAD / C * (angle - np.pi / 2)
    floor, theta_min = 0.1, np.radians(150)
    alpha = (1 + floor / 2) + (1 - floor / 2) * np.cos(angle / theta_min * np.pi)
    beta, s = 2 * C / HEAD, 2j * np.pi * f
    return (alpha * s + beta) / (s + beta) * np.exp(-s * (delay + 0.001))     # +1 ms keeps it causal


def head(az, el, f):
    """Complex response (left, right) at the frequencies f."""
    y = direction(az, el)[1]
    return ear_response(np.arccos(y), f), ear_response(np.arccos(-y), f)


def itd_ms(az):
    y = np.arcsin(direction(az)[1])
    return HEAD / C * (y + np.sin(y)) * 1000


def binaural(x, az, el=0.0):
    """Place a mono signal around the head."""
    n = 1 << int(np.ceil(np.log2(len(x) + 4096)))
    f = np.fft.rfftfreq(n, 1 / SR)
    spec = np.fft.rfft(x, n)
    return np.stack([np.fft.irfft(spec * h, n)[:len(x)] for h in head(az, el, f)], axis=1)


# ---------------------------------------------------------------- first-order ambisonics (AmbiX: W, Y, Z, X)

def encode(x, az, el=0.0):
    fx, fy, fz = direction(az, el)
    return np.stack([x, x * fy, x * fz, x * fx], axis=1)


def rotate(ambi, yaw):
    """Turn the whole sound field left by yaw degrees (head tracking turns it by minus the head's yaw)."""
    w, y, z, x = ambi.T
    c, s = np.cos(np.radians(yaw)), np.sin(np.radians(yaw))
    return np.stack([w, y * c + x * s, z, x * c - y * s], axis=1)


RING = [(45, 0), (-45, 0), (135, 0), (-135, 0), (45, 45), (-45, 45), (135, 45), (-135, 45),
        (45, -45), (-45, -45), (135, -45), (-135, -45)]


def ambi_to_binaural(ambi):
    """Feed virtual loudspeakers from the sound field, then put each loudspeaker around the head."""
    out = 0
    for az, el in RING:
        dx, dy, dz = direction(az, el)
        w, y, z, x = ambi.T
        out = out + binaural((w + 1.5 * (x * dx + y * dy + z * dz)) / len(RING), az, el)
    return out


# ---------------------------------------------------------------- 7.1.4

BED = ["L", "R", "C", "LFE", "Lss", "Rss", "Lrs", "Rrs", "Ltf", "Rtf", "Ltr", "Rtr"]
SPEAKERS = {"L": (30, 0), "R": (-30, 0), "C": (0, 0), "Lss": (90, 0), "Rss": (-90, 0), "Lrs": (135, 0),
            "Rrs": (-135, 0), "Ltf": (45, 45), "Rtf": (-45, 45), "Ltr": (135, 45), "Rtr": (-135, 45)}
# BS.1770: side channels count +1.5 dB, the LFE channel is ignored
WEIGHTS = [0 if n == "LFE" else 1.41 if n in ("Lss", "Rss") else 1 for n in BED]
# Lo/Ro style fold-down: every shared or off-front channel 3 dB down
DOWNMIX = {"L": (1, 0), "R": (0, 1), "C": (.707, .707), "Lss": (.707, 0), "Rss": (0, .707), "Lrs": (.707, 0),
           "Rrs": (0, .707), "Ltf": (.707, 0), "Rtf": (0, .707), "Ltr": (.707, 0), "Rtr": (0, .707)}


def ring_gains(az, names):
    """Constant-power pan between the two neighbors in one horizontal layer."""
    order = sorted(names, key=lambda n: SPEAKERS[n][0] % 360)
    angles = [SPEAKERS[n][0] % 360 for n in order]
    az %= 360
    for i, name in enumerate(order):
        a, b = angles[i], angles[(i + 1) % len(order)]
        span, pos = (b - a) % 360, (az - a) % 360
        if pos <= span:
            p = pos / span * np.pi / 2
            return {name: np.cos(p), order[(i + 1) % len(order)]: np.sin(p)}


def render_714(objects):
    out = np.zeros((len(next(iter(objects.values()))[0]), 12))
    for x, az, el in objects.values():
        up = min(max(el, 0), 45) / 45 * np.pi / 2
        for names, layer in ((["L", "R", "C", "Lss", "Rss", "Lrs", "Rrs"], np.cos(up)), (["Ltf", "Rtf", "Ltr", "Rtr"], np.sin(up))):
            for name, g in ring_gains(az, names).items():
                if layer * g > 1e-6:
                    out[:, BED.index(name)] += layer * g * x
    return out


def fold_to_stereo(bed):
    return sum(bed[:, [BED.index(n)]] * np.array(g) for n, g in DOWNMIX.items())


# ---------------------------------------------------------------- the immersive mix

def objects_from(space):
    """Rebuild the mix as positioned mono objects: (signal, azimuth, elevation)."""
    m = lambda n: space[n].mean(axis=1) * np.sqrt(2)      # undo the center pan law
    side = lambda n, c: space[n][:, c]
    return {
        "kick": (m("kick"), 0, 0), "bass": (m("bass"), 0, 0),
        "snare": (m("snare_top") + m("snare_bot"), 0, 0), "lead": (m("lead"), 0, 0),
        "oh_l": (side("overheads", 0), 35, 20), "oh_r": (side("overheads", 1), -35, 20),
        "gtr_l": (np.linalg.norm(space["guitar_l"], axis=1) * np.sign(space["guitar_l"][:, 0]), 70, 0),
        "gtr_r": (np.linalg.norm(space["guitar_r"], axis=1) * np.sign(space["guitar_r"][:, 1]), -70, 0),
        "pad_l": (side("pad", 0), 110, 30), "pad_r": (side("pad", 1), -110, 30),
        "room_l": (side("room", 0), 135, 20), "room_r": (side("room", 1), -135, 20),
        "plate_l": (side("plate", 0), 135, 45), "plate_r": (side("plate", 1), -135, 45),
        "echo": (space["echo"].mean(axis=1) * np.sqrt(2), -150, 0),
    }


def revise(objects):
    """Second pass, after measuring the first: lead up 2 dB, kick and bass spread over L and R."""
    new = dict(objects)
    x, az, el = new["lead"]
    new["lead"] = (x * lin(2), az, el)
    for name in ("kick", "bass"):
        x, _, _ = new.pop(name)
        new[name + "_l"], new[name + "_r"] = (x * lin(-3), 30, 0), (x * lin(-3), -30, 0)
    return new


def finish(x, target, ceiling=-1.0):
    gain = target - lufs(x)
    y, g = limit(x * lin(gain), ceiling)
    fade = np.ones(len(y))
    n = int(1.2 * SR)
    fade[-n:] = np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    return y * fade[:, None], float(g.min())


if __name__ == "__main__":
    from mix_stereo import stages
    s = stages()
    objects = objects_from(s["space"])
    print("--- where things sit:", {n: (o[1], o[2]) for n, o in objects.items()})
    direct = sum(binaural(*o) for o in objects.values())
    out, g = finish(direct, -18.0)
    report("binaural, objects", out)
    field = sum(encode(*o) for o in objects.values())
    report("binaural, 1st-order", finish(ambi_to_binaural(field), -18.0)[0])
    for label, objs in (("first pass", objects), ("second pass", revise(objects))):
        bed = render_714(objs)
        bed *= lin(-18.0 - lufs(bed, WEIGHTS))
        print(f"--- 7.1.4, {label}: {lufs(bed, WEIGHTS):.1f} LKFS, true peak {true_peak(bed):.1f} dBTP")
        levels = [f"{n} {db(dsp.rms(x)):.0f}" if np.any(x) else f"{n} silent" for n, x in zip(BED, bed.T)]
        print("    " + "  ".join(levels[:6]) + "\n    " + "  ".join(levels[6:]))
        report("    folded to 2.0", fold_to_stereo(bed))
        report("    binaural", finish(sum(binaural(*o) for o in objs.values()), -18.0)[0])
        for kind, fn in (("binaural", lambda o: binaural(*o)), ("fold-down", lambda o: fold_to_stereo(render_714({"o": o})))):
            rest = sum(fn(o) for n, o in objs.items() if n != "lead")
            print(f"    lead vs. rest, 1-4 kHz, {kind}: {band_db(fn(objs['lead']), 1000, 4000) - band_db(rest, 1000, 4000):+.1f} dB")
    st = s["mix"]
    print(f"--- interaural correlation: stereo mix {correlation(st):+.2f}, binaural {correlation(out):+.2f}")
    print("--- model cues:", {az: (round(itd_ms(az), 2), round(float(db(head(az, 0, np.array([4000.0]))[0][0]) - db(head(az, 0, np.array([4000.0]))[1][0])), 1)) for az in (0, 15, 30, 60, 90)})
