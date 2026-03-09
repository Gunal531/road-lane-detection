import cv2
import os
from src.lane_detection import detect_lanes

video_path = "Dataset/solidWhiteRight.mp4"

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

cap = cv2.VideoCapture(video_path)

width = int(cap.get(3))
height = int(cap.get(4))

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output/output_video.mp4', fourcc, 20.0, (width,height))

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    lane_frame = detect_lanes(frame)

    out.write(lane_frame)

    cv2.imshow("Lane Detection", lane_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()