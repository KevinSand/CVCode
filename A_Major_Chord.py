import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt

# parameters
fs = 44100      # sample rate
duration = 2.0  # seconds
t = np.linspace(0, duration, int(fs * duration), False)

# Frequencies
root = 440.0    # A4
major_third = 554.37    # C#5
perfect_fifth = 659.25  # E5

# Waves
wave1 = np.sin(2 * np.pi * root * t)
wave2 = np.sin(2 * np.pi * major_third * t)
wave3 = np.sin(2 * np.pi * perfect_fifth * t)

# Superposition
# Divide by 3 to prevent "clipping" (distortion)
chord = (wave1 + wave2 + wave3) / 3

# Fade out to not click at the end
envelope = np.exp(-t)
final_audio = chord * envelope

print("Playing A Major Chord...")
sd.play(final_audio, fs)
sd.wait()

# Plot 
plt.plot(t[:1000], final_audio[:1000])

plt.title("A Major Chord")
plt.xlabel("Time(seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()