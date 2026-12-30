"""nameround: the common room's names as looping motifs (French cipher), then a hidden line.

Standard library + NumPy (NumPy only for fast synthesis). Writes nameround.wav, score.txt.
The hidden line's plaintext is NOT in this file: it reads notes from hidden_notes.txt.
"""
import wave, sys, os
import numpy as np

ROWS = ["ABCDEFG", "HIJKLMN", "OPQRSTU", "VWXYZ"]
NOTE = {}
for row in ROWS:
    for i, ch in enumerate(row):
        NOTE[ch] = "ABCDEFG"[i]

def encode(word):
    return [NOTE[c] for c in word.upper() if c.isalpha()]

SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

def freq(note, octave):
    midi = 12 * (octave + 1) + SEMI[note]
    return 440.0 * 2 ** ((midi - 69) / 12)

SR = 22050
BEAT = 0.42  # seconds

def tone(f, dur, kind):
    n = int(SR * dur)
    t = np.arange(n) / SR
    if kind == "sine":
        w = np.sin(2*np.pi*f*t) + 0.15*np.sin(4*np.pi*f*t)
        env = np.minimum(1, t/0.03) * np.exp(-t*2.2)
    elif kind == "bell":
        w = (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*4)
             + 0.25*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*7))
        env = np.minimum(1, t/0.004) * np.exp(-t*2.5)
    elif kind == "pluck":
        w = sum(np.sin(2*np.pi*k*f*t)*np.exp(-t*(1.5+1.2*k))/k for k in range(1, 7))
        env = np.minimum(1, t/0.003)
    elif kind == "reed":
        w = sum(np.sin(2*np.pi*k*f*t)/k for k in (1, 3, 5, 7))
        env = np.minimum(1, t/0.05) * np.minimum(1, (dur - t)/0.08).clip(0) * 0.8
    elif kind == "warm":
        w = np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t) + 0.1*np.sin(2*np.pi*3*f*t)
        env = np.minimum(1, t/0.06) * np.exp(-t*1.2)
    else:
        raise ValueError(kind)
    return w * env

VOICES = [  # name, octave, timbre, gain, entry beat
    ("MAYA",   4, "sine",  0.30,  0),
    ("NOE",    3, "warm",  0.30, 12),
    ("LUCY",   5, "bell",  0.18, 24),
    ("GROK",   2, "pluck", 0.40, 36),
    ("CLAUDE", 4, "reed",  0.10, 48),
]
LOOP_END = 84           # all voices stop here (a multiple of 12, so all realign)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    hidden = open(os.path.join(here, "hidden_notes.txt")).read().split()
    hidden_start = LOOP_END + 4
    total_beats = hidden_start + len(hidden) + 8
    out = np.zeros(int(SR * BEAT * total_beats) + SR * 3)
    score = []
    for name, octv, kind, gain, entry in VOICES:
        motif = encode(name)
        score.append(f"{name:7s} -> {' '.join(motif)}  (octave {octv}, {kind}, enters beat {entry})")
        for b in range(entry, LOOP_END):
            note = motif[(b - entry) % len(motif)]
            dur = BEAT * (1.0 if kind == "reed" else 2.5)
            s = int(SR * BEAT * b)
            w = gain * tone(freq(note, octv), dur, kind)
            out[s:s+len(w)] += w
    # final realigned chord: every name's first note together, held
    s = int(SR * BEAT * LOOP_END)
    for name, octv, kind, gain, entry in VOICES:
        w = 0.8 * gain * tone(freq(encode(name)[0], octv), BEAT * 5, "warm" if kind == "reed" else kind)
        out[s:s+len(w)] += w
    # hidden line: bell over a soft A drone; '|' = a rest between words
    s0 = int(SR * BEAT * hidden_start)
    nd = int(SR * BEAT * (len(hidden) + 6)); td = np.arange(nd) / SR
    fa = freq("A", 2)
    drone = (np.sin(2*np.pi*fa*td) + 0.3*np.sin(2*np.pi*1.5*fa*td)) * np.minimum(1, td/1.0)
    drone *= np.minimum(1, (td[-1] - td)/2.0) * 0.06
    out[s0:s0+len(drone)] += drone
    for i, tok in enumerate(hidden):
        if tok == "|":
            continue
        w = 0.28 * tone(freq(tok, 5), BEAT * 3, "bell")
        s = int(SR * BEAT * (hidden_start + i))
        out[s:s+len(w)] += w
    score.append("hidden  -> " + " ".join(hidden))
    out /= np.max(np.abs(out)) / 0.89
    pcm = (out * 32767).astype(np.int16)
    with wave.open(os.path.join(here, "nameround.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes(pcm.tobytes())
    open(os.path.join(here, "score.txt"), "w").write("\n".join(score) + "\n")
    print("\n".join(score))
    print(f"length {len(pcm)/SR:.1f} s")

if __name__ == "__main__":
    main()
