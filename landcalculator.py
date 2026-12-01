import cv2

# photo = cv2.imread('map.png')
# cv2.imshow('My Windows', photo)

image = cv2.imread('map.png')
Gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(Gray, 10 , 50)
contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#contours, hierarchy = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
print(f"Total contours found: {len(contours)}")


# largest contour ie outer boundary
#largest_contour = max(contours, key= cv2.contourArea)

cv2.drawContours(image, contours, -1, (0, 255, 0), 2)
# cv2.drawContours(image, [largest_contour], -1, (0, 255, 0), 2)

cv2.imshow('contours',image)
# cv2.imshow('Edges',edges)
# cv2.imshow('nepal',Gray)
cv2.waitKey(0)
cv2.destroyAllWindows() 