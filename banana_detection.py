import cv2
from ultralytics import YOLO

# Part A: sample coordinates
coordinates = (124, 85, 408, 320)
x1, y1, x2, y2 = coordinates
print("Width:", x2 - x1)     # 284
print("Height:", y2 - y1)    # 235

# Part B: live camera
model = YOLO("yolo11n.pt")   # downloads on the first run
camera = cv2.VideoCapture(0) # 0 = your first camera

while True:
    success, frame = camera.read()   # take one picture
    if not success:
        print("Camera is not available")
        break

    result = model(frame, classes=[0], verbose=False)[0]  # 46 = banana

    if len(result.boxes) == 0:
        print("No banana detected")

    for box in result.boxes.xyxy:
        coordinates = tuple(box.int().tolist())
        x1, y1, x2, y2 = coordinates
        print("Banana at", coordinates, "width:", x2 - x1, "height:", y2 - y1)
        

    cv2.imshow("Banana detection", result.plot())   # show the box
    if cv2.waitKey(1) & 0xFF == ord("q"):           # press q to stop
        break

camera.release()
cv2.destroyAllWindows()

# NEW: save and show the captured picture
if captured is None:
    print("No banana picture was captured")
else:
    cv2.imwrite("banana_result.jpg", captured)
    cv2.imshow("Captured banana", captured)
    cv2.waitKey(0)
    cv2.destroyAllWindows()