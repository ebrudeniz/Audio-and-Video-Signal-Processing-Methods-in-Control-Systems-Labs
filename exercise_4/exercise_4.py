import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

print("--- 1. SIGNAL GENERATION ---")

# fs = Sampling frequency. 500 Hz is enough for 15 Hz and 40 Hz signals.
fs = 500 
t = np.arange(0, 5.0, 1/fs) # Time vector from 0 to 5 seconds

# u1(t) and u2(t) are harmonic signals, u3(t) is Gaussian noise
u1 = np.sin(2 * np.pi * 15 * t)  # 15 Hz harmonic signal
u2 = np.sin(2 * np.pi * 40 * t)  # 40 Hz harmonic signal
u3 = np.random.randn(len(t))     # Gaussian noise

# Composite signals
w1_clean = u1 + u2               # Without noise
w1_noisy = u1 + u2 + (0.5 * u3)  # With noise (scaled noise a bit to see sines)

# Normalizing the maximum amplitude to 1
w1_clean = w1_clean / np.max(np.abs(w1_clean))
w1_noisy = w1_noisy / np.max(np.abs(w1_noisy))

# Plotting the time waveform
plt.figure(figsize=(10, 4))
plt.plot(t, w1_noisy, color='blue')
plt.title('w1(t) Time Waveform (with Gaussian Noise)')
plt.xlabel('Time [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)
plt.show()


print("--- 2. FREQUENCY POWER SPECTRA ---")

# a) Two-sided frequency power spectrum for w1(t)
n_w1 = len(w1_noisy)
y_w1 = np.fft.fft(w1_noisy)
# Shift the zero-frequency component to the center of the spectrum
y_w1_shifted = np.fft.fftshift(y_w1)
freqs_w1 = np.fft.fftshift(np.fft.fftfreq(n_w1, 1/fs))
power_w1 = np.abs(y_w1_shifted)**2 / n_w1

plt.figure(figsize=(10, 4))
plt.plot(freqs_w1, power_w1, color='red')
plt.title('Two-Sided Power Spectrum of w1(t)')
plt.xlabel('Frequency [Hz]')
plt.ylabel('Power')
plt.grid(True)
plt.show()

# b) One-sided power spectrum for "handel.wav"
Fs_h, y_h = wavfile.read('handel.wav')
if y_h.ndim > 1:
    y_h = y_h[:, 0] # Convert to mono if stereo

n_h = len(y_h)
y_fft_h = np.fft.fft(y_h)

# We only take the first half of the FFT for one-sided spectrum
half_n = n_h // 2
power_h = np.abs(y_fft_h[:half_n])**2 / n_h
freqs_h = np.fft.fftfreq(n_h, 1/Fs_h)[:half_n]

plt.figure(figsize=(10, 4))
plt.plot(freqs_h, power_h, color='green')
plt.title('One-Sided Power Spectrum of "handel.wav"')
plt.xlabel('Frequency [Hz]')
plt.ylabel('Power')
plt.grid(True)
plt.show()


print("--- 3. SPECTROGRAMS ---")

# a) Spectrogram with Gaussian noise
plt.figure(figsize=(10, 4))
plt.specgram(w1_noisy, Fs=fs, NFFT=256, noverlap=128, cmap='viridis')
plt.title('Spectrogram of w1(t) WITH Gaussian Noise')
plt.xlabel('Time [s]')
plt.ylabel('Frequency [Hz]')
plt.colorbar(label='Intensity (dB)')
plt.show()

# b) Spectrogram without Gaussian noise
plt.figure(figsize=(10, 4))
plt.specgram(w1_clean, Fs=fs, NFFT=256, noverlap=128, cmap='viridis')
plt.title('Spectrogram of w1(t) WITHOUT Gaussian Noise')
plt.xlabel('Time [s]')
plt.ylabel('Frequency [Hz]')
plt.colorbar(label='Intensity (dB)')
plt.show()

# c) Spectrogram of "handel.wav"
plt.figure(figsize=(10, 4))
plt.specgram(y_h, Fs=Fs_h, NFFT=512, noverlap=256, cmap='inferno')
plt.title('Spectrogram of "handel.wav"')
plt.xlabel('Time [s]')
plt.ylabel('Frequency [Hz]')
plt.colorbar(label='Intensity (dB)')
plt.show()

print("Lab 4 tasks completed successfully!")