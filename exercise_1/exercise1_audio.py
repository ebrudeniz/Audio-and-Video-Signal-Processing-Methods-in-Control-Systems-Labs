#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Feb 26 11:54:07 2026

@author: ebru
"""

import soundfile as sf

filename = 'sample-3s.wav'
data, samplerate = sf.read(filename)

print(f"Number of samples: {len(data)}")
print(f"Sample rate: {samplerate} Hz")
print(f"Duration: {len(data) / samplerate} seconds")
