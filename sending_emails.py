
import smtplib
from email.message import EmailMessage
from string import Template
from pathlib import Path

html = Template(Path('../PythonProject1/templates/index.html').read_text())
email = EmailMessage()
email['From'] = 'sender_name'
email['to'] = 'Enter_reciever_email'
email['Subject'] = 'you won $1,000,000'

email.set_content(html.substitute(name= 'TinTin'))

with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:

    smtp.login('EMAIL_ADDRESS', 'EMAIL_PASSWORD')
    smtp.send_message(email)
    print('All good boss')
