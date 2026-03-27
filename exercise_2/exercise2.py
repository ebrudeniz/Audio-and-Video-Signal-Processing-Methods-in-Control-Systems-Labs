import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd
import time # to add delays between playbacks for better clarity

""" Plot the time course of the recording "handel" and describe the axes [-], [ms] """ 

# loading the soundfile into memory
Fs, y = wavfile.read('handel.wav')

# if the audio file is stereo(2 channels) ,we convert it to mono by taking just one channel for easier plotting 
if y.ndim > 1:
    y = y[:, 0]

# creating the time vector in milliseconds for plotting
t_ms = np.arange(len(y)) * (1000.0 / Fs)

# time domain plot
plt.figure(figsize=(10, 4))
plt.plot(t_ms, y)

plt.title('Rendering of the handel recording')
plt.xlabel('t [ms]')
plt.ylabel('y [-]')
plt.grid(True)
plt.show()


""" Plot the first 200ms of the recording from the time course, 
store this time period in a variable and play it back using the sound() method  """

# N = Fs * t  # 200 ms = 0.2 s
# # calculating the number of samples that correspond to 200 ms 
num_samples = int(Fs * 0.2) 

n = np.arange(num_samples)

# slicing part 
y2 = y[:num_samples]

# plotting the first 200 ms of the recording
plt.figure(figsize=(10, 4))
plt.plot(n, y2)
plt.xlabel('n [-]')
plt.ylabel('y_2 [-]')
plt.title('Plotting first 200 ms samples')
plt.grid(True)
plt.show()

# playing the first 200 ms of the recording
print("İlk 200ms'lik kesit oynatılıyor...")
sd.play(y2, Fs)
sd.wait()  # to wait until the sound finishes playing before moving on to the next part of the code

"""From your own recording (the recording from the previous exercise - create a new sound recording if necessary),
select the first, second and third 2000 samples and store them in variables.
Then play them back individually."""

# Fs_my = sample rate 
# y_my = audio data 
Fs_my, y_my = wavfile.read('sample-3s.wav')

# if it is stereo, we take just one channel for easier processing
if y_my.ndim > 1:
    y_my = y_my[:, 0]

# slicing the first 6000 samples into three parts of 2000 samples each
part1 = y_my[0:2000]     
part2 = y_my[2000:4000]   
part3 = y_my[4000:6000]   

# playing each part individually with a short pause in between for clarity
print("1. part playing (first 2000 samples)...")
sd.play(part1, Fs_my)
sd.wait() # Sesin bitmesini bekler
time.sleep(0.5) # Parçalar arasına yarım saniye sessizlik koyuyoruz ki net anlaşılsın

print("2. part playing (second 2000 samples)...")
sd.play(part2, Fs_my)
sd.wait()
time.sleep(0.5)

print("3. part playing (third 2000 samples)...")
sd.play(part3, Fs_my)
sd.wait()

print("Playback completed!")

"""Generate three arbitrary harmonic signals u1(t), u2(t), u3(t) such that: 
The frequencies u1(t) and u2(t) are between 20 and 60 Hz. 
The frequency u3(t) is from the interval 300-1k Hz 

Plot the time waveform of each of these signals over 2s,
choose a suitable sampling frequency fs and play back """

# fs >= 2 * fmax
# we choose fs = 8000 Hz to satisfy the Nyquist criterion for the highest frequency (1000 Hz) and to have a good resolution for the lower frequencies as well.
fs = 8000 
# creating the time vector for 2 seconds duration with the chosen sampling frequency
t = np.arange(0, 2.0, 1/fs) 

# 2. Yönergeye uygun frekansları (f1, f2, f3) belirleme
f1 = 30  
f2 = 55  
f3 = 880 

u1 = np.cos(2 * np.pi * f1 * t)
u2 = np.cos(2 * np.pi * f2 * t)
u3 = np.cos(2 * np.pi * f3 * t)

# plotting the three signals in separate subplots
plt.figure(figsize=(10, 8))

# u1(t) 
plt.subplot(3, 1, 1)
plt.plot(t, u1, color='blue')
plt.title('u1(t) - 40 Hz')
plt.xlabel('t [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)

# u2(t)
plt.subplot(3, 1, 2)
plt.plot(t, u2, color='green')
plt.title('u2(t) - 50 Hz')
plt.xlabel('t [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)

# u3(t) 
plt.subplot(3, 1, 3)
plt.plot(t, u3, color='red')
plt.title('u3(t) - 600 Hz')
plt.xlabel('t [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)

plt.tight_layout() # to prevent overlap of subplots
plt.show()

# 5. playing each signal individually with a short pause in between for clarity
print("u1(t) is playing (30 Hz)...")
sd.play(u1, fs)
sd.wait()
time.sleep(0.5)
print("u2(t) is playing (55 Hz)...")
sd.play(u2, fs)
sd.wait()
time.sleep(0.5)
sd.stop()

print("u3(t) is playing (880 Hz)...")
sd.play(u3, fs)
sd.wait()
sd.stop()

print("Step completed!")


"""For points 6 to 8: Normalize the resulting signals so that the amplitude is in the interval 〈-1.1〉.
6. Generate the composite signal by summing w1(t)=u1(t)+u2(t)+u3(t) and plot the time waveform 
7. Generate the composite signal using the product w2(t)= u1(t)*u3(t) and plot the time waveform 
8. Generate the composite signal using the product w2(t)= u2(t)*u3(t) and plot the time waveform"""

# 6. w1(t) = u1(t) + u2(t) + u3(t)  (Superposition of the three signals)(overlapping)
w1 = u1 + u2 + u3
# normalization to ensure the amplitude is in the interval [-1, 1]
w1_norm = w1 / np.max(np.abs(w1))

# 7. w2(t) = u1(t) * u3(t) signal is created by multiplying u1(t) and u3(t)
w2 = u1 * u3
# normalization
w2_norm = w2 / np.max(np.abs(w2))

# 8. w3(t) = u2(t) * u3(t) signal is created by multiplying u2(t) and u3(t)
w3 = u2 * u3
# normalization
w3_norm = w3 / np.max(np.abs(w3))

# Plotting Operations (Plotting the three composite signals one below the other)
plt.figure(figsize=(10, 8))

# w1(t) 
plt.subplot(3, 1, 1)
plt.plot(t, w1_norm, color='purple')
plt.title('w1(t) = u1(t) + u2(t) + u3(t) (Normalized)')
plt.xlabel('t [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)

# w2(t) 
plt.subplot(3, 1, 2)
plt.plot(t, w2_norm, color='orange')
plt.title('w2(t) = u1(t) * u3(t) (Normalized)')
plt.xlabel('t [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)

# w3(t) 
plt.subplot(3, 1, 3)
plt.plot(t, w3_norm, color='brown')
plt.title('w3(t) = u2(t) * u3(t) (Normalized)')
plt.xlabel('t [s]')
plt.ylabel('Amplitude [-]')
plt.grid(True)

plt.tight_layout()
plt.show()

print("All steps completed successfully!")