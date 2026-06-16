import numpy as np
import sounddevice as sd

# Parameters 
fs = 44200
duration = 2.00
t = np.linspace(0, duration, int(fs * duration), False)
f0 = 440.0      # Fundamental Frequency (Root)

# Fourier Synthesis (Building the Timbre)
fundamental = 1.0 * np.sin(2 * np.pi * f0 * t)
second_harm = 0.5 * np.sin(2 * np.pi * (2 * f0) * t)
third_harm = 0.3 * np.sin(2 * np.pi * (3 * f0) * t)
fourth_harm = 0.1 * np.sin(2 * np.pi * (4 * f0) * t)

# Superposition
violin_wave = (fundamental + second_harm + third_harm + fourth_harm)

# Normalization
violin_wave = violin_wave / np.max(np.abs(violin_wave))

print("Playing Fourier-Synthesized Voilin Tone...")
sd.play(violin_wave * 0.5, fs)
sd.wait()