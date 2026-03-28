#Write a script that-
# Resizes frames to 224x224
# Converts to tensor


import cv2 as cv
import numpy as np
import torch
import torchvision.transforms as transforms


img=cv.imread('face.jpg')
resize=cv.resize(img,(224,224),interpolation=cv.INTER_AREA)
img_rgb=cv.cvtColor(resize,cv.COLOR_BGR2RGB)
tr=transforms.ToTensor()
converted_tensor=tr(img_rgb)

