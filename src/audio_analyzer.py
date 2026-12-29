import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from pathlib import Path
import librosa

# Locate the audio recording
PROJECT_DIR = Path(__file__).resolve().parent.parent
AUDIO_FILE = PROJECT_DIR / "data" / "recordings" / "sample.wav"

# Load audio
sample_rate, audio = wavfile.read(str(AUDIO_FILE))

# Handle multiple audio channels
if audio.ndim > 1:
    audio = audio[:, 0]

# Calculate duration
duration = len(audio) / sample_rate

# Display audio information
print("Sampling Rate:", sample_rate, "Hz")
print("Number of Samples:", len(audio))
print("Duration:", duration, "seconds")
print("Audio Data Type:", audio.dtype)
# Convert audio into floating-point values
audio_normalized = audio.astype(np.float32) / 32768.0

# Calculate peak amplitude
peak_amplitude = np.max(np.abs(audio_normalized))

# Calculate RMS amplitude
rms_amplitude = np.sqrt(np.mean(audio_normalized ** 2))

print("Peak Amplitude:", peak_amplitude)
print("RMS Amplitude:", rms_amplitude)
# Create time values
time = np.arange(len(audio)) / sample_rate
# Calculate Zero-Crossing Rate

zero_crossings = np.count_nonzero(
    np.diff(np.signbit(audio_normalized))
)

zcr = zero_crossings / (len(audio_normalized) - 1)

print("Zero-Crossing Rate:", zcr)
# Calculate MFCC features

mfcc_features = librosa.feature.mfcc(
    y=audio_normalized,
    sr=sample_rate,
    n_mfcc=13
)

# Calculate average MFCC values
mean_mfcc = np.mean(mfcc_features, axis=1)

print("\nMFCC Features:")
print(mfcc_features.shape)

print("\nMean MFCC Values:")
print(mean_mfcc)

# Pitch extraction using pYIN

f0, voiced_flag, voiced_probs = librosa.pyin(
    audio_normalized,
    fmin=65,
    fmax=400,
    sr=sample_rate,
    frame_length=2048,
    hop_length=512
)

# Select pitch values from voiced frames
voiced_pitch = f0[voiced_flag]

if len(voiced_pitch) > 0:

    median_pitch = np.nanmedian(voiced_pitch)
    mean_pitch = np.nanmean(voiced_pitch)

    print("\nPitch Analysis:")
    print("Median Pitch:", round(float(median_pitch), 2), "Hz")
    print("Mean Pitch:", round(float(mean_pitch), 2), "Hz")
    print("Voiced Frames:", len(voiced_pitch))

else:
    print("\nNo reliable voiced pitch detected.")

# Visualise waveform
plt.figure(figsize=(12, 5))
plt.plot(time, audio_normalized)

plt.title("VoxCompass - Audio Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Normalised Amplitude")
plt.grid()

plt.show()

# Create pitch timeline
pitch_time = librosa.times_like(
    f0,
    sr=sample_rate,
    hop_length=512
)

# Visualise pitch contour
plt.figure(figsize=(12, 5))

plt.plot(pitch_time, f0, marker=".")

plt.title("VoxCompass - Pitch Contour")
plt.xlabel("Time (seconds)")
plt.ylabel("Fundamental Frequency (Hz)")
plt.grid()

plt.show()