import cv2
import supervision as sv
from rfdetr import RFDETRSmall
from config import CHECKPOINT

# Load trained model
model = RFDETRSmall(
  pretrain_weights=CHECKPOINT
)

# Open Video
cap = cv2.VideoCapture(0,cv2.CAP_DSHOW)

if not cap.isOpened():
  raise FileNotFoundError("Cannot open mp4 file...")

box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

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

cap.release()
cv2.destroyAllWindows()