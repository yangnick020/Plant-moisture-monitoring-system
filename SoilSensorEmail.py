import RPi.GPIO as GPIO
import time
import smtplib
from email.message import EmailMessage
from datetime import datetime

FROM_EMAIL = "1246476813@qq.com"
FROM_PWD = "segwjpagcyjdbaec"
TO_EMAIL = "1246476813@qq.com"

CHANNEL = 4
GPIO.setmode(GPIO.BCM)
GPIO.setup(CHANNEL, GPIO.IN)

def send_email(status):
    msg = EmailMessage()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = f" [Plant monitoring report]\n Time: {now}\nStatus: {status}"
    msg.set_content(body)
    msg["From"] = FROM_EMAIL
    msg["To"] = TO_EMAIL
    msg["Subject"] = "Plant moisture notification"

    try:
        server = smtplib.SMTP_SSL("smtp.qq.com", 465)
        server.login(FROM_EMAIL, FROM_PWD)
        server.send_message(msg)
        server.quit()
        print(f" Email launched successfully: {status}")
    except Exceptioin as e:
        print(f" Email launched unsuccesfully: {e}")

def check_moisture():
    if GPIO.input(CHANNEL):
        return " Soil is dry, please water! "
    else:
        return " Soil's moisture's ordinary, don't need to water. "
if __name__ == "__main__":
    try:
        print(" Plant monitoring system has started, monitoring for every 6 hours...")
        while True:
            status = check_moisture()
            send_email(status)
            print("Waiting for next test 4 hours later...")
            time.sleep(4 * 3600)
    except KeyboardInterrupt:
        print("\nProgram has finished, cleaning GPIO...")
        GPIO.cleanup()
