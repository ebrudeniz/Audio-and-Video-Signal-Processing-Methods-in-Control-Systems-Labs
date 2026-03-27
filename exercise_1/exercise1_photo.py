#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Feb 26 11:46:51 2026

@author: ebru
"""

from PIL import Image

img = Image.open("panda.jpeg")
img.show()

print(img.format)  
print(img.mode)
print(img.size)    


