import cv2
import math

points = []

# pixel to cm ratio
reference_width_cm = 10
reference_width_px = 137
ratio = reference_width_cm / reference_width_px

def draw_circle(event, x, y, flags, param):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        if len(points) == 2:
            points = []
        points.append((x, y))

cv2.namedWindow("Webcam")
cv2.setMouseCallback("Webcam", draw_circle)

cap = cv2.VideoCapture(0)

while True:
    _, frame = cap.read()

    for point in points:
        cv2.circle(frame, point, 5, (25, 15, 255), -1)

    # measure distance between two points
    if len(points) == 2:
        point1 = points[0]
        point2 = points[1]
        distance_px = math.hypot(point2[0] - point1[0], point2[1] - point1[1])

        # distance to cm
        distance_cm = distance_px * ratio

        cv2.putText(frame, fr"{int(distance_cm)} cm", (point1[0], point1[1] - 10), cv2.FONT_HERSHEY_PLAIN, 2.5, (25, 15, 235), 2)

    cv2.imshow("Webcam", frame)
    key = cv2.waitKey(1)

    if key == 27:  # ESC key to break
        break

cap.release()
cv2.destroyAllWindows()