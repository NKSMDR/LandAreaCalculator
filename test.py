import cv2
import numpy as np

image = cv2.imread('map.png')
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, thresh = cv2.threshold(gray,127,255,cv2.THRESH_BINARY_INV+ cv2.THRESH_OTSU)

kernel = np.ones((3,3),np.uint8)
closed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

#contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)#cv2.RETR.EXTERNAL pani use garna milxa for external boundary coordinates
contours, _ = cv2.findContours(closed, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
print(f"Total contours found: {len(contours)}")


# largest_contour = max(contours, key=cv2.contourArea)
# cv2.drawContours(image, [largest_contour], -1, (0, 255, 0), 2)
#cv2.drawContours(image, contours, -1, (0, 255, 0), 2)

max_contour= max(contours, key=cv2.contourArea)
max_area = cv2.contourArea(max_contour)

#mouse click dectection
def mouse_click(event, x, y, flags, _):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Clicked at: x={x} , y={y}")

        if cv2.pointPolygonTest(max_contour,(x,y), False)<0:
            print("clicked outside Nepal Border!")
            return

        selected_contour = None
        specific_area = float('inf')

        for contour in contours:
            area = cv2.contourArea(contour)

            if area>= max_area:
                continue

            result = cv2.pointPolygonTest(contour,(x,y),False)
            if result >= 0:
                if area < specific_area:
                    specific_area = area
                    selected_contour = contour
                    print(f"found contour with area{area}")

            if selected_contour is not None:
                cv2.drawContours(image,[selected_contour],-1,(0,255,0),2)
                cv2.imshow('Map',image)
                break


cv2.imshow('Map', image)
cv2.setMouseCallback('Map',mouse_click)
cv2.waitKey(0)
cv2.destroyAllWindows()