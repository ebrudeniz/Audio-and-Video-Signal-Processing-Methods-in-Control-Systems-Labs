clc;
clear all;
close all;

rng('default')
fs = 100;                                % sample frequency (Hz)
t = 0:1/fs:10-1/fs;                      % 10 second span time vector
x = (1.3)*sin(2*pi*15*t) ...             % 15 Hz component
  + (1.7)*sin(2*pi*40*(t-2)); ...         % 40 Hz component
  + 2.5*randn(size(t));                  % Gaussian noise;

figure(1);
plot(t, x);
xlabel('Frequency')
ylabel('Power')

y = fft(x);

n = length(x);          % number of samples
f = (0:n-1)*(fs/n);     % frequency range
power = abs(y).^2/n;    % power of the DFT

figure(2);
plot(f,power)
xlabel('Frequency')
ylabel('Power')


y0 = fftshift(y);         % shift y values
f0 = (-n/2:n/2-1)*(fs/n); % 0-centered frequency range
power0 = abs(y0).^2/n;    % 0-centered power

figure(3);
plot(f0,power0)
xlabel('Frequency')
ylabel('Power')


% Zajímavé zdroje informací:
% ======================
% https://www.mathworks.com/help/matlab/math/basic-spectral-analysis.html
% https://www.mathworks.com/help/signal/ref/spectrogram.html#bultmx7-window
% https://www.mathworks.com/help/matlab/ref/fft.html
% https://www.mathworks.com/help/signal/ug/discrete-fourier-transform.html
% https://www.vutbr.cz/www_base/zav_prace_soubor_verejne.php?file_id=18804
