#!/usr/bin/env python3
"""
CodeAlpha Task 2: Phishing Awareness Training - interactive quiz.
Author: Bhaumik Manish Bisht
Run: python quiz.py
"""

QUESTIONS = [
    ("You get an email: 'Your bank account will be BLOCKED in 2 hours. Click here and enter your OTP.' What do you do?",
     ["Click quickly before it is blocked", "Ignore the link, open the bank app / call the bank yourself", "Reply asking if it is real"], 1,
     "Urgency + OTP request is a classic phishing pattern. Banks never ask for OTP."),
    ("Which URL is the real one?",
     ["https://www.paypa1-secure-login.com", "https://www.paypal.com", "https://paypal.verify-account.xyz"], 1,
     "Check the exact domain. Extra words and look-alike letters mean a fake site."),
    ("A 'company CEO' emails asking you to buy gift cards urgently and keep it secret. This is:",
     ["Normal urgent work", "Social engineering (impersonation)", "A test you must pass quickly"], 1,
     "Authority + urgency + secrecy is how attackers bypass normal verification."),
    ("What is the safest way to check a suspicious delivery SMS link?",
     ["Open the link in incognito mode", "Go to the courier's official app/website yourself", "Forward it to friends to check"], 1,
     "Never use the link in the message. Navigate to the official site yourself."),
    ("Which of these is a strong protection against phishing?",
     ["Same password everywhere so you remember it", "Two-factor authentication (2FA) + a password manager", "Writing passwords in a notebook photo"], 1,
     "2FA blocks most account takeovers even if a password is stolen."),
    ("An attachment named 'Invoice.pdf.exe' arrives from an unknown sender. You should:",
     ["Open it to see the invoice", "Delete it / report it without opening", "Rename it and open"], 1,
     "Double extensions hide executable malware. Unexpected attachments are a red flag."),
    ("A login page looks perfect but the address bar shows no padlock and a strange domain. You should:",
     ["Log in, design looks genuine", "Close it - design is easy to copy, the domain is what matters", "Enter a wrong password first to test"], 1,
     "Attackers copy logos and layout perfectly. Always verify the domain."),
    ("You already clicked a phishing link and entered your password. First step?",
     ["Wait and watch", "Change that password from the official site, enable 2FA, and inform IT/bank", "Delete the email only"], 1,
     "Act fast: change password, revoke sessions, enable 2FA, report it."),
]


def run_quiz(input_fn=input):
    score = 0
    print("=== Phishing Awareness Quiz (8 questions) ===\n")
    for i, (question, options, correct, explanation) in enumerate(QUESTIONS, 1):
        print(f"Q{i}. {question}")
        for j, option in enumerate(options, 1):
            print(f"   {j}. {option}")
        answer = input_fn("Your answer (1-3): ").strip()
        if answer == str(correct + 1):
            score += 1
            print("Correct!")
        else:
            print(f"Not quite. Correct answer: {correct + 1}. {options[correct]}")
        print(f"Why: {explanation}\n")
    print(f"Final score: {score}/{len(QUESTIONS)}")
    if score == len(QUESTIONS):
        print("Excellent - you are phishing-aware.")
    elif score >= 6:
        print("Good. Review the explanations you missed.")
    else:
        print("Please go through the presentation once more, then retry.")
    return score


if __name__ == "__main__":
    run_quiz()
