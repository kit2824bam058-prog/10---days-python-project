import time
import random

sentences = [
    "Python is a powerful programming language",
    "Practice makes perfect in coding",
    "Artificial intelligence is the future",
    "Consistency is the key to success"
]

sentence = random.choice(sentences)

print("\n⌨️ Typing Speed Test\n")
print("Type this sentence:\n")
print(f"👉 {sentence}\n")

input("Press Enter when ready...")

start_time = time.time()
typed = input("\nStart typing:\n")
end_time = time.time()

# Time taken
time_taken = end_time - start_time

# WPM calculation
words = len(typed.split())
wpm = (words / time_taken) * 60

# Accuracy
correct = sum(1 for a, b in zip(sentence, typed) if a == b)
accuracy = (correct / len(sentence)) * 100

print("\n📊 Results:")
print(f"⏱ Time: {round(time_taken, 2)} sec")
print(f"⚡ WPM: {round(wpm, 2)}")
print(f"🎯 Accuracy: {round(accuracy, 2)}%")
