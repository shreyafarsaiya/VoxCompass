import math

# 1. Define the direction of each emotion
EMOTION_ANGLES = {
    "happiness": 90,
    "anger": 0,
    "sadness": 270,
    "fear": 180
}


# 2. Calculate the compass position
def calculate_compass_position(emotion_scores):

    total = sum(emotion_scores.values())

    if total <= 0:
        raise ValueError("Total emotion score must be positive.")

    x = 0
    y = 0

    for emotion, score in emotion_scores.items():

        if score < 0:
            raise ValueError("Emotion scores cannot be negative.")

        if emotion == "neutral":
            continue

        if emotion not in EMOTION_ANGLES:
            raise ValueError(f"Unknown emotion: {emotion}")

        angle = math.radians(EMOTION_ANGLES[emotion])

        weight = score / total

        x += weight * math.cos(angle)
        y += weight * math.sin(angle)

    return round(x, 4), round(y, 4)


# 3. Test with sample emotion scores
emotion_scores = {
    "happiness": 0.60,
    "anger": 0.30,
    "sadness": 0.10,
    "fear": 0.0,
    "neutral": 0.0
}

position = calculate_compass_position(emotion_scores)

print("Emotion Scores:", emotion_scores)
print("Compass Position:", position)