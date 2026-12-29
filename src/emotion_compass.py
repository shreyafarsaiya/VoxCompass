from matplotlib.widgets import Slider
import math
import matplotlib.pyplot as plt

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

    if any(score < 0 for score in emotion_scores.values()):
        raise ValueError("Emotion scores cannot be negative.")

    if total == 0:
        return 0.0, 0.0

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
# 4. Create an interactive emotion compass

fig, ax = plt.subplots(figsize=(8, 8))

fig.subplots_adjust(bottom=0.38)

# Draw compass circle
circle = plt.Circle((0, 0), 1, fill=False, linewidth=2)
ax.add_patch(circle)

# Draw axes
ax.axhline(0, linestyle="--", alpha=0.5)
ax.axvline(0, linestyle="--", alpha=0.5)

# Emotion labels
ax.text(0, 1.08, "HAPPINESS", ha="center")
ax.text(1.08, 0, "ANGER", va="center")
ax.text(0, -1.08, "SADNESS", ha="center")
ax.text(-1.08, 0, "FEAR", ha="right", va="center")

# Initial ball position
x, y = position

ball = ax.scatter(x, y, s=200, edgecolors="black")

direction_line, = ax.plot([0, x], [0, y], linestyle="--")

coordinate_label = ax.text(
    x + 0.05,
    y + 0.05,
    f"({x:.2f}, {y:.2f})"
)

# Configure compass
ax.set_xlim(-1.35, 1.35)
ax.set_ylim(-1.35, 1.35)
ax.set_aspect("equal")
ax.set_title("VoxCompass - Dynamic Emotion Map")
ax.grid(alpha=0.2)

# Create emotion sliders
ax_happiness = fig.add_axes([0.20, 0.27, 0.65, 0.03])
ax_anger = fig.add_axes([0.20, 0.21, 0.65, 0.03])
ax_sadness = fig.add_axes([0.20, 0.15, 0.65, 0.03])
ax_fear = fig.add_axes([0.20, 0.09, 0.65, 0.03])

slider_happiness = Slider(
    ax_happiness, "Happiness", 0, 1, valinit=0.6
)

slider_anger = Slider(
    ax_anger, "Anger", 0, 1, valinit=0.3
)

slider_sadness = Slider(
    ax_sadness, "Sadness", 0, 1, valinit=0.1
)

slider_fear = Slider(
    ax_fear, "Fear", 0, 1, valinit=0.0
)


# Update ball whenever a slider changes
def update_compass(value):

    scores = {
        "happiness": slider_happiness.val,
        "anger": slider_anger.val,
        "sadness": slider_sadness.val,
        "fear": slider_fear.val
    }

    new_x, new_y = calculate_compass_position(scores)

    ball.set_offsets([[new_x, new_y]])

    direction_line.set_data([0, new_x], [0, new_y])

    coordinate_label.set_position(
        (new_x + 0.05, new_y + 0.05)
    )

    coordinate_label.set_text(
        f"({new_x:.2f}, {new_y:.2f})"
    )

    fig.canvas.draw_idle()


# Connect sliders to compass
slider_happiness.on_changed(update_compass)
slider_anger.on_changed(update_compass)
slider_sadness.on_changed(update_compass)
slider_fear.on_changed(update_compass)

plt.show()