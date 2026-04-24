import cv2
import json
import time

# Load config
with open("config.json", "r") as f:
    config = json.load(f)

cap = cv2.VideoCapture(config["camera_index"], cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, config["frame_width"])
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config["frame_height"])

prev_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ================= FPS CALC =================
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0
    prev_time = curr_time

    # ================= CENTER BOX =================
    h, w, _ = frame.shape
    box_size = 200

    top_left = (w//2 - box_size//2, h//2 - box_size//2)
    bottom_right = (w//2 + box_size//2, h//2 + box_size//2)

    cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)

    # ================= CENTER POINT =================
    cv2.circle(frame, (w//2, h//2), 5, (0, 0, 255), -1)

    # ================= TEXT INFO =================
    cv2.putText(frame,
                f"FPS: {int(fps)}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),
                2)

    cv2.putText(frame,
                "OpenCV Drawing Basics",
                (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2)

    # ================= WINDOW =================
    cv2.imshow(config["window_name"], frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()