import math, wave, struct, os

SR = 44100
DUR = 12.0
N = int(SR * DUR)

def env_ad(t, t0, a, d):
    if t < t0: return 0.0
    dt = t - t0
    if dt < a: return dt / max(a, 1e-6)
    return math.exp(-(dt - a) / max(d, 1e-6))

def smooth(a, b, x):
    k = max(0.0, min(1.0, (x - a) / max(b - a, 1e-6)))
    return k * k * (3.0 - 2.0 * k)

buf = [0.0] * N

# 1. Warm editorial ambient pad (Dmaj9: D3, A3, E4, F#4, C#5) with slow breathing swell
freqs = [146.83, 220.00, 329.63, 369.99, 554.37]
amps  = [0.16,   0.11,   0.07,   0.055,  0.03]

for i in range(N):
    t = i / SR
    fade_in = smooth(0.0, 1.2, t)
    fade_out = 1.0 - smooth(10.8, 12.0, t)
    breath = 0.78 + 0.22 * math.sin(2 * math.pi * 0.22 * t)
    pad = 0.0
    for f, a in zip(freqs, amps):
        pad += a * math.sin(2 * math.pi * f * t + 0.3 * math.sin(2 * math.pi * 0.15 * t))
    s = pad * fade_in * fade_out * breath

    # 2. Subtle sub-bass heartbeat on main scene cuts (2.2s, 4.4s, 6.8s, 9.6s)
    for tc, strength in [(0.05, 0.22), (2.2, 0.26), (4.4, 0.24), (6.8, 0.24), (9.6, 0.34)]:
        if t >= tc and t < tc + 0.9:
            dt = t - tc
            f_sub = 95.0 * math.exp(-dt * 4.5) + 46.0
            s += strength * math.sin(2 * math.pi * f_sub * dt) * env_ad(t, tc, 0.015, 0.22)

    # 3. Delicate glass unscrew shimmer at 4.5s
    if 4.5 <= t < 5.5:
        dt = t - 4.5
        s += 0.11 * math.sin(2 * math.pi * 1760.0 * dt) * env_ad(t, 4.5, 0.01, 0.18)
        s += 0.07 * math.sin(2 * math.pi * 2637.0 * dt) * env_ad(t, 4.56, 0.01, 0.15)

    # 4. Golden serum droplet plink at 5.85s (rising pitch sine bubble)
    if 5.85 <= t < 6.35:
        dt = t - 5.85
        f_drop = 520.0 + 980.0 * (1.0 - math.exp(-dt * 18.0))
        s += 0.22 * math.sin(2 * math.pi * f_drop * dt) * env_ad(t, 5.85, 0.008, 0.09)

    # 5. Rhythmic cinema flash cuts at 9.0s, 9.2s, 9.4s
    for tf, f_hit in [(9.0, 220.0), (9.2, 277.18), (9.4, 329.63)]:
        if tf <= t < tf + 0.22:
            dt = t - tf
            s += 0.18 * math.sin(2 * math.pi * f_hit * dt) * env_ad(t, tf, 0.006, 0.07)

    # 6. Warm luxury chime at finale (9.62s)
    if 9.62 <= t < 11.9:
        dt = t - 9.62
        s += 0.12 * math.sin(2 * math.pi * 587.33 * dt) * env_ad(t, 9.62, 0.02, 0.85)
        s += 0.08 * math.sin(2 * math.pi * 880.00 * dt) * env_ad(t, 9.66, 0.02, 0.75)

    buf[i] = max(-0.92, min(0.92, s))

out_dir = r"c:\Users\Rhuan\portifolio\videos\cinema-aura-serum\assets"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "aura_soundtrack.wav")
with wave.open(out_path, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    frames = bytearray()
    for v in buf:
        iv = int(v * 32767)
        frames += struct.pack("<hh", iv, iv)
    wf.writeframes(frames)
print("Generated:", out_path, os.path.getsize(out_path), "bytes")
