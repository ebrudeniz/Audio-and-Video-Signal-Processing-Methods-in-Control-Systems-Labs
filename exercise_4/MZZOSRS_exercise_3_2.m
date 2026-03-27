clc;
clear all;
close all;

whaleFile = 'bluewhale.au';
[x,fs] = audioread(whaleFile);

% load handel;
% x=y;
% fs=Fs;

figure(1);
plot(x)
xlabel('Sample Number')
ylabel('Amplitude')

moan = x(2.45e4:3.10e4);
t = 10*(0:1/fs:(length(moan)-1)/fs);

figure(1);
plot(t,moan)
xlabel('Time (seconds)')
ylabel('Amplitude')
xlim([0 t(end)])

m = length(moan);       % original sample length
n = pow2(nextpow2(m));  % transform length
y = fft(moan,n);        % DFT of signal


f = (0:n-1)*(fs/n)/10;
power = abs(y).^2/n;      

figure(1);
plot(f(1:floor(n/2)),power(1:floor(n/2)))
xlabel('Frequency')
ylabel('Power')

% Zajímavé zdroje informací:
% ======================
% https://www.mathworks.com/help/matlab/math/basic-spectral-analysis.html
% https://www.mathworks.com/help/signal/ref/spectrogram.html#bultmx7-window
% https://www.mathworks.com/help/matlab/ref/fft.html
% https://www.mathworks.com/help/signal/ug/discrete-fourier-transform.html
% https://www.vutbr.cz/www_base/zav_prace_soubor_verejne.php?file_id=18804