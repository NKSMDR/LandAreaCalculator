import cv2
import numpy as np

image = cv2.imread('img.png')
original = image.copy()  # ✅ fixed here!
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
kernel = np.ones((3,3), np.uint8)
closed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
contours, _ = cv2.findContours(closed, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
print(f"Total contours found: {len(contours)}")

reference_points = []
scale = None
unit = None

max_contour = max(contours, key=cv2.contourArea)
max_area = cv2.contourArea(max_contour)

def mouse_click(event, x, y, flags, _):
    global scale, unit

    if event == cv2.EVENT_LBUTTONDOWN:

        # Still collecting reference points
        if len(reference_points) < 2:
            reference_points.append((x, y))
            print(f"Reference point {len(reference_points)} collected!")

            cv2.circle(image, (x, y), 5, (0, 0, 255), -1)
            cv2.imshow('Map', image)
            cv2.waitKey(1)

            if len(reference_points) == 2:
                x1, y1 = reference_points[0]
                x2, y2 = reference_points[1]
                pixel_distance = np.sqrt((x2-x1)**2 + (y2-y1)**2)
                print(f"Pixel distance: {pixel_distance:.2f} pixels")

                real_distance = float(input("Enter real world distance: "))
                unit = input("Enter unit (m/km/cm): ")

                scale = real_distance / pixel_distance
                print(f"Scale saved: 1 pixel = {scale:.4f} {unit}")

                image[:] = original[:]
                cv2.imshow('Map', image)
                print("Now click inside any boundary area!")

        # Reference done — select boundary
        else:
            # ✅ check scale is ready
            if scale is None:
                print("Please complete reference points first!")
                return

            if cv2.pointPolygonTest(max_contour, (x, y), False) < 0:
                print("Clicked outside border!")
                return

            selected_contour = None
            specific_area = float('inf')

            for contour in contours:
                area = cv2.contourArea(contour)
                if area >= max_area:
                    continue
                result = cv2.pointPolygonTest(contour, (x, y), False)
                if result >= 0:
                    if area < specific_area:
                        specific_area = area
                        selected_contour = contour

            # ✅ outside the loop now!
            if selected_contour is not None:
                display = original.copy()
                cv2.drawContours(display, [selected_contour], -1, (0, 255, 0), 2)
                real_area = specific_area * (scale ** 2)
                print(f"Pixel area: {specific_area:.2f} pixels²")
                print(f"Real area: {real_area:.2f} {unit}²")
                cv2.imshow('Map', display)

print("Click 2 reference points on the map!")
cv2.imshow('Map', image)
cv2.setMouseCallback('Map', mouse_click)

while True:
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cv2.destroyAllWindows()