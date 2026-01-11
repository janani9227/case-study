import random
import time

quotes = [
    "Believe in yourself.",
    "Keep going, you're doing great!",
    "Small steps lead to big changes.",
    "Dream big. Start small.",
    "Every day is a new chance."
]

print("✨ Random Motivation Generator ✨\n")

for i in range(3):
    time.sleep(1)
    print(f"Quote {i+1}: {random.choice(quotes)}")

print("\nHave a nice day! 🌸")
