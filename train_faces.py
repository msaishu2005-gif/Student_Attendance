import face_recognition
import os
import pickle

dataset_path = "dataset"
encodings = []
names = []

for student_id in os.listdir(dataset_path):

    student_folder = os.path.join(dataset_path, student_id)

    if not os.path.isdir(student_folder):
        continue

    for image_name in os.listdir(student_folder):

        image_path = os.path.join(student_folder, image_name)

        image = face_recognition.load_image_file(image_path)

        face_locations = face_recognition.face_locations(image)

        if len(face_locations) == 0:
            print("No face found:", image_name)
            continue

        face_encoding = face_recognition.face_encodings(
            image,
            face_locations
        )[0]

        encodings.append(face_encoding)
        names.append(student_id)

        print("Encoded:", student_id, image_name)

data = {
    "encodings": encodings,
    "names": names
}

with open("encodings/data.pkl", "wb") as file:
    pickle.dump(data, file)

print("Training completed!")