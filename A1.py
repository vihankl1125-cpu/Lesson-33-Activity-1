import random

from matplotlib import text
try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False
    print("Run 'pip install pyttsx3' to enable text-to-speech functionality.")
def setup_tts():
    """Initialize text to speech"""
    if not TTS_AVAILABLE:
        return None
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)  # Set speech rate
        engine.setProperty('volume', 0.9)  # Set volume
        return engine
    except:
        return None
    return None
def speak(engine, text):
    """Speak text or show fallback"""
    if engine:
        try:

            engine.say(text)
            engine.runAndWait()
        except:
            print(f"?????[AUDIO]: {text}")
    else:
        print(f"?????[AUDIO]: {text}")
def get_samples():
    """Fun phrases to try"""
    return [
        "Hello, world!",
        "The quick brown fox jumps over the lazy dog.",
        "Python programming is fun!",
        "Artificial intelligence is fascinating.",
        "I love learning new things.",
        "This is a test of the text-to-speech system.",
        "Have a great day!",
        "Keep up the good work!",
        "Never stop exploring.",
        "The future is bright with AI."
    ]
def main():
    print("???? Welcome to the Text-to-Speech Demo! ")
    print("========================================")
    engine = setup_tts()
    if engine:
        print("✅ Text-to-speech engine initialized successfully. Try saying something")
    else:
        print("No audio, but you can still learn!")
        speak(engine,"Hello! Type something for me to say")
    while True:
        text= input("\n??? You:").strip()
        if text.lower() == "exit":
            print("Goodbye!")
            break
        elif text.lower() == "sample":
            phrase = random.choice(get_samples())
            print(f"??? {phrase}")
            speak(engine, phrase)
        elif text:
            print("???? Type 'sample' for ideas or 'exit' to quit")
main()






