import csv

def check_email(subject, body):
    text = (subject + " " + body).lower()
    score = 0
    reasons = []

    if "urgent" in text:
        score += 2
        reasons.append("Urgent word found")
    if "password" in text or "otp" in text:
        score += 3
        reasons.append("Asks for password/OTP")
    if "click" in text or "login here" in text or "click here" in text:
        score += 2
        reasons.append("Suspicious link")
    if "verify" in text:
        score += 1
        reasons.append("Asks to verify")

    if score >= 5:
        risk = "High"
    elif score >= 2:
        risk = "Medium"
    else:
        risk = "Low"

    return score, risk, reasons

with open("emails.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        score, risk, reasons = check_email(row['subject'], row['body'])
        print(f"ID {row['id']} | {row['subject']} | Score: {score} | Risk: {risk} | Reasons: {', '.join(reasons) if reasons else 'None'}")
