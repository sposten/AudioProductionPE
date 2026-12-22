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
  A["Source"] --> B["Mic"]
  B --> C["Preamp"]
  C --> D["Edit"]
  D --> E["Mix"]
  E --> F["Master"]
  F --> G["Deliver"]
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

Suppose your interface's converter reaches 0 dBFS when the preamp feeds it +4 dBu (every model differs; it's in the manual), and you want peaks 12 dB below that, at −8 dBu. The preamp must add $-8 - (-52) = 44$ dB of **gain**. If the singer leans in and gets 6 dB louder, the file peaks at −6 dBFS instead of −12, and nothing breaks. That's headroom, and it's why you leave it.

#### Adding Sounds

Decibels don't add like money. Two *unrelated* sounds at 60 dB make 63, not 120. Sixteen unrelated tracks at −18 make about −6. Sixteen *identical* tracks would make +6 and clip. Real mixes land in between, so a mix bus that creeps up as you add tracks isn't a fault; it's arithmetic.

> [!TIP]
> **When someone gives you a level, repeat it back with the missing letters.** "Minus eighteen dBFS average, or minus eighteen LUFS?" You'll sound careful, not clueless, and now and then you'll catch a real mistake.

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

## Part 2: Getting It Recorded

### 7. Pick a DAW and a Starter Kit

A **DAW** (digital audio workstation) is the program where you record, edit and mix. Every serious one can make a professional record. The differences are workflow, price and what your friends use, so the best DAW is the one you'll open tomorrow.

| DAW (December 2026) | Runs on | License and rough price | Best at |
|---|---|---|---|
| **REAPER** 7.86 | Windows, Mac, Linux | \$60 discounted (personal use, or a business grossing up to \$20,000 a year); \$225 commercial. A license covers versions through 8.99 | Recording and mixing anything; small, fast, endlessly configurable |
| **GarageBand** 10.4 (Mac) | Mac, iPhone, iPad | Free | First projects; sessions open in Logic later |
| **Logic Pro** 13 | Mac, iPad (separate app) | \$199.99 once on the Mac, or by Apple Creator Studio subscription (\$12.99 a month) | Songwriting plus mixing, big instrument library, Atmos built in |
| **Ableton Live** 12 | Windows, Mac | List \$99 Intro, \$349 Standard, \$749 Suite. Live 13 is announced for early 2027 | Beats, loops, performing |
| **Pro Tools** 2026 | Windows, Mac | Free Intro tier with tight track limits; paid tiers by subscription (Artist is about \$99 a year) | Studio sessions, film and TV post |
| **Audacity** 4.0 | Windows, Mac, Linux | Free, open source | Trimming, cleaning, single-voice recording |

Check current pricing before buying; sales are constant. Two cautions. Audacity 4 arrived in September 2026 as a rebuild, and its first releases shipped without some 3.x features, including the mixer view and MIDI tracks, so look at its release notes if you rely on those. And Pro Tools Intro's limits are fine for learning, not for a band.

Not sure? **Mac: GarageBand. Anything else: REAPER.** Stay for ten projects before you shop again. Cubase, Studio One, FL Studio, Bitwig and DaVinci Resolve's Fairlight page are all respectable too.

#### Words Every DAW Shares

- **Track:** one lane of audio or notes. **Clip / region / item:** a block of recording on it.
- **Session / project:** the file that remembers everything. It *points to* the audio files, so move the whole folder, never just the file.
- **Plugin:** an add-on processor or instrument (**VST3**, **AU** on Mac, **AAX** for Pro Tools).
- **Bounce / render / export:** turn the session into a finished file.
- **Bus / aux / group:** a track that other tracks feed (Section 21).

#### The Starter Kit

A computer you already own; a two-input audio interface; one microphone, stand and pop filter; an XLR cable; closed wired headphones. Bought carefully, that's a few hundred dollars, and less used. Skip for now: channel strips, tube preamps, plugin bundles, "vocal booth" foam. Your DAW's built-in EQ, compressor and reverb are good enough for every exercise here.

> [!IMPORTANT]
> **Back up like you mean it.** Three copies, two kinds of storage, one somewhere else. A performance can't be re-downloaded. End every session by copying the project folder.

> **Try It Yourself (20 mins):** Install a DAW. Make a project named `2026-12-test`, set it to 48 kHz and 24-bit, record 20 seconds of anything, cut the silence off both ends, and export a WAV. Then find the project folder on disk and locate the raw recording inside it. You've now used the whole chain once.

### 8. Microphones: Types and Patterns

A microphone turns pressure into voltage. Two facts decide most choices: *how* it does that (type) and *where it listens* (pattern).

#### Three Types

| Type | How it works | Character | Watch out |
|---|---|---|---|
| **Dynamic** | A coil on a diaphragm moves in a magnet | Tough, handles loud sources, less detail up top | Quiet output, so it needs plenty of gain |
| **Condenser** | A charged diaphragm forms a capacitor | Sensitive, detailed, extended treble | Needs phantom power; hears your fridge too |
| **Ribbon** | A thin metal strip in a magnet | Smooth top end, usually figure-8 | Fragile; read the phantom power note in Section 10 |

The internet says "condensers for vocals." In an untreated bedroom, a dynamic mic a few centimeters from the mouth often gives a drier take, because closeness makes the voice loud relative to the room. **The room picks the mic as often as the source does.**

A **USB microphone** is a mic plus interface in one. It's a fine choice for one person talking. It's a dead end for two mics, because most computers dislike juggling two separate USB clocks.

#### Four Patterns

![Four polar plots: omni, cardioid, hypercardioid and figure-8, with rear lobes dashed](figures/polar-patterns.svg)

*Figure 4. Textbook pickup patterns, front at the top; rings are 10 dB apart. Dashed lobes pick up with reversed polarity.*

- **Omni** hears all directions equally. Natural tone, no proximity effect, lots of room.
- **Cardioid** rejects the rear. The default.
- **Hypercardioid** is tighter at the front but hears a little from directly behind. Its deaf spots are about 110° off the front, so stage wedges go to the side, not behind.
- **Figure-8** hears front and back and is deaf at the sides: ideal for two singers facing each other, or for putting a guitar in the null while recording a voice.

Real microphones follow these shapes in the mids and drift at the extremes. The most useful move is to **aim the null**, not the front: point the dead spot at whatever you don't want.

#### Proximity Effect

Directional mics boost bass as you get closer. At 5 cm the boost is large; at 30 cm it's modest. Radio voices exploit it. Uncontrolled, it means the tone changes every time the singer sways. Omnis don't do it.

```mermaid
flowchart TD
  A{"Is the room treated or dead?"} -->|"No"| B["Dynamic cardioid, close"]
  A -->|"Yes"| C{"Is the source very loud?"}
  C -->|"Yes"| D["Dynamic, or a condenser with a pad"]
  C -->|"No"| E{"Want detail or smoothness?"}
  E -->|"Detail"| F["Condenser"]
  E -->|"Smoothness"| G["Ribbon"]
```

*Figure 5. A first guess at a microphone. Your ears outrank the chart.*

> **Try It Yourself (15 mins):** With any mic (a phone will do), record one sentence at 5 cm, 20 cm and 1 m, then adjust playback so all three are equally loud. Write down how the bass and the room sound change. (b) A singer with a loud guitar amp behind them has a cardioid mic. Where should the amp be relative to the mic, and where if the mic is hypercardioid?

### 9. Mic Placement: Voice, Guitar, Drums, Piano

Moving a microphone 5 cm changes more than any EQ. The trick is to do it *on purpose*: one person moves the mic while another listens on headphones, or record short tests and label them out loud ("thirty centimeters, pointing at the twelfth fret").

#### Voice

- Start **15–20 cm** away with a **pop filter** about halfway between.
- Turn the mic **slightly off-axis** (aimed at the corner of the mouth). "P" and "S" blasts fly straight past.
- In a bad room come closer, 5–10 cm, and use a high-pass filter for the added bass.
- Set the lyrics so the singer isn't looking down, which squeezes the throat and changes the tone.
- The headphone mix is part of the microphone technique. A singer who can't hear pitch goes sharp or flat; one who hears too much of themselves holds back.

#### Acoustic Guitar

- Small condenser, **20–30 cm** from where the neck meets the body (around the 12th fret), aimed slightly toward the sound hole.
- **Not straight at the hole.** That's where the boom comes from.
- For stereo, record the part twice and pan the takes apart. Two *performances* sound wide and survive mono better than two mics on one.

#### Electric Guitar

- Dynamic mic almost touching the amp's grille. The **center of the cone** is brightest; sliding toward the edge gets darker. That one axis is most of the art.
- Use less distortion than feels right in the room.
- No amp? Plug straight in (use the **Hi-Z / instrument** input) and use an amp simulator. Record the clean signal so you can change your mind.

#### Drums

Fewer mics, better placed, beats a microphone on every shell.

| Mics you have | Put them here |
|---|---|
| 1 | In front of the kit at chest height, 1–1.5 m out; move until balanced |
| 2 | Kick, plus one overhead above the snare side |
| 3 | Kick, snare, one overhead |
| 4 | Kick, snare, two overheads |

Measure from the snare's center to *each* overhead with a string and make the distances **equal**, so the snare arrives at both at once and stays centered. Tune the drums and stop the rattles first. No kit or neighbors? Programmed drums are normal; *The "Pro Enough" Guide to Finger Drumming* covers playing them by hand.

#### Piano

- **Upright:** open the top lid, or remove the lower front panel, and place two mics about 30 cm away, one toward the low strings, one toward the high.
- **Grand:** lid up, two mics 30–40 cm above the strings near the hammers, 30 cm or more apart. Move back for a classical picture.
- Listen for pedal thumps and a squeaky bench before the good take, not after.

#### The 3:1 Rule

With several mics on several sources, keep each mic at least **three times** farther from the *other* source than from its own. The leak then arrives about 9.5 dB quieter, so the interference is mild. It's a guide for separate sources, not for two mics on one.

> [!TIP]
> **Record ten seconds, then listen in the DAW, not in the room.** What you hear standing next to the drummer isn't what the microphone heard.

> **Try It Yourself (25 mins):** Choose one source: your voice, a guitar, a kitchen pot. Record five 10-second tests, changing *one* thing each time (distance, angle, height, room position). Match their loudness, listen without looking at the names, and pick a winner. (b) Two singers stand 90 cm apart, each with their own mic. By the 3:1 rule, how close should each mic be?

### 10. Interfaces, Phantom Power and Gain Staging

The **audio interface** is the box between microphones and computer. Inside are **preamps** (which raise tiny mic voltages), **converters** (analog to digital and back) and a headphone amp. Modern budget converters are excellent. Pay for enough inputs, solid drivers and a preamp with enough gain for your mic.

#### Which Hole?

| Signal | Typical level | Connector and setting |
|---|---|---|
| Microphone | −60 to −30 dBu | XLR, mic input |
| Electric guitar or bass | Medium, needs very high input impedance | 1/4-inch, **Hi-Z / Inst** on |
| Keyboard, synth, mixer | About −10 dBV to +4 dBu | 1/4-inch, **Line** |

Consumer gear is specified at −10 dBV and professional gear at +4 dBu. The letters differ, so subtracting doesn't work: the real gap is about **11.8 dB**.

**Balanced** cables (XLR, or TRS, with two black bands on the plug) carry the signal twice with opposite polarity. The receiver flips one copy and adds them, so any hum picked up along the way cancels. Use balanced cables for anything long.

#### Phantom Power

Condensers need electricity, and the interface sends it, 48 volts, up the same cable. That's **phantom power**, the button marked **48V**.

- Dynamic mics on balanced cables ignore it.
- **Ribbons: be careful.** Many modern ribbons tolerate it, but some vintage designs, a miswired or shorted cable, or plugging in while it's live can damage the ribbon. Leave it off unless the manual says otherwise.
- Turn it **off**, wait a few seconds, then plug or unplug. Mute the speakers first, because it pops.
- Many interfaces switch 48V for two inputs at once. Check before you add a ribbon next to a condenser.

#### Gain Staging: One Rule, Four Places

**Gain staging** means keeping the signal comfortable at each step: well above the noise, well below the ceiling.

```mermaid
flowchart LR
  A["Preamp<br/>peaks -12"] --> B["Clip gain<br/>evened out"]
  B --> C["Plugins<br/>out = in"]
  C --> D["Mix bus<br/>peaks -6"]
```

*Figure 6. Levels to aim for, in dBFS. They're targets with slack, not commandments.*

1. Ask for the **loudest part** of the song, not a polite "check, one two." People get 6 dB louder when they perform.
2. Turn up the preamp until peaks land around **−12 dBFS**. Average level will be near −18 to −24. That looks small. It's right.
3. Watch for the clip light. **Preamp clipping can't be undone**; a quiet 24-bit take can simply be turned up.
4. Inside the DAW, the mixer works in 32-bit floating point, which effectively can't clip between tracks. But plugins that imitate analog gear react to level, and the final file has a hard ceiling. So keep the same habits.

> [!NOTE]
> **"32-bit float recording"** on some recorders means two converters cover a huge range, so gain matters far less. It doesn't stop the *microphone* from distorting, or the singer from being too far away.

> **Try It Yourself (10 mins):** Set gain for speech so normal talking peaks at −18 dBFS. Now shout as you would in a chorus. What's the peak? That's why you test loud. (b) Your peaks hit −2 dBFS in rehearsal. How much should you lower the preamp to reach −12?

### 11. Sample Rate and Bit Depth Without the Myths

Digital audio measures the voltage thousands of times a second and writes each value down. *How often* is the **sample rate**. *How finely* is the **bit depth**. More has been written nonsensically about these two numbers than about any other topic in audio.

#### Sample Rate Sets the Highest Frequency. That's All.

A sample rate of 48,000 captures everything below 24,000 Hz. Captures it **exactly**, not as a staircase: the converter rebuilds the one smooth curve that fits the samples. Drawing stair steps between dots is a picture of the *storage*, not the sound. (The sampling theorem says why, and the Signal Processing guide proves it out.) Anything above the limit must be filtered off before sampling, or it folds down as false tones, called **aliasing**.

| Rate | Use it for |
|---|---|
| **44.1 kHz** | Old CD standard; fine if a project already uses it |
| **48 kHz** | Default: video, games, podcasts, Atmos |
| **96 kHz** | Recordings you'll slow down a lot; certain clients. Doubles file size and CPU |

Some processing does benefit from higher rates inside, notably distortion, and good plugins handle that by **oversampling** on their own.

#### Bit Depth Sets the Noise Floor. That's All.

Each bit is worth about 6 dB between the loudest sound and the rounding noise.

| Depth | Theoretical range | Use |
|---|---|---|
| 16-bit | About 98 dB | Final CD-style delivery |
| 24-bit | About 146 dB | Recording (real converters reach roughly 110–125) |
| 32-bit float | Effectively unlimited inside the DAW | Processing, passing files between programs |

Record at **24-bit**. You leave 12 dB of headroom and still sit far above any noise your room can't beat. When you finally export to 16-bit, turn on **dither**, a whisper of noise that turns ugly rounding errors into a smooth hiss. Dither once, at the end.

#### True Peak: The Curve Between the Dots

Because the real waveform is the curve, it can rise *above* the highest sample.

![A sine wave whose stored samples all sit at 0.71 while the curve between them reaches 1.0](figures/intersample-peak.svg)

*Figure 7. Every stored sample is at −3.0 dBFS, but the rebuilt waveform reaches 0.0.*

This is a real computed case, a tone at a quarter of the sample rate. An ordinary peak meter is wrong by 3 dB. A **true peak** meter (**dBTP**) estimates the curve by oversampling. That's why delivery specs say "−1 dBTP."

#### How Big Are the Files?

One mono track at 48 kHz and 24-bit is $48{,}000 \times 3$ bytes per second, about **8.6 MB a minute**. Twenty-four tracks for an hour: about 12 GB.

> **Try It Yourself (10 mins):** (a) What's the highest frequency a 44.1 kHz file can hold? (b) How many megabytes is a 4-minute stereo file at 48 kHz, 24-bit? (c) A forum post says 96 kHz sounds smoother "because there are more steps." In one sentence, what's wrong with that?

### 12. Latency: Why You Hear Yourself Late

Press a key, wait, hear the note. That gap is **latency**, and it can wreck a performance. The computer handles audio in chunks called **buffers**, because it can't do everything at once. Bigger chunks mean safer processing and longer waits.

$$ \text{one buffer} = \frac{\text{buffer size}}{\text{sample rate}} $$

| Buffer (samples) | One buffer at 48 kHz | Good for |
|---|---|---|
| 64 | 1.3 ms | Playing software instruments, if the computer copes |
| 128 | 2.7 ms | Recording |
| 256 | 5.3 ms | Recording, smaller computers |
| 1,024 | 21.3 ms | Mixing |

You wait for at least one buffer in and one out, plus converters and safety margins, so the **round trip** is more than twice the table. Most DAWs display it. Sound travels about 30 cm in 0.9 ms, so a 5 ms delay is like standing 1.7 m from your amp. Under roughly 10 ms is comfortable for most players; singers on headphones are the pickiest, because the late copy combs against the voice in their own skull.

#### Three Ways Around It

1. **Direct monitoring.** The interface feeds the mic straight to the headphones, skipping the computer. Nearly zero delay. **Mute that track in the DAW** or you'll hear it twice.
2. **Small buffer, few plugins.** Record at 128, then raise to 1,024 for mixing. Look-ahead limiters and linear-phase EQs add their own delay, so bypass them while recording.
3. **Freeze or bounce** heavy instrument tracks to audio first.

Clicks and pops during recording are **dropouts**: the computer missed its deadline. Raise the buffer one notch, plug in the laptop, close the browser. On Windows, use the maker's **ASIO** driver.

> [!NOTE]
> **Recorded too late?** DAWs shift takes to compensate for the round trip, using what the driver reports. If overdubs land consistently late, record the metronome back through a cable from output to input, measure the offset, and enter it in the settings.

> **Try It Yourself (10 mins):** (a) How long is a 512-sample buffer at 48 kHz? (b) Find your DAW's latency display. Write down the round trip at the smallest and largest buffers. (c) Two players stand 6 m apart on a stage. How late do they hear each other, in milliseconds?

### 13. Running a Session: Takes, Comping and Care

A session is ten percent technology and ninety percent keeping a nervous human comfortable. The engineer's job is to be ready, boring and kind.

#### Before Anyone Arrives

- Template open, tracks **named** (`Lead Vox`, not `Audio 14`), tempo and key entered, click working.
- Cables tested, stands up, headphone mix roughed in, spare cable, water on the floor (never on the desk).
- **Agree on the paperwork early:** who's credited, who owns the recording, who gets copies. Section 39 has the short version.
- Fridge off, phone in airplane mode, door sign up. (Put your car keys in the fridge so you remember to turn it back on.)

#### During

1. **Record the warm-up.** Relaxed first takes win more often than anyone admits.
2. Get three or four **full takes** before fixing details.
3. Take notes as you go: a lyric sheet with marks per take. `++` great, `ok`, `x` for a wrong word. Symbols, not colors.
4. **Punch in** (record over a small spot) for single bad lines. Start two bars early so breath and energy match.
5. Give one instruction at a time, phrased as an image rather than a fault. "Tell it to one person" works; "you were flat" makes the next take flat too.
6. **Record 30 seconds of silence** in the room. You'll need that **room tone** for edits.
7. Quit before the voice does. Usually that's well under three hours.

#### Comping

**Comping** means building one performance from the best parts of several takes. Most DAWs stack them in **take lanes**.

- Choose by **feel first, pitch second**. Timing and tuning can be nudged; conviction can't.
- Pick phrases, not syllables. Ten edits per line sounds like ten edits per line.
- Cut in silence or on a breath or consonant, never mid-vowel, with a **crossfade** of 5–20 ms.
- Check that breaths make sense: two in a row is a giveaway.
- Listen through once with your eyes shut. If you notice an edit, redo it.

> [!TIP]
> **Print a rough mix the same day.** Artists fall in love with it, you remember what you were hearing, and a month later it reminds you what the song was about before you improved it to death.

> **Try It Yourself (30 mins):** Record yourself reading or singing one 30-second passage three times. Mark a sheet while listening once through each. Build a comp using at least one phrase from every take, with crossfades. Then export it and ask a friend how many edits they hear.

### 14. Editing: Cleaning Up Without Killing It

Editing happens before mixing. Mixing around a mistake costs an hour; removing it costs a minute. The rule: **save a copy, edit the copy, stop when it's clean, not when it's perfect.**

#### The Pass, in Order

1. **Trim and fade.** Cut dead space, and put a short fade on each clip edge. A cut away from zero makes a click because the waveform jumps; a 5 ms fade removes the jump.
2. **Remove noises.** Chair creaks, count-ins, coughs. Lower breaths by 6–10 dB rather than deleting them. A singer who never inhales is unsettling.
3. **Even out with clip gain.** Raise the mumbled line, lower the shouted one. Do it *before* the compressor, so the compressor has an easy day.
4. **Timing.** Fix what bothers you, using your ears first and the grid second. Quantizing everything to 100% removes the reason you hired a human. Move groups of drum mics **together**, or their phase relationship breaks.
5. **Pitch.** Correct sour notes gently. Transparent tuning keeps vibrato and slides and moves only the average. Heavy tuning is a style: choose it, don't drift into it.
6. **Noise reduction, lightly.** These tools learn a noise "fingerprint" and subtract it. Too much makes a watery, chirping sound. Aim for *less noticeable*, not silent; the music will hide the rest.
7. **Consolidate and label,** then save as a new version: `song_mix_01`.

#### Two Editing Skills to Steal

**The crossfade.** When joining two pieces of the same steady sound, use an *equal-gain* fade (they're alike, so they add fully). When joining two different sounds, use *equal-power* (they add like strangers, so an equal-gain fade would dip about 3 dB in the middle).

**The nudge test.** Unsure if a moved note is better? Loop two bars and toggle undo and redo. If you can't choose after three loops, it doesn't matter. Move on.

#### Know When to Stop

A take with a spine-tingling moment and one late chord is a great take. If you're zoomed in so far you can see single samples and nothing is clicking, zoom out and play the song.

> **Try It Yourself (20 mins):** Take your comp from Section 13. Trim it, fade every edge, lower the breaths by 8 dB, and even out the phrases using clip gain only. Bypass-compare by exporting both. (b) Why should all the microphones on a drum kit be moved as a group?

## Part 3: The Mixing Toolbelt

### 15. The Static Mix: Balance and Panning

Mixing is mostly turning things up and down. Everything else in this part exists to make turning things up and down *work*. So start with the **static mix**: faders and pan only, no plugins.

#### A Method That Doesn't Stall

1. Pull every fader down.
2. Loop the **busiest section**, usually the last chorus.
3. Bring up the most important thing first. In most songs that's the voice.
4. Add the rhythm (kick, snare), then bass, then everything else in order of importance.
5. Bring each new track up from silence until you *miss it if it's muted*, then stop.
6. Take 15 minutes. Then listen to the entire song from another room, through the open door.

The other-room test is magic. Details vanish and balance remains. If the voice disappears or the snare is all you hear, you know it at once.

Expect a decent static mix to be most of the way there. If it isn't, the trouble is probably in the recording or the arrangement: two parts fighting for one job won't be cured by EQ. **Mute is a mixing tool.**

#### Panning

**Panning** sets how much of a track goes left and right. A typical pan knob is **constant-power**: at the center each side is 3 dB down, so a sound swept across doesn't bulge in the middle.

- **Center:** lead voice, kick, snare, bass. They carry the song and need both speakers.
- **Sides:** doubles, harmonies, keyboards, percussion. Put parts with similar rhythm opposite each other.
- **Pick a drum viewpoint** (player's or audience's) and stick to it.
- **Be brave.** Beginners pan everything 10% left or right, which is the same as center but blurrier. Try three positions first: left, center, right.
- **Balance the edges.** If a bright shaker sits left, something with similar energy belongs on the right.

Remember who's listening: one earbud, a phone, a café ceiling speaker. Nothing essential should exist only on one side.

> [!TIP]
> **Set your balance on small speakers or quietly.** If the mix works when it's barely audible, it will work anywhere. Quiet listening is also the easiest way to hear whether the voice is loud enough.

> **Try It Yourself (30 mins):** Take any multitrack (your own, or the raw tracks generated by this guide's code) and make a static mix in 15 minutes flat with a timer. Print it. Then hide the DAW's screen and listen from the hallway. Write three fader moves, make them, print again. (b) With a constant-power pan, how loud is each side when the sound is centered?

### 16. EQ: Carving Room

An **equalizer** turns parts of the spectrum up or down. Balance is a fader for the whole track; EQ is a fader for a slice of it.

![Four EQ curves: a 90 Hz high-pass, a narrow cut at 320 Hz, a wide boost at 2 kHz and a high shelf](figures/eq-shapes.svg)

*Figure 8. The four shapes you need, computed from this guide's own filter code.*

- **High-pass (low-cut):** removes everything below a point. The steepness is in dB per octave.
- **Bell / peak:** a bump or dip with a center, a **gain** and a width called **Q**. High Q is narrow.
- **Shelf:** raises or lowers everything beyond a point.
- **Low-pass:** removes the top.

#### Four Jobs, In This Order

1. **Remove what isn't the instrument.** High-pass voice around 80–100 Hz and guitar around 80–140. Go up until it thins, then back off. Don't high-pass everything out of habit; low mids are where warmth lives.
2. **Fix a problem.** Something rings, booms or honks. Find it and cut it **narrowly**.
3. **Make room.** Two parts share a band. Decide who owns it, then dip the *other* one 2–4 dB there, widely.
4. **Flatter it.** Small, wide boosts: air on a voice, snap on a snare.

To find an ugly resonance, make a narrow boost, sweep slowly, stop where it's worst, and turn the boost into a cut. One warning: *everything* sounds awful with a big narrow boost. So listen first, name the problem ("boxy"), then hunt only in that word's range from Section 2.

#### Where to Look First

| Source | Often cut | Often lift |
|---|---|---|
| Voice | Rumble below 80–100; boxiness 250–500 | Presence 3–5 kHz; air above 10 kHz |
| Kick | Cardboard 250–500 | Thump 50–80; click 2–5 kHz |
| Snare | Ring (find it) | Body around 200; crack 2–5 kHz |
| Bass | Mud 150–300 if it fights the kick | Growl 700 Hz–1.5 kHz for small speakers |
| Acoustic guitar | Boom 100–200 | Sparkle 8–12 kHz |
| Electric guitar | Fizz above 8 kHz; mud below 100 | Bite 2–4 kHz |

These are places to *look*, not settings to copy.

#### Habits

- **EQ in the mix, not in solo.** A guitar that sounds thin alone may be exactly right with the band.
- **Cuts narrow, boosts wide,** and seldom more than 6 dB. If you need 12, move the microphone.
- **Level match** when you compare. A boost is louder, and louder wins unfairly.
- **Dynamic EQ** applies a band only when it's too loud. Good for a voice that turns harsh only on the high notes.
- **Linear-phase** EQ avoids shifting the timing of frequencies but can smear attacks and adds delay. Use ordinary EQ until you have a specific reason.

> **Try It Yourself (20 mins):** On a voice recording: high-pass from 40 Hz upward until it sounds thin, then back off. Find one boxy spot and cut 3–4 dB. Add a 2 dB shelf above 9 kHz. Set the output so bypassed and active are equally loud, then toggle blind (eyes shut, click many times). Can you tell which is which, and do you *prefer* it? (b) A guitar and a voice clash around 3 kHz. Which one do you cut?

### 17. Compression: A Fast, Obedient Fader

A **compressor** turns loud parts down automatically. After that you can turn the whole track up, so the quiet parts are heard. Think of an assistant with a hand on the fader and strict instructions.

#### The Controls

- **Threshold:** the level where the assistant acts.
- **Ratio:** how firmly. At 4:1, every 4 dB over the threshold comes out as 1.
- **Attack:** how quickly the fader goes down.
- **Release:** how quickly it returns.
- **Knee:** whether it starts abruptly or gradually.
- **Makeup gain:** turn the result back up.
- **Gain reduction (GR) meter:** how many dB it's removing right now. This is the meter to watch.

![Left: output against input for three ratios. Right: gain change over time for a fast and a slow attack](figures/compression.svg)

*Figure 9. Left, what a ratio does (threshold −24 dB, soft knee). Right, 4:1 on a sound that jumps from −36 to −12 dB: the fast attack clamps at once; the slow one lets the first moments through.*

**Worked example.** Threshold −24, ratio 4:1, input peak −10. That's 14 dB over. $14 / 4 = 3.5$, so the output is $-24 + 3.5 = -20.5$ dB, and the meter reads **10.5 dB** of gain reduction.

#### Attack and Release Are the Personality

A **slow attack** (20–40 ms) lets the hit through and tames the body: punch. A **fast attack** (under 5 ms) catches the hit itself: smoother, and duller if you overdo it. A **fast release** brings up the tail and room: excitement, or **pumping**. A **slow release** just rides the level. Very fast settings on bass can distort, because the compressor starts following individual waves.

| Source | Ratio | Attack | Release | GR to aim for |
|---|---|---|---|---|
| Voice | 3:1 | 5–15 ms | 80–150 ms | 3–6 dB |
| Bass | 4:1 | 15–30 ms | 100–200 ms | 3–6 dB |
| Snare | 4:1 | 10–30 ms | 80–150 ms | 3–6 dB |
| Drum bus | 2:1 | 20–40 ms | 100 ms or auto | 1–3 dB |
| Whole mix | 1.5:1 to 2:1 | 30 ms | Auto | 1–2 dB |

**How to set it:** make it obvious, then back off. Drop the threshold until GR shows 10 dB. Adjust attack and release until the *movement* suits the song. Then raise the threshold to a sane amount, match the loudness, and compare.

#### Useful Variations

- **Two gentle compressors** in a row sound more natural than one working hard.
- **Parallel compression:** blend a squashed copy under the original. You lift quiet detail and keep the peaks.
- **Limiter:** a compressor with an extreme ratio and near-instant attack. It's a safety net and a loudness tool.
- **Multiband:** separate compressors for each frequency range. Powerful, and an easy way to wreck a mix. Later.

> [!CAUTION]
> **If you can't say what a compressor is for, bypass it.** "Because it's a vocal" isn't a reason. "The verses disappear behind the guitar" is.

> **Try It Yourself (20 mins):** (a) Threshold −20, ratio 5:1, peak −5. What comes out, and what does the GR meter read? (b) Put a 4:1 compressor on a drum loop with 10 dB of GR. Loop it and compare a 1 ms and a 40 ms attack, level matched. Describe the snare in each. (c) A voice has quiet verses and one huge note. Would you compress first or use clip gain first, and why?

### 18. Gates, De-essers and Saturation

Three specialists. Each solves one problem brilliantly and causes trouble when used as decoration.

#### Gates and Expanders

A **gate** turns a track down when it falls *below* a threshold. Use it to quiet a tom mic between hits, or amp hiss between riffs.

- **Range / depth:** 10–15 dB of reduction usually sounds more natural than silence.
- **Hold and release:** long enough that notes finish. Chattering means the hold is too short.
- **Look-ahead** opens just before the hit, so attacks survive.

On voices, prefer cutting by hand or an **expander** (a gentle gate). A hard gate on speech makes the background noise pop on and off, which draws more attention than leaving it alone.

#### De-essers

Recorded "S" sounds are bursts at roughly 5–9 kHz, and compression plus a treble boost makes them worse. A **de-esser** is a compressor that listens and acts only up there.

Set the frequency by soloing the detector if it lets you. Then lower the threshold until the esses calm down, and back off before the singer develops a lisp. Aim for 3–6 dB on the worst ones. Extreme cases are better handled by turning individual esses down by hand.

Order: usually *before* a bright EQ boost and either side of the compressor. Try both.

#### Saturation

**Saturation** is gentle distortion. Push a signal into something that rounds off its peaks and it gains harmonics that weren't there. This helps in three ways:

- **Audibility on small speakers.** Harmonics of a 50 Hz bass at 100, 150 and 200 Hz tell the ear about a note the phone can't play.
- **Density.** Rounded peaks mean a higher average at the same peak.
- **Attitude.** Tape, tube and transformer plugins each have a flavor.

It's easy to overdo, since each track sounds better alone and the sum turns to gravel. Saturation creates new high frequencies, so software versions should **oversample** to avoid aliasing. And, as ever, distortion makes things louder: match levels before you fall in love.

> **Try It Yourself (15 mins):** Put saturation on a bass track. Listen on a phone speaker with it off, then on, at equal loudness. Then turn the drive up until it's clearly wrong and back it off by half. (b) A gate on a tom clips off the end of every hit. Which two controls do you try?

### 19. Reverb and Delay: Building the Room

Dry, close-miked tracks sound like a dozen people in a dozen closets. **Reverb** and **delay** put them somewhere.

#### Reverb

Real rooms answer in stages: the direct sound, a few distinct **early reflections**, then a dense fading **tail**. The controls follow that:

- **Decay (RT60):** seconds until the tail falls 60 dB. Small room 0.3–0.6, plate 1–2, hall 2–4.
- **Pre-delay:** the gap before reverb starts. 20–60 ms keeps words clear, because the ear gets the consonant first.
- **Damping / filters:** cut the reverb's lows below 200–300 Hz and highs above 5–8 kHz. This one habit fixes most muddy reverb.
- **Type:** *room* glues, *plate* flatters voices, *hall* is grand, *spring* twangs. **Convolution** reverb copies a real space from a recording of it (an **impulse response**); **algorithmic** reverb computes one and is easier to bend.

**Front to back** is what reverb really controls. To push something away: more reverb, less treble, lower level, shorter pre-delay. To pull it forward: the opposite.

#### Delay

A **delay** repeats the sound. It adds space without the fog, so it's often the better choice in a busy mix. Match it to the tempo:

$$ \text{one beat in ms} = \frac{60{,}000}{\text{BPM}} $$

At 100 BPM: quarter 600 ms, dotted eighth 450, eighth 300, sixteenth 150.

| Delay | Effect |
|---|---|
| Under about 30 ms | Fuses with the original; thickens, or combs |
| 60–120 ms, one repeat | **Slapback**, vintage closeness |
| Eighth or dotted eighth | Rhythmic space |
| Quarter with feedback | Big, obvious echo |

Filter the repeats darker than the source and tuck them 12–20 dB below it. You should notice when they're muted, not when they're on.

#### Use Sends, Not Inserts

Put one reverb on its own bus and **send** tracks to it (Section 21). The band then shares one room, you spend CPU once, and you can EQ the reverb alone. Two spaces are plenty: one short, one long.

> [!TIP]
> **Set the reverb level, then turn it down 2 dB.** You've been listening to it for five minutes and have stopped hearing it.

> **Try It Yourself (20 mins):** (a) What's a dotted-eighth delay at 92 BPM? (An eighth is half a beat; a dotted eighth is three quarters of one.) (b) Send a dry voice to a plate with 0 ms and then 50 ms of pre-delay. In which can you understand the words more easily? (c) Mute all your reverbs in the last chorus for one bar. Too empty, or a relief?

### 20. Phase, Polarity and Mono

Two microphones hear one snare. Mixed together, it sounds *thinner* than either. Welcome to phase, the least visible cause of weak recordings.

#### Two Words People Mix Up

**Polarity** is up versus down. Flip it and every push becomes a pull. It has nothing to do with time, and there's a button for it, usually marked **Ø**.

**Phase** is about *when*. If a second copy arrives late, some frequencies line up and add, and others are half a cycle off and cancel.

![Comb filter: deep evenly spaced notches when two equal copies combine 1 ms apart, a small ripple when one is 10 dB quieter](figures/comb-filter.svg)

*Figure 10. Adding a sound to a copy of itself 1 ms late. This is a **comb filter**.*

The first notch lands at $1 / (2 \times \text{delay})$. One millisecond (34 cm of extra distance) puts it at 500 Hz, with more at 1,500, 2,500 and so on. The dashed line is the escape: when one copy is about 10 dB quieter, the damage is a mild ripple. That's the reasoning behind the 3:1 rule in Section 9.

#### Where It Bites, and the Fix

- **Top and bottom snare mics:** when the head moves away from one, it moves toward the other. **Flip polarity on the bottom mic.**
- **Close mic plus overheads:** the overheads are late. Sometimes that's pleasant depth; sometimes it hollows out the snare. Try the flip, then try sliding the overheads earlier.
- **Bass DI plus amp:** the amp mic is late. Align the waveforms, then check polarity.
- **Two mics on one guitar:** move one until it sounds full, *while listening to both in mono*.

The test is quick: play both, press Ø on one. **Keep whichever has more low end.**

#### Mono Still Matters

Phones held upright, smart speakers, shops, clubs and one shared earbud play something near mono. Folding to mono adds left and right. Whatever is identical survives; whatever is opposite **vanishes**.

A **correlation meter** shows the relationship: +1 is mono, 0 is unrelated left and right, and below 0 means parts will cancel. A healthy mix hovers above zero most of the time. Quick dips are fine; living below zero isn't.

Stereo-widening plugins are the usual culprits. For true width, record a part twice. For a wide synth, keep a solid center and spread only the upper part.

> **Try It Yourself (15 mins):** (a) Where's the first notch if a copy is 0.5 ms late? How much extra distance is that? (b) Duplicate a mono track, pan the copies hard left and right, and flip one's polarity. Look at the correlation meter, then press mono. (c) Put your last mix in mono at low volume. What got quieter, and is it something you'd miss?

### 21. Routing, Buses, Sidechains and Automation

Once a session passes ten tracks, organization *is* mixing. Routing decides how much each fader can do for you.

#### Three Kinds of Path

- **Insert:** the plugin sits *in* the track; all the sound passes through. EQ, compression.
- **Send:** a *copy* goes elsewhere, by an adjustable amount. Reverb, delay, parallel compression.
- **Bus / group:** several tracks flow into one fader.

```mermaid
flowchart LR
  K["Kick, snare, overheads"] --> D["Drum bus"]
  B["Bass"] --> M["Mix bus"]
  G["Guitars, pad"] --> I["Music bus"]
  V["Lead voice"] --> O["Vocal bus"]
  D --> M
  I --> M
  O --> M
  V -. "send" .-> R["Reverb return"]
  K -. "send" .-> R
  R --> M
  K -. "sidechain key" .-> B
```

*Figure 11. The routing used in Part 5. Solid lines carry the sound; dashed lines carry copies.*

With this in place, "drums down a hair" is one move. It also makes **stems** (submixes for film, remixes or Atmos) nearly automatic. A send is normally **post-fader**, so the reverb follows the track's volume; choose **pre-fader** for a singer's headphone mix.

#### Sidechain

A **sidechain** lets one track control the processor on another. The classic: a compressor on the *bass* listens to the *kick*. Every kick pushes the bass down a few dB for a tenth of a second, and both stay clear without anyone touching EQ. The same trick lowers music under a podcast voice (**ducking**), or turns a pad down whenever the singer sings.

For ducking: fast attack, release timed so the sound is back before the next hit, 2–6 dB. Make it extreme and you have the pumping sound of dance music.

#### Automation

A mix that never moves sounds like a demo. **Automation** records fader and knob moves over time. In order of payoff:

1. **Ride the lead voice,** phrase by phrase, so every word is heard. This does more than any plugin.
2. **Lift the choruses.** Half a dB to 1 dB on the music, or pull the verses down by that much.
3. **Fill the gaps.** Push a guitar lick when the singer breathes.
4. **Throw the echo.** Open the delay send on one word at the end of a line.
5. **Tidy the ends:** count-ins, noise, fades.

Do it late, after EQ and compression settle. And ride *before* the compressor (clip gain or a gain plugin) to feed it evenly; ride *after* it (the fader) to place the voice in the mix.

> **Try It Yourself (30 mins):** Build the routing in Figure 11 as a template in your DAW and save it. You'll reuse it for years. (b) On one song, automate only the lead voice, start to finish, with no other changes. (c) Should a reverb send be pre- or post-fader if you want the reverb to fade out along with the track?

### 22. A Mix Order That Works, and References

There's no correct order, but there are orders that waste less time. This one goes from big and cheap to small and fussy.

```mermaid
flowchart TD
  A["1. Prep: edit, label, route"] --> B["2. Static mix: faders and pan"]
  B --> C["3. Repairs: polarity, high-pass, ringing"]
  C --> D["4. EQ to make room"]
  D --> E["5. Compression and rides"]
  E --> F["6. Space: reverb and delay"]
  F --> G["7. Automation"]
  G --> H["8. Checks: mono, quiet, phone, reference"]
  H -->|"Something's off"| B
  H -->|"Holds up"| I["9. Print, sleep, listen again"]
```

*Figure 12. A mix order. Notice that the arrow goes back to the faders, not to a new plugin.*

**Work top-down when you can.** Two dB of EQ on the drum bus may save six plugins.

**Set a clock.** Two or three hours, then stop. Decisions made in hour five get reversed in the morning.

**Mix into the finish line lightly, if at all.** A gentle compressor on the mix bus from early on is fine. A loudness limiter isn't: it hides problems.

#### References Keep You Honest

Your ears adapt to anything within ten minutes, including a terrible mix. A **reference track** resets them.

1. Import one or two commercial songs in a similar style onto a track that *skips* your mix bus.
2. **Turn them down** to match your mix, usually 6 dB or more, since they're mastered. Match by LUFS, not by eye.
3. Ask narrow questions: How loud is the voice versus the snare? How deep does the bass go? How wide is the chorus? How wet?
4. Write one change. Make it. Go back.

You're calibrating, not copying. And only use music you've legally obtained; it stays in your session.

#### The Notes Method

Export the mix, leave the studio, and listen on a walk or in a car, writing timestamps: `1:12 snare too loud`. Limit each round to the five most important. When a round produces only "maybe" notes, you're finished. No mix is ever perfect; it's *done* when changes stop making it better.

> **Try It Yourself (45 mins):** Mix one song in the order above with a two-hour limit. Tomorrow, listen before opening the session and write no more than five notes. Fix them in 20 minutes and print version two. (b) Your mix is −20 LUFS and your reference is −9. How much do you turn the reference down?

### 23. Loudness, True Peak and Streaming

For decades louder records got noticed, so everyone crushed their dynamics to win: the **loudness war**. Streaming services mostly ended it by playing everything at about the same level.

#### What Services Do

They measure your track's integrated LUFS and turn it up or down to a target. A −8 LUFS master on a −14 service simply gets turned down 6 dB. You keep the squashing and lose the advantage.

| Where | Level | Source of the number |
|---|---|---|
| Spotify | −14 LUFS by default; listeners can pick −11 (Loud) or −19 (Quiet) | Spotify's artist help page |
| Apple Podcasts | −16 LKFS, give or take 1; true peak at most −1 | Apple's audio requirements |
| Apple Music, Atmos | No louder than −18 LKFS; true peak at most −1 | Apple's delivery spec |
| Apple Music, stereo | About −16 | Trade press; not found on an Apple page |
| YouTube, TIDAL | About −14 | Measured by third parties |
| Deezer | About −15 | Measured by third parties |
| European TV (EBU R 128) | −23 LUFS | Broadcast standard |
| US TV (ATSC A/85) | −24 LKFS | Broadcast practice |

Spotify also says to keep true peaks below **−1 dBTP**, and below **−2 dBTP** if your master is louder than −14, since lossy encoding of hot tracks can overshoot. When an album is played as an album, Spotify adjusts it as one unit, so your quiet interlude stays quiet.

#### So What Should You Aim For?

**Don't master to −14 because a chart says so.** These are *playback* levels, not submission rules. Many commercial releases are louder, because that density is part of their style. The sensible approach:

1. Make it sound right for the genre, comparing against references at equal loudness.
2. Keep true peak at or below −1 dBTP.
3. Compare your louder and gentler versions **after** turning both to −14. If the louder one has lost its punch, choose the gentler one.

For most independent music that lands somewhere between −14 and −9. Podcasts and broadcast *are* different: hit the target.

> [!NOTE]
> **Songs quieter than the target** may be raised or may be left alone, depending on the service, the app's settings and how much peak room there is. Some listeners switch normalization off. Another reason not to obsess.

*The "Pro Enough" Guide to Creating with AI* has a 20-minute finishing pass if you just need one file at a sensible level.

> **Try It Yourself (15 mins):** (a) Your master is −9.5 LUFS. How far does Spotify's default turn it down? (b) Its true peak is −0.2 dBTP. What would you change, and why? (c) Measure three songs you own with a free loudness meter. How far apart are they?

## Part 4: Spatial Audio

### 24. How Two Ears Find a Sound

Close your eyes and someone jingles keys. You point right at them. You did that with two pressure sensors on the sides of your head. Everything called "spatial audio" is an attempt to feed those two sensors what they expect.

#### Clue 1: Time

A sound on your left reaches the left ear first. The gap is the **interaural time difference (ITD)**. For a head treated as a ball of radius $a$ (8.75 cm is the usual value), with the source at angle $\theta$ to the side:

$$ \text{ITD} = \frac{a}{c}\,(\theta + \sin\theta) $$

At 90° that's 0.66 milliseconds, about the largest delay your brain has to deal with (low notes, which bend around the head, can arrive slightly later still). At 30° it's 0.26. In good conditions people can detect changes in it far smaller than that.

#### Clue 2: Level

Your head casts a shadow. The far ear hears less treble: the **interaural level difference (ILD)**. Low notes, with waves longer than your head, bend around it and barely differ.

![Left: time difference rising to 0.66 ms at 90 degrees. Right: level difference growing with frequency](figures/itd-ild.svg)

*Figure 13. Both clues for a spherical head, from this guide's own model. Real heads are bumpier.*

As a rule, time does the work below about 1.5 kHz and level above it. The split isn't sharp, but it's a useful picture. It also explains why a subwoofer can sit in a corner: low bass tells you very little about where it is.

#### Clue 3: Shape

Now the catch. A sound at 30° in front and one at 150° behind have *identical* time and level differences. So does a whole cone of positions pointing out from your ear: the **cone of confusion**. What separates front, back, up and down is your **outer ear** (the pinna). Its folds reflect high frequencies and carve notches that move with the direction, mostly above 3 kHz or so. You've spent your life learning your own set.

All three clues together form the **HRTF**, the head-related transfer function: a pair of filters, one per ear, for each direction. It's as individual as a fingerprint, and that's the main reason spatial headphone audio amazes one person and does nothing for another.

#### Clue 4: Moving, and the Room

If you turn your head and the sound swings the opposite way, it was in front. If it swings with you, it was behind. That's why **head tracking** helps so much. And reflections tell you distance: more reverb compared with direct sound means farther off.

One more effect to know: when two copies of a sound arrive within roughly 1 to 30 ms, you hear *one* sound, located at the **first**. That's the **precedence effect** (or Haas effect), and it keeps rooms from sounding like chaos.

> **Try It Yourself (10 mins):** Have a friend shake keys at different spots around you while your eyes are closed. Point each time. Then repeat with one ear plugged, and again while cupping your hands behind both ears. Where do mistakes cluster? (b) Compute the ITD for 60°. (Use radians: 60° is 1.047.) (c) Why is a kick drum a poor choice for a sound that's supposed to fly over the listener's head?

### 25. Binaural and Ambisonics

#### Why Headphones Aren't Tiny Speakers

With speakers, both ears hear both speakers: your left ear gets the right speaker a quarter of a millisecond late and shaded. Headphones remove that. Left stays left, and the band appears in a line *inside your head*. **Binaural** audio puts the missing clues back.

#### Two Ways to Get It

- **Record it.** Put small mics in a dummy head's ears (or, carefully, at your own). Played on headphones, it can be startling. Played on speakers, it's a slightly odd stereo recording.
- **Render it.** Take a dry mono sound, pick a direction, and filter it with the HRTF pair for that direction. Do it for each sound and add. This is what games, Atmos headphone playback and Part 5 do.

Here's the heart of a renderer, simplified from this guide's `code/spatial.py`. It treats the head as a ball:

```python
import numpy as np

HEAD, C, SR = 0.0875, 343.0, 48000

def ear_response(angle, f):
    """Delay and shadow for one ear. angle = radians from that ear's axis."""
    if angle < np.pi / 2:
        delay = -HEAD / C * np.cos(angle)            # near side: early
    else:
        delay = HEAD / C * (angle - np.pi / 2)       # far side: around the head
    alpha = 1.05 + 0.95 * np.cos(angle / np.radians(150) * np.pi)
    beta, s = 2 * C / HEAD, 2j * np.pi * f
    shadow = (alpha * s + beta) / (s + beta)         # treble up near, down far
    return shadow * np.exp(-s * (delay + 0.001))

def binaural(x, azimuth):
    """azimuth: 0 = front, +90 = left."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    side = np.sin(np.radians(azimuth))
    ears = np.arccos(side), np.arccos(-side)
    return np.stack([np.fft.irfft(np.fft.rfft(x) * ear_response(e, f), len(x))
                     for e in ears], axis=1)
```

The delay is Woodworth's classic formula and the shadow filter comes from a 1998 model by Brown and Duda. A ball has no outer ears, so this version **can't** tell front from back, or up from down. The test suite proves it: a sound at 30° and one at 150° come out sample-for-sample the same. Real renderers use measured HRTFs.

#### Making It Less Fake

- **Personal HRTFs.** Apple can build a profile from a phone camera scan of your ears (Personalized Spatial Audio), and Dolby offers headphone personalization for its production tools.
- **A bit of room.** Early reflections pull the sound out of your head.
- **Head tracking.** The scene stays put while you turn.

Don't fold a binaural file into a speaker mix, and don't process it twice. Two sets of ears in a row is a mess.

#### Ambisonics: Recording a Sphere

**Ambisonics** stores the sound field at one point, instead of speaker feeds. First-order needs four channels: **W** (all directions) and **X, Y, Z** (front-back, left-right, up-down). Think of an omni mic and three figure-8s in one spot.

$$ W = s,\quad X = s\cos\theta\cos\phi,\quad Y = s\sin\theta\cos\phi,\quad Z = s\sin\phi $$

Here $\theta$ is the angle to the left, $\phi$ the height, and $s$ the sound. The brilliant part: **turning the whole world is a tiny bit of arithmetic** on X and Y, however many sounds are inside. That makes ambisonics ideal for VR and 360° video.

First order is blurry. **Higher orders** add channels and sharpness: second order has 9, third has 16, or $(n+1)^2$ in general. The common file convention is **AmbiX**, with channels ordered W, Y, Z, X. An older one (FuMa) uses a different order and level, and mixing them up is the usual reason "everything's in the wrong place."

> **Try It Yourself (15 mins):** (a) How many channels does fourth-order ambisonics need? (b) A listener wearing head-tracked headphones turns 40° to the left. By how much, and which way, must the renderer turn the sound field? (c) Search for a binaural recording of a barbershop or a forest and listen on headphones, then on speakers. What disappears?

### 26. Beds, Objects, Atmos and Its Rivals

#### Channels, Then Objects

**Channel-based** audio is what you know: stereo is two channels, **5.1** is five plus a low-frequency channel. The mixer decides what each *speaker* plays. If the listener's speakers differ, tough luck.

**Object-based** audio stores a sound plus a note saying *where it should be*. A **renderer** at the listener's end works out how to do that with the speakers (or headphones) present.

The number format reads *ear level . subwoofer . overhead*. So **7.1.4** is seven around you, one LFE and four above.

| | Bed | Object |
|---|---|---|
| What it is | A fixed channel layout, up to 7.1.2 in Atmos | Mono audio plus position and size over time |
| Good for | Room sound, pads, crowd, anything wide | Leads, effects, things that move |
| Access to the LFE | Yes | No |

The **LFE** channel (the ".1") is an *extra* effects channel, not "the bass." Playback systems already send low notes to the subwoofer. In music, use it sparingly or not at all; headphone and stereo versions may leave it out completely.

#### Dolby Atmos

Atmos is the commercial heavyweight. Dolby's renderer takes up to **128 inputs**: typically a 7.1.2 bed (10 channels) and up to 118 objects. The master is saved as an **ADM BWF**: one large WAV with all the audio plus position data.

You don't need special hardware to start. Logic Pro, Pro Tools Studio and Ultimate, Cubase Pro and Nuendo, and DaVinci Resolve Studio have Atmos rendering built in. For other programs Dolby sells a standalone Renderer (\$299 list when checked). REAPER and Ableton Live don't include Atmos authoring; people route them into a separate renderer.

Listeners get Atmos music on Apple Music, Amazon Music and TIDAL. Spotify doesn't offer it as of December 2026.

#### "Spatial Audio" on Apple Devices

Apple uses **Spatial Audio** as an umbrella for its *playback* technology: Atmos mixes, surround video, and stereo that's been "spatialized." Three consequences for you:

- **Apple uses its own headphone renderer.** In a Dolby workflow you can tag each object **Off, Near, Mid or Far** for headphones. Avid's documentation says iPhones ignore those tags and virtualize a speaker-style render instead; the tags apply on services using Dolby's AC-4 format. So a mix can differ between Apple Music and elsewhere. Logic lets you monitor through either renderer. Check both.
- **Head tracking is a listener's choice:** Off, Fixed or Head Tracked on recent AirPods.
- **Wired headphones need a setting.** With Dolby Atmos set to *Automatic*, Apple Music plays it on recognized headphones and built-in speakers; others need *Always On*.

#### Eclipsa Audio and IAMF

**IAMF** (Immersive Audio Model and Formats) is the open alternative, from the Alliance for Open Media, the group behind the AV1 video codec. It's a royalty-free *container* that carries channels or ambisonics compressed with Opus, AAC, FLAC or plain PCM. Version 2.0.0 was published in August 2026. **Eclipsa Audio** is the brand name Google and Samsung put on it.

YouTube has accepted Eclipsa uploads since January 2025, Samsung TVs have supported it since their 2025 range, and Google publishes a free, open-source plugin (Apache 2.0) for making it. For independent video creators, it's the cheapest route to immersive sound on a big platform. For music services, Atmos is still what they ask for. There's also **MPEG-H**, used in some broadcasting, and Sony's **360 Reality Audio**, which TIDAL dropped in 2024.

```mermaid
flowchart LR
  A{"Where will people hear it?"} -->|"Music services"| B["Stereo master first, then Atmos as ADM BWF"]
  A -->|"YouTube"| C["Stereo, plus Eclipsa if it adds something"]
  A -->|"VR or 360 video"| D["Ambisonics, AmbiX order"]
  A -->|"Game"| E["Mono sounds, engine places them"]
  A -->|"Headphones only"| F["Binaural render"]
```

*Figure 14. Which spatial format? Every branch still needs a good stereo version.*

> [!NOTE]
> **Is it worth it?** Most listeners will hear your stereo version. Make that great first. Atmos pays off for dense arrangements that need room, ambient and film music, and clients who require it.

> **Try It Yourself (10 mins):** (a) How many speakers are in a 9.1.6 system, counting the subwoofer? (b) Bed or object: a rain ambience, a helicopter passing overhead, a lead vocal? (c) If you subscribe to a service with Atmos, play one song in Atmos and in stereo, matched for loudness by ear. What moved, and did the song get better?

### 27. Speakers, Headphones, ADM and Fold-Down Checks

#### Where the Speakers Go

![7.1.4 layout from above and from the side with labeled angles](figures/layout-714.svg)

*Figure 15. A 7.1.4 layout. Squares are at ear height; circles are overhead.*

| Speaker | Target here | Dolby's home-setup range |
|---|---|---|
| Left, right | 30° | 22–30° |
| Center | 0° | 0° |
| Side surrounds | 90° | 90–110° |
| Rear surrounds | 135° | 135–150° |
| Top front | 45° up | 30–55° up |
| Top rear | 135° (45° up from behind) | 125–150° |

For plain 5.1, the ITU layout puts the two surrounds at 100–120°. In a studio, keep all speakers at the same distance (or delay the near ones), match their levels, and use one model throughout. Dolby publishes separate, stricter guidelines for professional rooms; read those before you spend.

That's twelve speakers, a multi-output interface and a treated room. **Most independent Atmos music starts on headphones,** then gets checked in a real room before release. Renting an Atmos studio for that check is far cheaper than building one.

#### Mixing in Space Without Making People Sick

1. **Anchor the song.** Lead, kick, snare and bass stay in front. People face the band.
2. **Be careful with the center channel.** Everything hard-centered means one speaker carries the song. Spreading some into left and right is usual.
3. **Use space for width, not tricks.** Pads, reverbs, doubles and audience go to the sides and above. One moving object per section is plenty.
4. **Keep low end low and forward.** It has no direction anyway.
5. **Mind the tone.** Sounds behind and above lose presence. If a guitar matters, don't put it in the ceiling.

#### Loudness and Delivery

Apple's spec for Atmos music: integrated loudness **no higher than −18 LKFS**, true peak **no higher than −1 dBTP**, 24-bit at 48 kHz (96 is accepted), as one ADM BWF per song, matching the stereo version's length closely (its guide gives a 50 ms tolerance between stereo and immersive sources). There's no bus limiter on an object mix, since objects only combine *after* rendering. Control loudness at the tracks and groups.

And it must be **mixed from multitracks or stems**. Apple's guide rules out upmixing a finished stereo file, or adding reverb to one and calling it spatial.

#### The Fold-Down Test

Most systems will squeeze your 7.1.4 mix into something smaller. A typical stereo **downmix** keeps left and right, and adds the center, surrounds and heights at about −3 dB. So before you deliver, listen to:

- **Stereo fold-down:** balance still right? Peaks still under the ceiling?
- **5.1 or 7.1:** did overhead parts land somewhere sensible?
- **Binaural,** in each renderer you care about: lead clear? Reverb too strong?
- **Against the stereo master,** same loudness: is it recognizably the same song?

Part 5 runs exactly these checks, and one of them fails.

> **Try It Yourself (15 mins):** (a) An Atmos mix measures −15.5 LKFS. How far must it come down for Apple Music? (b) Your overheads hold a pad that folds into left and right at −3 dB, along with the same pad in the side speakers. What happens to it in stereo? (c) Sketch your song from above on paper: mark each part with a shape (■ for fixed, ◆ for moving, ○ for overhead). Is there a reason for each position?

## Part 5: One Song, Nine Tracks: Mixing "Low Tide Signal"

### 28. The Brief and the Raw Tracks

Time to use everything. The job: take nine raw tracks of a short original piece, produce a stereo master, and then a spatial version. Alex wrote it; you're the mixer. The brief is one line: *"Late-night, warm, voice up front, and it has to work on a phone."*

"Low Tide Signal" runs ten bars at 100 BPM, 26 seconds with its tail, in D minor: two bars of guitar and pad, four bars where the drums, bass and lead come in, and four bars of hook.

**Everything is synthetic.** A Python script builds each track from sine waves, noise and filters, so there's nothing to license and the "right answers" are known. The "lead vocal" is a buzzing source pushed through vowel-shaped filters. It's a stand-in with the *problems* of a voice, not a singer. And no one has listened to any of it: this whole part goes by measurements. In your own work, meters come second and ears first.

#### Get It Running

The code is in the guide's repo under `code/`. It needs Python and NumPy, and the easiest way is `uv` (*The "Pro Enough" Guide to Python* explains setup):

```bash
cd code
uv run --no-project --with numpy python make_tracks.py    # list the raw tracks
uv run --no-project --with numpy python mix_stereo.py     # sections 29-33
uv run --no-project --with numpy python spatial.py        # section 34
uv run --no-project --with numpy --with scipy --with pyloudnorm python tests.py
```

Each mixing script takes around a minute, since the filters are plain Python loops written to be read. Here's what arrives:

```text
kick       mono   peak   -8.0 dBFS    -26.4 LUFS
snare_top  mono   peak   -9.0 dBFS    -30.5 LUFS
snare_bot  mono   peak  -12.0 dBFS    -31.6 LUFS
overheads  stereo peak  -12.0 dBFS    -32.3 LUFS  corr +0.98
bass       mono   peak  -12.0 dBFS    -24.3 LUFS
guitar_l   mono   peak  -14.0 dBFS    -29.8 LUFS
guitar_r   mono   peak  -14.0 dBFS    -29.4 LUFS
pad        stereo peak  -16.0 dBFS    -25.2 LUFS  corr -0.56
lead       mono   peak   -8.0 dBFS    -24.8 LUFS
```

Read it like a detective. Peaks are healthy, nothing clips. But the pad's correlation is **−0.56**, so it'll cancel in mono. The kick peaks 4 dB above the bass and still measures 2 dB quieter: short sounds have high peaks and little loudness.

#### The Known Faults

| Track | What's wrong |
|---|---|
| Lead | 45 Hz rumble, 60 Hz hum, a ring at 320 Hz, harsh esses, phrases at very different levels |
| Snare bottom | Reversed polarity |
| Overheads | 2.0 ms late, as if 0.7 m farther away |
| Pad | Heavy around 270 Hz and far too wide |
| Bass | Long notes sitting on the kick |

#### The Tools

`dsp.py` holds the processors: filters, compressor, gate, de-esser, saturation, limiter, reverb, delay and pan. `meters.py` holds the meters. This is the entire decision-making part of the compressor, following Section 17 exactly:

```python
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
```

That's a compressor. The expensive ones differ in how they measure level, how release adapts, and what flavor of distortion they add. The tests compare the filters with SciPy and the loudness meter with the `pyloudnorm` package; the meter agreed within 0.05 LU on test noise.

> **Try It Yourself (15 mins):** (a) From the table of levels, which track has the largest gap between peak and loudness, and why? (b) Use `gain_curve` or a pencil: threshold −24, ratio 3, no knee, level −12. What's the gain change? (c) If you have a DAW, export the raw tracks with a few lines of Python (`soundfile` writes WAVs) and mix along with the next sections.

### 29. The Static Mix

First, what happens if every fader sits at zero? The mix measures −19.0 LUFS, and folding it to mono drops it 1.2 LU, mainly thanks to that pad. It's not a mix, just everything at once. (In the printed results, "peak" is dBFS, "true" is dBTP, "corr" is correlation, and "mono" is the loudness change in LU when folded to mono.)

#### Setting Faders by Meter

With ears you'd raise each track until it felt right. Here the script brings each track, *on its own*, to a target loudness, a decent method for a first guess in any DAW:

| Track | Target | Pan | Reasoning |
|---|---|---|---|
| Lead | −21 LUFS | Center | The brief: voice up front |
| Kick | −23 | Center | Pulse |
| Bass | −25 | Center | Under the kick |
| Snare top | −26 | Center | Backbeat |
| Guitars | −30 each | 80% left and right | Two different takes, so real width |
| Overheads | −31 | As recorded | Cymbals and glue |
| Pad | −33 | As recorded | Felt, not noticed |
| Snare bottom | −33 | Center | A pinch of rattle |

Starting with the lead loudest and working down puts the brief's priorities straight into the numbers. Your targets will vary by genre; a rock mix might put the snare level with the voice.

```text
unity (faders at 0)    peak  -4.2 true  -3.4 LUFS -19.0 crest 17.1 corr +0.57 mono -1.2
1 static balance       peak  -1.9 true  -1.2 LUFS -18.3 crest 18.7 corr +0.90 mono +0.1
```

Correlation went from +0.57 to +0.90, because the problem pad is now much quieter. Mono loss disappeared too. **Balance hid the fault without fixing it.** That's a common trap: the pad will still vanish in mono; you'd just need to be listening for it.

Peaks are at −1.9 dBFS, closer to the ceiling than the −6 suggested in Section 10. Inside a floating-point mixer that's harmless, and the master stage will set the final level.

> **Try It Yourself (20 mins):** (a) By how many dB was the pad turned down from its raw −25.2 LUFS? (b) In `mix_stereo.py`, change the lead's target to −24, run it, and see which numbers in the "clean_mix" line at the bottom move. (c) In your own project, set starting faders with a loudness meter, then spend five minutes correcting by ear. Which tracks did the meter get wrong?

### 30. Repairs and EQ

Now fix what's broken, before anything gets louder.

#### Polarity and Time

The bottom snare mic needs one button. We look at the snare's body, 150–250 Hz:

```text
top alone  -38.4   as recorded  -41.2   polarity flipped  -36.3 dB
```

Adding the bottom mic *as recorded* made the drum **2.8 dB thinner** than using the top mic alone. Flipped, it's 2.1 dB fuller. That's a 4.9 dB swing in the body of the snare from a button that costs nothing. Always check it.

The overheads arrive 2.0 ms late. That puts the first cancellation at $1/(2 \times 0.002) = 250$ Hz, inside the snare's body. Sliding them earlier by 96 samples (0.002 × 48,000) lines them up. On a real kit you might prefer some of the delay, since it's the sound of a room. Try both.

#### EQ With Reasons

```python
t["lead"] = eq(t["lead"], ("hp", 90), ("hp", 90), ("peak", 320, 4, -6),
               ("highshelf", 9000, .7071, 2))
t["bass"] = eq(t["bass"], ("hp", 35), ("peak", 60, 1.2, -3), ("peak", 750, 1, 3))
t["kick"] = eq(t["kick"], ("peak", 60, 1.2, 2), ("peak", 300, 1.2, -3))
t["pad"] = width(eq(t["pad"], ("hp", 150), ("peak", 270, 0.9, -7)), 0.45)
```

Each move has a job:

- **Lead:** two high-pass filters in a row make a steeper slope for the rumble and hum. A narrow cut handles the ring. A small shelf adds air.
- **Bass and kick:** a trade. The kick owns 60 Hz, so the bass dips there and gains some 750 Hz, where phones can hear it.
- **Pad:** lose the mud, and shrink the side signal to 45%.
- **Guitars** (not shown): high-pass at 140 Hz and a 3 dB dip around 2.6 kHz, giving up the voice's territory.

![Spectrum of the lead before and after: rumble and hum far lower, the peak near 320 Hz reduced](figures/scenario-lead-eq.svg)

*Figure 16. The lead before and after. Above 1 kHz very little changed, which is what a repair should look like.*

Measured results: energy below 80 Hz fell by about **20 dB** relative to the voice. The pad's correlation went from −0.56 to +0.17, and its mono loss from 6.5 LU to 2.3. (Completely unrelated left and right would lose 3.0, so that's a normal wide pad.)

One number got *worse*. The lead's loudest ess, compared with the track's overall loudness, rose from −1.0 to **+1.2 dB**. Part of that is the "air" shelf, and the larger part is that cutting the ring made everything *except* the esses quieter. Fixing one thing moves the balance of the rest. It's the next section's first customer.

> **Try It Yourself (20 mins):** (a) Overheads arrive 1.5 ms late. Where's the first notch, and how many samples is that at 48 kHz? (b) Remove the shelf from the lead line, rerun, and compare the "ess" value. (c) Why dip the guitars rather than boost the voice at 2.6 kHz?

### 31. Dynamics: Rides, De-essing, Ducking

The lead's four phrases differ by **12.3 LU** from quietest to loudest. Our singer drifts around the microphone. A compressor told to fix all that would have to work so hard you'd hear it. So: automation first, compression second.

#### The Lead

1. **Ride.** Phrase one up 6 dB, phrase three down 2.5, phrase four up 2.5. In a DAW, that's clip gain, four mouse drags.
2. **De-ess.** Everything above 5 kHz goes through its own fast 4:1 compressor, 1 ms attack. It takes off up to 12.8 dB, but only during the esses.
3. **Compress.** 3:1, 8 ms attack, 120 ms release, at most 6.5 dB of gain reduction.

![Loudness of the lead over time: the raw take swings widely, the treated one stays in a band](figures/scenario-lead-level.svg)

*Figure 17. The same lead before and after, matched to the same overall loudness. The quiet first phrase is now as audible as the third.*

```text
raw      phrase range 11.8 LU   ess  -1.0 dB
cleaned  phrase range 12.3 LU   ess  +1.2 dB
leveled  phrase range  1.6 LU   ess  -9.0 dB
```

A range of 1.6 LU is tight, right for a pop lead over a busy band. For a jazz ballad you'd leave more. The esses dropped about 10 dB. On a real singer, that much could cause a lisp, and only listening would tell you. Try half as much first.

There was a cost here as well: raising phrase one by 6 dB raised its leftover rumble and hiss with it. That's why we cleaned first.

#### Bass and Kick

The bass gets ordinary 4:1 compression with a 20 ms attack, then a sidechain: a 2:1 compressor listening to the *kick*.

```python
t["bass"], gains["bass"] = compress(t["bass"], -20, 4, attack=20, release=150)
t["bass"], gains["duck"] = compress(t["bass"], -30, 2, attack=2, release=90, key=t["kick"])
t["bass"] = saturate(t["bass"], 6)
```

At the first 100 ms of each kick we compare the two instruments. In the static mix, the kick was 7.1 dB above the bass. After the EQ trade and ducking, it's **12.6 dB**. The kick got clearer without its fader moving. Then a little saturation adds harmonics for the phone.

#### Snare

Both mics get a gate that turns down 15 dB between hits, quieting hi-hat leakage without going silent.

#### Is the Voice Clearer?

A handy number for "voice up front" is the lead's level against *everything else combined* between 1 and 4 kHz, where words live. After EQ it was −4.0 dB; after dynamics it's **−2.2**. Same loudness target, clearer voice. (Commercial mixes vary widely. Use it to compare your own versions, not as a goal.)

> **Try It Yourself (20 mins):** (a) Why ride *before* compressing? (b) In `mix_stereo.py`, set the ride's numbers to zero and rerun. What happens to the phrase range and the compressor's biggest gain reduction? (c) What would you hear if the ducking release were 600 ms, with kicks 900 ms apart?

### 32. Space, Buses and Glue

So far the piece is nine dry tracks. Now it gets a place to live.

#### Two Rooms and an Echo

| Return | Settings | Fed by |
|---|---|---|
| Room | 0.5 s, 5 ms pre-delay | Snare, overheads, guitars, a little lead |
| Plate | 1.6 s, 45 ms pre-delay | Lead, snare, pad |
| Echo | Dotted eighth (450 ms), darker each repeat, panned 35% right | Lead |

The reverbs are convolutions with synthetic impulse responses: filtered noise that fades by 60 dB in the stated time. (The test suite measures a "1.0 s" one at 1.006 s.) Sends are high-passed at 200 Hz, so the low end stays dry. Kick and bass get no reverb on purpose.

#### The Routing

It's Figure 11: a drum bus with 2:1 compression and a 25 ms attack, a music bus for guitars and pad, effects returns, then the mix bus. The mix bus has a 1.5:1 "glue" compressor that reaches at most 2.5 dB.

#### Automation

One move, on the music bus: full level in the intro, **down 1 dB** when the lead enters, **up 1 dB** in the hook. A two-decibel difference between verse and hook doesn't sound like much on paper. It's the sort of shift listeners feel as "the chorus lifted" and never notice as a fader.

#### What the Meters Say

```text
3 dynamics             peak  -1.6 true  -0.9 LUFS -17.8 crest 19.0 corr +0.92 mono +0.1
4 space + buses        peak  -3.5 true  -2.8 LUFS -18.9 crest 18.3 corr +0.82 mono -0.5
```

Correlation fell from +0.92 to +0.82: the mix got **wider**, because the left and right reverbs are unrelated. The mono penalty is half an LU, all of it reverb and width, so the mono version is a touch drier. That's a good trade, and it happens in most mixes.

> [!TIP]
> **Two spaces, three jobs.** The short room makes the drums and guitars one band. The long plate puts the voice on a stage. The echo fills gaps between lines. If you add a fourth, have a sentence ready for why.

> **Try It Yourself (20 mins):** (a) At 100 BPM, how long is a dotted eighth? Check it against the table. (b) Change the plate's decay to 3.5 seconds and rerun. What happens to correlation and mono change? (c) Why high-pass the reverb *send* rather than the track?

### 33. The Stereo Master

The mix is at −18.9 LUFS with peaks at −3.5 dBFS and a true peak of −2.8 dBTP. Before we decide how loud to go, look at the crest factor: 18 dB is very spiky. The drums stick far out above everything else.

#### The Chain

1. **High-pass at 28 Hz.** Removes energy no speaker here can use.
2. **High shelf, +1.5 dB at 8 kHz.** A mild brightening. In real mastering, this decision comes from references.
3. **Gain into a limiter.** Ceiling −1 dBTP, 5 ms look-ahead.

For a target we choose **−14 LUFS**. For this sparse, late-night piece there's no reason to crush it, and at −14 the loudness services will barely touch it.

Getting from −18.9 to −14 needs around 5 dB of gain, but peaks at −3.5 have less than 3 dB of room. The limiter covers the difference:

```text
4 space + buses        peak  -3.5 true  -2.8 LUFS -18.9 crest 18.3 corr +0.82 mono -0.5
5 master               peak  -1.1 true  -1.1 LUFS -14.0 crest 15.9 corr +0.82 mono -0.5
```

At most, the limiter took off **3.5 dB**, on the drum hits. Crest factor went from 18.3 to 15.9. Stereo width and mono behavior didn't change. All three requirements check out: −14.0 LUFS, −1.1 dBTP, and nothing disappears in mono. (That's the usual 4-times meter. Oversampling 16 times finds −0.9, because a peak can hide between even those extra points. If a delivery spec is strict, set the ceiling a few tenths lower.)

#### How the Limiter Avoids Clicks

It looks 5 ms *ahead*, finds the gain each upcoming peak needs, takes the lowest value in that window, and then smooths it so the volume glides down before the hit. It reads *true* peaks, from a 4-times oversampled copy. The tests push noise into it 18 dB hot and check that the result stays under −1 dBTP.

#### If We'd Gone Louder

We also ran the master at −9 LUFS. The limiter's deepest cut went from 3.5 dB to **9.6**, and the crest factor fell from 15.9 to 10.7. On Spotify's default that version would be turned down 5 dB, arriving at the *same* loudness as this one with flatter drums. That's Section 23 in one example.

#### Listen for Yourself

The repo's `audio/` folder holds three short files, 16-bit with dither: the static balance, this master, and the headphone version from the next section. The first and third are at −18 LUFS and the master is at −14, so **turn the master down 4 dB** before comparing. Your ears are the test this guide couldn't run. If you disagree with a decision, change the number and rerun it.

> **Try It Yourself (20 mins):** (a) How much would Spotify's Quiet setting (−19 LUFS) turn this master down? (b) Run `master(mix, target=-9)` and compare the crest factor and the limiter's deepest reduction. (c) Take a finished mix of your own, make masters at −14 and −9, turn the second down 5 dB, and choose blind.

### 34. Going Spatial: Binaural and 7.1.4

The stereo version is finished, so it's the reference for everything that follows. For the spatial mix we go back to the **processed tracks**, not the stereo file, and give each one a position.

#### A Seating Plan

| Sound | Direction | Height | Why |
|---|---|---|---|
| Lead, kick, snare, bass | Front | Ear level | Anchor |
| Overheads | 35° left and right | 20° | Cymbals slightly above |
| Guitars | 70° left and right | Ear level | Wrap the listener |
| Pad | 110° left and right | 30° | Around and above |
| Room | 135° | 20° | The space behind you |
| Plate | 135° | 45° | Tail floats up and back |
| Echo | 150° to the right | Ear level | Answers from behind |

These are 15 mono **objects**, and the same list feeds three renderers: direct binaural, first-order ambisonics to binaural, and a 7.1.4 panner. That's the object idea in miniature: *mix once, render to fit.*

#### First Pass

```text
7.1.4: -18.0 LKFS, true peak -1.2 dBTP
    L -36  R -37  C -19  LFE silent  Lss -33  Rss -33
    Lrs -39  Rrs -37  Ltf -39  Rtf -41  Ltr -32  Rtr -31
    folded to 2.0      peak  -1.7 true  -0.7 LUFS -17.8
    lead vs. rest, 1-4 kHz, binaural: -6.1 dB
    lead vs. rest, 1-4 kHz, fold-down: -4.1 dB
```

The speaker line shows average level per channel. The checks found three problems:

1. **The center speaker does nearly all the work,** 12 dB above anything else and 17 above left and right. On real speakers, that's a mono song with decoration.
2. **The stereo fold-down fails.** Its true peak is −0.7 dBTP, over our −1 ceiling, though the 7.1.4 version itself passed at −1.2. Channels that behaved separately added up.
3. **The voice sinks on headphones.** Against everything else, it's 2 dB weaker in binaural than in the fold-down. Sounds at the sides reach the near ear with *extra* treble from this head model, while the front gets none.

None of these shows up on a single loudness meter reading −18.0.

#### Second Pass

Two changes: lead up 2 dB, and kick and bass spread equally across left and right instead of sitting in the center.

```text
7.1.4: -18.0 LKFS, true peak -2.5 dBTP
    L -25  R -26  C -21  LFE silent  Lss -34  Rss -34
    Lrs -39  Rrs -38  Ltf -40  Rtf -42  Ltr -32  Rtr -32
    folded to 2.0      peak  -2.4 true  -1.4 LUFS -17.8
    binaural           peak  -4.8 true  -4.5 LUFS -18.0
    lead vs. rest, 1-4 kHz, binaural: -4.1 dB
    lead vs. rest, 1-4 kHz, fold-down: -2.1 dB
```

The front is now shared by three speakers, the fold-down passes at −1.4 dBTP, and the headphone voice is where the stereo-style version used to be. The fix wasn't a limiter. It was *placement*.

#### What This Version Can't Do

- **It has no height and no front-back cue on headphones.** Our ball-shaped head has no ears. The plate at 135° and one at 45° would be identical. Real renderers do better with measured HRTFs, and vary by listener.
- **It isn't a Dolby Atmos file.** It uses similar ideas (objects, a bed layout, −18 LKFS), but making a deliverable ADM BWF takes an Atmos-capable program.
- **No head tracking.** The ambisonic path makes it possible: `rotate(field, -yaw)` before rendering turns the world the other way. The test confirms that rotating a sound encoded at 20° by 30° equals encoding it at 50°.

#### The Same Job in a DAW

In Logic, Pro Tools Studio or Cubase Pro: duplicate the finished stereo session, switch the project to Atmos, send drums, bass and pads to the bed or to objects, make the lead an object, delete the mix-bus limiter, place things, then monitor binaural, 7.1.4 (if you can) and 2.0, and watch the loudness meter for −18. Export the ADM BWF and test the actual encoded file on a phone.

> **Try It Yourself (30 mins):** (a) Explain in one sentence how the 7.1.4 mix can pass a true-peak check while its stereo fold-down fails. (b) In `objects_from`, move the guitars from 70° to 30° and rerun. What happens to the binaural correlation? (c) Listen to the binaural file on headphones, then the stereo master turned down 4 dB. Write one thing that's better and one that's worse. Then swap headphones with a friend and compare notes.

## Part 6: Finishing in the Real World

### 35. Mastering in Outline

**Mastering** is the last pass: a fresh look at the finished mix (or a set of them), small corrections, final loudness, and correct files. It's quality control with taste. It isn't a rescue; a master can't turn down a snare that's glued into a stereo file.

#### What Happens

1. **Listen with references,** level matched, and write three notes at most.
2. **Broad EQ.** Moves of half a dB to 2 dB. If you want 4 dB, reopen the mix.
3. **Gentle compression,** 1–2 dB, or none at all.
4. **Limiter,** for level and true-peak safety.
5. **For an album or EP:** sequence, gaps, fades, and *relative* loudness, so the ballad isn't as loud as the rocker.
6. **Export** each format, then listen to the exported file from beginning to end. People have released songs with a missing last second.

#### Do It Yourself or Hire?

| Do it yourself when | Hire when |
|---|---|
| It's a demo, a podcast, a game loop, a first single | It's an album you've spent a year on |
| You can wait a week and return fresh | You can't hear below 60 Hz in your room |
| Budget is zero | Going to vinyl, or a label is involved |

What you're buying is a better room, an unbiased pair of ears and someone who'll tell you to fix the mix. Prices vary from modest per-song rates to a lot; ask for a sample, and ask how many revisions are included.

**Automated mastering** (online services, and the assistant built into Logic) matches your song's tone and loudness to a learned target. It's fast, often perfectly acceptable, and can't tell that your "too dark" mix was dark on purpose. Useful for demos and as a second opinion.

#### Sending a Mix to a Mastering Engineer

- 24-bit or 32-bit float WAV at the session's sample rate. **No upsampling, no dither, no MP3.**
- Mix-bus limiter **off** (glue compressor on is fine). Any peak level that isn't clipping is OK.
- Leave a second of space at both ends, and don't fade unless the fade is final.
- Include your limited rough so they know the feel you were after, plus references and artist, title and sequence.

> **Try It Yourself (20 mins):** Write a one-page note to an imaginary mastering engineer for a song of yours: files, format, references, one worry. Then answer it as the engineer: which request really belongs in the mix? (b) Why send a file without dither if it's 24-bit and will be processed again?

### 36. Podcasts and Dialogue

Speech has one job: every word understood, without effort, by someone doing the dishes. That makes it simpler than music and much less forgiving.

#### Recording

- **One mic per person,** close (8–15 cm), slightly off to the side, and headphones for everybody.
- Soft room. Kitchens and glass offices are the enemy.
- **Remote guests: record each person locally** (a "double-ender"), using a service that does it for you or by asking them to record themselves too. The call's audio is just for talking. Clap once together at the start to help line things up.
- Record each voice on **its own track.** Crosstalk can only be fixed when it's separate.
- Take 20 seconds of room tone.

#### The Speech Chain

| Step | Starting point |
|---|---|
| Edit | Remove false starts; keep natural pauses |
| Noise reduction | Light; 6–10 dB |
| High-pass | 80 Hz (100 for higher voices) |
| EQ | Small cut 200–400 for boxiness; small lift 3–5 kHz for clarity |
| De-ess | 3–5 dB on the worst |
| Compress | 3:1, 3–6 dB; a second gentle one if needed |
| Match speakers | Each voice to the same short-term loudness |
| Loudness | **−16 LUFS, true peak −1 dBTP** (Apple's recommendation) |

Leave some breaths. Cutting every "um" makes people sound like navigation systems.

**Music under speech:** duck it 12–20 dB below the voice and pick something without vocals. Test on a phone in a noisy place, since quiet words vanish there first.

**A mono file is fine** for talk. If you do that, know your meter: the same mono voice measured as a one-channel file reads 3 LU lower than when it plays identically from both channels, because the standard adds channel powers. Players and hosts don't all handle this the same way, so decide on one format, measure the exported file, and check how your host describes it.

#### Dialogue for Video and Games

- **Dialogue first.** Mix the voice, then fit music and effects around it.
- **Boom or lavalier?** A boom just out of frame sounds natural; a clip-on is consistent but hears clothing.
- **ADR** (re-recording lines later) must match the original's distance and room. That's what the room tone and an impulse response are for.
- Games: deliver voice files dry, consistent in loudness and mono. The engine adds position and room.
- **Always include captions or a transcript.** Someone can't hear your excellent mix.

> **Try It Yourself (30 mins):** Record a two-minute conversation with one microphone each. Run the chain, match the voices, and hit −16 LUFS. Listen on a phone with a tap running. Which words got lost? (b) Your finished episode is −19.2 LUFS with a true peak of −4. Can you reach −16 by gain alone and stay under −1?

### 37. Delivery: Formats, Names and Metadata

The mix is done. Now don't lose the race in the paperwork. Most rejected deliveries fail on something boring.

#### File Formats

| Format | Type | Use it for |
|---|---|---|
| **WAV / BWF** | Uncompressed | Masters, stems, anything another professional opens |
| **AIFF** | Uncompressed | Same, Apple tradition |
| **FLAC / ALAC** | Lossless, about half the size | Archives, downloads |
| **AAC** | Lossy | Video, podcasts, Apple world |
| **MP3** | Lossy | Podcasts and previews that must play anywhere |
| **Opus** | Lossy, excellent at low bitrates | Web, games, voice chat |
| **ADM BWF** | WAV plus position data | Atmos masters |

**Lossless** means the exact samples come back. **Lossy** discards what a hearing model predicts you'll miss. Never encode lossy to lossy: keep a lossless master and make every version from it.

#### A Delivery Folder

```text
LowTideSignal_v3_2026-12-22/
  Masters/   LowTideSignal_Master_48k24.wav
             LowTideSignal_Instrumental_48k24.wav
             LowTideSignal_ACapella_48k24.wav
  Stems/     01_Drums.wav  02_Bass.wav  03_Music.wav  04_Lead.wav  05_FX.wav
  Spatial/   LowTideSignal_ADM_48k24.wav
  README.txt (tempo, key, sample rate, versions, credits, contact)
```

- **Print alternates now:** instrumental, a cappella, a clean version, a TV mix (no lead). In a year your plugins won't open.
- **Stems all start at the same sample zero** and are equal in length, so they line up when dropped in anywhere. Played together at 0 dB they should recreate the mix (minus mix-bus processing, which you should mention).
- Say in the README whether effects are included.
- Never name anything `final`. It'll be followed by `final2`.

#### Metadata

- **ISRC:** a unique code for one *recording*. Your distributor usually assigns it, or you can become a registrant. The same recording keeps its code everywhere; a remix or live take gets a new one, and your Atmos version may too. Ask.
- **UPC / EAN:** the code for a *release* (single, EP, album).
- **ISWC:** the code for the underlying *composition*.
- **Credits:** legal names, roles, and writer splits, gathered while everyone's still friends.
- WAV has no universal place for all this, so the release form is what counts. Spell names identically everywhere.

To reach streaming services, an independent artist uses a **distributor**. They differ in yearly fee versus commission, whether music stays up if you stop paying, and whether they accept Atmos. Read that part before the logo.

> [!IMPORTANT]
> **Archive the raw tracks and a printed WAV of every processed track,** not just the session file. Sessions die with their software. WAVs from the 1990s still open.

> **Try It Yourself (30 mins):** (a) Build the folder above for one of your songs, with a README. Then import only the stems into an empty project and check that they rebuild the mix. (b) You fix a typo in the title but the audio is unchanged. New ISRC? (c) You release an acoustic version. New ISRC? New ISWC?

### 38. Stem Separation and AI Tools, Honestly

Machine learning has made some impossible jobs ordinary. It has also made some bad ideas very easy.

#### Stem Separation

**Stem separation** takes a finished mix and estimates its parts: voice, drums, bass, other. Logic Pro has a Stem Splitter built in; other DAWs, web services and open-source tools such as **Demucs** do it too. (Demucs' original repository has been archived; its author maintains a fork. The code is MIT-licensed, while people have asked what the training data's research-only terms mean for the models, so look into that before building a business on it.)

It's an *estimate*. Two sounds sharing the same frequencies at the same moment can't be un-added perfectly. Expect watery cymbals, ghostly reverb tails and bits of voice in the guitar. The parts sound better together than alone.

| Good uses | Poor uses |
|---|---|
| Fixing your own old mix when the session is gone | Pretending you have multitracks |
| Turning a voice up 2 dB in a live recording | A bare a cappella for a release |
| Practice tracks; transcribing | Sampling a song without permission |
| Studying how a record is arranged | Making "Atmos" from a stereo file for Apple Music, which its rules forbid |

Separating a song doesn't change who owns it.

#### Other Helpers

- **Noise and reverb removal for speech:** remarkably good. Overdone, it makes people sound like robots reading ransom notes. Blend in some of the original.
- **Mix assistants** suggest EQ and levels. Treat them as an intern: a fine first draft, no knowledge of what the song is about.
- **Pitch and timing tools** have been "AI" longer than the marketing has.
- **Text-based editing:** delete a word in the transcript and it's cut from the audio. A gift for podcasters. Check every join.
- **Voice cloning and generation** can patch a word or invent a singer. Only with clear, written permission from the person (Section 39).
- **Music generators:** *The "Pro Enough" Guide to Creating with AI* covers prompts, plans and rights.

#### Three Questions Before You Use One

1. **Where does my audio go?** Uploading a client's unreleased song may break an agreement. Prefer tools that run on your computer.
2. **Am I allowed to?** Tool license, song rights, person's consent: three separate yeses.
3. **Would I tell the client?** If not, that's your answer.

Some distributors and platforms ask you to disclose AI-generated content. Rules differ and are moving, so read the current form rather than relying on memory.

> **Try It Yourself (20 mins):** Take a mix *you* made and still have the session for. Separate it with any tool, then compare the estimated voice with your real voice track. Note three differences. (b) A client asks you to "make an Atmos version" and sends one stereo WAV for an Apple Music release. What do you say?

### 39. Rights and Consent When Recording People

This is general information, mostly about the US, and not legal advice. For anything with money attached, talk to a lawyer who does music or media.

#### One Song, Two Copyrights

A released song contains a **composition** (melody and words) and a **sound recording** (this particular captured performance). They're separate works with potentially different owners. You can write a song and not own the recording; you can own a recording of someone else's song. Recording a cover needs permission for the composition (in the US, a mechanical license for audio-only releases; video is separate). *The "Pro Enough" Guide to Music Theory & Songwriting* goes further on writers' shares and collecting societies.

Who owns the *recording* when a friend sings, you engineer and a drummer comes for an afternoon? Without a written agreement, the answer may be "it's complicated, and possibly all of you." So write it down.

#### The One-Page Agreement

Before or right after the session, everyone signs something covering:

- Names, date, song titles, what each person did
- Who **owns** the recording, and who wrote the song and in what shares
- **Payment:** flat fee, share of income, or neither
- **Credit:** exact spelling
- **Permitted uses:** release, video, samples, future remixes
- **AI and voice:** whether the voice may be cloned, modeled or used for training. If you don't intend it, say **no** in writing.
- Who keeps the files, and for how long

Decent templates are available from musicians' organizations and volunteer lawyers' groups for the arts.

#### Recording Conversations

Under US federal law, one participant's consent is generally enough to record a conversation. **Around eleven states generally require everyone's consent,** a few more do in particular situations, and other countries have their own rules, including privacy law about voices as personal data. When people are in different places, follow the strictest rule.

The practical version: **always ask, and get the "yes" on the recording.** "I'm recording this for the podcast, is that OK?" It takes three seconds, and it's also simply polite.

- Say when recording begins and *when it ends*.
- Let guests ask for a cut before publication. Agree on a deadline.
- **Children:** a parent or guardian's written permission, always.
- Never hide a microphone.

#### Voices and Likeness

A person's voice may be protected by state "right of publicity" laws. Tennessee's **ELVIS Act** covers voices explicitly. A federal bill, the **NO FAKES Act**, would create a national right over digital replicas; a Senate committee approved it in June 2026, and this guide found no sign it had become law. The ethics don't need to wait: don't imitate, clone or "finish" someone's performance without permission.

#### In the Studio

You'll hear people off guard, singing badly, saying things between takes. Delete the talkback. Don't share rough takes. Don't post the funny outtake. An engineer's reputation is mostly discretion.

> **Try It Yourself (20 mins):** Draft a one-page session agreement for an imaginary session where Jordan sings, Priya plays bass for a flat fee, and you engineer and mix. Which lines would have been awkward to ask *after* the song did well? (b) You're in a one-party state and interview someone in an all-party state. Which rule do you follow?

### 40. "My Mix Sounds Bad, Now What?" A Troubleshooting Playbook

Everyone's mix sounds bad at some point, normally around 11 p.m. The method doesn't change: **stop adding, find out where it goes wrong, fix it at the source.**

```mermaid
flowchart TD
  A["It sounds bad"] --> B["Rest 15 minutes, then listen quietly"]
  B --> C{"Bad on other speakers too?"}
  C -->|"No"| D["It's your room: check on headphones and with references"]
  C -->|"Yes"| E{"Still bad with all plugins bypassed?"}
  E -->|"No"| F["Turn plugins back on one at a time"]
  E -->|"Yes"| G{"Is one track bad on its own?"}
  G -->|"Yes"| H["Repair or re-record it"]
  G -->|"No"| I["Balance or arrangement: faders down, start again"]
```

*Figure 18. Start here, before you touch an EQ.*

#### By Symptom

| It's... | Likely cause | First things to try |
|---|---|---|
| **Muddy** | Several tracks piled up at 150–400 Hz | High-pass the parts that aren't bass; cut the *pad or guitars*, not everything; filter reverb lows |
| **Harsh** | 2–5 kHz pile-up, over-bright boosts, clipping | Remove boosts first; check for clipped takes; tame cymbals |
| **Thin** | Polarity or timing between mics; high-passes too high | Press Ø; mono test; lower the filters |
| **Buried voice** | Masking, no rides | Ride the fader; dip guitars at 2–4 kHz; less reverb |
| **Voice sits on top, disconnected** | Too dry or too loud | Share the room reverb with the band; lower 1 dB |
| **Boomy in the car** | You couldn't hear the bass in your room | Compare with references; check on headphones |
| **Lifeless** | Too much compression, attacks too fast | Bypass every compressor; bring back only the needed ones |
| **Cluttered** | Too many parts | Mute something. Then mute something else |
| **Small in mono** | Fake widening, out-of-phase pads | Correlation meter; narrow or replace the wide track |
| **Quieter than everything else** | Spiky peaks eating the headroom | Tame drum peaks at the track; then the limiter |
| **Pumping** | One loud low sound driving the bus compressor | High-pass the compressor's sidechain; less GR |
| **Great yesterday, awful today** | Ears | That's why we sleep on it |

#### Technical Trouble

| Symptom | Check |
|---|---|
| No sound at all | Output device in the DAW; interface knob; a stray **solo** button; wrong headphone output |
| No input | Track armed; correct input; 48V for a condenser; cable (swap it first) |
| Hum at 50 or 60 Hz | Move the guitar or cable away from power supplies; balanced cables; laptop on battery. **Never remove a safety ground** |
| Clicks while recording | Raise the buffer; close programs; use the maker's driver |
| Clicks at edits | Short fades and crossfades |
| Hearing yourself twice | Direct monitoring *and* software monitoring both on |
| Everything's slow and low, or fast and high | Sample rate mismatch: 44.1 kHz audio in a 48 kHz project, unconverted |
| Export sounds different | A plugin set to real-time only; a bypassed bus; normalization applied at export; your player "enhancing" |
| Atmos mix strange on headphones | Wrong renderer; head tracking on; stereo version playing instead of Atmos |

#### When You're Really Stuck

1. **Save as a new version, pull all the faders down and rebalance in 15 minutes.** It beats an evening of tweaking more often than it should.
2. **Compare with your rough mix.** If the rough feels better, find out what you ruined.
3. **Ask one person one question.** Not "what do you think?" but "could you understand the second verse?"
4. **Re-record.** Twenty minutes with a better mic position beats two hours of repair.
5. **Let it go.** Finished songs teach more than perfect loops. Put it out, write down three lessons, start the next.

That's really the whole craft. Good source, right distance, sane levels, honest balance, a few well-aimed tools, and checks on systems you don't control. You now know what each knob is for and what to measure when you're not sure. You're pro enough. Go press record.

> **Try It Yourself (30 mins):** Open your worst old mix. Walk down Figure 18 without skipping steps and write the *single* cause you end up at. Fix just that and print a new version. (b) A friend's mix sounds good on their speakers, but boomy in every car. Is the problem more likely in the plugins or the room?

## Appendix A: The "Pro Enough" Recording, Mixing & Spatial Audio Cheat Sheet

### Levels to Aim For

| Where | Target |
|---|---|
| Recording peaks | About −12 dBFS, on the loudest part |
| Mix-bus peaks | About −6 dBFS, no clipping |
| Music master | What suits the genre; often −14 to −9 LUFS; true peak ≤ −1 dBTP |
| Spotify playback | −14 (Loud −11, Quiet −19) |
| Podcast | −16 LUFS ±1, ≤ −1 dBTP |
| Atmos for Apple Music | ≤ −18 LKFS, ≤ −1 dBTP |
| TV | −23 LUFS (Europe), −24 LKFS (US) |

### Decibel Math

| Situation | Result |
|---|---|
| Amplitude × 2 / × 10 | +6 dB / +20 dB |
| Two unrelated equal sounds | +3 dB |
| Two identical sounds | +6 dB |
| Double the distance in open air | −6 dB |
| Each bit of depth | About 6 dB |
| +4 dBu versus −10 dBV | 11.8 dB apart |

### Hearing (NIOSH Advice)

| Level | Daily limit |
|---|---|
| 85 dBA | 8 hours |
| 88 | 4 hours |
| 91 | 2 hours |
| 94 | 1 hour |
| 97 | 30 minutes |
| 100 | 15 minutes |

### Handy Formulas

| Want | Formula | Example |
|---|---|---|
| Wavelength | 343 / frequency | 100 Hz: 3.4 m |
| Lowest room mode | 343 / (2 × distance) | 3 m: 57 Hz |
| First comb notch | 1 / (2 × delay) | 1 ms: 500 Hz |
| Delay from distance | distance / 343 | 1 m: 2.9 ms |
| Beat length | 60,000 / BPM ms | 100: 600 ms |
| Dotted eighth | 45,000 / BPM ms | 100: 450 ms |
| Buffer length | samples / rate | 128 at 48k: 2.7 ms |
| Compressor output | threshold + over / ratio | −24, 14 over, 4:1: −20.5 |
| File size | rate × bytes × channels × seconds | 48k/24-bit mono: 8.6 MB a minute |

### Session Settings

| Setting | Recording | Mixing |
|---|---|---|
| Sample rate / depth | 48 kHz, 24-bit | Same; don't change midway |
| Buffer | 64–256 | 1,024 |
| Monitoring | Direct, or low-latency mode | Through the DAW |

### Mic Starting Points

| Source | Mic | Position |
|---|---|---|
| Voice | Condenser, or dynamic in a poor room | 15–20 cm (dynamic 5–10), slightly off-axis |
| Acoustic guitar | Small condenser | 20–30 cm from the 12th fret |
| Guitar amp | Dynamic | At the grille; center bright, edge dark |
| Drums, 3 mics | Dynamic on kick and snare, condenser above | Check polarity |
| Upright piano | Two condensers | Lid open, about 30 cm, low and high |
| Speech | Dynamic | 8–15 cm |

### Processor Starting Points

| Job | Tool | Setting |
|---|---|---|
| Rumble | High-pass | 80–100 Hz (voice) |
| Boxiness | Bell cut | 250–500 Hz, −3 dB |
| Words unclear | Dip the *other* tracks | 2–4 kHz, −3 dB, wide |
| Uneven voice | Clip gain, then compressor | 3:1, 10 ms, 120 ms, 3–6 dB |
| Sharp esses | De-esser | 5–9 kHz, 3–6 dB |
| Kick lost in bass | Sidechain | 2–6 dB, fast attack, about 100 ms release |
| Bass gone on phones | Saturation, or lift 700–1,500 Hz | Level matched |
| Muddy reverb | EQ on the return | Cut below 200–300 Hz |
| Glue | Bus compressor | 1.5:1 to 2:1, 30 ms, 1–2 dB |

### Before You Export

| Check | Done? |
|---|---|
| Listened start to end, no clicks | |
| Mono: nothing vital disappears | |
| Quiet: voice still clear | |
| Phone, earbuds, car | |
| Compared with a reference at equal loudness | |
| LUFS and true peak measured on the *exported file* | |
| Dither on, only if exporting 16-bit | |
| Instrumental, a cappella, stems printed | |
| Names, credits, codes checked | |
| Folder backed up in three places | |

### Spatial Quick Facts

| Item | Value |
|---|---|
| 7.1.4 | 7 at ear level, 1 LFE, 4 overhead |
| Angles used here | 0, 30, 90, 135 degrees; heights at 45 degrees |
| Atmos inputs | 128 total: usually a 10-channel bed plus up to 118 objects |
| Atmos master file | ADM BWF, 24-bit, 48 kHz |
| Largest time difference between ears | About 0.66 ms (sphere model) |
| Ambisonic channels, order *n* | (n + 1)², so 4, 9, 16 |
| AmbiX order | W, Y, Z, X |
| Always check | Stereo fold-down, binaural, against the stereo master |

## Appendix B: The "Pro Enough" Glossary

### 0–9
- **360 Reality Audio:** Sony's object-based immersive music format.

### A
- **A cappella:** The voice alone.
- **AAC (Advanced Audio Coding):** A common lossy format; Apple devices and video use it.
- **AAX:** Pro Tools' plugin format.
- **Ableton Live:** A DAW built around loops and performance.
- **AC-4:** A Dolby codec used to stream Atmos to some devices.
- **Active monitor:** A speaker with its amplifier inside.
- **ADM (Audio Definition Model):** A standard way to describe channels, objects and positions inside a file.
- **ADM BWF:** A Broadcast Wave file carrying audio plus ADM data; the usual Atmos master.
- **ADR (Automated Dialogue Replacement):** Re-recording spoken lines after filming.
- **AIFF:** An uncompressed audio file format from Apple.
- **ALAC:** Apple's lossless format.
- **Aliasing:** False tones created when frequencies above half the sample rate aren't filtered out.
- **Ambisonics:** Storing a whole sound field at one point, independent of speakers.
- **AmbiX:** The common ambisonic file convention, ordered W, Y, Z, X.
- **Amplitude:** The size of a vibration.
- **ASIO:** A low-latency audio driver system for Windows.
- **ATSC A/85:** The US television loudness practice, −24 LKFS.
- **Attack:** How quickly a processor reacts.
- **AU (Audio Units):** Apple's plugin format.
- **Audacity:** A free, open-source audio editor.
- **Automation:** Recorded moves of faders and knobs over time.
- **Aux:** A track fed by other tracks; see *Bus*.
- **AV1:** An open video codec from the group behind IAMF.

### B
- **Balanced cable:** One that carries the signal twice, in opposite polarity, so noise cancels.
- **Bass trap:** A thick absorber for low frequencies, often in corners.
- **Bed:** In Atmos, a fixed group of channels, up to 7.1.2.
- **Binaural:** Two-channel sound made for headphones, with direction clues included.
- **Bit depth:** Bits per sample; sets the noise floor.
- **Bitwig Studio:** A DAW for electronic production.
- **Bluetooth:** Wireless audio; convenient, delayed and compressed.
- **Boom:** A microphone on a pole.
- **Bounce / render / export:** Turning a session into an audio file.
- **BPM:** Beats per minute.
- **BS.1770:** The ITU standard that defines loudness and true-peak measurement.
- **Buffer:** The chunk of samples a computer processes at once.
- **Bus:** A path that combines several tracks.
- **BWF (Broadcast Wave Format):** A WAV file with extra production information.

### C
- **Cardioid:** A heart-shaped pickup pattern that rejects the rear.
- **Center channel:** The speaker straight ahead.
- **Clip gain:** The volume of one piece of audio, ahead of all plugins.
- **Clipping:** Flattened peaks from going over the maximum level.
- **Codec:** A method for encoding and decoding audio.
- **Comb filter:** Regular notches caused by a sound mixing with a delayed copy.
- **Comping:** Building one performance from several takes.
- **Composition:** The underlying song (melody and words), separate from any recording.
- **Compressor:** A processor that turns down loud parts automatically.
- **Condenser microphone:** A sensitive mic using a charged diaphragm; needs power.
- **Cone of confusion:** Directions that give the same time and level differences between ears.
- **Converter:** Turns analog into digital, or back.
- **Convolution:** Applying a recorded or synthetic space to a sound using its impulse response.
- **Correlation:** Similarity of left and right, from +1 (mono) to −1 (opposite).
- **Crest factor:** The gap between peak and average level.
- **Crossfade:** Fading one clip out while another fades in.
- **Cubase / Nuendo:** Steinberg's DAWs for music / post-production.

### D
- **DaVinci Resolve:** Video software with a full audio page, Fairlight.
- **DAW (Digital Audio Workstation):** Recording, editing and mixing software.
- **dB (decibel):** A ratio on a logarithmic scale.
- **dB SPL:** Sound pressure level in air.
- **dBA:** Sound level weighted to resemble hearing.
- **dBFS:** Decibels below digital full scale.
- **dBTP:** True peak in decibels relative to full scale.
- **dBu / dBV:** Voltage levels relative to 0.775 volts / 1 volt.
- **Decay (RT60):** Time for reverb to fall 60 dB.
- **De-esser:** A compressor aimed at "S" sounds.
- **Delay:** An echo effect, or any lateness.
- **Demucs:** An open-source stem separation tool.
- **DI (Direct Input):** Recording an instrument's electrical signal without a mic.
- **Diaphragm:** The moving surface in a microphone.
- **Direct monitoring:** Hearing the input straight from the interface.
- **Distributor:** A company that delivers your music to streaming services.
- **Dither:** Tiny noise that hides rounding errors when reducing bit depth.
- **Dolby Atmos:** Dolby's object-based immersive format.
- **Double-ender:** Each remote guest is recorded locally.
- **Downmix / fold-down:** Reducing many channels to fewer.
- **Dropout:** A click or gap when the computer misses its deadline.
- **Ducking:** Turning one sound down whenever another plays.
- **Dynamic EQ:** EQ that acts only when a band gets too loud.
- **Dynamic microphone:** A tough mic using a coil and magnet.

### E
- **Early reflections:** The first distinct echoes in a room.
- **EBU R 128:** European broadcast loudness recommendation, −23 LUFS.
- **Eclipsa Audio:** Google and Samsung's brand for IAMF.
- **ELVIS Act:** Tennessee's law protecting name, likeness and voice.
- **EQ (equalizer):** Raises or lowers chosen frequency ranges.
- **Expander:** A gentle gate.

### F
- **Fader:** A volume control.
- **Feedback:** A loop: a mic hearing its own speaker, or a delay repeating itself.
- **Figure-8:** A pickup pattern that hears front and back, not sides.
- **FL Studio:** A pattern-based DAW.
- **FLAC:** An open lossless format.
- **Frequency:** Vibrations per second, in hertz.
- **FuMa:** An older ambisonic convention, incompatible with AmbiX without conversion.
- **Fundamental:** The lowest frequency of a note.

### G
- **Gain:** Amplification, especially at the input.
- **Gain reduction (GR):** How much a compressor is turning down.
- **Gain staging:** Keeping sensible levels at each step.
- **GarageBand:** Apple's free DAW.
- **Gate:** Turns a signal down when it falls below a threshold.
- **Glue:** Light bus compression that makes parts move together.

### H
- **Harmonics:** Frequencies above the fundamental that shape tone.
- **Head tracking:** Adjusting headphone sound as the listener turns.
- **Headroom:** Space between your level and the maximum.
- **Hertz (Hz):** Cycles per second.
- **High-pass filter:** Removes frequencies below a point; also called low-cut.
- **Hi-Z:** A high-impedance input for guitars and basses.
- **HRTF (Head-Related Transfer Function):** How your head and ears filter sound from each direction.
- **Hypercardioid:** A tight pattern with a small rear lobe.

### I
- **IAMF (Immersive Audio Model and Formats):** An open immersive audio container.
- **ILD (Interaural Level Difference):** Loudness difference between the ears.
- **Impulse response:** A recording or calculation of how a space or device responds to a click.
- **Insert:** A processor directly in a track's path.
- **Integrated / short-term / momentary:** Loudness over the whole program / 3 seconds / 0.4 seconds.
- **Interface:** The box connecting mics and speakers to a computer.
- **ISRC:** An identifying code for one recording.
- **ISWC:** An identifying code for one composition.
- **ITD (Interaural Time Difference):** Arrival-time difference between the ears.
- **ITU:** The international body that publishes standards such as BS.1770.

### K
- **Knee:** How gradually a compressor starts working.

### L
- **Latency:** Delay between input and output.
- **Lavalier:** A small clip-on microphone.
- **Level matching:** Making two versions equally loud before comparing.
- **LFE (Low-Frequency Effects):** The ".1" channel.
- **Limiter:** A compressor that enforces a maximum.
- **Line level:** The level of keyboards, mixers and other gear.
- **Linear-phase EQ:** EQ that doesn't shift frequencies in time relative to each other.
- **Logic Pro:** Apple's professional DAW.
- **Look-ahead:** Delaying audio so a processor can react before a peak.
- **Lossless / lossy:** Compression that keeps everything / discards some.
- **Loudness normalization:** Playing everything at a similar level.
- **Loudness war:** The race to make records louder by crushing dynamics.
- **Low-pass filter:** Removes frequencies above a point.
- **LU (Loudness Unit):** One decibel of loudness difference.
- **LUFS / LKFS:** Loudness relative to full scale; two names, one unit.

### M
- **Makeup gain:** Level added after compression.
- **Masking:** One sound hiding another.
- **Mastering:** Final adjustment and preparation for release.
- **Mechanical license:** Permission to reproduce a composition in audio form.
- **Metadata:** Titles, credits and codes attached to audio.
- **Mid / side:** Sum and difference of left and right.
- **MIDI:** Note and control data, not sound.
- **Mix bus:** Where everything combines.
- **Monitor:** A studio speaker; also, to listen.
- **Mono:** One channel.
- **MP3:** An old and universal lossy format.
- **MPEG-H:** An immersive audio system used in some broadcasting.
- **Multiband compressor:** Separate compression per frequency range.

### N
- **NIOSH:** The US agency that researches workplace safety; recommends 85 dBA over 8 hours.
- **NO FAKES Act:** A proposed US federal law on digital replicas.
- **Noise floor:** The level of background noise.
- **Null:** The direction a microphone hears least.
- **NumPy:** A Python library for number arrays.

### O
- **Object:** A sound with position data.
- **Octave:** A doubling of frequency.
- **Off-axis:** Away from the direction a microphone faces.
- **Omni:** Picks up equally from all directions.
- **Opus:** An efficient open lossy format.
- **OSHA:** The US workplace safety regulator.
- **Overdub:** Recording along with existing tracks.
- **Overheads:** Microphones above a drum kit.
- **Oversampling:** Processing at a higher rate to avoid aliasing.

### P
- **Pad:** A soft sustained sound; also, a switch that lowers a mic's level.
- **Pan:** Position between left and right.
- **Parallel compression:** Mixing a squashed copy with the original.
- **Peak:** The highest level.
- **Personalized Spatial Audio:** Apple's ear-scan profile for headphones.
- **Phantom power:** 48 volts sent up a mic cable.
- **Phase:** Timing relationship between waves.
- **Pinna:** The outer ear.
- **Plate:** A reverb type once made with a metal sheet.
- **Plugin:** Add-on software for a DAW.
- **Polarity:** Which way is "up" in a signal; flipped with the Ø button.
- **Pop filter:** A screen that stops breath blasts.
- **Preamp:** Raises mic level to a usable one.
- **Precedence effect (Haas effect):** We locate a sound by its first arrival.
- **Pre-delay:** Time before reverb begins.
- **Pre-fader / post-fader:** A send taken before / after the volume control.
- **Pro Tools:** Avid's DAW, common in studios and film.
- **Proximity effect:** Bass boost when a directional mic is close.
- **Pumping:** Audible breathing from a compressor.
- **Punch-in:** Recording over a short section.
- **pyloudnorm:** A Python loudness meter package.

### Q
- **Q:** The narrowness of an EQ band.
- **Quantize:** Snap notes to a grid.

### R
- **Ratio:** How strongly a compressor acts.
- **REAPER:** A small, flexible, low-cost DAW.
- **Reference track:** A finished song used for comparison.
- **Release:** How quickly a processor lets go; also, publishing music.
- **Renderer:** Software that turns objects and beds into speaker or headphone signals.
- **Reverb:** The dense echo of a space.
- **Ribbon microphone:** Uses a thin metal strip; smooth and fragile.
- **Right of publicity:** Legal control over the commercial use of your identity.
- **RMS:** A type of average level.
- **Room mode:** A bass resonance set by room size.
- **Room tone:** Recorded "silence" of a space.
- **Round trip:** Input-to-output delay.

### S
- **Sample rate:** Samples per second.
- **Saturation:** Gentle distortion that adds harmonics.
- **SciPy:** A Python science library.
- **Send:** An adjustable copy of a track sent elsewhere.
- **Shelf:** An EQ shape affecting everything beyond a point.
- **Sibilance:** Strong "S" and "SH" sounds.
- **Sidechain:** The signal a processor listens to, which may be another track.
- **Slapback:** One short echo.
- **Sound recording:** One captured performance; separate from the composition.
- **Spatial Audio:** Apple's name for its immersive playback features.
- **Static mix:** Faders and pan only.
- **Stem separation:** Estimating the parts of a finished mix.
- **Stems:** Submixes such as drums or vocals.
- **Stereo:** Two channels, left and right.
- **Studio One:** A DAW for recording and songwriting.

### T
- **Take:** One recorded attempt. **Take lanes** stack several.
- **Talkback:** The mic an engineer uses to talk to performers.
- **Threshold:** The level where a processor starts.
- **Timbre:** Tone color.
- **Tinnitus:** Ringing in the ears.
- **Transient:** The short, sharp start of a sound.
- **Translation:** How well a mix holds up on other systems.
- **TRS / TS:** Quarter-inch plugs with three / two contacts.
- **True peak:** The highest point of the reconstructed waveform.

### U
- **UPC / EAN:** A release's product code.
- **uv:** A fast tool for running Python with packages.

### V
- **VST3:** A widely used plugin format.

### W
- **WAV:** The standard uncompressed audio file.
- **Wavelength:** The length of one cycle in space.

### X
- **XLR:** The three-pin connector on microphones.

### Y
- **Youlean Loudness Meter:** A free loudness meter plugin.

## Appendix C: Where to Learn More

### Books

- ***Mixing Secrets for the Small Studio*, Mike Senior.** The best next step after this guide: practical, skeptical, made for bedrooms. Look for the newest edition.
- ***Recording Secrets for the Small Studio*, Mike Senior.** The same spirit applied to microphones.
- ***The Mixing Engineer's Handbook*, Bobby Owsinski.** Methods and interviews, updated regularly.
- ***Modern Recording Techniques*, David Miles Huber (with co-authors in recent editions).** A broad textbook used in many courses.
- ***Mastering Audio*, Bob Katz.** Levels, dynamics and listening, by a mastering engineer who campaigned against the loudness war.
- ***Master Handbook of Acoustics*, F. Alton Everest and Ken Pohlmann.** Rooms, from first principles to panels.
- ***Immersive Sound*, edited by Agnieszka Roginska and Paul Geluso.** Binaural, ambisonic and multichannel audio in depth.
- ***The Science of Sound*, Thomas Rossing and co-authors.** How instruments, ears and rooms work.

### Official Pages (Check These First)

- **ITU-R BS.1770** and **EBU R 128 / Tech 3343:** the loudness recipe, and a readable guide to using it. Free.
- **Spotify for Artists: Loudness normalization**, **Apple Podcasts: Audio requirements** and the **Apple Video and Audio Asset Guide.**
- **Dolby Professional and Dolby Learning:** renderer documentation and Atmos courses.
- **AOMedia's IAMF specification** and Google's **eclipsa-audio-plugin** repository.
- **NIOSH: Noise and Hearing Loss,** including the free Sound Level Meter app.
- **US Copyright Office Circulars 56 and 56A:** recordings and compositions, explained by the source.
- **Reporters Committee for Freedom of the Press: Reporter's Recording Guide,** for consent laws by state.
- **Your DAW's manual.** Truly. Read the chapters on routing and automation.

### Practice

- **Cambridge Music Technology's "Mixing Secrets" multitrack library** (cambridge-mt.com): hundreds of free sessions to mix, with suggestions for beginners. Read each project's terms.
- **Sound On Sound:** decades of articles; the *Mix Rescue* and *Inside Track* series are the ones to binge.
- **Youlean Loudness Meter:** a free LUFS and true-peak meter.
- **IEM Plug-in Suite** and **SPARTA:** free ambisonics tools from university researchers.
- **This guide's `code/` folder:** change a number, rerun, see what moves.

### Communities

- **r/audioengineering** and **r/mixingmastering** on Reddit, with regular feedback threads. **Gearspace** for gear debates (bring salt).
- **The Audio Engineering Society (AES),** including student chapters.
- **Your nearest venue, church or college radio station.** Someone there needs help with cables, and it's the fastest education available.

### Sibling Pro Enough Guides

- ***The "Pro Enough" Guide to Signal Processing*:** filters, Fourier and sampling, properly.
- ***The "Pro Enough" Guide to Music Theory & Songwriting*:** what to record.
- ***The "Pro Enough" Guide to Beginner Piano*** and ***Finger Drumming*:** playing it.
- ***The "Pro Enough" Guide to Creating with AI*:** generators, stems and rights.
- ***The "Pro Enough" Guide to Python*:** for bending the code to your will.
- ***The "Pro Enough" Guide to Starting a Small Business*:** when somebody offers to pay you.

## Appendix D: Answers to the Try It Yourself Exercises

Listening exercises have no answer key, so those parts say what to look for, or are left out.

**§1.** Yours to judge. Typical first notes: "more room" (source and room, or mic distance), "duller" (mic position), "quieter" (master), "voice buried" (mix).

**§2.** (a) $343/200 \approx 1.7$ m. (b) 41, 82, 123 and 164 Hz. None: such a phone starts at the 8th harmonic (328 Hz), so you hear only the upper harmonics and your brain supplies the note.

**§3.** (a) +6 dB, so it doubled. (b) $85 + 10\log_{10}3 \approx 89.8$ dB. (c) 16 dB. (d) 5 dB.

**§4.** (b) 2 hours. (c) 4 hours.

**§5.** (a) The room, almost certainly. (b) Use $343/(2d)$ for length, width and height in meters. (c) Boom and dropout spots are room modes; if your chair is in one, move it before buying anything.

**§6.** No single answer. In most pop the voice is close to snare level or a little above, and on the phone the bass survives only as harmonics.

**§7.** Look inside the project folder for a subfolder of audio files. That's your real recording; the project file only points at it.

**§8.** (a) Close: more bass, less room. Far: thinner and roomier. (b) Cardioid: directly behind the mic. Hypercardioid: about 110° off the front, to the rear side, since it hears a bit straight behind.

**§9.** (b) 30 cm or closer, since the other singer must be at least three times farther away.

**§10.** (a) Commonly 10–20 dB above talking, which is why a quiet mic check misleads. (b) 10 dB.

**§11.** (a) Just under 22,050 Hz. (b) $48{,}000 \times 3 \times 2 \times 240 \approx 69$ MB. (c) There are no steps in the output: the converter rebuilds a smooth curve, and a higher rate only extends the highest frequency.

**§12.** (a) 10.7 ms. (b) Varies. Round trip is always more than two buffers. (c) $6 / 343 \approx 17.5$ ms.

**§13.** If your friend hears fewer edits than you made, good. Edits they do catch are usually mismatched breaths or a change in tone from moving off the mic.

**§14.** (b) Because the time differences between them are part of the sound. Move one and the others combine with it differently, creating comb filtering.

**§15.** (b) 3 dB below full, so the two together have the same power as one side alone.

**§16.** (b) Usually the guitar. The voice carries the words, so let it own the range.

**§17.** (a) 15 dB over; $15/5 = 3$; output −17 dB; GR 12 dB. (b) 1 ms: flatter, duller hit with more room sound. 40 ms: sharper crack. (c) Clip gain first, so the compressor isn't slammed by one note and set for nothing else.

**§18.** (b) Hold and release (longer). Lowering the threshold helps too.

**§19.** (a) $60{,}000/92 \times 0.75 \approx 489$ ms. (b) 50 ms, for most people.

**§20.** (a) $1/(2 \times 0.0005) = 1{,}000$ Hz; about 17 cm. (b) The meter reads −1 and mono is silent. (c) Expect wide synths, reverbs and doubled guitars to drop.

**§21.** (c) Post-fader.

**§22.** (b) 11 dB.

**§23.** (a) 4.5 dB. (b) Lower the limiter ceiling so the true peak is at or below −2 dBTP, which is Spotify's advice for masters louder than −14, since lossy encoding can push peaks up. (c) Older or acoustic recordings are often far quieter than modern pop.

**§24.** (a) With one ear plugged, everything drifts toward the open side; front-back mistakes are common. (b) $0.0875/343 \times (1.047 + 0.866) \approx 0.49$ ms. (c) Height is heard through treble shaped by the outer ear, and a kick has little treble and long waves.

**§25.** (a) 25. (b) 40° to the *right*, so the scene stays still in the world. (c) On speakers, the height, closeness and outside-the-head feeling mostly collapse.

**§26.** (a) 16. (b) Rain: bed. Helicopter: object. Lead vocal: usually an object, though it can live in the bed.

**§27.** (a) At least 2.5 dB. (b) It builds up: both copies are added to the same two channels, so the pad gets louder (up to 6 dB if the copies are identical). (c) If a part has no reason, put it back in front.

**§28.** (a) The snare top, 21.5 dB from peak to LUFS. Snare hits are very short and mostly silence lies between them. (The overheads are close, at 20.3.) (b) 12 dB over, 4 out: −8 dB. (c) No fixed answer.

**§29.** (a) $33 - 25.2 = 7.8$ dB. (b) The lead-versus-rest number falls by 3 dB, from −4.0 to −7.0. (c) Meters usually misjudge sounds with a narrow job: hats, shakers, sub-bass.

**§30.** (a) $1/(2 \times 0.0015) = 333$ Hz; 72 samples. (b) It drops from +1.2 to +0.3 dB. (c) Boosting raises the total and adds harshness. Dipping the masker gives the same clarity for free.

**§31.** (a) The ride corrects slow, large differences invisibly, so the compressor only handles small quick ones. (b) The range rises from 1.6 to about 7.7 LU and the deepest gain reduction from 6.5 to 8.1 dB. (c) The bass would hardly recover before the next kick, so it would sound permanently low, swelling just before each hit.

**§32.** (a) 450 ms. (b) Barely anything: correlation stays at +0.82 and mono change at −0.5, because the reverb is scaled to the same energy, just spread over a longer time. A meter can miss what you'd hear right away. (c) It keeps low end out of the reverb while the dry sound keeps its weight.

**§33.** (a) 5 dB. (b) Crest factor falls from 15.9 to 10.7, and the deepest reduction grows from 3.5 to 9.6 dB. (c) Many people choose the gentler one once volume is equal.

**§34.** (a) Peaks in separate speakers never met until the fold-down added them into two channels. (b) It rises slightly, from +0.79 to about +0.81: closer to the front means more alike at both ears. (c) Personal, and expect your friend to disagree.

**§35.** (a) Anything about a single instrument ("snare too loud") belongs in the mix. (b) Dither is for the final reduction in bit depth; the engineer adds it once, at the end.

**§36.** (a) Usually word endings and trailing-off sentences. (b) No, but nearly: +3.2 dB takes the true peak to −0.8, over the −1 limit. A limiter has to catch the last 0.2 dB.

**§37.** (b) No, same recording. (c) New ISRC, since it's a new recording; same ISWC, since it's the same composition.

**§38.** (b) Apple's rules require multitracks or stems made from them, not a separated or upmixed stereo file. Ask for the session or original stems; if they don't exist, offer a better stereo master instead.

**§39.** (a) Ownership, shares of income and credit, normally. (b) The stricter: get everyone's consent.

**§40.** (b) The room (or the speakers). They can't hear the bass they've added, so check on headphones and against references.
