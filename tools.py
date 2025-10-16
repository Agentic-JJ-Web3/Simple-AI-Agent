import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv
from crewai.tools import BaseTool  # Assuming from crewai.tools
load_dotenv()

class EmailTool(BaseTool):
    name: str = "Email Sender Tool"
    description: str = "Sends a styled HTML email with summary to multiple recipients."

    def _run(self, summary: str, recipients: str = None) -> str:
        # Build recipient list: You + friends, or override
        if not recipients:
            friends = os.getenv('FRIENDS_EMAILS', '')
            recipients = os.getenv('EMAIL_USER')
            if friends:
                recipients += ',' + friends.strip()

        recipient_list = [email.strip() for email in recipients.split(',') if '@' in email]
        if not recipient_list:
            return "Error: No valid recipients!"

        print(f"DEBUG: Sending to {recipient_list}")  # See in console

        msg = MIMEMultipart('alternative')
        msg['From'] = os.getenv('EMAIL_USER')
        msg['To'] = recipients  # Comma-separated for To field (Gmail shows all)
        msg['Subject'] = "Your Shared Tech Digest"

        # HTML styling: Agent provides base, we wrap for beauty
        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; color: #333;">
        <h2 style="color: #007BFF;">Hey Team! Latest Tech Update 🚀</h2>
        <p>Here's the styled summary with references:</p>
        {summary}  <!-- Agent's styled content here -->
        <hr>
        <p>Powered by your AI Crew. Share and discuss!</p>
        </body>
        </html>
        """
        msg.attach(MIMEText(html_body, 'html'))

        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(os.getenv('EMAIL_USER'), os.getenv('EMAIL_PASS'))
            text = msg.as_string()
            server.sendmail(os.getenv('EMAIL_USER'), recipient_list, text)
            server.quit()
            return f"Email sent successfully to {', '.join(recipient_list)}"
        except Exception as e:
            return f"Error sending email: {str(e)}"