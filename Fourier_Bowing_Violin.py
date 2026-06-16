import numpy as np
import sounddevice as sd

# Parameters 
fs = 44200
duration = 2.0
f0 = 440.0
t = np.linspace(0, duration, int(fs * duration), False)

# Define ADSR Timing in seconds
attack_time = 0.5       # Slowly "bowing" in
decay_time = 0.3
sustain_level = 0.6     # Volume holds at 60%
release_time = 0.5

# Creates the Pieces of the Envelope
num_samples = len(t)
adsr = np.zeros(num_samples)

# Calculate indices
a_end = int(attack_time * fs)
d_end = int((attack_time + decay_time) * fs)
r_start = int((duration - release_time) * fs)

# PieceWise logic (Applied Math: Lineat Interpolation)
adsr[:a_end] = np.linspace(0, 1, a_end)     # Attack
adsr[a_end:d_end] = np.linspace(1, sustain_level, d_end - a_end)    #Decay
adsr[d_end:r_start] = sustain_level     # Sustain
adsr[r_start:] = np.linspace(sustain_level, 0, num_samples - r_start)    # Release

# Violin Wave
wave = (1.0 * np.sin(2 * np.pi * f0 * t) +
        0.5 * np.sin(2 * np.pi * (2 * f0) * t) +
        0.3 * np.sin(2 * np.pi * (3 * f0) * t))

# Normaization + ADSR
final_audio = (wave / np.max(np.abs(wave))) * adsr

print("Playing Violin with ADSR Envelope...")
sd.play(final_audio * 0.5, fs)
sd.wait()