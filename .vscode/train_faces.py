import face_recognition
import os
import pickle


def train():

 DATASET_DIR = "E:/mokadetection/.vscode/dataset"
 ENCODINGS_FILE = "encodings.pickle"

 known_encodings = []
 known_names = []


 print("[INFO] بدء معالجة الصور...")



 for person_name in os.listdir(DATASET_DIR):
    person_path = os.path.join(DATASET_DIR, person_name)

    if not os.path.isdir(person_path):
        continue

    for image_name in os.listdir(person_path):
        image_path = os.path.join(person_path, image_name)

        print(f"[INFO] معالجة {image_path}")
        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)

        if len(encodings) == 0:
            print(f"[WARNING] لم يتم العثور على وجه في {image_path}")
            continue

        known_encodings.append(encodings[0])
        known_names.append(person_name)

    print("[INFO] حفظ البيانات...")
    data = {
    "encodings": known_encodings,
    "names": known_names
 }

    with open(ENCODINGS_FILE, "wb") as f:
     pickle.dump(data, f)

    print("[SUCCESS] تم إنشاء ملف encodings.pickle بنجاح ✅")
