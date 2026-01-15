import speech_recognition as sr
import whisper
import ollama
import pyttsx3
import warnings

# Ignore benign warnings
warnings.filterwarnings("ignore", category=UserWarning)

# --- CONFIGURATION ---
WAKE_WORD = "computer"  # (Optional implementation later)
EXIT_COMMANDS = ["exit", "quit", "stop"]

# 1. Setup Voice (Text-to-Speech)
engine = pyttsx3.init()
def speak(text):
    print(f"🗣️ AI: {text}")
    engine.say(text)
    engine.runAndWait()

# 2. Setup Ear (Whisper)
print("⏳ Loading Whisper Model...")
model = whisper.load_model("base")
print("✅ Whisper Loaded. Ready to talk!")

# 3. Setup Mic
listener = sr.Recognizer()

def listen_and_transcribe():
    with sr.Microphone() as source:
        print("\n🎤 Listening... (Speak now)")
        listener.adjust_for_ambient_noise(source)
        try:
            # Listen for voice
            audio = listener.listen(source, timeout=5)
            
            # Save temporarily to process with Whisper
            with open("temp_command.wav", "wb") as f:
                f.write(audio.get_wav_data())
            
            # Transcribe with Whisper
            result = model.transcribe("temp_command.wav")
            text = result["text"].strip()
            print(f"👂 You said: {text}")
            return text
        except sr.WaitTimeoutError:
            return ""
        except Exception as e:
            print(f"Error: {e}")
            return ""

# --- MAIN LOOP ---
while True:
    user_input = listen_and_transcribe()
    
    if not user_input:
        continue  # Heard nothing, loop again

    # Check for exit
    if user_input.lower().strip(".,!") in EXIT_COMMANDS:
        speak("Goodbye!")
        break

    # Send to Ollama (The Brain)
    try:
        stream = ollama.chat(
            model='llama3',
            messages=[{'role': 'user', 'content': user_input}],
            stream=True  # Stream response so it feels faster
        )
        
        # Collect the full response to speak it
        full_response = ""
        print("🧠 Thinking...", end="", flush=True)
        
        for chunk in stream:
            part = chunk['message']['content']
            full_response += part
            print(part, end="", flush=True)
            
        print() # New line
        speak(full_response)

    except Exception as e:
        speak(f"I encountered an error: {str(e)}")