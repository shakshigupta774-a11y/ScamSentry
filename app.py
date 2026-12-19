
import streamlit as st
import sys
from pathlib import Path

# 1. Locate the project directory
BASE_DIR = Path(__file__).resolve().parent

# 2. Allow Python to import modules from src
sys.path.append(str(BASE_DIR / "src"))

from main import analyze_message


# 3. Configure the Streamlit page
st.set_page_config(
    page_title="ScamSentry",
    page_icon="🛡️",
    layout="centered"
)


# 4. Application heading
st.title("🛡️ ScamSentry")
st.subheader("AI-Powered Scam Message Analyzer")

st.write(
    "Analyze suspicious messages and identify potential "
    "spam indicators using Machine Learning and rule-based detection."
)

st.divider()


# 5. Message input
message = st.text_area(
    "Paste your suspicious message below:",
    placeholder="Example: Your account has been suspended. Verify your OTP immediately...",
    height=160
)


# 6. Analyze button
if st.button("Analyze Message", type="primary"):

    if not message.strip():

        st.warning("Please enter a message first.")

    else:

        with st.spinner("Analyzing message..."):
            result = analyze_message(message)

        st.divider()

        # 7. Analysis report
        st.subheader("Analysis Report")

        # Display risk score
        st.metric(
            "Risk Score",
            f'{result["risk_score"]}/100'
        )

        # Display risk level
        if result["risk_level"] == "HIGH":
            st.error("🚨 HIGH RISK")

        elif result["risk_level"] == "MEDIUM":
            st.warning("⚠️ MEDIUM RISK")

        else:
            st.success("✅ LOW RISK")

        # 8. Machine Learning prediction
        st.write("### Machine Learning Prediction")

        st.write(
            "Prediction:",
            result["prediction"]
        )

        st.write(
            "Model Confidence:",
            f'{result["confidence"]}%'
        )

        # 9. Suspicious indicators grouped by category
        st.write("### Suspicious Indicators")

        if result["indicators"]:

            grouped_indicators = {}

            for item in result["indicators"]:

                category = item["category"]
                evidence = item["evidence"]

                if category not in grouped_indicators:
                    grouped_indicators[category] = []

                grouped_indicators[category].append(evidence)

            for category, evidence_list in grouped_indicators.items():

                evidence_text = ", ".join(
                    f"`{word}`" for word in evidence_list
                )

                st.warning(
                    f"**{category}**\n\n"
                    f"Detected evidence: {evidence_text}"
                )

        else:

            st.success("No suspicious indicators detected.")

        # 10. Safety recommendation
        st.write("### Safety Recommendation")

        st.info(result["recommendation"])


# 11. Application footer
st.divider()

st.caption(
    "ScamSentry | A Machine Learning and NLP-based "
    "SMS Spam Analysis Prototype"
)

st.caption(
    "Note: Results are predictions, not proof of fraud. "
    "Always verify suspicious messages independently."
)
