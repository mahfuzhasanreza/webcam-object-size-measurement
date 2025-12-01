import cv2

points = []

def draw_circle(event, x, y, flags, param):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))

cv2.namedWindow("Webcam")
cv2.setMouseCallback("Webcam", draw_circle)

cap = cv2.VideoCapture(0)

while True:
    _, frame = cap.read()

    for point in points:
        cv2.circle(frame, point, 5, (25, 15, 255), -1)

    cv2.imshow("Webcam", frame)
    key = cv2.waitKey(1)

    if key == 27:  # ESC key to break
        break

cap.release()
cv2.destroyAllWindows()