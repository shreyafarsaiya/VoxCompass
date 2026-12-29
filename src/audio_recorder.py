import sounddevice as sd
from scipy.io.wavfile import write
from pathlib import Path

# Audio recording settings
SAMPLE_RATE = 16000
DURATION = 5
CHANNELS = 1

# Create a folder to store recordings
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "data" / "recordings"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "sample.wav"


def record_audio():

    print("Recording will start now...")
    print("Speak something for 5 seconds!")

    try:
        # Record audio from the microphone
        recording = sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="int16"
        )

        # Wait until recording finishes
        sd.wait()

        # Save recording as WAV
        write(str(OUTPUT_FILE), SAMPLE_RATE, recording)

        print("\nRecording completed successfully!")
        print("Saved at:", OUTPUT_FILE)

    except sd.PortAudioError as error:
        print("Microphone error:", error)

    except Exception as error:
        print("Something went wrong:", error)


if __name__ == "__main__":
    record_audio()