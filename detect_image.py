import cv2
import supervision as sv
from rfdetr import RFDETRSmall
from config import CHECKPOINT, IMAGE_INPUT, IMAGE_OUTPUT

# Load trained model
model = RFDETRSmall(
  pretrain_weights=CHECKPOINT
)

# Read image
image = cv2.imread(IMAGE_INPUT)

if image is None:
  raise FileNotFoundError("File Not Found...")

# Perform detection
detections = model.predict(
  image,
  threshold=0.5
)

# Draw boxes and labels
box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

annotated = box_annotator.annotate(
  scene=image.copy(),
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

# Save Image
cv2.imwrite(IMAGE_OUTPUT,annotated)

# Display Image
cv2.imshow("RF-DETR Person Detection",annotated)
cv2.waitKey(0)
cv2.destroyAllWindows()
