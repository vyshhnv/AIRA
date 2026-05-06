import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


# --------------------------
# GENERATE SUBJECT
# --------------------------
def generate_subject(lead):
    score = lead.get("score")

    if score == "HOT":
        return "Your best-fit course at ABC Institute 🎯"
    elif score == "WARM":
        return "Let’s help you choose the right course"
    return "Course guidance from ABC Institute"


# --------------------------
# GENERATE MESSAGE (HTML)
# --------------------------
def generate_message(lead):
    name = lead.get("name") or "there"
    score = lead.get("score")

    if score == "HOT":
        body = f"""
        <p>Hi <b>{name}</b>,</p>

        <p>Thanks for your interest in <b>ABC Institute</b>.</p>

        <p>Based on your profile, we’ve identified a course that aligns well with your career goals.</p>

        <p>Our team can guide you step-by-step to get started quickly.</p>

        <p style="margin-top:20px;">
        👉 <b>Reply to this email</b> and we’ll help you with the next steps.
        </p>
        """

    elif score == "WARM":
        body = f"""
        <p>Hi <b>{name}</b>,</p>

        <p>We noticed you're exploring courses at <b>ABC Institute</b>.</p>

        <p>If you're unsure which path is right for you, we can help you choose based on your goals.</p>

        <p style="margin-top:20px;">
        👉 Just reply to this email and we’ll guide you.
        </p>
        """

    else:
        body = f"""
        <p>Hi <b>{name}</b>,</p>

        <p>Thank you for checking out <b>ABC Institute</b>.</p>

        <p>If you need help understanding courses or career options, feel free to reach out anytime.</p>

        <p style="margin-top:20px;">
        👉 We're here to help you get started.
        </p>
        """

    return f"""
    <html>
    <body style="font-family:Arial; line-height:1.6; color:#333;">
        {body}

        <br>
        <p>Best regards,<br>
        <b>ABC Institute</b><br>
        Admissions Team</p>
    </body>
    </html>
    """


# --------------------------
# SEND EMAIL (ROBUST)
# --------------------------
def send_email(to_email, message, lead=None):
    try:
        sender = os.getenv("EMAIL_USER")
        password = os.getenv("EMAIL_PASS")

        if not sender or not password:
            raise ValueError("Email credentials missing in .env")

        msg = MIMEMultipart("alternative")
        msg["Subject"] = generate_subject(lead or {})
        msg["From"] = sender
        msg["To"] = to_email

        msg.attach(MIMEText(message, "html"))

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, to_email, msg.as_string())

        print(f"✅ Email sent to {to_email}")

    except Exception as e:
        print(f"❌ Email error: {e}")