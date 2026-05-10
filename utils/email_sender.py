import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import smtplib
from dotenv import load_dotenv
from config import Config
from utils.logger import get_logger

logger = get_logger(__name__)

load_dotenv()

def send_report(file_path: str)-> None:
    logger.info("Preparing email")

    msg = MIMEMultipart()
    msg["From"] = Config.SENDER
    msg["To"] = Config.RECIPIENT
    msg["Subject"] = "Sales Report"
    msg.attach(MIMEText("Please find the report attached.", "plain"))

    logger.info(f"Attaching report: {file_path}")
    with open(file_path, "rb") as f:
        attachment = MIMEBase("application", "octet-stream")
        attachment.set_payload(f.read())

    encoders.encode_base64(attachment)
    attachment.add_header("Content-Disposition", f"attachment; filename={os.path.basename(file_path)}")
    msg.attach(attachment)

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(Config.SENDER, Config.PASSWORD)
            server.sendmail(Config.SENDER, Config.RECIPIENT, msg.as_string())
        logger.info("Email sent successfully")
    except smtplib.SMTPException as e:
        logger.error(f"failed to send email: {e}")
        raise
    