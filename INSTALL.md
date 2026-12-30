# Installation

This project is a person detection system based on RF-DETR. It supports images, local videos, a webcam, RTSP CCTV streams, and YouTube live streams.

## Requirements

- Windows 10 or 11
- Python 3.10
- NVIDIA GPU and compatible CUDA drivers (optional but recommended)
- Internet access for downloading Python packages and the initial RF-DETR dependencies
- FFmpeg access for RTSP and YouTube live streams

The existing virtual environment was created with Python 3.10.10. Using Python 3.10 is recommended for the most compatible setup.

## 1. Clone or download the project

Open PowerShell in the directory where you want to store the project, then run:

```powershell
git clone <repository-url>
cd person-detection-rfdetr
```

If the project is already downloaded, open the project directory in PowerShell:

```powershell
cd C:\Users\<username>\Desktop\Python\person-detector
```

## 2. Create a virtual environment

```powershell
py -3.10 -m venv rfdetr_env
```

Activate it:

```powershell
.\rfdetr_env\Scripts\activate
```

Confirm the environment is active:

```powershell
python --version
python -m pip --version
```

Python should report version 3.10.x.

## 3. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

## 4. Install dependencies

Install the packages used by the scripts:

```powershell
python -m pip install -r requirements.txt
```

For a GPU setup, install the PyTorch build that matches your NVIDIA driver and CUDA version. Refer to the official PyTorch installation instructions or use:

```powershell
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu124
```

Do not install both `opencv-python` and `opencv-python-headless` unless you specifically need the headless build for a server environment. This project uses OpenCV windows, so `opencv-python` is the appropriate default for local Windows use.

## 5. Verify the installation

```powershell
python -c "import cv2, supervision, torch, rfdetr, yt_dlp; print('Dependencies installed successfully')"
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

CUDA availability should be `True` when using a correctly configured GPU installation.

## 6. Train the model

With the virtual environment active, run:

```powershell
python train_rfdetr.py
```

The trained checkpoints and metrics are saved to `rfdetr_output`.

## 7. Configure paths and streams

Edit [config.py](config.py) as needed.

## 8. Run detection

With the virtual environment active, run one of the following from the project directory.

### Detect people in an image

```powershell
python detect_image.py
```

### Detect people in a video

```powershell
python detect_video.py
```

### Detect people from a webcam

```powershell
python detect_webcam.py
```

### Detect people from an RTSP CCTV stream

```powershell
python detect_cctv.py
```

### Detect people from a YouTube live stream

```powershell
python detect_yt_live.py
```
