import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt

# parameters
fs = 44100      # sample rate Hz
duration = 2.0  # seconds
frequency = 440.0   # the note 'A'

# Generate time axis and sine wave
t = np.linspace(0, duration, int(fs * duration), False)
audio_signal = 0.5 * np.sin(2 * np.pi * frequency * t) # 0.5 is volume

print ("playing sound...")
sd.play(audio_signal, fs)
sd.wait()
print("done!")
print(f"The 'Time' vector has {t.shape[0]} elements.")
print(f"The 'Audio' vecotr has {audio_signal.shape[0]} elements.")

# Plots first 1000 samples to see sine wave clearly
plt.plot(t[:1000], audio_signal[:1000])

# Plot lablels
plt.title("Sine wave (A 440Hz)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)

# Displays window
plt.show()