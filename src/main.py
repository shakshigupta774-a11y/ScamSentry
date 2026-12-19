
from analyzer import predict_message
from rule_engine import detect_suspicious_indicators


# 1. Generate overall risk assessment
def analyze_message(message):

    # Get ML prediction
    ml_result = predict_message(message)

    # Get rule-based indicators
    indicators = detect_suspicious_indicators(message)

    spam_probability = ml_result["spam_probability"]

    # Calculate risk score
    # ML contributes 70%, detected rules contribute 30%
    rule_score = min(len(indicators) * 10, 30)

    risk_score = round(
        (spam_probability * 0.70) + rule_score
    )

    # Determine risk level
    if risk_score >= 70:
        risk_level = "HIGH"
    elif risk_score >= 40:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    # Generate safety recommendation
    if risk_level == "HIGH":
        recommendation = (
            "Do not click links or share personal information. "
            "Verify the sender through an official channel."
        )
    elif risk_level == "MEDIUM":
        recommendation = (
            "Be cautious. Check the sender and verify "
            "any requests before taking action."
        )
    else:
        recommendation = (
            "No major warning signs were detected. "
            "Still verify unexpected requests."
        )

    return {
        "prediction": ml_result["prediction"],
        "confidence": ml_result["confidence"],
        "risk_score": risk_score,
        "risk_level": risk_level,
        "indicators": indicators,
        "recommendation": recommendation
    }


# 2. Test the complete system
if __name__ == "__main__":

    message = input("\nPaste a message to analyze: ")

    try:
        result = analyze_message(message)

        print("\n========== SCAMSENTRY REPORT ==========")

        print("ML Prediction:", result["prediction"])
        print("ML Confidence:", str(result["confidence"]) + "%")
        print("Risk Score:", str(result["risk_score"]) + "/100")
        print("Risk Level:", result["risk_level"])

        print("\nSuspicious Indicators:")

        if result["indicators"]:
            for item in result["indicators"]:
                print("-", item["category"])
        else:
            print("No suspicious indicators found.")

        print("\nSafety Recommendation:")
        print(result["recommendation"])

        print("\n=======================================")

    except ValueError as error:
        print("Error:", error)
