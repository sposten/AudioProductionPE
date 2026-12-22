# The "Pro Enough" Guide to Recording, Mixing & Spatial Audio

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! You have a song, a podcast, a game soundtrack or a band in the garage, and a computer that can record all of it. You also have the nagging feeling that everybody else knows something you don't, because their recordings sound finished and yours sound like a phone in a sock drawer.

Here's the good news: the gap is mostly not gear. It's a short list of habits (put the microphone in the right place, leave headroom, balance before you process, check in mono, compare at equal loudness) plus enough understanding of decibels, microphones and compressors to know which knob answers which problem. That's what **Pro Enough** means here: you can record a clean take, mix it so it holds up on a car stereo and a phone, deliver a file nobody rejects, and explain what "Atmos" actually does to a mix. You won't be replacing a mastering engineer. You'll know when to hire one.

The guide has six parts. **Part 1** covers sound, decibels, your ears (and keeping them), rooms and speakers. **Part 2** is recording: software, microphones, interfaces, sessions and editing. **Part 3** is the mixing toolbelt, one tool at a time. **Part 4** explains spatial audio, from how two ears find a sound to Dolby Atmos and its open rival. **Part 5** is the running project, **"Low Tide Signal"**: a 26-second original piece in nine tracks with deliberate faults, taken from raw tracks to a stereo master to a binaural and 7.1.4 version, with every processor written in plain Python and every step measured. **Part 6** covers mastering, podcasts, delivery, AI tools, rights, and a "My mix sounds bad, now what?" playbook. Appendices hold a cheat sheet, a glossary, further reading and exercise answers.

You don't need to read music or know any math beyond multiplying. The Python in Part 5 is optional: you can follow the numbers without running a line. *The "Pro Enough" Guide to Signal Processing* covers the math under the hood, *The "Pro Enough" Guide to Music Theory & Songwriting* covers the notes, and this guide stays in the studio between them.

**What was and wasn't tested.** The code in this guide was run, and every measurement printed from it is real output. Nobody has listened to the results: where this guide says a mix improved, it means a number moved, and it says which one. The DAW, microphone and interface sections describe standard practice and published specifications, not hands-on reviews.

*Last updated: December 2026. Software versions, prices, streaming loudness targets and spatial delivery rules change often, so double-check those against the official page before you spend money or deliver a file.*

---

## Part 1: Sound, Ears and Rooms

<style>p:has(> img:only-child) { break-after: avoid; } .mermaid-figure:has(+ p > em:first-child) { break-after: avoid; }</style>

### 1. Why Learn This? (And the 90-Second History Lesson)

A recording is a set of decisions about air. Where the microphone stood, how loud the singer was, which of two sounds got to own the low end: those choices are baked in long before anyone reaches for a plugin. Software has made the tools nearly free, so the decisions are what's left to learn.

They're worth learning even if you never release a song. Clear speech decides whether people finish your video. Balanced effects and music decide whether your game feels expensive. And the skill travels: a compressor is a compressor in every program.

#### The 90-Second History

1. **Sound becomes an object (1877).** Thomas Edison's phonograph scratched vibrations into tinfoil and played them back. For almost fifty years recording stayed mechanical: musicians crowded around a horn, and "mixing" meant telling the trumpet to stand farther away.
2. **Electricity arrives (1920s).** Microphones and amplifiers let engineers record quiet sounds and blend several mics. In December 1931, Alan Blumlein at EMI in London filed a patent that laid out two-channel recording. He called it "binaural." We call it stereo.
3. **Tape (1935 on).** AEG showed its Magnetophon tape recorder at the Berlin radio fair in 1935. Tape could be cut with a razor blade and spliced, so a performance no longer had to be one performance.
4. **Multitrack (1950s to 70s).** Guitarist Les Paul pushed the idea of stacking parts, and Ampex built early eight-track machines in the mid-1950s. By the 1970s a record was assembled over weeks, and mixing had become a craft of its own.
5. **Digital (1980s to 2000s).** The CD made digital sound ordinary. Pro Tools and its rivals then moved the tape machine, the razor blade and eventually the whole console onto a computer.
6. **Sound gets a location (2012 on).** Dolby Atmos reached cinemas with Pixar's *Brave* in June 2012. Instead of only filling channels, a mixer could say "this sound is *there*." Apple Music added Atmos songs in June 2021, and headphones became the most common way to hear them.

Each step made it easier to fix things later. The habit that survived every step is still the best one: get it right at the source.

#### The Whole Job on One Page

```mermaid
flowchart LR
  A["Source and room"] --> B["Microphone"]
  B --> C["Preamp and converter"]
  C --> D["Recording and edit"]
  D --> E["Mix: balance, EQ, dynamics, space"]
  E --> F["Master and check"]
  F --> G["Deliver: stereo, podcast, spatial"]
```

*Figure 1. The chain. A problem is cheapest to fix at the box where it starts.*

Read it left to right when you work and right to left when you troubleshoot. If the master is harsh, ask the mix. If the mix can't fix it, ask the microphone.

> **Try It Yourself (10 mins):** Pick one recording you love and one you made (a voice memo counts). On the same headphones, at a comfortable volume, write three plain-English differences ("the voice is closer," "I can hear the room"). For each, guess which box in Figure 1 caused it. Keep the list: by Part 3 you'll know what to do about each line.

### 2. Sound in One Page

You need five ideas about sound, and you can carry them all in your head.

**Sound is air pressure wobbling.** A speaker cone pushes, the air squeezes, the squeeze travels, your eardrum moves. The size of the wobble is **amplitude** (we hear it as loudness). The number of wobbles per second is **frequency**, in **hertz (Hz)** (we hear it as pitch).

**People hear roughly 20 Hz to 20,000 Hz,** and the top end drops with age and noise damage. Plenty of adults hear nothing above 15,000 Hz and enjoy music just fine.

**Octaves are doublings.** From 100 to 200 Hz is an octave; so is 5,000 to 10,000. That's why frequency displays are drawn with 100, 1,000 and 10,000 evenly spaced: your ear works in ratios.

**Real sounds are stacks.** A note at 110 Hz also contains energy at 220, 330, 440 and so on. The lowest is the **fundamental**, the rest are **harmonics**, and their mixture is **timbre**, the reason a flute and a guitar playing the same note don't sound alike. It's also why a bass guitar survives a phone speaker that can't reproduce its fundamental: you hear the harmonics and your brain fills in the note.

**Sound has a size.** Speed is about 343 meters per second in room-temperature air, so wavelength is $343 / f$:

| Frequency | Wavelength | What it means |
|---|---|---|
| 50 Hz | 6.9 m | Bigger than most bedrooms, so rooms mess with bass |
| 100 Hz | 3.4 m | Bends around furniture and through thin walls |
| 1,000 Hz | 34 cm | About the size of a head |
| 10,000 Hz | 3.4 cm | Blocked by a hand, absorbed by a curtain |

That table explains more studio mysteries than any plugin manual. Bass problems need big, thick solutions; treble problems yield to a blanket.

#### The Map You'll Mix With

| Band | Range | What lives there | Too much is called |
|---|---|---|---|
| Sub | 20–60 Hz | Kick weight, synth bass, truck rumble | Boomy |
| Bass | 60–250 Hz | Bass notes, warmth, chest of a voice | Muddy |
| Low mids | 250–500 Hz | Body of guitars, room boxiness | Boxy |
| Mids | 500 Hz–2 kHz | Melody, words, most of the energy | Honky, nasal |
| Presence | 2–5 kHz | Clarity, pick attack, consonants | Harsh |
| Sibilance | 5–9 kHz | "S" sounds, cymbals | Piercing |
| Air | 9–20 kHz | Shimmer, breath, hiss | Brittle |

The borders are conventions, not physics. Learn the words, because half of mixing is translating "it's boxy" into "cut a little around 350."

> **Try It Yourself (10 mins):** (a) What's the wavelength of a 200 Hz tone? (b) A bass guitar's low E is about 41 Hz. List its first four harmonics. Which could a phone speaker that gives up below 300 Hz reproduce? (c) If you have any DAW with an EQ, sweep a narrow boost slowly across a song at low volume and note which word from the table fits each region.

### 3. Decibels Untangled: dBFS, dBu, SPL and LUFS

"It's at minus eighteen" means nothing until you ask *minus eighteen what?* The decibel is the most useful and most confusing unit in audio, and the confusion has a single cause: **a decibel is a ratio, not an amount.** Saying "6 dB" is like saying "twice as much." The letters after "dB" tell you twice as much as *what*.

#### The Ratio

For amplitude-like things (voltage, sample values, sound pressure):

$$ \text{dB} = 20 \log_{10}\!\left(\frac{A}{A_\text{ref}}\right) $$

For power-like things, the 20 becomes a 10. You need about five values:

| Change | Amplitude ratio | In practice |
|---|---|---|
| +1 dB | × 1.12 | Barely noticeable on a whole mix |
| +3 dB | × 1.41 | Double the power; two unrelated equal sounds together |
| +6 dB | × 2 | Double the amplitude; two *identical* sounds together |
| +10 dB | × 3.16 | Roughly "twice as loud" to most listeners |
| +20 dB | × 10 | Enormous |

Why logarithms? Because the quietest sound you can hear and the loudest you can stand differ in pressure by a factor of about a million. "0 to 120 dB" is easier to put on a fader.

#### The Four References

| Unit | Compared with | Where you see it | Typical numbers |
|---|---|---|---|
| **dB SPL** | 20 micropascals, about the faintest audible sound | Air: rooms, stages, sound meters | Talking 60, loud mix room 85, rock show 100+ |
| **dBu** | 0.775 volts | Cables, preamps, interface specs | Mic −50, pro line level +4 |
| **dBFS** | The largest value a digital file can hold | DAW meters | Peaks −12 while recording; 0 is the ceiling |
| **LUFS** | Full scale, weighted for hearing and averaged over time | Loudness meters, streaming specs | Song −14, podcast −16, TV −23 |

Three notes save a lot of grief.

**dBFS runs downward from zero.** There's nothing above 0 dBFS in an ordinary file, so meters read negative. A peak that tries to go higher is flattened: **clipping**.

**Peak and loudness are different questions.** A single hand clap can peak at −1 dBFS and be nowhere near loud. A dense chord can peak at −10 and feel huge. The gap between the peak and the average (RMS) level is the **crest factor**. Use peaks to avoid clipping; use LUFS to compare how loud things are.

**LUFS (also written LKFS) is a recipe.** The ITU standard BS.1770 filters the audio to resemble hearing (less bass, a bit more treble), averages power in 400 ms blocks, and ignores the silent and very quiet ones so a pause doesn't drag the number down. **Integrated** LUFS covers the whole program, **short-term** the last 3 seconds, **momentary** the last 0.4. A difference of one LU is one dB.

#### Worked: From Lips to File

A singer produces 94 dB SPL at the microphone, which is a firm voice up close. A common stage dynamic mic, the Shure SM58, is specified at 1.85 millivolts for exactly that pressure. In dBu:

$$ 20\log_{10}\!\left(\frac{0.00185}{0.775}\right) \approx -52\ \text{dBu} $$

Suppose your interface's fully open input clips at +4 dBu equivalent after its preamp (every model differs; it's in the manual) and you want peaks 12 dB below that, at −8 dBu. The preamp must add $-8 - (-52) = 44$ dB of **gain**. If the singer leans in and gets 6 dB louder, the file peaks at −6 dBFS instead of −12, and nothing breaks. That's headroom, and it's why you leave it.

#### Adding Sounds

Decibels don't add like money. Two *unrelated* sounds at 60 dB make 63, not 120. Sixteen unrelated tracks at −18 make about −6. Sixteen *identical* tracks would make +6 and clip. Real mixes land in between, so a mix bus that creeps up as you add tracks isn't a fault; it's arithmetic.

> [!TIP]
> **When someone gives you a level, repeat it back with the missing letters.** "Minus eighteen dBFS average, or minus eighteen LUFS?" You'll sound careful, not clueless, and about a third of the time you'll have caught a real mistake.

> **Try It Yourself (10 mins):** (a) A fader goes from −10 to −4. What happened to the amplitude? (b) Three unrelated machines each make 85 dB SPL where you stand. What's the total? (c) A file peaks at −3 dBFS and its RMS level is −19 dBFS. What's the crest factor? (d) A song measures −9 LUFS and a service plays it at −14. How much does it get turned down?

### 4. Your Hearing, and How to Keep It

Your ears are the only studio monitor you can't replace. Inner-ear hair cells don't grow back, and the damage is quiet: no pain, just a slow loss of the top end, and sometimes **tinnitus**, a ringing that never leaves. This section comes before the fun parts on purpose.

#### Dose = Level × Time

Two US agencies publish numbers, and they don't match.

| | NIOSH (recommendation) | OSHA (legal workplace limit) |
|---|---|---|
| 8-hour level | 85 dBA | 90 dBA (hearing program starts at 85) |
| Halve the time for every | 3 dB | 5 dB |
| 94 or 95 dBA | 1 hour at 94 | 4 hours at 95 |
| 100 dBA | 15 minutes | 2 hours |

NIOSH's figure is the health advice; OSHA's is the law's compromise. NIOSH estimated the lifetime excess risk of work-related hearing loss at about 8% for its limit and 25% for OSHA's. Follow NIOSH. (**dBA** is dB SPL with bass turned down to mimic the ear; every phone meter app shows it.)

![Line chart of allowed daily time against level, the NIOSH line falling much faster than the OSHA line](figures/exposure-time.svg)

*Figure 2. How long until a full daily dose. Note the vertical scale: each few decibels costs you half your time.*

For everyday listening, the World Health Organization and the ITU suggest a weekly budget: 80 dB for 40 hours for adults, 75 dB for children. Many phones can track headphone level against it.

#### Worked Example

A band rehearses for 90 minutes at 100 dBA. By NIOSH's rule, 15 minutes is a full dose, so 90 minutes is **six days' worth**. By OSHA's rule it's 75% of one. The ears in the room don't care which agency is right. Wear plugs.

#### Habits That Work

- **Mix at a conversational level,** around 70–80 dB SPL. If you must raise your voice to talk over the speakers, it's too loud.
- **Check loud briefly, then turn down.** A loud listen lasts 30 seconds.
- **Turn the volume down before** you plug in headphones, change a cable, open a session, or touch a mic near speakers. Feedback in headphones is a real injury risk.
- **Take ten minutes off every hour.** Ears fatigue, and tired ears add treble. This is a quality rule as much as a safety one.
- **Use proper plugs for loud sources.** Musicians' plugs with flat filters keep music intelligible. Foam plugs block more but muffle.
- **Protect the drummer first,** and anyone standing by a guitar amp.
- **Get a hearing test** if you're serious. It's a baseline, and it tells you what you can't hear.

> [!WARNING]
> **Ringing or muffled hearing after a session is a sign of overexposure, even if it fades by morning.** If it lasts, or you lose hearing suddenly in one ear, see a doctor promptly; sudden loss is treated as urgent.

#### Loud Sounds Better, and That's a Trap

The ear is less sensitive to bass and extreme treble at low volume and flattens out as things get louder. So *any* louder version sounds fuller and more exciting. This fools everyone, including people selling plugins. The defense is called **level matching**: when you compare two versions, set them to the same loudness first. It'll come up in nearly every section of Part 3.

> **Try It Yourself (10 mins):** Install a sound level app (NIOSH publishes a free one for iPhone) and measure your usual listening level at your ears for a minute. Phone apps are approximate, but good enough. Then use Figure 2 to find your daily limit there. (b) By NIOSH's 3 dB rule, how long may you spend at 91 dBA? (c) At 88?

### 5. Rooms: Treatment Isn't Soundproofing

People buy foam to keep the neighbors happy. It doesn't. Two different problems share one confusing vocabulary, so split them now.

| | Soundproofing (isolation) | Acoustic treatment |
|---|---|---|
| Goal | Keep sound in or out | Make the sound *inside* accurate |
| Works by | Mass, air-tight seals, decoupled layers | Absorbing and scattering reflections |
| Looks like | Double drywall, solid doors, door seals | Thick panels, bass traps, full bookshelves |
| Foam squares? | Useless | Helps treble only |
| Cost | High; mostly construction | Modest; often DIY |

For isolation on a budget: seal the gaps (sound leaks like water, so a door sweep beats a wall of foam), pick a quiet hour, and turn down.

#### What the Room Does to You

**Reflections.** Sound reaches your ears directly, then again off the desk, walls and ceiling a few milliseconds later. The copies interfere and carve notches in what you hear (Section 20 shows the shape).

**Room modes.** Between two parallel walls, waves whose half-length fits the gap build up. The lowest is $343 / (2 \times \text{distance})$. For a room 4.2 × 3.0 × 2.4 m, that's about **41, 57 and 71 Hz**, plus multiples. At some spots those notes boom; at others they vanish. A mix made in a spot where 57 Hz disappears comes out with too much of it.

**Reverberation.** A bare room keeps ringing, and that ring gets recorded with every take.

#### A Plan for a Normal Bedroom

![Plan of a room with speakers and listener in a triangle, panels at the side-wall reflection points and traps in the corners](figures/room-plan.svg)

*Figure 3. A starting layout. The dashed lines are first reflections: treat the wall where they bounce.*

1. **Face the short wall,** centered left to right, so both speakers see the same room.
2. **Sit about 38% of the way** from the front wall. It's a rule of thumb that avoids the worst mode positions, not a law. Never sit against the back wall or in the exact middle.
3. **Make an equal triangle** with the speakers, tweeters at ear height, angled at you.
4. **Kill first reflections.** Sit in place while a friend slides a mirror along the side wall. Wherever you see a tweeter, hang a panel. Do the ceiling if you can.
5. **Trap the corners.** Bass collects there. Use thick absorbers (10 cm or more of mineral wool or rigid fiberglass, wrapped in fabric), floor to ceiling if possible.
6. **Break up the back wall** with a full bookshelf or a thick panel.

Thin foam everywhere is the classic mistake. It eats treble, leaves the bass, and turns the room dull *and* boomy.

> [!CAUTION]
> **Wrap mineral wool or fiberglass in fabric, wear gloves and a dust mask while cutting it, and don't hang anything heavy above a chair** without real fixings. Don't cover vents, heaters or outlets, and choose fire-rated material.

For *recording*, you can cheat: a duvet hung behind the singer, a closet full of clothes, a mattress on its side. Put the soft stuff **behind the performer**, because that's what a cardioid mic is looking at.

> **Try It Yourself (15 mins):** (a) Clap once in your room and in your clothes closet. Which rings? (b) Measure your room and compute its three lowest modes. (c) Play a slow bass-heavy song and walk around. Find one spot where the bass doubles and one where it nearly disappears. Is your chair in either?

### 6. Monitors and Headphones

You can only fix what you can hear. The aim isn't speakers that flatter; it's speakers that *tell on you*.

**Studio monitors** are speakers built for an even response rather than a pleasing one. For a bedroom, a pair with 5-inch woofers is plenty. Bigger woofers in an untreated small room buy more bass trouble, not more truth. Most are **active**: the amplifier is inside, so you connect them straight to the interface.

**Headphones** remove the room from the argument. That's why they're the honest choice in a bad room, at 1 a.m., or for editing.

| | Closed-back | Open-back |
|---|---|---|
| Leakage | Low | High, both ways |
| Best for | Recording (clicks don't leak into the mic) | Mixing, long sessions |
| Weakness | Bass can be uneven | Useless next to a live mic |

If you buy one pair, buy closed-back wired ones and learn them well. What headphones get wrong is space: each ear hears only its own channel, so panning feels extreme and reverb feels louder than it will on speakers. They also make bass level hard to judge. Section 25 explains the physics.

#### Making Flawed Speakers Useful

- **Learn them with references.** Play ten songs you know well. If all ten seem bass-light on your speakers, your speakers are bass-light, and your mix should seem bass-light too.
- **Mark a volume.** Pick a comfortable level, tape a line by the knob, and mix there. Your judgment of bass depends on it.
- **Check elsewhere.** Phone speaker, car, cheap earbuds. This is called **translation**, and it's the actual exam.
- **Consider correction** (software that measures the room or a headphone model and applies EQ). It helps with tone. It can't remove an echo or fill a deep notch.

Never mix over **Bluetooth**. The codec changes the sound a little; the delay (well over 100 ms on many earbuds) makes playing along impossible. As a *checking* device, though, Bluetooth earbuds are perfect, because that's what your listeners use.

> [!NOTE]
> **Spend in this order:** a treated corner of a room, decent closed headphones, one good-enough microphone, an interface, then monitors. A \$2,000 monitor in a bare square room is a very expensive way to hear the room.

> **Try It Yourself (20 mins):** Choose three commercial songs near the style you want to make. Listen on your main setup and on a phone speaker. For each, write down how loud the vocal is compared with the snare, and how much bass survives on the phone. These are now your **reference tracks**; put copies in a folder. You'll use them in Section 22.
