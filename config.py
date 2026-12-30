from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# CONFIGS FOR detect_image.py
IMAGE_INPUT = str(BASE_DIR / "inputs" / "images" / "street-02.webp")
IMAGE_OUTPUT = str(BASE_DIR / "outputs" / "images" / "detection.jpg")

# CONFIGS FOR detect_video.py
VIDEO_INPUT = str(BASE_DIR / "inputs" / "videos" / "street-01.mp4")
VIDEO_OUTPUT = str(BASE_DIR / "outputs" / "videos" / "detection.mp4")

# CONFIGS FOR detect_cctv.py
RTSP_URL = "rtsp://rtsp.rtsplink.com/live/retail?token=YOUR_TOKEN_KEY" # https://rtsplink.com/

# CONFIGS FOR detect_yt_live.py
YOUTUBE_LIVE_URL ="https://www.youtube.com/watch?v=xqdukYhcGEU" # https://vigilyst.com/en/

# DO NOT CHANGE THEM
CHECKPOINT = str(BASE_DIR / "rfdetr_output" / "checkpoint_best_total.pth")
DATASET_DIR = str(BASE_DIR / "dataset_coco")
OUTPUT_DIR = str(BASE_DIR / "rfdetr_output")
