# (key, topic, question, recommendation)
QUESTIONS = [
 ("password","Passwords","Do you use a unique password for every important account?","Use a password manager and give each account its own long password."),
 ("mfa","Multi-factor authentication","Is multi-factor authentication on for your email and banking?","Turn on MFA, preferring an authenticator app or passkey."),
 ("updates","Software updates","Do your devices and apps update automatically?","Enable automatic updates."),
 ("phishing","Phishing","Do you check the sender and link before acting on a message?","Verify unexpected requests through a channel you already trust."),
 ("backup","Backups","Do you back up important files and test restoring them?","Keep a separate backup and test a restore."),
 ("wifi","Wi-Fi","Does your home Wi-Fi use WPA2 or WPA3 with a changed admin password?","Use WPA3 or WPA2 and change the router’s default password."),
 ("device","Device protection","Are your devices locked with a PIN and encrypted?","Set a screen lock and turn on device encryption."),
 ("account","Account security","Do you review account sign-ins and recovery details?","Check active sessions and recovery options every few months."),
]
ANSWERS = [("2","Yes, always"),("1","Partly"),("0","No or not sure")]
def evaluate(data):
    if any(data.get(k) not in ("0","1","2") for k, *_ in QUESTIONS):
        return None
    score = round(sum(int(data[k]) for k, *_ in QUESTIONS) * 100 / 16)
    gaps = [k for k in sorted((q[0] for q in QUESTIONS), key=lambda k: data[k]) if data[k] != "2"]
    return score, gaps
def risk(score):
    return "Lower risk" if score >= 80 else "Moderate risk" if score >= 50 else "High risk"
