"""
generate_bgm.py
Generates a gentle, warm, subtle ambient background music track using additive synthesis
(sine harmonics with soft envelope, gentle chords: Cmaj7 - Am7 - Fmaj7 - G) at -24dB.
"""

import numpy as np
import scipy.io.wavfile as wavfile
import os

def create_ambient_bgm(output_path, duration_sec=400, sample_rate=44100):
    t = np.linspace(0, duration_sec, int(sample_rate * duration_sec), endpoint=False)
    audio = np.zeros_like(t)
    
    # Chord progression frequencies (Hz): Cmaj7, Am7, Fmaj7, G
    # Each chord lasts 8 seconds
    chords = [
        [130.81, 164.81, 196.00, 246.94, 261.63], # C3, E3, G3, B3, C4
        [110.00, 130.81, 164.81, 196.00, 220.00], # A2, C3, E3, G3, A3
        [87.31, 130.81, 174.61, 220.00, 261.63],  # F2, C3, F3, A3, C4
        [98.00, 123.47, 146.83, 196.00, 246.94]   # G2, B2, D3, G3, B3
    ]
    chord_dur = 8.0 # seconds
    
    total_chords = int(np.ceil(duration_sec / chord_dur))
    for i in range(total_chords):
        c_idx = i % len(chords)
        chord_freqs = chords[c_idx]
        
        t_start = i * chord_dur
        t_end = min((i + 1) * chord_dur, duration_sec)
        idx_start = int(t_start * sample_rate)
        idx_end = int(t_end * sample_rate)
        
        if idx_start >= len(t):
            break
            
        chord_t = t[idx_start:idx_end] - t_start
        chord_len = len(chord_t)
        
        # Smooth attack and release envelope
        attack_len = int(2.0 * sample_rate)
        release_len = int(2.5 * sample_rate)
        env = np.ones(chord_len)
        if chord_len > attack_len:
            env[:attack_len] = np.sin(np.linspace(0, np.pi/2, attack_len)) ** 2
        if chord_len > release_len:
            env[-release_len:] = np.cos(np.linspace(0, np.pi/2, release_len)) ** 2
            
        chord_signal = np.zeros(chord_len)
        for freq in chord_freqs:
            # Fundamental + soft second harmonic
            f_sig = 0.7 * np.sin(2 * np.pi * freq * chord_t) + 0.3 * np.sin(4 * np.pi * freq * chord_t + 0.5)
            chord_signal += f_sig
            
        chord_signal /= len(chord_freqs)
        chord_signal *= env
        audio[idx_start:idx_end] += chord_signal
        
    # Normalize to a very soft ambient level: -26 dB peak
    max_val = np.max(np.abs(audio))
    if max_val > 0:
        audio = audio / max_val
    audio = audio * 0.05  # Subtle background volume
    
    audio_int16 = (audio * 32767).astype(np.int16)
    wavfile.write(output_path, sample_rate, audio_int16)
    print(f"Ambient background track created: {output_path} ({duration_sec}s)")

if __name__ == "__main__":
    out_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "audio", "bgm.wav"))
    create_ambient_bgm(out_file)
