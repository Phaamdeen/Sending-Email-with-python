# Sending-Email-with-python
# Python Email Sender with HTML Templates
This project is a simple Python application that sends HTML-based emails using Gmail’s SMTP service. It demonstrates how to create dynamic email content with templates and securely send emails using SSL.


# Features
Sends emails using Gmail SMTP (SSL)
Supports HTML email templates
Uses Python’s built-in libraries (no external dependencies)
Dynamic content insertion using string.Template
Secure authentication with Gmail App Passwords

# Technologies Used

Python 3
smtplib – for sending emails via SMTP
email.message.EmailMessage – for constructing the email
string.Template – for HTML templating
pathlib – for reading template files

# How It Works

The HTML email template is loaded from the templates/index.html file.
Dynamic values (such as the recipient’s name) are injected into the template.
An email message is created using EmailMessage.
The script connects securely to Gmail’s SMTP server using SSL.
The email is sent to the recipient.

 # Usage

Clone the repository
Create an HTML file inside the templates folder
Update the sender email and recipient email
Generate a Gmail App Password
Run the script: python main.py
If successful, you’ll see: All good boss

# Example Use Cases

Automated notifications
Welcome emails
Newsletter systems
Password reset emails
Learning SMTP and email automation in Python

# Author

Phaamdeen
