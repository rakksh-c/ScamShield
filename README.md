# ScamShield – Message Security Analyzer

ScamShield is a small web application I built to check suspicious messages and identify possible scam-related signs. It looks for things like suspicious words, links, urgent requests and money-related phrases, then gives the message a risk score.

I built this project using Python and Flask, along with HTML, CSS and JavaScript for the frontend.

## Why I Built This

Scam messages are becoming common through SMS, email and other messaging platforms. Many of them try to make people act quickly or share sensitive information. I wanted to build a simple tool that could help users notice some of these warning signs before trusting a message.

## What It Does

- Allows users to paste a message for analysis.
- Checks for suspicious keywords and phrases.
- Detects URLs present in the message.
- Identifies urgency-related language.
- Checks for money-related requests.
- Calculates a risk score out of 100.
- Displays a LOW, MEDIUM or HIGH risk level.
- Shows the indicators found in the message.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

## How It Works

The user enters a message into the website. The message is sent to the Flask backend, where it is checked against a set of predefined scam-related patterns and indicators. Based on the detected indicators, the application calculates a score and displays the results on the webpage.

## Running the Project

**1. Clone the repository**

```bash
git clone https://github.com/rakksh-c/ScamShield.git
```

**2. Open the project folder**

```bash
cd ScamShield
```

**3. Install the required packages**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

**5. Open your browser and visit**

http://127.0.0.1:5000

## Project Structure

```text
ScamShield/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## What I Learned

While building this project, I got hands-on experience connecting a Flask backend with a frontend, handling requests using JavaScript, working with Python logic and organizing files in a web application.

## Future Improvements

I would like to improve the project by adding machine learning-based message classification, better URL analysis and more scam detection patterns.

## Note

This project uses rule-based analysis for educational purposes. Its results are estimates and should not be treated as a guarantee that a message is safe or fraudulent.

---

**Built by Rakshitha C**  
AI & Data Science Engineering Student