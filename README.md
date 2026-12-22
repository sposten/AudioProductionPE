# AudioProductionPE — The "Pro Enough" Guide to Recording, Mixing & Spatial Audio

A friendly, practical, zero-gatekeeping guide to recording a clean take, mixing it so it holds up everywhere, and understanding spatial audio, for musicians, podcasters, game makers and anyone with a microphone and a laptop.

## Files in This Repository

- **[`pro-enough-recording-mixing-spatial-audio-guide.md`](pro-enough-recording-mixing-spatial-audio-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, and exercises).
- **[`pro-enough-recording-mixing-spatial-audio-guide.html`](pro-enough-recording-mixing-spatial-audio-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-recording-mixing-spatial-audio-guide.pdf`](pro-enough-recording-mixing-spatial-audio-guide.pdf)** — Ready-to-share PDF version.
- **[`code/`](code/)** — The Part 5 project in plain Python and NumPy: nine synthetic tracks, the processors, the meters, the stereo mix and master, the spatial renders, and tests.
- **[`audio/`](audio/)** — Three 26-second FLAC files made by that code: the static balance, the stereo master, and a binaural version for headphones.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.

## What's Inside

1. **Part 1: Sound, Ears and Rooms** — Sound in one page, decibels untangled, protecting your hearing, room treatment, monitors and headphones.
2. **Part 2: Getting It Recorded** — Choosing a DAW, microphones and placement, interfaces and gain, sample rate and bit depth, latency, running a session, editing.
3. **Part 3: The Mixing Toolbelt** — Balance and panning, EQ, compression, gates and de-essers, reverb and delay, phase and mono, routing and automation, a mix order that works, loudness.
4. **Part 4: Spatial Audio** — How two ears find a sound, binaural and ambisonics, beds and objects, Dolby Atmos, Apple Spatial Audio and Eclipsa Audio, speaker layouts and fold-down checks.
5. **Part 5: One Song, Nine Tracks: Mixing "Low Tide Signal"** — A running project from faulty raw tracks to a stereo master, a binaural render and a 7.1.4 version, with every step measured.
6. **Part 6: Finishing in the Real World** — Mastering, podcasts and dialogue, delivery and metadata, stem separation and AI tools, rights and consent, and a "My mix sounds bad, now what?" playbook.
7. **Appendix A:** The "Pro Enough" Recording, Mixing & Spatial Audio Cheat Sheet.
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More.
10. **Appendix D:** Answers to the Try It Yourself exercises.

## Run the Code

```bash
cd code
uv run --no-project --with numpy python mix_stereo.py
uv run --no-project --with numpy python spatial.py
uv run --no-project --with numpy --with soundfile python make_audio.py
uv run --no-project --with numpy --with scipy --with pyloudnorm python tests.py
```

All the audio is synthesized by the scripts: no samples, no recordings of people.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-recording-mixing-spatial-audio-guide.md
```

Regenerate the figures with `uv run --no-project --with numpy --with matplotlib python figures/make_figures.py`.

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-recording-mixing-spatial-audio-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
