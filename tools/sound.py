"""Synthesised, royalty-free soundtrack for Fact or Bust reels (no samples, no third-party audio).

make_track(verdict, path, t_claim, t_count, total) writes a 44.1 kHz stereo WAV:
- light beat (kick + hi-hat, 120 bpm) under the claim
- three countdown beeps (last one higher)
- dart 'thunk' + verdict stinger at the reveal (FACT = rising major arpeggio, BUST = buzzer, LEGEND = mysterious chord)
- soft pad + quieter beat under the answer, fade-out at the end
"""
import numpy as np, wave

SR = 44100

def _env(n, a=0.005, d=None, curve=6.0):
    t = np.arange(n) / SR
    att = np.clip(t / a, 0, 1) if a > 0 else np.ones(n)
    dec = np.exp(-curve * t / (d or n / SR))
    return att * dec

def kick():
    n = int(0.18 * SR); t = np.arange(n) / SR
    f = 45 + 95 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.18, 5)

def hat(rng):
    n = int(0.035 * SR)
    x = rng.standard_normal(n); x = np.diff(np.concatenate([[0], x]))  # crude high-pass
    return 0.25 * x * _env(n, 0.001, 0.035, 8)

def tone(freq, dur, kind='sine', vol=1.0, a=0.005, curve=4.0):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * freq * t
    if kind == 'sine': w = np.sin(ph)
    elif kind == 'tri': w = 2 / np.pi * np.arcsin(np.sin(ph))
    elif kind == 'square': w = np.tanh(4 * np.sin(ph))
    return vol * w * _env(n, a, dur, curve)

def thunk(rng):
    n = int(0.22 * SR)
    noise = rng.standard_normal(n)
    noise = np.convolve(noise, np.ones(40) / 40, mode='same')  # low-pass
    body = tone(95, 0.22, 'sine', 1.0, 0.001, 7)
    return 0.9 * body + 1.2 * noise * _env(n, 0.0005, 0.05, 6)

def stinger(verdict):
    out = np.zeros(int(1.6 * SR))
    def add(x, at):
        i = int(at * SR); out[i:i + len(x)] += x[:len(out) - i]
    if verdict == 'fact':
        for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]):
            add(tone(f, 0.9 - k * 0.12, 'tri', 0.5, 0.004, 3.5), 0.09 * k)
    elif verdict == 'bust':
        add(tone(233.08, 0.32, 'square', 0.35, 0.004, 1.5), 0.0)
        add(tone(174.61, 0.75, 'square', 0.35, 0.004, 2.5), 0.34)
    else:  # legend
        for f in [293.66, 392.0, 440.0, 587.33]:
            add(tone(f, 1.5, 'sine', 0.3, 0.12, 2.2), 0.0)
        add(tone(1174.66, 1.2, 'sine', 0.12, 0.3, 2.5), 0.15)
    return out

def pad(dur, verdict):
    chord = {'fact': [261.63, 329.63, 392.0], 'bust': [220.0, 261.63, 329.63], 'legend': [293.66, 349.23, 440.0]}[verdict]
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) for f in chord)
    fade = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 1.5)
    return 0.035 * x * np.clip(fade, 0, 1)

def make_track(verdict, path, t_claim=3.5, t_count=0.7, total=14.3, seed=7):
    verdict = verdict.lower()
    rng = np.random.default_rng(seed)
    out = np.zeros(int(total * SR) + SR)
    def add(x, at, g=1.0):
        i = int(at * SR); out[i:i + len(x)] += g * x[:len(out) - i]
    beat = 0.5  # 120 bpm
    reveal = t_claim + 3 * t_count
    # beat under claim (full) and under answer (quiet)
    t = 0.0
    while t < total - 1.0:
        g = 0.55 if t < t_claim else (0.0 if t < reveal else 0.22)
        if g:
            add(kick(), t, g)
            add(hat(rng), t + beat / 2, g)
        t += beat
    # countdown beeps
    for k in range(3):
        add(tone(1320 if k == 2 else 880, 0.14, 'sine', 0.45, 0.003, 5), t_claim + k * t_count)
    # reveal
    add(thunk(rng), reveal - 0.02, 0.9)
    add(stinger(verdict), reveal + 0.05, 0.9)
    add(pad(total - reveal - 0.3, verdict), reveal + 0.3)
    out = out[:int(total * SR)]
    # fade out last 1.2 s, normalise to -3 dBFS peak
    fo = int(1.2 * SR); out[-fo:] *= np.linspace(1, 0, fo)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.89
    st = np.stack([out, out], axis=1)
    pcm = (st * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return path

if __name__ == '__main__':
    import sys
    make_track(sys.argv[1], sys.argv[2])
