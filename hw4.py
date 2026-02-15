import cv2
import os

img=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/bg.jpg', cv2.IMREAD_COLOR)
cv2.imshow('Base Image', img)
cv2.waitKey(0)

cv2.rectangle(img,(90,20),(170,150),(0,0,0),3)
cv2.imshow('Base Image with rect', img)
cv2.waitKey(0)

cv2.circle(img,(130,45),17,(0,0,255),-3)
cv2.imshow('Sky Image with rect, red circle', img)
cv2.waitKey(0)

cv2.circle(img,(130,85),17,(0,255,255),-3)
cv2.imshow('Sky Image with rect, red circle, yellow circle', img)
cv2.waitKey(0)

cv2.circle(img,(130,125),17,(0,255,0),-3)
cv2.imshow('Sky Image with rect, red circle, yellow circle, green circle', img)
cv2.waitKey(0)