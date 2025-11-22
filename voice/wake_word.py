import pvporcupine
import pyaudio
import struct
import threading
from utils.speaker import speak_async

def wait_for_wake_word(callback):
    """Listen for the wake word 'Jarvis' with Porcupine."""
    try:
        porcupine = pvporcupine.create(
            access_key="RSPigtRVvw5sHucmXLH/Joooy1V7mNfutJ25HmHWRDj8/+tPAqlpzQ==",  # Replace with your key
            keywords=["jarvis"]
        )
        
        pa = pyaudio.PyAudio()
        stream = pa.open(
            rate=porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=porcupine.frame_length,
            input_device_index=None  # Use default microphone
        )
        
        print("🎧 Listening for 'Jarvis'...")
        
        try:
            while True:
                try:
                    pcm = stream.read(porcupine.frame_length, exception_on_overflow=False)
                    pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
                    
                    if porcupine.process(pcm) >= 0:
                        print("🎧 Wake word detected!")
                        callback()
                except Exception as e:
                    print(f"Error in wake word detection: {e}")
                    continue
                    
        except KeyboardInterrupt:
            print("Stopping wake word detection...")
        finally:
            stream.stop_stream()
            stream.close()
            pa.terminate()
            porcupine.delete()
            
    except Exception as e:
        print(f"Failed to initialize wake word detection: {e}")
        print("Make sure you have a valid Porcupine access key and microphone access.")
