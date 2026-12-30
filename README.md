MORNYE
 
A personal AI assistant written in Python. It runs on your own computer, with no paid API.
 
NOTE: Mornye is a work in progress. Opening apps (stated in the code), controlling bots, screen reading and computer vision are not finished yet.
 
 
FEATURES
 
- Chat with llama3.2 through Ollama (https://ollama.com)
- Talk to it: speech recognition with faster-whisper
- Hear it reply: speech output with Piper (en_GB-alba-medium voice)
- Remembers past conversations between runs
 
 
REQUIREMENTS
 
- Windows
- Python (built with 3.14)
- Ollama
- A microphone and speakers
 
 
SETUP
 
Open a terminal in the project folder, then run:
 
    ollama pull llama3.2
    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install ollama piper-tts faster-whisper sounddevice numpy
    python -m piper.download_voices en_GB-alba-medium
 
An internet connection is needed for setup and for the first run, which downloads the Whisper model. After that, it runs locally.
 
 
USAGE
 
    python mornye.py
 
- Type a message and press Enter
- Or press Enter on an empty line, then speak for up to 5 seconds
- Type quit to exit
 
 
PRIVACY
 
Conversations are saved in memory.json in the project folder. It is listed in .gitignore so it is not uploaded. Delete it to clear Mornye's memory. If the folder is synced by a service such as OneDrive, the file syncs too.
 
 
ROADMAP
 
Done:    chat, saved memory, voice input and output
To do:   open apps and control bots, screen reading and computer vision
