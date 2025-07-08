import smtplib
import ssl
from email.mime.text import MIMEText # Importar MIMEText

smtp_server = "smtp.gmail.com"
port = 587  # For starttls
sender_email = "vitorpolanski17@gmail.com"
password = "rgxm jpny dnxk fpjl"
receiver_email = "vitorpolanski17@gmail.com"

message_html = """
Subject: Olá de Python Puro!

Este é um email de teste enviado via script Python.
"""
# Usar MIMEText para garantir a codificação correta
# 'html' indica que o conteúdo é HTML
msg = MIMEText(message_html, 'html', 'utf-8')
msg['Subject'] = "Olá de Python Puro!"
msg['From'] = sender_email
msg['To'] = receiver_email

# Create a secure SSL context
context = ssl.create_default_context()

try:
    server = smtplib.SMTP(smtp_server, port)
    server.ehlo()
    server.starttls(context=context) # Secure the connection
    server.ehlo()
    server.login(sender_email, password)
    server.send_message(msg) # Usar send_message para objetos MIME
    print("Email enviado com sucesso!")
except Exception as e:
    print(f"Erro ao enviar email: {e}")
finally:
    if 'server' in locals() and server:
        server.quit()