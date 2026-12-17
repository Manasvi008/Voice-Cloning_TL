
import torch
from TTS.api import TTS
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

device = "cuda" if torch.cuda.is_available() else "cpu"
print("Using device:", device)

tts = TTS(
    "tts_models/multilingual/multi-dataset/xtts_v2"
).to(device)

tts.tts_to_file(
    text="Hello everyone. This is my first experiment with zero-shot voice cloning a project by tinkering lab .",
    speaker_wav=str(BASE_DIR / "dataset" / "reference.wav"),
    language="en",
    file_path=str(BASE_DIR / "outputs" / "cloned_voice.wav")
)

print("Voice cloning successful!")
