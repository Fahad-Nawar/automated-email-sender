import smtplib
import time
import logging
from email.message import EmailMessage
from attach_cv import attach_file

# ************************************
# دالة لتحديد خادم SMTP بناءً على البريد الإلكتروني
# ************************************

def get_smtp_settings(email):
    """ دالة لتحديد الخادم والبورت بناءً على البريد الإلكتروني """
    domain = email.split('@')[1]  # استخراج اسم النطاق بعد @

    # إعدادات الخوادم لكل بريد إلكتروني
    if domain == "gmail.com":
        return "smtp.gmail.com", 587  # خادم Gmail
    elif domain == "outlook.com" or domain == "hotmail.com":
        return "smtp-mail.outlook.com", 587  # خادم Outlook/Hotmail
    elif domain == "yahoo.com":
        return "smtp.mail.yahoo.com", 587  # خادم Yahoo
    elif domain == "icloud.com" or domain == "me.com":
        return "smtp.mail.me.com", 587  # خادم iCloud
    elif domain == "yandex.com":
        return "smtp.yandex.com", 587  # خادم Yandex
    elif domain == "mail.com":
        return "smtp.mail.com", 587  # خادم Mail.com
    else:
        raise ValueError("Unsupported email domain.")  # إذا كان النطاق غير مدعوم

# ************************************
# دالة لإعداد البريد الإلكتروني
# ************************************

def configure_email():
    """ دالة لإعداد البريد الإلكتروني وإعدادات السيرفر """
    email = input("Enter your email: ")  # طلب الإيميل من المستخدم
    password = input("Enter your password: ")  # طلب كلمة المرور من المستخدم

    try:
        # تحديد خادم SMTP بناءً على البريد الإلكتروني
        smtp_server, smtp_port = get_smtp_settings(email)

        print(f"SMTP Server: {smtp_server}")
        print(f"SMTP Port: {smtp_port}")

        # تحديث المتغيرات في ملف الإعدادات (email_config.py) باستخدام المدخلات
        global EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_SERVER, SMTP_PORT
        EMAIL_ADDRESS = email
        EMAIL_PASSWORD = password
        SMTP_SERVER = smtp_server
        SMTP_PORT = smtp_port

        return smtp_server, smtp_port
    except ValueError as e:
        print(f"Error: {e}")
        return None, None

# ************************************
# إعداد السجلات (Logging)
# ************************************
logging.basicConfig(filename="email_sending.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# دالة قراءة الإيميلات من ملف email_list.txt
def get_email_list(filename):
    try:
        with open(filename, "r") as f:
            emails = [line.strip() for line in f if line.strip()]
        return emails
    except Exception as e:
        logging.error(f"Error reading email list: {e}")
        raise

def send_email(email, file_path=None):
    try:
        msg = EmailMessage()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = email
        msg["Subject"] = "Job Application"
        msg.set_content(
            "Hello,\n\n"
            "I hope this message finds you well.\n\n"
            "Please find my CV attached for your review.\n\n"
            "Best regards."
        )

        if file_path:
            attach_file(msg, file_path)

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
            logging.info(f"✔ Sent to: {email}")
            print(f"✔ Sent to: {email}")

    except smtplib.SMTPAuthenticationError as e:
        logging.error(f"Authentication failed for {email}: {e}")
        print(f"✖ Authentication failed for {email}: {e}")
    except Exception as e:
        logging.error(f"Failed to send to {email} | Error: {e}")
        print(f"✖ Failed to send to {email} | Error: {e}")
        
def main():
    emails = get_email_list("email_list.txt")

    smtp_server, smtp_port = configure_email()
    if not smtp_server:
        print("Failed to configure email. Exiting.")
        return

    attach_choice = input("Do you want to attach a file? (yes/no): ").strip().lower()

    file_path = None
    if attach_choice in ["yes", "y"]:
        file_path = input("Enter the file path: ").strip().strip('"')

    print("Start sending emails...\n")

    for email in emails:
        send_email(email, file_path)
        time.sleep(12)

    logging.info("All emails have been sent.")
    print("\nDone.")

if __name__ == "__main__":
    main()