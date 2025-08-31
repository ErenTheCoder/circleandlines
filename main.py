import cv2
import numpy as np
import random

image = cv2.imread('pika.png')

img = np.zeros((500, 500, 3,), dtype = "uint8")
 
start_point = (0,0) 
end_point = (250,250)
color = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
color1 = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
thickness = 9


cv2.line(img,start_point, end_point, color, thickness)
cv2.line(image,start_point, end_point, color, thickness)

cv2.rectangle(img,( 100,100), (400,300), color, 2)
cv2.rectangle(img,( 100,100), (400,300), color1, 2)





cv2.imshow("shapes", img)
cv2.imshow("Shapes", img )
cv2.waitKey(0)
cv2.destroyAllWindows()