# Instalação

Este projeto é um sistema de detecção de pessoas baseado em inteligência artificial, desenvolvido com RF-DETR. Ele oferece suporte a várias fontes de entrada, incluindo imagens, arquivos de vídeo locais, webcams, câmeras CCTV com transmissão RTSP e transmissões ao vivo do YouTube.

## Requisitos

- Windows 10 ou 11
- Python 3.10
- GPU NVIDIA e drivers CUDA compatíveis (opcional, mas recomendado)
- Acesso à Internet para baixar os pacotes Python e as dependências iniciais do RF-DETR
- FFmpeg para transmissões RTSP e transmissões ao vivo do YouTube

O ambiente virtual existente foi criado com Python 3.10.10. Recomenda-se utilizar Python 3.10 para garantir a melhor compatibilidade.

## 1. Clonar o projeto

```powershell
git clone https://github.com/KrishBharadwaj5678/HumanVision.git
```

Navegue até o diretório do projeto:

```powershell
cd HumanVision
```

## 2. Criar um ambiente virtual

```powershell
py -3.10 -m venv rfdetr_env
```

Ative o ambiente virtual:

```powershell
.\rfdetr_env\Scripts\activate
```

Confirme se o ambiente está ativo:

```powershell
python --version
python -m pip --version
```

O Python deve apresentar a versão 3.10.x.

## 3. Atualizar o pip

```powershell
python -m pip install --upgrade pip
```

## 4. Instalar as dependências

Instale os pacotes utilizados pelos scripts:

```powershell
python -m pip install -r requirements.txt
```

Para utilizar a GPU, instale a versão do PyTorch compatível com o driver NVIDIA e a versão do CUDA. Consulte as instruções oficiais de instalação do PyTorch ou utilize:

```powershell
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu124
```

## 5. Verificar a instalação

```powershell
python -c "import cv2, supervision, torch, rfdetr, yt_dlp; print('Dependencies installed successfully')"
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

A disponibilidade do CUDA deverá ser `True` quando estiver utilizando uma instalação de GPU configurada corretamente.

## 6. Treinar o modelo

Com o ambiente virtual ativo, execute:

```powershell
python train_rfdetr.py
```

Os checkpoints do modelo treinado e as métricas serão salvos no diretório `rfdetr_output`.

## 7. Configurar caminhos e transmissões

Edite o arquivo [config.py](config.py) conforme necessário.

## 8. Executar a detecção

### Detectar pessoas em uma imagem

```powershell
python detect_image.py
```

### Detectar pessoas em um vídeo

```powershell
python detect_video.py
```

### Detectar pessoas através de uma webcam

```powershell
python detect_webcam.py
```

### Detectar pessoas através de uma transmissão CCTV RTSP

```powershell
python detect_cctv.py
```

### Detectar pessoas em uma transmissão ao vivo do YouTube

```powershell
python detect_yt_live.py
```
