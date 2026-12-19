
import re
import json
import math
from pathlib import Path
from collections import Counter


# 1. Locate and load the trained model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "scam_model.json"

with open(MODEL_PATH, "r", encoding="utf-8") as file:
    model = json.load(file)

vocabulary = set(model["vocabulary"])
log_priors = {
    int(key): value
    for key, value in model["log_priors"].items()
}
log_likelihoods = {
    int(key): values
    for key, values in model["log_likelihoods"].items()
}


# 2. Tokenize the input message
def tokenize(text):
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


# 3. Predict whether a message is spam or legitimate
def predict_message(message):

    if not message.strip():
        raise ValueError("Please enter a message to analyze.")

    words = Counter(tokenize(message))

    scores = {}

    for label in [0, 1]:

        score = log_priors[label]

        for word, count in words.items():

            if word in vocabulary:
                score += count * log_likelihoods[label][word]

        scores[label] = score

    # Convert log scores into normalized confidence values
    max_score = max(scores.values())

    probabilities = {
        label: math.exp(scores[label] - max_score)
        for label in scores
    }

    total = sum(probabilities.values())

    probabilities = {
        label: value / total
        for label, value in probabilities.items()
    }

    # Select the class with the highest probability
    prediction = max(probabilities, key=probabilities.get)

    result = {
        "prediction": "SPAM" if prediction == 1 else "LEGITIMATE",
        "confidence": round(probabilities[prediction] * 100, 2),
        "spam_probability": round(probabilities[1] * 100, 2),
        "legitimate_probability": round(probabilities[0] * 100, 2)
    }

    return result


# 4. Test the analyzer
if __name__ == "__main__":

    test_message = "Congratulations! You have won a free prize. Call now!"

    result = predict_message(test_message)

    print("\nSCAMSENTRY ANALYSIS")
    print("-------------------------")
    print("Message:", test_message)
    print("Prediction:", result["prediction"])
    print("Confidence:", str(result["confidence"]) + "%")
    print("Spam probability:", str(result["spam_probability"]) + "%")
    print("Legitimate probability:", str(result["legitimate_probability"]) + "%")
