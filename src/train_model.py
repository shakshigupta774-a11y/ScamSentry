
import csv
import re
import json
import math
import random

from collections import Counter, defaultdict
from pathlib import Path

# ---------------------------------------
# 1. Load the cleaned dataset
# ---------------------------------------

messages = []

with open("data/messages.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        messages.append({
            "message": row["message"],
            "label": int(row["label"])
        })

print("Dataset loaded:", len(messages), "messages")


# ---------------------------------------
# 2. Tokenize the messages
# ---------------------------------------

def tokenize(text):
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


# ---------------------------------------
# 3. Split data into training and testing
# ---------------------------------------

random.seed(42)

class_0 = [m for m in messages if m["label"] == 0]
class_1 = [m for m in messages if m["label"] == 1]

random.shuffle(class_0)
random.shuffle(class_1)

def split_class(records):
    split_index = int(len(records) * 0.8)
    return records[:split_index], records[split_index:]

train_0, test_0 = split_class(class_0)
train_1, test_1 = split_class(class_1)

train_data = train_0 + train_1
test_data = test_0 + test_1

random.shuffle(train_data)
random.shuffle(test_data)

print("Training messages:", len(train_data))
print("Testing messages:", len(test_data))


# ---------------------------------------
# 4. Train Multinomial Naive Bayes
# ---------------------------------------

class_counts = Counter()
word_counts = defaultdict(Counter)
total_words = Counter()
vocabulary = set()

for item in train_data:

    label = item["label"]
    words = tokenize(item["message"])

    class_counts[label] += 1

    for word in words:
        word_counts[label][word] += 1
        total_words[label] += 1
        vocabulary.add(word)

# Laplace smoothing parameter
alpha = 1

total_messages = len(train_data)
vocab_size = len(vocabulary)

log_priors = {}
log_likelihoods = {0: {}, 1: {}}

for label in [0, 1]:

    log_priors[label] = math.log(
        class_counts[label] / total_messages
    )

    denominator = total_words[label] + alpha * vocab_size

    for word in vocabulary:

        probability = (
            word_counts[label][word] + alpha
        ) / denominator

        log_likelihoods[label][word] = math.log(probability)


# ---------------------------------------
# 5. Predict new messages
# ---------------------------------------

def predict(message):

    words = tokenize(message)
    scores = {}

    for label in [0, 1]:

        score = log_priors[label]

        for word, count in Counter(words).items():

            if word in vocabulary:
                score += count * log_likelihoods[label][word]

        scores[label] = score

    return max(scores, key=scores.get)


# ---------------------------------------
# 6. Evaluate the model
# ---------------------------------------

true_positive = 0
false_positive = 0
true_negative = 0
false_negative = 0

for item in test_data:

    actual = item["label"]
    predicted = predict(item["message"])

    if actual == 1 and predicted == 1:
        true_positive += 1

    elif actual == 0 and predicted == 1:
        false_positive += 1

    elif actual == 0 and predicted == 0:
        true_negative += 1

    else:
        false_negative += 1

accuracy = (
    (true_positive + true_negative) / len(test_data)
)

precision = (
    true_positive / (true_positive + false_positive)
    if true_positive + false_positive else 0
)

recall = (
    true_positive / (true_positive + false_negative)
    if true_positive + false_negative else 0
)

f1 = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

print("\nMODEL EVALUATION")
print("-------------------------")

print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1 Score:  {f1:.4f}")

print("\nConfusion Matrix:")
print([
    [true_negative, false_positive],
    [false_negative, true_positive]
])


# ---------------------------------------
# 7. Save the trained model
# ---------------------------------------

model_data = {
    "vocabulary": sorted(vocabulary),
    "log_priors": {
        str(k): v for k, v in log_priors.items()
    },
    "log_likelihoods": {
        str(k): v for k, v in log_likelihoods.items()
    }
}

Path("models").mkdir(exist_ok=True)

with open("models/scam_model.json", "w") as file:
    json.dump(model_data, file)

print("\nModel saved successfully!")
