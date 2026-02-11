import os
import boto3
from twilio.rest import Client
import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import List
from dotenv import load_dotenv

load_dotenv()

class AlertSystem:
    def __init__(self):
        # Email configuration
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")
        self.from_email = os.getenv("FROM_EMAIL", self.smtp_user)
        
        # Twilio configuration
        self.twilio_account_sid = os.getenv("TWILIO_ACCOUNT_SID", "")
        self.twilio_auth_token = os.getenv("TWILIO_AUTH_TOKEN", "")
        self.twilio_phone = os.getenv("TWILIO_PHONE_NUMBER", "")
        
        # AWS SNS configuration
        self.aws_region = os.getenv("AWS_REGION", "us-east-1")
        self.sns_topic_arn = os.getenv("SNS_TOPIC_ARN", "")
        
        # Initialize clients
        self.twilio_client = None
        self.sns_client = None
        
        if self.twilio_account_sid and self.twilio_auth_token:
            self.twilio_client = Client(self.twilio_account_sid, self.twilio_auth_token)
        
        if self.sns_topic_arn:
            self.sns_client = boto3.client('sns', region_name=self.aws_region)
    
    async def send_email_alert(self, to_emails: List[str], subject: str, body: str) -> dict:
        """Send email alert"""
        if not self.smtp_user or not self.smtp_password:
            return {"status": "error", "message": "Email not configured"}
        
        try:
            message = MIMEMultipart()
            message["From"] = self.from_email
            message["To"] = ", ".join(to_emails)
            message["Subject"] = subject
            
            message.attach(MIMEText(body, "html"))
            
            await aiosmtplib.send(
                message,
                hostname=self.smtp_host,
                port=self.smtp_port,
                username=self.smtp_user,
                password=self.smtp_password,
                start_tls=True
            )
            
            return {"status": "success", "message": f"Email sent to {len(to_emails)} recipients"}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def send_sms_alert(self, to_phone: str, message: str) -> dict:
        """Send SMS alert via Twilio"""
        if not self.twilio_client:
            return {"status": "error", "message": "Twilio not configured"}
        
        try:
            sms = self.twilio_client.messages.create(
                body=message,
                from_=self.twilio_phone,
                to=to_phone
            )
            return {"status": "success", "message": f"SMS sent: {sms.sid}"}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def send_sns_alert(self, message: str, subject: str = "Shadow Guardian Alert") -> dict:
        """Send alert via AWS SNS"""
        if not self.sns_client or not self.sns_topic_arn:
            return {"status": "error", "message": "AWS SNS not configured"}
        
        try:
            response = self.sns_client.publish(
                TopicArn=self.sns_topic_arn,
                Message=message,
                Subject=subject
            )
            return {"status": "success", "message": f"SNS published: {response['MessageId']}"}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    async def trigger_emergency_alert(self, anomaly_data: dict) -> dict:
        """Trigger all configured alert channels"""
        timestamp = datetime.utcnow().isoformat()
        severity = anomaly_data.get("severity", "HIGH")
        score = anomaly_data.get("anomaly_score", 0)
        
        subject = f"🚨 Shadow Guardian Alert - {severity} Severity"
        
        email_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; padding: 20px;">
            <h2 style="color: #dc2626;">⚠️ Dangerous Silence Detected</h2>
            <p><strong>Timestamp:</strong> {timestamp}</p>
            <p><strong>Severity:</strong> <span style="color: #dc2626;">{severity}</span></p>
            <p><strong>Anomaly Score:</strong> {score:.4f}</p>
            <p><strong>Description:</strong> {anomaly_data.get('description', 'Abnormal silence pattern detected')}</p>
            <hr>
            <p style="color: #666;">This is an automated alert from Shadow Guardian AI Safety System.</p>
            <p style="color: #666;">Please check the monitoring dashboard immediately.</p>
        </body>
        </html>
        """
        
        sms_body = f"🚨 Shadow Guardian Alert: {severity} severity anomaly detected at {timestamp}. Score: {score:.4f}. Check dashboard immediately."
        
        results = {
            "email": None,
            "sms": None,
            "sns": None
        }
        
        # Send email
        alert_emails = os.getenv("ALERT_EMAILS", "").split(",")
        if alert_emails and alert_emails[0]:
            results["email"] = await self.send_email_alert(alert_emails, subject, email_body)
        
        # Send SMS
        alert_phone = os.getenv("ALERT_PHONE", "")
        if alert_phone and self.twilio_client:
            results["sms"] = self.send_sms_alert(alert_phone, sms_body)
        
        # Send SNS
        if self.sns_client:
            results["sns"] = self.send_sns_alert(sms_body, subject)
        
        return results
