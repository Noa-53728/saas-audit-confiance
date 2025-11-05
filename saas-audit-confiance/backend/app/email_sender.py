from .config import SENDGRID_API_KEY, SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, EMAIL_FROM
import smtplib
from email.message import EmailMessage
import requests

def send_magic_link(email: str, link: str):
    subject = 'Your magic login link'
    body = f'Click this link to login: {link}\n\nLink valid for 15 minutes.'
    if SENDGRID_API_KEY:
        # simple SendGrid API call
        url = 'https://api.sendgrid.com/v3/mail/send'
        payload = {
            'personalizations': [{'to': [{'email': email}]}],
            'from': {'email': EMAIL_FROM},
            'subject': subject,
            'content': [{'type': 'text/plain', 'value': body}]
        }
        headers = {'Authorization': f'Bearer {SENDGRID_API_KEY}', 'Content-Type': 'application/json'}
        r = requests.post(url, json=payload, headers=headers, timeout=10)
        r.raise_for_status()
        return True
    elif SMTP_HOST and SMTP_USER:
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = subject
        msg['From'] = EMAIL_FROM
        msg['To'] = email
        s = smtplib.SMTP(SMTP_HOST, SMTP_PORT or 587)
        s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
        s.quit()
        return True
    else:
        raise Exception('No email provider configured')
