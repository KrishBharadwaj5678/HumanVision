# インストール

このプロジェクトは、RF-DETRを使用したAIベースの人物検出システムです。画像、ローカル動画ファイル、ウェブカメラ、RTSPベースのCCTVカメラ、YouTubeライブストリームなど、複数の入力ソースに対応しています。

## 必要条件

- Windows 10 または 11
- Python 3.10
- NVIDIA GPUおよび互換性のあるCUDAドライバー（任意ですが推奨）
- PythonパッケージおよびRF-DETRの初期依存関係をダウンロードするためのインターネット接続
- RTSPおよびYouTubeライブストリーム用のFFmpeg

既存の仮想環境はPython 3.10.10で作成されています。最も高い互換性を確保するため、Python 3.10の使用を推奨します。

## 1. プロジェクトをクローンする

```powershell
git clone https://github.com/KrishBharadwaj5678/HumanVision.git
```

プロジェクトディレクトリに移動します。

```powershell
cd HumanVision
```

## 2. 仮想環境を作成する

```powershell
py -3.10 -m venv rfdetr_env
```

仮想環境を有効化します。

```powershell
.\rfdetr_env\Scripts\activate
```

仮想環境が有効になっていることを確認します。

```powershell
python --version
python -m pip --version
```

Pythonのバージョンが3.10.xと表示されることを確認してください。

## 3. pipをアップグレードする

```powershell
python -m pip install --upgrade pip
```

## 4. 依存関係をインストールする

スクリプトで使用するパッケージをインストールします。

```powershell
python -m pip install -r requirements.txt
```

GPUを使用する場合は、NVIDIAドライバーおよびCUDAのバージョンに対応したPyTorchをインストールしてください。公式のPyTorchインストール手順を参照するか、次のコマンドを使用してください。

```powershell
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu124
```

## 5. インストールを確認する

```powershell
python -c "import cv2, supervision, torch, rfdetr, yt_dlp; print('Dependencies installed successfully')"
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

正しく設定されたGPUを使用している場合、CUDAの利用可能性は`True`と表示されます。

## 6. モデルをトレーニングする

仮想環境を有効にした状態で、次のコマンドを実行します。

```powershell
python train_rfdetr.py
```

トレーニング済みのチェックポイントとメトリクスは、`rfdetr_output`に保存されます。

## 7. パスとストリームを設定する

必要に応じて、[config.py](config.py)を編集してください。

## 8. 検出を実行する

### 画像内の人物を検出する

```powershell
python detect_image.py
```

### 動画内の人物を検出する

```powershell
python detect_video.py
```

### ウェブカメラから人物を検出する

```powershell
python detect_webcam.py
```

### RTSP CCTVストリームから人物を検出する

```powershell
python detect_cctv.py
```

### YouTubeライブストリームから人物を検出する

```powershell
python detect_yt_live.py
```
