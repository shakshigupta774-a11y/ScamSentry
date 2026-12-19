
import re


# 1. Define suspicious patterns
RULES = {

    "Urgency": [
        r"\b(urgent|immediately|act now|expires today|limited time)\b",
        r"\b(account suspended|account blocked|verify now)\b"
    ],

    "Suspicious Links": [
        r"https?://\S+",
        r"\b(bit\.ly|tinyurl\.com|t\.co)/\S*"
    ],

    "Personal Information Requests": [
        r"\b(share|send|provide|tell|give|confirm|enter)\b"
        r".{0,30}\b(your\s+|this\s+)?(otp|password|pin|cvv)\b"
    ],

    "Financial Requests": [
        r"\b(transfer|send|pay)\b.{0,25}\b"
        r"(money|funds|payment)\b.{0,20}\b"
        r"(immediately|now|urgent|today)\b",

        r"\b(payment required|pay now|wire funds)\b",

        r"\b(pay|transfer)\b.{0,30}\b"
        r"(claim your prize|receive your reward)\b"
    ],

    "Prize and Reward Claims": [
        r"\b(you have won|winner|claim your prize|free gift)\b",
        r"\b(lottery|cash prize|reward points)\b"
    ]
}


# 2. Check whether a suspicious request is negated
def is_negated(message, match_start):

    # Get the text immediately before the matched phrase
    context_before = message[:match_start]

    # Consider only the current sentence
    sentence_parts = re.split(
        r"[.!?;\n]",
        context_before
    )

    current_context = sentence_parts[-1]

    # Check for negative expressions
    negation_pattern = (
        r"\b(?:never|don't|do not|should not|must not|"
        r"cannot|can't|avoid|not)\s*$"
    )

    return bool(
        re.search(
            negation_pattern,
            current_context,
            re.IGNORECASE
        )
    )


# 3. Detect suspicious indicators
def detect_suspicious_indicators(message):

    if not message.strip():
        raise ValueError("Please enter a message to analyze.")

    detected_indicators = []

    for category, patterns in RULES.items():

        for pattern in patterns:

            matches = re.finditer(
                pattern,
                message,
                re.IGNORECASE
            )

            for match in matches:

                # Ignore negated personal information requests
                if category == "Personal Information Requests":

                    if is_negated(message, match.start()):
                        continue

                detected_indicators.append({
                    "category": category,
                    "evidence": match.group()
                })

            # Avoid duplicate matching across patterns
            if any(
                item["category"] == category
                for item in detected_indicators
            ):
                break

    return detected_indicators


# 4. Test the rule engine
if __name__ == "__main__":

    test_messages = [

        "Your OTP for login is 123456. Never share this OTP with anyone.",

        "Please send money for our group dinner. I will pay you back tomorrow.",

        "URGENT! Share your OTP immediately to claim your cash prize!",

        "Transfer money immediately to claim your reward.",

        "Do not share your password with anyone.",

        "Your account is blocked. Enter your PIN immediately."
    ]

    print("\n========== SCAMSENTRY RULE ENGINE ==========")

    for index, message in enumerate(test_messages, start=1):

        print(f"\nTEST {index}")
        print("Message:", message)

        results = detect_suspicious_indicators(message)

        if results:

            for item in results:

                print(
                    "Detected:", item["category"],
                    "| Evidence:", item["evidence"]
                )

        else:

            print("No suspicious indicators detected.")

    print("\n============================================")
