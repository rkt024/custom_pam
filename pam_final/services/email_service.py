import smtplib
from email.message import EmailMessage
from config import SMTP_SERVER, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD

def send_email(receivers, cc, subject, body, attachments):
    if not SMTP_USERNAME or not SMTP_PASSWORD:
        return False, "SMTP Credentials are not configured in .env file."
        
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = SMTP_USERNAME
    msg['To'] = receivers
    if cc:
        msg['Cc'] = cc

    signature = """

--
भूमि प्रशासन कार्यालय  
चावहिल, काठमाण्डौं

Land Administration Office  
Chabahil, Kathmandu

📞 Phone: [01-4822617, 01-4822618]
✉️ Email: chabahil@dolma.gov.np, bpkchabahil@dolma.gov.np
🌐 Website: https://chabahil.dolma.gov.np/office/chabahil"""
    final_body = f"{body}{signature}" if body else signature
    
    msg.set_content(final_body)

    for uploaded_file in attachments:
        file_data = uploaded_file.read()
        file_name = uploaded_file.name
        # Defaulting to octet-stream for simplicity, can be refined with mimetypes module if needed
        msg.add_attachment(file_data, maintype='application', subtype='octet-stream', filename=file_name)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
        return True, "Email sent successfully"
    except Exception as e:
        return False, str(e)
