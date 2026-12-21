
import cv2

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found!")
    exit()

# Previous detected face
previous_face = None

# Frames to keep face visible
missed_frames = 0
MAX_MISSED_FRAMES = 8

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.05,
        minNeighbors=5,
        minSize=(20,20)
    )

    if len(faces) > 0:

        # Select largest detected face
        face = max(faces, key=lambda f: f[2] * f[3])

        if previous_face is not None:
            # Smooth position
            alpha = 0.7

            face = tuple(
                int(alpha * new + (1 - alpha) * old)
                for new, old in zip(face, previous_face)
            )

        previous_face = face
        missed_frames = 0

    else:
        missed_frames += 1

        if missed_frames <= MAX_MISSED_FRAMES:
            face = previous_face
        else:
            face = None
            previous_face = None

    # Draw rectangle
    if face is not None:

        x, y, w, h = face

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            3
        )

        cv2.putText(
            frame,
            "Face Detected",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    cv2.putText(
        frame,
        f"Missed Frames: {missed_frames}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2
    )

    cv2.imshow("Stable Face Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
