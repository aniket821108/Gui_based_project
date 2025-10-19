import face_recognition
import cv2
import os
import time

# Load known face
known_image = face_recognition.load_image_file("known_faces/WIN_20250717_03_32_34_Pro.jpg")
known_face_encoding = face_recognition.face_encodings(known_image)[0]

# Initialize webcam
video_capture = cv2.VideoCapture(0)

print("Please look at the camera to authenticate...")

authenticated = False
start_time = time.time()

while True:
    ret, frame = video_capture.read()
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = small_frame[:, :, ::-1]

    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces([known_face_encoding], face_encoding)
        if True in matches:
            authenticated = True
            break

    # Timeout after 10 seconds
    if authenticated or time.time() - start_time > 10:
        break

video_capture.release()
cv2.destroyAllWindows()

if authenticated:
    print("✅ Access Granted!")
else:
    print("❌ Access Denied.")
 
