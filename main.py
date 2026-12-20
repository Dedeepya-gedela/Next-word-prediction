
import re
from collections import defaultdict, Counter

# Training sentences
sentences = [
    "I love artificial intelligence",
    "I love machine learning",
    "I love python programming",
    "Artificial intelligence is interesting",
    "Machine learning is useful",
    "Python programming is easy",
    "I am learning artificial intelligence",
    "I am learning python"
]

# Create Bigram Model
model = defaultdict(Counter)

for sentence in sentences:
    words = sentence.lower().split()

    for i in range(len(words) - 1):
        model[words[i]][words[i + 1]] += 1

# Next word prediction function
def predict_next_word(word):
    word = word.lower()

    if word in model:
        prediction = model[word].most_common(1)[0][0]
        return prediction
    else:
        return "No prediction available"

# User input
print("NEXT WORD PREDICTION SYSTEM")
print("---------------------------")

while True:
    text = input("\nEnter a sentence (or exit): ")

    if text.lower() == "exit":
        break

    words = text.lower().split()
    last_word = words[-1]

    next_word = predict_next_word(last_word)

    print("Input Sentence:", text)
    print("Predicted Next Word:", next_word)
