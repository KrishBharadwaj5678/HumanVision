import cv2
import time
import yt_dlp
import supervision as sv
from rfdetr import RFDETRSmall
from config import CHECKPOINT, YOUTUBE_LIVE_URL

def get_stream_url():
  options = {
    "format": "bestvideo[height<=720]/bestvideo/best",
    "quiet": True,
    "no_warnings": True,
    "noplaylist": True
  }

  with yt_dlp.YoutubeDL(options) as ydl:
    info = ydl.extract_info(
      YOUTUBE_LIVE_URL,
      download=False
    )

    stream_url = info.get("url")

    if not stream_url and info.get("requested_formats"):
       stream_url = info["requested_formats"][0]["url"]

    if not stream_url:
      raise RuntimeError("Could not extract video stream.")

    return stream_url

# Load trained model
model = RFDETRSmall(
  pretrain_weights=CHECKPOINT,
  num_classes=1
)

stream_url = get_stream_url()

cap = cv2.VideoCapture(stream_url, cv2.CAP_FFMPEG)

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