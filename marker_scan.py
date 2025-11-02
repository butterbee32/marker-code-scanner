# Install required libraries first:
# pip install opencv-python pyzbar

import cv2
from pyzbar.pyzbar import decode

# Load the image
image_path = "your_image.png"  # Replace with your actual image filename
img = cv2.imread(image_path)

# Decode the barcode
decoded_objects = decode(img)

# Print results
for obj in decoded_objects:
    print("Type:", obj.type)
    print("Data:", obj.data.decode("utf-8"))
