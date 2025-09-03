# Shape Detection Project

## Info and approach 
Hello MIA! I'm Mostafa and this is my solution for the task. It uses classical CV techniques to detect geometric shapes and their colors in an image. This avoids deep learning methods, and it relies instead on classic method like edge detection, contour analysis, and geometric properties.

## What I used
- **Canny Edge Detection**: Identify stuff in the grayscale image.
- **Contour Analysis**: Extracted contours using OpenCV's `findContours` to isolate individual shapes.
- **Shape Classification**: Approximated contours with `approxPolyDP` and used the number of vertices and aspect ratio to classify shapes.
- **Color Identification**: Converted RGB to HSV color space, applied specific hue, saturation, and value thresholds to determine the color.

## Image Example while working in the process
![Grayscale image](test_gray.jpg)

## Challenges and Insights
- **Challenges**: When trying the code for the first time, it never detected yellow shapes at all, turns out i needed to modify the S value in HSV when analyzing the image because it did not recognize the shape at all
- **Insights**: You need to adjust values sometimes to get a perfect result

## Here's the final result image after all!
![Detected Shapes](result_image.jpg)