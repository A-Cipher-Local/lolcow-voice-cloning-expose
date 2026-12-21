#!/usr/bin/env bash
set -u

OUT_WAV="$HOME/better_voice_hello.wav"

python3 - "$OUT_WAV" <<'PY'
import math, random, struct, sys, wave

SR = 48000
out_path = sys.argv[1]
rng = random.Random(101)

# Formants (F1, F2, F3 Hz) + consonant/glide cues
PHONEMES = {
    "H":    (650.0, 1700.0, 2600.0, "asp"),
    "EH":   (540.0, 1820.0, 2500.0, "voiced"),
    "L":    (360.0, 1150.0, 2650.0, "voiced"),
    "OH":   (480.0,  860.0, 2420.0, "voiced"),
    "AH":   (720.0, 1120.0, 2450.0, "voiced"),
    "Y":    (280.0, 2100.0, 2750.0, "voiced"),
    "OO":   (310.0,  840.0, 2250.0, "voiced"),
    "REST": (0.0,    0.0,    0.0,    "silent"),
}

# (phoneme, f_start, f_end, dur_sec, bass_hz, kick, snare, hat)
sequence = [
    # "Hel-lo"
    ("H",    0.0,    0.0,    0.055, 65.41, False, False, False),
    ("EH",   130.81, 146.83, 0.165, 65.41, True,  False, True),
    ("L",    146.83, 155.56, 0.065, 0.0,   False, False, False),
    ("OH",   164.81, 155.56, 0.290, 0.0,   False, False, True),
    ("REST", 0.0,    0.0,    0.120, 0.0,   False, True,  False),
    # "how are you?"
    ("H",    0.0,    0.0,    0.050, 73.42, False, False, False),
    ("AH",   146.83, 174.61, 0.195, 73.42, True,  False, True),
    ("AH",   155.56, 146.83, 0.145, 0.0,   False, False, True),
    ("Y",    155.56, 164.81, 0.060, 0.0,   False, False, False),
    ("OO",   164.81, 196.00, 0.440, 65.41, True,  True,  True),
    ("REST", 0.0,    0.0,    0.200, 0.0,   False, False, True),
] * 2

# Accumulate float samples first so we can apply a short stereo echo tail
mono_mix = []
glottal_phase = 0.0
bass_phase = 0.0
prev_sample = 0.0

for ph, f0, f1_hz, dur, bass_f, kick, snare, hat in sequence:
    n = int(SR * dur)
    fade = max(1, int(SR * 0.010))
    form1, form2, form3, mode = PHONEMES[ph]

    for i in range(n):
        t = i / SR
        prog = i / max(1, n - 1)
        env = min(1.0, i / fade, (n - i) / fade)
        sig = 0.0

        if mode == "asp":
            # Breathy 'H' aspirate noise
            n_white = rng.random() * 2.0 - 1.0
            sig += 0.45 * (n_white - prev_sample) * env
            prev_sample = n_white

        elif mode == "voiced" and f0 > 0.0:
            vib = 1.0 + 0.0045 * math.sin(2.0 * math.pi * 5.0 * t) * min(1.0, t * 5.0)
            curr_f = (f0 + (f1_hz - f0) * prog) * vib
            glottal_phase = (glottal_phase + curr_f / SR) % 1.0

            # Smooth LF-inspired glottal pulse (rounded closing slope reduces harsh buzz)
            gp = glottal_phase
            if gp < 0.65:
                glottal = 0.5 - 0.5 * math.cos(math.pi * gp / 0.65)
            else:
                glottal = math.cos(math.pi * (gp - 0.65) / (2.0 * 0.35))
            glottal = (glottal - 0.35) * 1.6

            # Formant-weighted overtones using continuous glottal_phase
            v_out = 0.0
            max_h = min(22, int((SR * 0.45) / max(1.0, curr_f)))
            for h in range(1, max_h + 1):
                hf = curr_f * h
                w1 = math.exp(-((hf - form1) / 105.0) ** 2) * 1.25
                w2 = math.exp(-((hf - form2) / 155.0) ** 2) * 0.90
                w3 = math.exp(-((hf - form3) / 220.0) ** 2) * 0.40
                tilt = 1.0 / (h ** 0.75)
                v_out += tilt * (0.14 + w1 + w2 + w3) * math.sin(2.0 * math.pi * h * glottal_phase)

            # Blend glottal wave + formant peaks for clearer syllable contour
            sig += (0.35 * glottal + 0.55 * v_out) * env

        # Phase-continuous bass anchor
        if bass_f > 0.0:
            bass_phase = (bass_phase + bass_f / SR) % 1.0
            bp = 2.0 * math.pi * bass_phase
            sig += (1.0 * math.sin(bp) + 0.45 * math.sin(2.0 * bp)) * 0.60 * env

        # Kick
        if kick and t < 0.075:
            k_env = math.exp(-t * 36.0)
            k_freq = 140.0 * math.exp(-t * 32.0) + 48.0
            sig += 1.05 * math.sin(2.0 * math.pi * k_freq * t) * k_env

        # Snare
        if snare and t < 0.095:
            s_env = math.exp(-t * 28.0)
            body = 0.55 * math.sin(2.0 * math.pi * 180.0 * math.exp(-t * 16.0) * t)
            noise = 0.75 * (rng.random() * 2.0 - 1.0)
            sig += (body + noise) * s_env * 0.95

        # Hi-hat
        if hat and t < 0.025:
            h_env = math.exp(-t * 105.0)
            sig += 0.18 * (rng.random() * 2.0 - 1.0) * h_env

        mono_mix.append(sig)

# Add a short 110ms slapback/room echo so the phrase blends into the beat
delay_samples = int(SR * 0.11)
decay = 0.28
samples = bytearray()

for idx, dry in enumerate(mono_mix):
    echo = mono_mix[idx - delay_samples] * decay if idx >= delay_samples else 0.0
    left_in = dry + echo
    right_in = dry + (echo * 0.75)
    l_val = int(max(-32767, min(32767, math.tanh(left_in * 1.35) * 32767)))
    r_val = int(max(-32767, min(32767, math.tanh(right_in * 1.35) * 32767)))
    samples.extend(struct.pack("<hh", l_val, r_val))

with wave.open(out_path, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(samples)
PY

if command -v paplay >/dev/null 2>&1; then
  paplay --volume=65536 "$OUT_WAV"
elif command -v aplay >/dev/null 2>&1; then
  aplay -q "$OUT_WAV"
fi
