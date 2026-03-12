import ssl
import smtplib

from email.message import EmailMessage
from ssl import create_default_context
from string import Template
from pathlib import Path
from csv import DictReader


def send_email(email_senders_file, email_receivers_file):

    try:
        # Read sender details
        with open(email_senders_file, 'r') as file:
            reader1 = DictReader(file)
            senders = list(reader1)

        # Read receiver details
        with open(email_receivers_file, 'r') as file:
            reader2 = DictReader(file)
            receivers = list(reader2)

        # Read HTML template once
        html = Template(Path("sample.html").read_text())

        for sender in senders:

            email_sender = sender.get('email_sender')
            email_acc_password = sender.get('password')
            subject = sender.get('email_subject')

            for receiver in receivers:

                name = receiver.get('name')
                receivers_email = receiver.get('email_receiver')

                email = EmailMessage()
                email["From"] = email_sender
                email["To"] = receivers_email
                email["Subject"] = subject

                email.set_content(html.substitute({"name": name}), 'html')
               

                context = ssl._create_unverified_context()

                with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
                    smtp.ehlo()
                    smtp.login(email_sender, email_acc_password)
                    smtp.send_message(email)

                print("Email sent to:", receivers_email)

    except Exception as err:
        print("Something went wrong")
        print(err)


send_email('email_senders.csv', 'email_receivers.csv')