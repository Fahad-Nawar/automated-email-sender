def send_email(email):
    try:
        msg = EmailMessage()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = email
        msg["Subject"] = subject

        # تخصيص الرسالة لكل إيميل
        personalized_body = f"Dear {email},\n\n{body}"
        msg.set_content(personalized_body)
        msg.add_alternative(html_body, subtype="html")

        # إرفاق السيرة الذاتية
        attach_cv(msg)

        # إرسال الرسالة
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
            logging.info(f"✔ Sent to: {email}")
            print(f"✔ Sent to: {email}")
    except Exception as e:
        logging.error(f"Failed to send to {email} | Error: {e}")
        print(f"✖ Failed to send to {email} | Error: {e}")