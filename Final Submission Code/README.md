# Local AI Voice Assistant (Windows)

A privacy-focused, offline voice assistant that runs entirely on local hardware. It uses **OpenAI Whisper** for speech recognition and **Meta Llama 3** (via Ollama) for natural language processing.

## 🏗️ Architecture
![System Architecture](assets/architecture.png)
*(Note: Upload your architecture diagram image to an 'assets' folder and link it here, or simply drag and drop the image into the GitHub editor)*

The system pipeline:
1. **Input:** Microphone captures audio (SpeechRecognition).
2. **Ear:** Whisper converts Audio → Text.
3. **Brain:** Ollama (Llama 3) processes Text → Text Response.
4. **Mouth:** pyttsx3 converts Response → Audio.

## ⚙️ Prerequisites
* **Python 3.10+**
* **FFmpeg** (Added to System Path)
* **Ollama** (Running in background)

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/local-ai-assistant.git](https://github.com/your-username/local-ai-assistant.git)
   cd local-ai-assistant