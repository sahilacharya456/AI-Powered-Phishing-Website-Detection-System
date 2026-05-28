# import sys
# import os
# import joblib
# from feature_extraction.url_features import extract_url_features

# # Fix path to load model/scaler correctly from project root
# model = joblib.load(os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl"))
# scaler = joblib.load(os.path.join(os.path.dirname(__file__), "..", "model", "scaler.pkl"))

# def predict_url(url):
#     features = extract_url_features(url)
#     X = scaler.transform([list(features.values())])
#     prediction = model.predict(X)[0]
#     return "🚨 Phishing Detected!" if prediction == 1 else "✅ Legitimate"








import sys
import os
import joblib
from datetime import datetime
from feature_extraction.url_features import extract_url_features

# Load model and scaler
model = joblib.load(os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl"))
scaler = joblib.load(os.path.join(os.path.dirname(__file__), "..", "model", "scaler.pkl"))

# Logging function
# def log_prediction(url, label, confidence):
#     log_path = os.path.join(os.path.dirname(__file__), "..", "logs", "predictions.csv")
#     os.makedirs(os.path.dirname(log_path), exist_ok=True)
    
#     with open(log_path, "a") as f:
#         f.write(f"{datetime.now()},{url},{label},{confidence:.2f}\n")



def log_prediction(url, label, confidence):
    file_path = "prediction_log.csv"
    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", encoding="utf-8") as f:
        if not file_exists:
            f.write("timestamp,url,label,confidence\n")
        f.write(f"{datetime.now()},{url},{label},{confidence:.2f}\n")





# # Prediction function
# def predict_url(url):
#     features = extract_url_features(url)
#     X = scaler.transform([list(features.values())])
#     prediction = model.predict(X)[0]
#     confidence = model.predict_proba(X)[0][1]  # Probability of phishing (label 1)

#     # label = "🚨 Phishing" if prediction == 1 else "✅ Legitimate"
#     label = "🚨 Phishing" if prediction > 0.5 else "✅ Legitimate"

#     result = f"{label} (Confidence: {confidence*100:.2f}%)"

#     log_prediction(url, label, confidence*100)
#     return result




# Prediction function (updated)
def predict_url(url):
    # Extract features and scale them
    features = extract_url_features(url)
    X = scaler.transform([list(features.values())])

    # Get prediction and probability
    prediction = model.predict(X)[0]  # returns 0 or 1
    confidence = model.predict_proba(X)[0][1]  # Probability of phishing (label 1)

    # Assign label based on predicted class
    label = "🚨 Phishing" if prediction == 1 else "✅ Legitimate"

    # Debug logging
    print(f"URL: {url}")
    print(f"Predicted Class: {prediction}")
    print(f"Phishing Confidence: {confidence*100:.2f}%")
    print(f"Label Assigned: {label}")

    # Format result string
    result = f"{label} (Confidence: {confidence*100:.2f}%)"

    # Log result to file
    log_prediction(url, label, confidence*100)

    return result
