# Voice-Cloning_TL

## Zero-Shot Voice Cloning using XTTS-v2

### Overview
This project implements zero-shot voice cloning using the
pretrained XTTS-v2 model. It generates speech using a short
reference audio without additional speaker-specific training.

### Features
- Zero-shot voice cloning
- GPU-accelerated inference using CUDA
- Text-to-speech generation with reference audio
- CPU fallback support

### Tested Environment
- Python 3.11
- NVIDIA GeForce RTX 4050 Laptop GPU (6 GB)
- PyTorch 2.8.0 with CUDA 12.6
- Coqui TTS 0.28.0
- Transformers 4.57.6

### Installation

```bash
python -m pip install -r requirements.txt
```

### Usage

1. Create a dataset folder in the project root.
2. Place an authorized reference recording as dataset/reference.wav.
3. Create an outputs folder in the project root.
4. Modify the input text in zero_shot/voice_clone.py.
5. Run:

```bash
python zero_shot/voice_clone.py
```

The generated speech is saved to outputs/cloned_voice.wav.

### Initial Results
Zero-shot voice cloning was successfully executed using
an 11.26-second reference audio recording.

Objective speaker similarity and speech quality evaluation
are planned for subsequent experiments.

### Responsible Use
Use only your own voice or recordings from speakers who
have explicitly consented to voice cloning.
