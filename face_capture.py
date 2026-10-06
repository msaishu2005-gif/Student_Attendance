import cv2
import os


def capture_faces(register_no):

    folder = f"dataset/{register_no}"

    os.makedirs(folder, exist_ok=True)

    camera = cv2.VideoCapture(0)

    count = 0

    print("Camera started...")
    print("Press Q to stop")

    while True:

        ret, frame = camera.read()

        if not ret:
            break

        cv2.imshow("Face Capture", frame)

        key = cv2.waitKey(1)

        # S press ചെയ്യുമ്പോൾ photo save ചെയ്യും
        if key == ord("s"):

            count += 1

            filename = f"{folder}/{count}.jpg"

            cv2.imwrite(filename, frame)

            print("Saved:", filename)

            if count == 5:
                break

        elif key == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

    print("Face capture completed!")