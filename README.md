## ScamSentry 🛡️

**An AI-based SMS Spam Detection System using Multinomial Naive Bayes and Rule-Based Analysis.**

ScamSentry is a Python-based prototype designed to analyze SMS messages, identify potential spam or suspicious content, and generate risk assessments with safety recommendations.

## Features

- **SMS Classification:** Uses a custom Multinomial Naive Bayes classifier to classify messages as legitimate or spam.
- **Rule-Based Detection:** Identifies suspicious patterns such as urgent requests, suspicious links, requests for personal information, financial requests, and prize claims.
- **Risk Scoring:** Combines machine learning predictions and rule-based indicators to generate a risk score.
- **Evidence Extraction:** Highlights suspicious patterns detected in a message.
- **Safety Recommendations:** Provides recommendations based on the assessed risk level.
- **Interactive Interface:** Uses Streamlit to provide a simple interface for analyzing SMS messages.

## 🖥️ Application Screenshots

### Homepage
![ScamSentry Homepage](screenshots/homepage.png)

### Legitimate Message Analysis
![Legitimate Message Result](screenshots/legitimate-result.png)

### High-Risk Message Detection
![High-Risk Result](screenshots/high-risk-result.png)

### Detailed Suspicious Indicators
![High-Risk Analysis Details](screenshots/high-risk-details.png)


## Tech Stack

- **Language:** Python
- **Machine Learning:** Multinomial Naive Bayes
- **Text Analysis:** Tokenization, Regular Expressions (Regex)
- **Interface:** Streamlit
- **Development Tools:** VS Code, Git, GitHub

## Project Structure

ScamSentry/
│
├── data/
│   └── readme
│
├── models/
│   └── scam_model.json
│
├── src/
│   ├── analyzer.py
│   ├── main.py
│   ├── prepare_data.py
│   ├── rule_engine.py
│   └── train_model.py
│
├── app.py
├── .gitignore
└── README.md


## Installation and Setup

### 1. Clone the repository


git clone https://github.com/shakshigupta774-a11y/ScamSentry.git


### 2. Navigate to the project directory

cd ScamSentry


### 3. Create a virtual environment

python -m venv .venv

### 4. Activate the virtual environment

**Windows PowerShell:**

.venv\Scripts\Activate.ps1

### 5. Install dependencies

Install the required Python packages used by the application.

python -m pip install -r requirements.txt


Additional dependencies, if required by the project, should be installed before running the application.

### 6. Run the application

python -m streamlit run app.py


The application will open in your browser, usually at:

`http://localhost:8501`

## Model Evaluation

The classification model was evaluated using a stratified 80:20 train-test split on a dataset containing 5,169 SMS messages.

 Evaluation Metric : Score 
 Accuracy : 98.26% 
 Precision : 97.48% 
 Recall : 88.55% 
 F1-Score : 92.80% 

### Confusion Matrix


                 Predicted
                Ham    Spam

Actual Ham       901      3
Actual Spam       15    116


## Limitations

- ScamSentry is an experimental SMS classification prototype, not a production-grade fraud detection system.
- Model predictions may produce false positives and false negatives.
- Model confidence scores should not be interpreted as calibrated probabilities of fraud.
- Users should independently verify suspicious messages before taking action.

## Future Improvements

- Improve classification performance on diverse and previously unseen SMS messages.
- Expand suspicious-pattern detection.
- Improve false-positive handling.
- Explore transformer-based NLP models.
- Enhance the user interface and reporting capabilities.

## Author

**Shakshi Gupta**

B.Tech Information Technology Student

- GitHub: [shakshigupta774-a11y](https://github.com/shakshigupta774-a11y)
- Project: [ScamSentry](https://github.com/shakshigupta774-a11y/ScamSentry)

---

*ScamSentry is developed as a learning project to explore machine learning, text classification, and rule-based SMS analysis.*