#!/usr/bin/env python3
"""Builds Phishing_Awareness_Training.pptx (CodeAlpha Task 2).
Run: pip install python-pptx && python make_presentation.py"""
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

BG = RGBColor(0x0F, 0x17, 0x2A)
ACCENT = RGBColor(0x38, 0xBD, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xE2, 0xE8, 0xF0)

SLIDES = [
    ("Phishing Awareness Training", [
        "CodeAlpha Cyber Security Internship - Task 2",
        "By Bhaumik Manish Bisht",
        "Learn to spot phishing emails, fake websites and social engineering.",
    ]),
    ("What is Phishing?", [
        "A fraud where attackers pretend to be a trusted person or company.",
        "Goal: steal passwords, OTPs, card details or install malware.",
        "Delivered by email, SMS, WhatsApp, calls and fake websites.",
        "It attacks people, not computers - awareness is the defence.",
    ]),
    ("How to Recognise a Phishing Email / SMS", [
        "Urgency and threats: 'Account blocked in 2 hours!'",
        "Sender address that looks slightly wrong.",
        "Generic greeting: 'Dear customer' instead of your name.",
        "Unexpected attachment or a link asking you to log in / pay.",
        "Spelling mistakes and strange formatting.",
    ]),
    ("Fake Websites: Check the Domain", [
        "Attackers copy the real page design perfectly.",
        "Real: paypal.com   Fake: paypa1-secure-login.com",
        "Extra words, hyphens and odd endings (.xyz, .top) are red flags.",
        "No padlock (HTTPS) on a login/payment page = close it.",
        "Type the official address yourself; never trust message links.",
    ]),
    ("Social Engineering Tactics", [
        "Authority: pretending to be CEO, bank officer or police.",
        "Urgency: 'Do it now, do not tell anyone.'",
        "Fear: account block, legal action, parcel held.",
        "Greed: lottery, refund, job offer with a small 'fee'.",
        "Helpfulness: fake support asking for OTP to 'help' you.",
    ]),
    ("Real-World Examples", [
        "Bank KYC SMS asking for OTP through a link.",
        "Parcel delivery fee of Rs 25 through a fake payment page.",
        "CEO email asking for gift cards in secret.",
        "Internship offer asking for a refundable training fee.",
        "Full breakdowns: see phishing_examples.md in this repo.",
    ]),
    ("Best Practices: Stay Safe", [
        "Never share OTP, PIN, password or card details - with anyone.",
        "Enable two-factor authentication (2FA) on every account.",
        "Use a password manager - it will not autofill on fake sites.",
        "Verify requests through official app / known phone number.",
        "Keep software updated; report phishing instead of deleting quietly.",
    ]),
    ("If You Already Clicked", [
        "1. Change the password from the official website immediately.",
        "2. Enable 2FA and sign out all other sessions.",
        "3. Inform your bank / IT team the same day.",
        "4. Run an antivirus scan if you downloaded a file.",
        "5. Watch statements for unknown transactions.",
    ]),
    ("Interactive Quiz + Thank You", [
        "Test yourself: run  python quiz.py  (8 questions with explanations).",
        "Golden rule: Stop - Check the domain - Verify yourself.",
        "Thank you! Questions welcome.",
        "Bhaumik Manish Bisht | CodeAlpha Cyber Security Intern",
    ]),
]


def add_slide(prs, title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    bg = slide.background.fill
    bg.solid(); bg.fore_color.rgb = BG
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), prs.slide_width, Inches(0.08))
    bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
    box = slide.shapes.add_textbox(Inches(0.7), Inches(0.5), Inches(11.9), Inches(1))
    run = box.text_frame.paragraphs[0].add_run(); run.text = title
    run.font.size = Pt(36); run.font.bold = True; run.font.color.rgb = WHITE
    box = slide.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(5))
    frame = box.text_frame; frame.word_wrap = True
    for i, bullet in enumerate(bullets):
        para = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        para.space_after = Pt(16)
        run = para.add_run(); run.text = "-  " + bullet
        run.font.size = Pt(22); run.font.color.rgb = LIGHT


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.33), Inches(7.5)
    for title, bullets in SLIDES:
        add_slide(prs, title, bullets)
    prs.save("Phishing_Awareness_Training.pptx")
    print(f"Saved Phishing_Awareness_Training.pptx with {len(SLIDES)} slides")


if __name__ == "__main__":
    main()
