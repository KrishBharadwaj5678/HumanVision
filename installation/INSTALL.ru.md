# Установка

Этот проект представляет собой систему обнаружения людей на основе искусственного интеллекта, использующую **RF-DETR**. Система поддерживает несколько источников видеоданных: изображения, локальные видеофайлы, веб-камеры, CCTV-камеры с RTSP-потоком и прямые трансляции YouTube.

## Требования

- Windows 10 или 11.
- Python 3.10.
- Видеокарта NVIDIA и совместимые драйверы CUDA (необязательно, но рекомендуется).
- Подключение к Интернету для загрузки Python-пакетов и первоначальных зависимостей RF-DETR.
- FFmpeg для работы с RTSP-потоками и прямыми трансляциями YouTube.

Существующее виртуальное окружение было создано с использованием Python 3.10.10. Для обеспечения максимальной совместимости рекомендуется использовать Python 3.10.

## 1. Клонирование проекта

Откройте PowerShell в каталоге, где хотите сохранить проект, и выполните:

```powershell
git clone https://github.com/KrishBharadwaj5678/HumanVision.git
```

Перейдите в каталог проекта:

```powershell
cd HumanVision
```

## 2. Создание виртуального окружения

Создайте виртуальное окружение с помощью Python 3.10:

```powershell
py -3.10 -m venv rfdetr_env
```

Активируйте виртуальное окружение:

```powershell
.\rfdetr_env\Scripts\activate
```

Проверьте, что виртуальное окружение активировано:

```powershell
python --version
python -m pip --version
```

Версия Python должна быть 3.10.x.

## 3. Обновление pip

Обновите pip до последней версии:

```powershell
python -m pip install --upgrade pip
```

## 4. Установка зависимостей

Установите необходимые для работы проекта пакеты:

```powershell
python -m pip install -r requirements.txt
```

### Настройка GPU (необязательно)

Для использования GPU установите версию PyTorch, совместимую с драйвером NVIDIA и версией CUDA.

Например, для CUDA 12.4 выполните:

```powershell
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu124
```

## 5. Проверка установки

Проверьте установленные зависимости:

```powershell
python -c "import cv2, supervision, torch, rfdetr, yt_dlp; print('Dependencies installed successfully')"
```

Проверьте доступность CUDA:

```powershell
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

Если GPU настроен правильно, результат должен быть:

```text
CUDA available: True
```

Если используется CPU, результат может быть:

```text
CUDA available: False
```

## 6. Обучение модели

При активном виртуальном окружении выполните:

```powershell
python train_rfdetr.py
```

Обученные контрольные точки модели (checkpoints) и метрики сохраняются в папке:

```text
rfdetr_output
```

## 7. Настройка путей и потоков

При необходимости отредактируйте файл [config.py](config.py).

В нём можно настроить необходимые пути к файлам, параметры видеопотоков и другие параметры обнаружения.

## 8. Запуск обнаружения людей

Убедитесь, что виртуальное окружение активировано и вы находитесь в каталоге проекта.

### Обнаружение людей на изображении

```powershell
python detect_image.py
```

### Обнаружение людей в видеофайле

```powershell
python detect_video.py
```

### Обнаружение людей с веб-камеры

```powershell
python detect_webcam.py
```

### Обнаружение людей с RTSP-потока CCTV-камеры

```powershell
python detect_cctv.py
```

### Обнаружение людей в прямой трансляции YouTube

```powershell
python detect_yt_live.py
```
