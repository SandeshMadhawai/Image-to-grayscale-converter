#Image to grayscale  ,  threshold converter  using numpy

import numpy as np
from matplotlib.image import imread #(imread = converts the image into numpy array)
import matplotlib.pyplot as plt #(where we will use this as a plt)


#load the image

image = imread(r"C:\Users\SANDESH\OneDrive\Desktop\Python Course\Numpy\Sandesh linkedin pfp.jpeg")
print("image shape", image.shape)

#Extract RGB channels (Numpy concept of indexing and slicing)

R = image [ : , : , 0]
G = image [ : , : , 1]
B = image [ : , : , 2]

#Convert to gray Scale (Numpy concept of broadcasting and element-wise operation)

grayscale = 0.2989 * R + 0.5870 * G + 00.1140 * B
print("Grayscale Shape" , grayscale)

#Apply threshold
#syntax :- np.where(condition , value_if_true , value_if_false)

threshold_value = 128
thresholded = np.where(grayscale > threshold_value , 255 , 0)

#Dispaly Results

plt.figure(figsize=(12,4)) #Create a canvas to plot ur images

plt.subplot(1 , 3, 1) #displays 3 images in a row ( row , coloumn , first image konti asel [ 1 for original , 2 for grayscale , 3 for threshold])
plt.title("Original")
plt.imshow(image.astype(np.uint8)) #imshow will show the img and uint8 mhnje jo pn data convert houn yenar ahe to jr float madhe asa tr tyala integer madhe krun deil..
#basically converts pixel value into integers

plt.subplot(1 , 3 , 2)
plt.title("Gray Scale")
plt.imshow(grayscale , cmap="gray") #cmap means grayscale madhe img show kr

plt.subplot(1 , 3 , 3)
plt.title("Threshold")
plt.imshow(thresholded , cmap="gray")


plt.tight_layout() #yach kaam as ahe ki images madhe je distance ahe te proper maintained krun thevel , images la overlapped nahi krnar
plt.show() #Bhai sarv code kelay ata amhala amchi image show kr 
