import cv2
import time
import supervision as sv
from rfdetr import RFDETRSmall
from config import CHECKPOINT, RTSP_URL

# Load trained model
model = RFDETRSmall(
  pretrain_weights=CHECKPOINT,
  num_classes=1
)

cap = cv2.VideoCapture(RTSP_URL,cv2.CAP_FFMPEG)

cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

if not cap.isOpened():
  raise FileNotFoundError("Cannot connect to RTSP...")

box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

frame_count = 0
start_time = time.time()

try: 

  while True:
    
    ret, frame = cap.read()

    if not ret:
      break

    # Detect people
    detections = model.predict(
      frame,
      threshold=0.5
    )

    # Draw boxes
    annotated = box_annotator.annotate(
      scene=frame.copy(),
      detections=detections
    )

    labels = [
      f"Person {confidence:.2f}"
      for confidence in detections.confidence
    ]

    annotated = label_annotator.annotate(
      scene=annotated,
      detections=detections,
      labels=labels
    )

    cv2.imshow("RF-DETR Video Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
      break

finally:
  cap.release()
  cv2.destroyAllWindows()