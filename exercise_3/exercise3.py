import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy import signal

# reading the audio file
# Fs: sample rate, y: audio data
Fs, y = wavfile.read('sample-3s.wav')

# if it is stereo, we take just one channel for easier processing
if y.ndim > 1:
    y = y[:, 0]

# to avoid from overflow
y = y.astype(float)

# selecting the first 2000 samples for analysis
part1 = y[0:2000]

print("--- 1. RMS, MEAN, ZERO CROSSINGS ---")

# RMS (Root Mean Square) calculation
rms_val = np.sqrt(np.mean(part1**2))
print(f"RMS Value: {rms_val:.4f}")

# Mean calculation
mean_val = np.mean(part1)
print(f"Mean Value: {mean_val:.4f}")

# Zero crossings
# np.sign(part1) turns the positive values to 1, negative values to -1, and zeros remain 0.
# np.diff() calculates the difference between consecutive elements. if signal changes from positive to negative (+1 to -1) results in -2, and if it changes from negative to positive (-1 to +1) results in +2.if it is not changing, it results in 0. 
zero_crossings = np.where(np.diff(np.sign(part1)))[0]
print(f"Total Zero Crossings detected: {len(zero_crossings)}")
print(f"First 10 Zero Crossing Indices: {zero_crossings[:10]}\n")

# Sıfır geçişlerini zaman alanında, orijinal sinyal üzerinde renkli olarak vurgulayıp çizdirme
plt.figure(figsize=(10, 4))
plt.plot(part1, label='Original Signal (part1)')
plt.plot(zero_crossings, part1[zero_crossings], 'ro', label='Zero Crossings') # Kırmızı noktalar
plt.title('Time Domain Signal with Zero Crossings Highlighted')
plt.xlabel('Samples [-]')
plt.ylabel('Amplitude [-]')
plt.legend()
plt.grid(True)
plt.show()

print("--- 2. REMOVE THE DC COMPONENT ---")

# to remove the DC component, we subtract the mean value from the original signal
y_no_dc = y - np.mean(y)

# time domain plot of the signal with DC component removed
plt.figure(figsize=(10, 4))
plt.plot(y_no_dc[0:2000], color='purple')
plt.title('Signal with DC Component Removed (first 2000 samples)')
plt.xlabel('Samples [-]')
plt.ylabel('Amplitude [-]')
plt.grid(True)
plt.show()

print("--- 3. INTERPOLATION AND DECIMATION ---")

# upsampling the signal by a factor of 2 using interpolation
# the signal becomes smoother and has more samples, but the original information content is preserved.
num_samples = len(part1)
interpolated_signal = signal.resample(part1, num_samples * 2)

# drawing the time curve of the processed interpolated signal
plt.figure(figsize=(10, 4))
plt.plot(np.linspace(0, num_samples, num_samples * 2), interpolated_signal, color='green')
plt.title('Interpolated Signal (2x Upsampling)')
plt.xlabel('Original Sample Grid [-]')
plt.ylabel('Amplitude [-]')
plt.grid(True)
plt.show()

# downsampling the signal by a factor of 2 using decimation
# the signal has fewer samples, but it retains the essential information.
decimated_signal = signal.decimate(part1, 2)

# drawing the time curve of the processed decimated signal
plt.figure(figsize=(10, 4))
plt.plot(np.linspace(0, num_samples, num_samples // 2), decimated_signal, color='orange')
plt.title('Decimated Signal (Factor of 2 Downsampling)')
plt.xlabel('Original Sample Grid [-]')
plt.ylabel('Amplitude [-]')
plt.grid(True)
plt.show()

print("Exercise 3 tüm adımlarıyla başarıyla tamamlandı!")