import cv2
import supervision as sv
from rfdetr import RFDETRSmall
from config import CHECKPOINT, VIDEO_INPUT, VIDEO_OUTPUT

# Load trained model
model = RFDETRSmall(
  pretrain_weights=CHECKPOINT
)

# Open Video
cap = cv2.VideoCapture(VIDEO_INPUT)

if not cap.isOpened():
  raise FileNotFoundError("Cannot open mp4 file...")

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create output video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter(
  VIDEO_OUTPUT,
  fourcc,
  fps,
  (width,height)
)

box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

frame_count = 0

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

  # Save frame
  out.write(annotated)

  cv2.imshow("RF-DETR Video Detection", annotated)

  frame_count += 1

  if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cap.release()
out.release()
cv2.destroyAllWindows()