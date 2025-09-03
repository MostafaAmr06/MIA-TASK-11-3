import cv2
import numpy as np

# load the image
image = cv2.imread('shapes_image.jpg')
og = image.copy() #saves a copy of the original image for later use

# converts image to grayscale to make it easier to process edge detection
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edged = cv2.Canny(gray, 30, 100)

cv2.imwrite('test_gray.jpg', edged) #I saved the gray image to give an example of how it looks

# find contours
contours, _ = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# define color ranges
def get_color_name(hsv_color):
    h, s, v = hsv_color
    if s < 30 and v > 200:
        return "white"
    elif h < 10 or h > 170:
        return "red"
    elif 20 <= h < 40 and s > 90:
        return "yellow" #i had issues with yellow shapes and i had to add the s > 90 condition to make it work
    elif h < 80:
        return "green"
    elif h < 130:
        return "blue"
    return "unknown"

#detect the shapes and colors
for contour in contours:
    peri = cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, 3, True)
    x, y, w, h = cv2.boundingRect(contour)
    aspect = float(w) / h
    if len(approx) == 3:
        shape = "Triangle"
    elif len(approx) == 4 and 0.95 <= aspect <= 1.05: #very close to 1 means its a square
        shape = "Square"
    elif len(approx) == 4:
        shape = "Rectangle"
    else:
        shape = "Circle"
    
    # get color
    mask = np.zeros(image.shape[:2], np.uint8)
    cv2.drawContours(mask, [contour], -1, 255, -1)
    mean_color = cv2.mean(image, mask=mask)[:3]
    hsv_color = cv2.cvtColor(np.uint8([[mean_color]]), cv2.COLOR_BGR2HSV)[0][0]
    color = get_color_name(hsv_color)
    
    # write the shape and color on the image
    cv2.putText(og, f"{shape} {color}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
    cv2.rectangle(og, (x, y), (x+w, y+h), (0, 0, 0), 2)

#save, display and exit
cv2.imwrite('result_image.jpg', og)
cv2.imshow('result_image.jpg', og)
cv2.waitKey(0)
cv2.destroyAllWindows()