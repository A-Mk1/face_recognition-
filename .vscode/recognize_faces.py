import cv2
import face_recognition
import pickle
import time
from datetime import datetime


def baise():

 
 ENCODINGS_FILE = "encodings.pickle"
 LOG_FILE = "absence_log.txt"
 ABSENCE_TIME = 60
 RECOGNITION_INTERVAL = 20  
 cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
 face_cascade = cv2.CascadeClassifier(cascade_path)


 print("📦 تحميل بيانات الوجوه...")
 with open(ENCODINGS_FILE, "rb") as f:
     data = pickle.load(f)

 known_encodings = data["encodings"]
 known_names = data["names"]
 EXPECTED_PEOPLE = set(known_names)

 last_seen = {name: time.time() for name in EXPECTED_PEOPLE}
 logged_absence = set()



 def log_absence(name):
    time_now = datetime.now().strftime("%H:%M:%S")
    message = f"{name} لم يتم العثور عليه الساعة {time_now}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message)
    print("📝", message.strip())



 cap = cv2.VideoCapture(0)
 if not cap.isOpened():
    print("❌ لا يمكن فتح الكاميرا")
    exit()

 tracker = None
 tracking = False
 tracked_name = "Unknown"
 frame_count = 0

 print("🎥 النظام يعمل...")

 while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1


    if tracking:
        success, box = tracker.update(frame)

        if success:
            x, y, w, h = [int(v) for v in box]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, tracked_name, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

            last_seen[tracked_name] = time.time()
        else:
            tracking = False  


    if frame_count % RECOGNITION_INTERVAL == 0 or not tracking:

     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

     faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(60, 60)
     )

     for (x, y, w, h) in faces:

        face_roi = frame[y:y+h, x:x+w]
        rgb_face = cv2.cvtColor(face_roi, cv2.COLOR_BGR2RGB)

        encodings = face_recognition.face_encodings(rgb_face)

        name = "Unknown"

        if len(encodings) > 0:
            encoding = encodings[0]
            distances = face_recognition.face_distance(known_encodings, encoding)
            best_match_index = distances.argmin()

            if distances[best_match_index] < 0.5:
                name = known_names[best_match_index]
                last_seen[name] = time.time()


        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        cv2.putText(frame, name, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)


        if name != "Unknown":
            tracker = cv2.TrackerCSRT_create()
            tracker.init(frame, (x, y, w, h))
            tracking = True
            tracked_name = name
            break



    current_time = time.time()
    for person in EXPECTED_PEOPLE:
        if current_time - last_seen[person] > ABSENCE_TIME:
            if person not in logged_absence:
                log_absence(person)
                logged_absence.add(person)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


 cap.release()
 cv2.destroyAllWindows()
 print("🛑 تم إيقاف النظام")
