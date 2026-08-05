import cv2

img=cv2.imread("Grey_Tshirt.jpg")
img

array([[[255, 255, 255],
        [255, 255, 255],
        [255, 255, 255],
        ...,
        [255, 255, 255],
        [255, 255, 255],
        [255, 255, 255]],

       [[255, 255, 255],
        [255, 255, 255],
        [255, 255, 255],
        ...,
        [255, 255, 255],
        [255, 255, 255],
        [255, 255, 255]],

       [[255, 255, 255],
        [255, 255, 255],
        [255, 255, 255],
        ...,
        [255, 255, 255],
        [255, 255, 255],
        [255, 255, 255]],

       ...,
...
        [255, 255, 255],
        ...,
        [255, 255, 255],
        [255, 255, 255],
        [255, 255, 255]], shape=(350, 350, 3), dtype=uint8)

cv2.imshow("IMAGE",img)
cv2.waitKey(12000)
cv2.destroyAllWindows()

import matplotlib.pyplot as plt
plt.imshow(img)

conv_img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
plt.imshow(conv_img)

import cv2
import matplotlib.pyplot as plt

# Main image
conv_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Read logo
logo = cv2.imread("logo.jpg")
logo = cv2.cvtColor(logo, cv2.COLOR_BGR2RGB)

# Resize logo
w = int(input("enter the width:"))
h = int(input("enter the height:"))
logo = cv2.resize(logo, (w, h))

# User inputs logo position
x = int(input("Enter X position: "))
y = int(input("Enter Y position: "))

# Check if logo fits inside the image
if x >= 0 and y >= 0 and x + w <= conv_img.shape[1] and y + h <= conv_img.shape[0]:
    conv_img[y:y+h, x:x+w] = logo
else:
    print("Invalid position! Logo exceeds image boundary.")

# Display image
plt.imshow(conv_img)
plt.axis("off")
plt.show()