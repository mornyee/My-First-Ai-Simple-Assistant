import json
import wave
import winsound
from pathlib import Path
import os

import ollama
import sounddevice as sd
from faster_whisper import WhisperModel
from piper import PiperVoice

# ---------- Setup ----------
FOLDER = Path(__file__).parent
MEMORY_FILE = FOLDER / "memory.json"
SPEECH_FILE = str(FOLDER / "speech.wav")

voice = PiperVoice.load(str(FOLDER / "en_GB-alba-medium.onnx"))
whisper = WhisperModel("base.en", device="cpu", compute_type="int8")
system = {"role": "system", "content": "You are Mornye, my personal assistant. You are a confident woman who speaks directly and politely. Keep answers brief. If you are unsure, say so."}

# ---------- Functions ----------
APPS = {
    "notepad": "notepad",
    "calculator": "calc",
    "chrome": "chrome",
    "spotify": "spotify:",
    "vs code": "vscode:",
}

def open_app(prompt):
    command = prompt.lower().strip(" .!?")
    for filler in ["can you ", "could you ", "please "]:
        command = command.removeprefix(filler)
    command = command.removesuffix(" please")

    for name, target in APPS.items():
        if command == "open " + name:
            os.startfile(target)
            return "Opening " + name + "."
    return None

def speak(text):
    with wave.open(SPEECH_FILE, "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)
    winsound.PlaySound(SPEECH_FILE, winsound.SND_FILENAME)

def listen(seconds=5):
    print("Listening...")
    audio = sd.rec(seconds * 16000, samplerate=16000, channels=1, dtype="float32")
    sd.wait()
    segments, _ = whisper.transcribe(audio.flatten())
    return " ".join(s.text.strip() for s in segments)

# ---------- Main program ----------
if MEMORY_FILE.exists():
    history = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
else:
    history = []

while True:
    prompt = input("\nType, or press Enter to talk: ")
    if prompt == "":
        prompt = listen()
        print("You:", prompt)
    if prompt == "":
        continue
    if prompt == "quit":
        break

    result = open_app(prompt)
    if result:
        print("Mornye:", result)
        speak(result)
        continue
    history.append({"role": "user", "content": prompt})

    print("Mornye: ", end="", flush=True)
    answer = ""
    messages = [system] + history[-20:]
    for chunk in ollama.chat(model="llama3.2", messages=messages, stream=True, keep_alive="30m"):
        text = chunk["message"]["content"]
        print(text, end="", flush=True)
        answer += text
    print()

    history.append({"role": "assistant", "content": answer})
    MEMORY_FILE.write_text(json.dumps(history, indent=2), encoding="utf-8")
    speak(answer)