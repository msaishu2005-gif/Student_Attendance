import cv2
import os

student_id = input("Enter Student ID: ").strip()

folder = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "dataset",
    student_id
)

os.makedirs(folder, exist_ok=True)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()

count = 0

while True:
    ret, frame = camera.read()

    if not ret:
        print("Error: Could not read frame.")
        break

    cv2.imshow("Face Capture", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        filename = os.path.join(folder, f"image{count}.jpg")

        cv2.imwrite(filename, frame)

        print("Image saved:", filename)

        count += 1

    elif key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print("Face capture completed.")
