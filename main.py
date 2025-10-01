import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Email configuration
sender_email = "xavierfingers@gmail.com"
receiver_email = "zaino2@educbe.ca"
password = ""  # Change to you`re password   # For Gmail: generate in account > security > app passwords

subject = "Test Email"
body = "Hello! This is a test email sent from Python."

# Create the email
msg = MIMEMultipart()
msg["From"] = sender_email
msg["To"] = receiver_email
msg["Subject"] = subject

msg.attach(MIMEText(body, "plain"))

try:
    # Connect to Gmail SMTP server
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, msg.as_string())
    server.quit()
    print("? Email sent successfully!")
except Exception as e:
    print("? Error:", e)

