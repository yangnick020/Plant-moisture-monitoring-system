import smtplib
from email.message import EmailMessage

from_email = "1246476813@qq.com"
from_pwd = "segwjpagcyjdbaec"
to_email = "1246476813@qq.com"

msg = EmailMessage()
msg.set_content("Tested: Ras emil launched successfully!")
msg["From"] = from_email
msg["To"] = to_email
msg["Subject"] = "Plant Sensor Test Email"

try:
    server = smtplib.SMTP_SSL("smtp.qq.com", 465)
    server.login(from_email, from_pwd)
    server.send_message(msg)
    print(" Email launched successfully! Please check your QQ mail inbox")
    server.quit()
except Exception as e:
    print(f" Email launched unsucessfully, wrong informaiton: {e}")

