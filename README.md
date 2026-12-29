# 🎙️ VoxCompass
### Multimodal Speech Emotion Recognition and Dynamic Emotion Visualization

VoxCompass is an AI/ML project designed to explore emotional characteristics in human speech by combining vocal emotion analysis and spoken-language sentiment analysis.

The goal is to represent changing and mixed emotional signals through an interactive circular compass, where a visual indicator moves according to estimated emotional states.

> **Project tagline:** Let your voice reveal its emotional direction.

## 🎯 Project Objectives

- Analyse vocal characteristics from recorded speech.
- Extract meaningful audio features for emotion analysis.
- Analyse the sentiment and meaning of spoken words.
- Combine vocal and textual predictions.
- Represent mixed emotional signals mathematically.
- Visualise changing emotional estimates through a dynamic compass.

## ⚙️ Current Implementation

The project is currently in its initial development stage.

### 1. Emotion-to-Coordinate Conversion
- Emotion scores represented numerically.
- Emotion directions assigned using angles.
- Polar-to-Cartesian coordinate conversion.
- Weighted combination of emotion scores.

### 2. Interactive Emotion Compass
- Circular compass visualisation.
- Four initial emotion directions.
- Interactive emotion sliders.
- Dynamic indicator positioning.
- Coordinate updates using Matplotlib.

### 3. Audio Recording
- Microphone-based audio recording.
- WAV audio format.
- 16 kHz sampling rate.
- Mono audio recording.

### 4. Audio Feature Extraction
The current audio analysis module extracts:

- Peak Amplitude
- RMS Energy
- Zero-Crossing Rate (ZCR)
- Mel-Frequency Cepstral Coefficients (MFCC)
- Fundamental Frequency (F0) using pYIN

It also includes waveform visualisation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical computations |
| Matplotlib | Data visualisation |
| SciPy | WAV audio processing |
| SoundDevice | Microphone recording |
| Librosa | Audio feature extraction |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
VoxCompass/
│
├── src/
│   ├── emotion_compass.py
│   ├── audio_recorder.py
│   └── audio_analyzer.py
│
├── data/
│   └── recordings/
│
├── .gitignore
└── README.md
```

Personal audio recordings and the virtual environment are excluded from version control.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/shreyafarsaiya/VoxCompass.git
```

### 2. Navigate to the project

```bash
cd VoxCompass
```

### 3. Install dependencies

```bash
python -m pip install numpy matplotlib scipy sounddevice librosa
```

### 4. Run the emotion compass

```bash
python src/emotion_compass.py
```

### 5. Record audio

```bash
python src/audio_recorder.py
```

### 6. Analyse recorded audio

```bash
python src/audio_analyzer.py
```

A working microphone is required for audio recording.

## 🗺️ Development Roadmap

| Feature | Status |
|---|---|
| Emotion coordinate calculation | ✅ Implemented |
| Interactive emotion compass | ✅ Implemented |
| Microphone audio recording | ✅ Implemented |
| Waveform visualisation | ✅ Implemented in code |
| Audio feature extraction | ✅ Implemented |
| MFCC extraction | ✅ Implemented |
| Pitch extraction (F0) | ✅ Implemented |
| Advanced audio analysis | 🔄 Planned |
| Voice emotion recognition model | ⬜ Planned |
| Speech-to-text processing | ⬜ Planned |
| Text sentiment analysis | ⬜ Planned |
| Multimodal emotion fusion | ⬜ Planned |
| Real-time emotion tracking | ⬜ Planned |
| Final emotion summary | ⬜ Planned |

## 🔬 Future Scope

The planned development includes:

1. Training or integrating a voice emotion recognition model.
2. Implementing speech-to-text conversion.
3. Developing an NLP-based sentiment analysis component.
4. Combining vocal and textual predictions.
5. Improving mathematical emotion representation.
6. Developing a real-time interactive emotion compass.
7. Evaluating model performance and prediction reliability.

## 📌 Current Project Status

VoxCompass is currently a working mathematical, interactive and audio-processing prototype.

It does not yet identify emotions from actual voice recordings. The current emotion scores are manually supplied, and audio features are being extracted as preparation for future machine learning models.

The project will gradually evolve into a multimodal speech emotion analysis system.

---

**Developed as an independent AI/ML portfolio project.**