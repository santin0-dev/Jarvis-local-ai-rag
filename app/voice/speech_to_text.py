import json
import queue
from pathlib import Path

import sounddevice as sd
from vosk import KaldiRecognizer, Model


AUDIO_SAMPLE_RATE = 16000
MODEL_PATH = Path("models/vosk-model-small-en-us-0.15")


def listen_for_speech() -> str:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Vosk model not found at: {MODEL_PATH}")

    audio_queue: queue.Queue[bytes] = queue.Queue()
    model = Model(str(MODEL_PATH))
    recognizer = KaldiRecognizer(model, AUDIO_SAMPLE_RATE)

    def audio_callback(indata, frames, time, status):
        audio_queue.put(bytes(indata))

    print("Jarvis: Listening... speak now.")

    with sd.RawInputStream(
        samplerate=AUDIO_SAMPLE_RATE,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=audio_callback,
    ):
        while True:
            audio_data = audio_queue.get()

            if recognizer.AcceptWaveform(audio_data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "").strip()

                if text:
                    return text