import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt

# parameters
fs = 44100      # sample rate
duration = 2.0  # seconds
t = np.linspace(0, duration, int(fs * duration), False)

# Frequencies
freq1 = 440.0    # A4
freq2 = 440.5   #


# Waves
wave1 = np.sin(2 * np.pi * freq1 * t)
wave2 = np.sin(2 * np.pi * freq2 * t)


# Superposition
# Divide by 3 to prevent "clipping" (distortion)
chord = (wave1 + wave2) / 2

# Fade out to not click at the end
#envelope = np.exp(-t)
final_audio = chord #* envelope

print("Playing Pure Envelope Chord...")
sd.play(final_audio, fs)
sd.wait()

# Plot 
plt.plot(t[:66150], final_audio[:66150])

plt.title("Pure Envelope Chord")
plt.xlabel("Time(seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()