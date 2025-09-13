import cv2
import numpy as np

img = cv2.imread("blobs.jpeg")

gray_blobs = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur_blobs = cv2.blur(gray_blobs, (3,3))

detected_circles = cv2.HoughCircles(blur_blobs, cv2.HOUGH_GRADIENT, 1, 20, param1=20, param2=30, minRadius=1, maxRadius=100)
if detected_circles is not None:
    detected_circles = np.uint16(np.around(detected_circles))
    print(detected_circles)
    for c in detected_circles[0,:]:
        x = c[0]
        y = c[1]
        r =c [2]
        cv2.circle(img, (x,y), 1, (200,2,200), 2)
        cv2.circle(img,(x,y), r, (200,2,200),5)
        cv2.imshow("Circle Detection", img)
        cv2.waitKey(0)



cv2.destroyAllWindows()