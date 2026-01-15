import speech_recognition as sr
import ollama
import pyttsx3
import whisper

print("✅ Libraries imported successfully.")

# 1. Test Microphone
r = sr.Recognizer()
with sr.Microphone() as source:
    print("🎤 Say something short (testing microphone)...")
    audio = r.listen(source, timeout=3)
    print("✅ Microphone heard you.")

# 2. Test Whisper
print("⏳ Loading Whisper model...")
model = whisper.load_model("base")
print("✅ Whisper model loaded.")

# 3. Test Ollama
try:
    response = ollama.chat(model='llama3', messages=[
        {'role': 'user', 'content': 'Say hello in one word.'},
    ])
    print(f"🤖 AI Response: {response['message']['content']}")
except Exception as e:
    print(f"❌ Ollama Error: {e} (Make sure Ollama is running)")

    print("\n🎉 SYSTEM READY! You can build your assistant now.")
