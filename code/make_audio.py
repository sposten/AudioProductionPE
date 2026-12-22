"""Render the three listening files into ../audio as 16-bit FLAC with TPDF dither."""
import numpy as np
import soundfile
from dsp import SR, lin
from meters import lufs, report
from mix_stereo import stages, total
from spatial import binaural, finish, objects_from, revise


def dither16(x):
    r = np.random.default_rng(16)
    noise = (r.random(x.shape) - r.random(x.shape)) / 32768
    return np.round(np.clip(x + noise, -1, 32767 / 32768) * 32768).astype(np.int16)


s = stages()
rough = total(s["rough"])
files = {
    "1-static-balance": rough * lin(-18 - lufs(rough)),
    "2-stereo-master": s["final"],
    "3-binaural-headphones": finish(sum(binaural(*o) for o in revise(objects_from(s["space"])).values()), -18.0)[0],
}
for name, x in files.items():
    soundfile.write(f"../audio/{name}.flac", dither16(x), SR, subtype="PCM_16")
    back, sr = soundfile.read(f"../audio/{name}.flac")
    assert sr == SR
    report(name, back)
