#!/usr/bin/env python3
"""
Voxcentra HTML Email Sender
Send HTML emails via Gmail SMTP

Requirements:
- Gmail account with App Password enabled
- HTML email template file
"""

import smtplib
import os
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
import logging
from typing import Optional, List

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Install with: pip install python-dotenv")
    print("Falling back to system environment variables...")


class GmailSender:
    """Gmail SMTP email sender for HTML emails"""
    
    def __init__(self, email: str, password: str, smtp_server: str = None, smtp_port: int = None):
        """
        Initialize Gmail sender
        
        Args:
            email: Gmail address (e.g., voxcentra@gmail.com)
            password: Gmail App Password (not regular password)
            smtp_server: SMTP server (defaults to smtp.gmail.com)
            smtp_port: SMTP port (defaults to 587)
        """
        self.email = email
        self.password = password
        self.smtp_server = smtp_server or os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = smtp_port or int(os.getenv('SMTP_PORT', '587'))
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def load_html_template(self, html_file_path: str, template_vars: dict = None) -> str:
        """
        Load HTML template from file and replace template variables
        
        Args:
            html_file_path: Path to HTML file
            template_vars: Dictionary of template variables to replace
            
        Returns:
            HTML content as string with variables replaced
            
        Raises:
            FileNotFoundError: If HTML file doesn't exist
        """
        try:
            with open(html_file_path, 'r', encoding='utf-8') as file:
                html_content = file.read()
            
            # Replace template variables if provided
            if template_vars:
                for key, value in template_vars.items():
                    placeholder = f"{{{{{key}}}}}"
                    html_content = html_content.replace(placeholder, str(value))
                    
            return html_content
        except FileNotFoundError:
            self.logger.error(f"HTML file not found: {html_file_path}")
            raise
        except Exception as e:
            self.logger.error(f"Error reading HTML file: {e}")
            raise
    
    def send_html_email(
        self,
        to_emails: List[str],
        subject: str,
        html_content: str,
        plain_text: Optional[str] = None,
        attachments: Optional[List[str]] = None
    ) -> bool:
        """
        Send HTML email via Gmail SMTP
        
        Args:
            to_emails: List of recipient email addresses
            subject: Email subject line
            html_content: HTML content of the email
            plain_text: Optional plain text version
            attachments: Optional list of file paths to attach
            
        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            # Create message container - using 'related' for embedded images
            msg = MIMEMultipart('related')
            msg['From'] = self.email
            msg['To'] = ', '.join(to_emails)
            msg['Subject'] = subject
            
            # Create alternative container for HTML and plain text
            msg_alternative = MIMEMultipart('alternative')
            
            # Create comprehensive plain text version if not provided
            if plain_text is None:
                plain_text = f"""
Welcome to Voxcentra!

Thank you for reaching out to us! We're excited about the possibility of bringing your vision to life through our cutting-edge AI filmmaking and visual storytelling solutions.

We harness state-of-the-art technology to produce cinematic experiences that were previously impossible, time-consuming, or prohibitively expensive.

Let's Build Your World Together

Simply reply to this email with details about your project so we can better understand your vision and provide you with a tailored approach.

Please include in your reply:
- Project Description: A detailed overview of what you're looking to create
- Visual Style: Photorealistic, stylized, animated, or specific aesthetic preferences
- Scope & Duration: Estimated length and complexity of your project
- Timeline: When you'd like to start and your ideal completion date
- Budget Range: Your approximate budget or investment level
- Inspiration: Any reference materials, examples, or similar work you admire

Ready to explore the possibilities?

Once we review your project details, we'll schedule a personalized conference call to dive deeper into your vision and discuss how we can bring it to life.

Reply to: voxcentra@gmail.com

---
Voxcentra
AI Filmmaking & Visual Storytelling
Website: https://voxcentra.com/
LinkedIn: https://www.linkedin.com/company/voxcentra
Instagram: https://www.instagram.com/voxcentra/
X: https://x.com/voxcentra

Build your world with us.
                """
            
            # Create the plain-text and HTML version of your message
            part1 = MIMEText(plain_text, 'plain', 'utf-8')
            part2 = MIMEText(html_content, 'html', 'utf-8')
            
            # Add HTML/plain-text parts to alternative container
            msg_alternative.attach(part1)
            msg_alternative.attach(part2)
            
            # Attach the alternative container to main message
            msg.attach(msg_alternative)
            
            # Add attachments if provided
            if attachments:
                for file_path in attachments:
                    if os.path.isfile(file_path):
                        self._attach_file(msg, file_path)
                    else:
                        self.logger.warning(f"Attachment file not found: {file_path}")
            
            # Add logo as embedded image
            logo_path = os.path.join(os.path.dirname(__file__), 'images', 'logotype-no-bg.png')
            if os.path.exists(logo_path):
                self._attach_image(msg, logo_path, 'logotype')
            else:
                self.logger.warning(f"Logo file not found: {logo_path}")
            
            # Add footer logo as embedded image
            footer_logo_path = os.path.join(os.path.dirname(__file__), 'images', 'logo-final.png')
            if os.path.exists(footer_logo_path):
                self._attach_image(msg, footer_logo_path, 'footer_logo')
            else:
                self.logger.warning(f"Footer logo file not found: {footer_logo_path}")
            
            # Add AI banner image as embedded image
            ai_banner_path = os.path.join(os.path.dirname(__file__), 'images', 'ai-banner.jpg')
            if os.path.exists(ai_banner_path):
                self._attach_image(msg, ai_banner_path, 'ai_banner')
            else:
                self.logger.warning(f"AI banner file not found: {ai_banner_path}")
            
            # Create SMTP session
            self.logger.info("Connecting to Gmail SMTP server...")
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()  # Enable security
            server.login(self.email, self.password)
            
            # Send email
            self.logger.info(f"Sending email to: {', '.join(to_emails)}")
            text = msg.as_string()
            server.sendmail(self.email, to_emails, text)
            server.quit()
            
            self.logger.info("Email sent successfully!")
            return True
            
        except smtplib.SMTPAuthenticationError:
            self.logger.error("SMTP Authentication failed. Check your email and App Password.")
            return False
        except smtplib.SMTPRecipientsRefused:
            self.logger.error("Recipients refused. Check email addresses.")
            return False
        except smtplib.SMTPServerDisconnected:
            self.logger.error("SMTP server disconnected unexpectedly.")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")
            return False
    
    def _attach_image(self, msg: MIMEMultipart, image_path: str, cid: str):
        """
        Attach an image to the email message with Content-ID for embedding
        
        Args:
            msg: MIMEMultipart message object
            image_path: Path to image file to attach
            cid: Content-ID for referencing in HTML (without 'cid:' prefix)
        """
        try:
            with open(image_path, "rb") as image:
                from email.mime.image import MIMEImage
                img_data = image.read()
                image_mime = MIMEImage(img_data)
                image_mime.add_header('Content-ID', f'<{cid}>')
                image_mime.add_header('Content-Disposition', 'inline', filename=os.path.basename(image_path))
                msg.attach(image_mime)
                self.logger.info(f"Embedded image: {image_path} as cid:{cid}")
        except Exception as e:
            self.logger.error(f"Error embedding image {image_path}: {e}")
    
    def _attach_file(self, msg: MIMEMultipart, file_path: str):
        """
        Attach a file to the email message
        
        Args:
            msg: MIMEMultipart message object
            file_path: Path to file to attach
        """
        try:
            with open(file_path, "rb") as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
            
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                f"attachment; filename= {os.path.basename(file_path)}"
            )
            msg.attach(part)
            self.logger.info(f"Attached file: {file_path}")
        except Exception as e:
            self.logger.error(f"Error attaching file {file_path}: {e}")
    
    def send_template_email(
        self,
        to_emails: List[str],
        subject: str,
        html_template_path: str,
        template_vars: dict = None,
        attachments: Optional[List[str]] = None
    ) -> bool:
        """
        Send email using HTML template file with variable replacement
        
        Args:
            to_emails: List of recipient email addresses
            subject: Email subject line
            html_template_path: Path to HTML template file
            template_vars: Dictionary of template variables to replace
            attachments: Optional list of file paths to attach
            
        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            html_content = self.load_html_template(html_template_path, template_vars)
            return self.send_html_email(to_emails, subject, html_content, attachments=attachments)
        except Exception as e:
            self.logger.error(f"Error sending template email: {e}")
            return False
    
    def generate_template_vars(
        self,
        client_name: str,
        service_interest: str = "visual content"
    ) -> dict:
        """
        Generate template variables for personalized emails
        
        Args:
            client_name: Name of the client/lead
            service_interest: Primary service they're interested in
            
        Returns:
            Dictionary of template variables
        """
        # Extract only the first name from the full name
        first_name = client_name.split()[0] if client_name else "there"
        
        # Normalize service interest
        service_interest_lower = service_interest.lower()
        
        # Check if service interest is "other" or should be hidden
        show_service_interest = (
            service_interest_lower not in ['other', 'others', 'n/a', 'na', ''] and
            service_interest.strip() != ''
        )
        
        # Debug logging
        self.logger.info(f"Service interest received: '{service_interest}'")
        self.logger.info(f"Service interest normalized: '{service_interest_lower}'")
        self.logger.info(f"Show service interest: {show_service_interest}")
        
        # Generate service interest section
        if show_service_interest:
            service_interest_section = f"""
            <div class="intro-text">
                Based on your interest in <strong>{service_interest}</strong>, we'd love to learn more about your specific project requirements.
            </div>
            """
        else:
            service_interest_section = """
            <div class="intro-text">
                We'd love to learn more about your specific project requirements.
            </div>
            """
        
        # Define service highlights (keep for potential future use)
        service_highlights = {
            'FILMMAKING_HIGHLIGHT': 'highlighted' if 'film' in service_interest_lower else '',
            'ANIMATION_HIGHLIGHT': 'highlighted' if 'animation' in service_interest_lower else '',
            'MOTION_GRAPHICS_HIGHLIGHT': 'highlighted' if 'motion' in service_interest_lower or 'graphic' in service_interest_lower else '',
            'CGI_HIGHLIGHT': 'highlighted' if 'cgi' in service_interest_lower or 'vfx' in service_interest_lower or 'visual effect' in service_interest_lower else '',
            'MUSIC_VIDEO_HIGHLIGHT': 'highlighted' if 'music' in service_interest_lower else '',
            'PRODUCT_VIDEO_HIGHLIGHT': 'highlighted' if 'product' in service_interest_lower else '',
            'SOCIAL_MEDIA_HIGHLIGHT': 'highlighted' if 'social' in service_interest_lower else '',
            'CORPORATE_HIGHLIGHT': 'highlighted' if 'corporate' in service_interest_lower else ''
        }
        
        # Template variables - use first name only for the greeting
        template_vars = {
            'CLIENT_NAME': first_name,
            'CLIENT_FULL_NAME': client_name,
            'SERVICE_INTEREST': service_interest,
            'SERVICE_INTEREST_SECTION': service_interest_section,
            **service_highlights
        }
        
        return template_vars


def main():
    """
    Main function for command-line usage
    """
    # Configuration - Load from .env file or environment variables
    SENDER_EMAIL = os.getenv('SENDER_EMAIL', 'voxcentra@gmail.com')
    SENDER_PASSWORD = os.getenv('GMAIL_APP_PASSWORD')
    
    # Client information (can be overridden via environment variables for testing)
    client_name = os.getenv('CLIENT_NAME', 'Charles')
    client_email = os.getenv('CLIENT_EMAIL', 'charlesbueso@gmail.com')
    service_interest = os.getenv('SERVICE_INTEREST', 'filmmaking and animation')
    
    # Recipients configuration
    recipients = [client_email]
    
    # Email configuration
    first_name = client_name.split()[0] if client_name else "there"
    subject = os.getenv('EMAIL_SUBJECT', f'Welcome to Voxcentra, {first_name}! Let\'s Build Your World Together')
    html_template = os.getenv('HTML_TEMPLATE_PATH', 'email.html')
    
    # Check if password is provided
    if not SENDER_PASSWORD:
        print("Error: Gmail App Password not found!")
        print("Please set the GMAIL_APP_PASSWORD in your .env file or environment variable.")
        print("Example in .env file:")
        print('GMAIL_APP_PASSWORD="your-app-password-here"')
        print("Or set environment variable:")
        print("$env:GMAIL_APP_PASSWORD='your-app-password-here'")
        sys.exit(1)
    
    # Check if HTML template exists
    if not os.path.exists(html_template):
        print(f"Error: HTML template file '{html_template}' not found!")
        print("Please ensure the email.html file is in the same directory.")
        sys.exit(1)
    
    # Create sender instance
    gmail_sender = GmailSender(SENDER_EMAIL, SENDER_PASSWORD)
    
    # Generate template variables
    template_vars = gmail_sender.generate_template_vars(
        client_name=client_name,
        service_interest=service_interest
    )
    
    # Send the email
    print(f"Sending personalized email from {SENDER_EMAIL} to {client_email}...")
    print(f"Client: {client_name}")
    print(f"Service Interest: {service_interest}")
    print(f"Subject: {subject}")
    
    success = gmail_sender.send_template_email(
        to_emails=recipients,
        subject=subject,
        html_template_path=html_template,
        template_vars=template_vars
    )
    
    if success:
        print("✅ Personalized email sent successfully!")
        print(f"📧 Sent to: {client_email}")
        print(f"👤 Personalized for: {client_name}")
        print(f"🎯 Highlighted service: {service_interest}")
    else:
        print("❌ Failed to send email. Check the logs for details.")
        sys.exit(1)


def send_lead_email(client_name: str, client_email: str, service_interest: str = "visual content", apple_compatible: bool = False, outlook_compatible: bool = False):
    """
    Convenience function to send email to a lead with custom parameters
    
    Args:
        client_name: Name of the client/lead
        client_email: Email address of the client
        service_interest: Service they're interested in
        apple_compatible: Use Apple Mail compatible template
        outlook_compatible: Use Outlook compatible template (overrides apple_compatible)
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    # Load configuration
    SENDER_EMAIL = os.getenv('SENDER_EMAIL', 'voxcentra@gmail.com')
    SENDER_PASSWORD = os.getenv('GMAIL_APP_PASSWORD')
    
    if not SENDER_PASSWORD:
        print("Error: Gmail App Password not found!")
        return False
    
    # Create sender
    gmail_sender = GmailSender(SENDER_EMAIL, SENDER_PASSWORD)
    
    # Generate template variables
    template_vars = gmail_sender.generate_template_vars(
        client_name=client_name,
        service_interest=service_interest
    )
    
    # Email configuration
    first_name = client_name.split()[0] if client_name else "there"
    subject = f"Welcome to Voxcentra, {first_name}! Let's Build Your World Together"
    
    # Choose template based on compatibility mode
    if outlook_compatible:
        html_template = 'email-outlook-compatible.html'
        print(f"🔧 Debug: Using Outlook-compatible template: {html_template}")
    elif apple_compatible:
        html_template = 'email-apple-compatible.html'
        print(f"🔧 Debug: Using Apple-compatible template: {html_template}")
    else:
        html_template = os.getenv('HTML_TEMPLATE_PATH', 'email.html')
        print(f"🔧 Debug: Using standard template: {html_template}")
    
    # Send email
    return gmail_sender.send_template_email(
        to_emails=[client_email],
        subject=subject,
        html_template_path=html_template,
        template_vars=template_vars
    )


if __name__ == "__main__":
    main()
