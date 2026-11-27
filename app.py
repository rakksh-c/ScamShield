from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

SUSPICIOUS_WORDS = [
    "urgent", "immediately", "verify",
    "password", "otp", "winner",
    "prize", "claim", "free",
    "bank", "blocked", "suspended",
    "click here", "limited time",
    "refund", "lottery", "gift",
    "investment", "guaranteed",
    "account locked", "kyc"
]

URL_PATTERN = r"(https?://\S+|www\.\S+)"


def analyze_message(message):

    score = 0
    findings = []

    text = message.lower()

    detected_words = [
        word for word in SUSPICIOUS_WORDS
        if word in text
    ]

    if detected_words:
        score += min(len(detected_words) * 10, 40)
        findings.append(
            "Suspicious words detected: "
            + ", ".join(detected_words)
        )

    urls = re.findall(URL_PATTERN, message, re.IGNORECASE)

    if urls:
        score += 20
        findings.append(
            f"Message contains {len(urls)} URL(s)."
        )

    urgency_words = [
        "now", "today", "immediately",
        "within minutes", "act fast"
    ]

    if any(word in text for word in urgency_words):
        score += 15
        findings.append("Urgency-related language detected.")

    financial_words = [
        "transfer", "send money", "payment",
        "upi", "pay now", "transaction"
    ]

    if any(word in text for word in financial_words):
        score += 15
        findings.append("Financial request indicators detected.")

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    if not findings:
        findings.append(
            "No predefined suspicious patterns were detected."
        )

    return {
        "score": score,
        "risk": risk,
        "findings": findings,
        "urls": urls
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "Message is required."}), 400

    message = data["message"].strip()

    if not message:
        return jsonify({"error": "Enter a message to analyze."}), 400

    if len(message) > 5000:
        return jsonify({
            "error": "Message is too long. Maximum 5000 characters."
        }), 400

    result = analyze_message(message)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)