import speech_recognition as sr

r = sr.Recognizer()
mic = sr.Microphone()

def listen_command():
    with mic as source:
        r.adjust_for_ambient_noise(source)
        print("Listening for command...")
        audio = r.listen(source, timeout=3, phrase_time_limit=5)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return None
    except sr.RequestError:
        print("Could not request results from Google.")
        return None
