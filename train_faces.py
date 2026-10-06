import face_recognition
import os
import pickle


def train_faces():

    known_encodings = []
    known_registers = []

    dataset_folder = "dataset"

    for register_no in os.listdir(dataset_folder):

        student_folder = os.path.join(
            dataset_folder,
            register_no
        )

        if not os.path.isdir(student_folder):
            continue

        for image_name in os.listdir(student_folder):

            image_path = os.path.join(
                student_folder,
                image_name
            )

            image = face_recognition.load_image_file(
                image_path
            )

            encodings = face_recognition.face_encodings(
                image
            )

            if len(encodings) > 0:

                known_encodings.append(encodings[0])

                known_registers.append(
                    register_no
                )

    data = {
        "encodings": known_encodings,
        "registers": known_registers
    }

    os.makedirs("encodings", exist_ok=True)

    with open(
        "encodings/encodings.pkl",
        "wb"
    ) as file:

        pickle.dump(data, file)

    print("Face training completed!")