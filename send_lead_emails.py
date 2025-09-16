#!/usr/bin/env python3
"""
Voxcentra Lead Email Examples
Demonstrates how to send personalized emails to leads with different service interests
"""

import os
import sys
from html_to_email import send_lead_email

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Using system environment variables.")

def send_example_emails():
    """
    Send example emails to demonstrate different service personalizations
    """
    
    # Example leads with different service interests
    leads = [
        # {
        #     "name": "Samantha Amador",
        #     "email": "sgutierrezamador@gmail.com",
        #     "service": "Social Media Content"
        # },
        # {
        #     "name": "Juan Pablo Lanzo",
        #     "email": "jplanzo@gmail.com",
        #     "service": "Other"
        # },
        # {
        #     "name": "Tara Williams",
        #     "email": "tarawilliams3911@gmail.com",
        #     "service": "Other"
        # }
    ]
    
    print("🎬 Voxcentra Lead Email Sender")
    print("=" * 50)
    
    # Check if Gmail App Password is configured
    if not os.getenv('GMAIL_APP_PASSWORD'):
        print("❌ Error: Gmail App Password not configured!")
        print("Please set GMAIL_APP_PASSWORD in your .env file.")
        return
    
    print(f"📧 Sender: {os.getenv('SENDER_EMAIL', 'voxcentra@gmail.com')}")
    print()
    
    successful_sends = 0
    total_leads = len(leads)
    
    for i, lead in enumerate(leads, 1):
        print(f"Sending email {i}/{total_leads}...")
        print(f"  👤 Name: {lead['name']}")
        print(f"  📧 Email: {lead['email']}")
        print(f"  🎯 Interest: {lead['service']}")
        
        # Send personalized email - use Outlook compatible for Hotmail/Outlook users
        is_outlook_user = any(domain in lead['email'].lower() for domain in ['hotmail', 'outlook', 'live'])
        
        # Debug: Print which template is being used
        if is_outlook_user:
            print(f"  📧 Template: Outlook-compatible (detected domains: hotmail/outlook/live)")
        else:
            print(f"  📧 Template: Apple-compatible (standard template)")
        
        success = send_lead_email(
            client_name=lead['name'],
            client_email=lead['email'],
            service_interest=lead['service'],
            outlook_compatible=is_outlook_user,  # Use Outlook template for Outlook/Hotmail users
            apple_compatible=not is_outlook_user  # Use Apple template for others
        )
        
        if success:
            print(f"  ✅ Sent successfully!")
            successful_sends += 1
        else:
            print(f"  ❌ Failed to send")
        
        print()
    
    print("📊 Summary:")
    print(f"  Successful: {successful_sends}/{total_leads}")
    print(f"  Failed: {total_leads - successful_sends}/{total_leads}")

def send_single_lead_email():
    """
    Send email to a single lead (useful for testing)
    """
    # Get client info from environment variables or use defaults
    client_name = os.getenv('CLIENT_NAME', 'Test Client')
    client_email = os.getenv('CLIENT_EMAIL', 'test@example.com')
    service_interest = os.getenv('SERVICE_INTEREST', 'Other')  # Changed default to 'Other' for testing
    
    print("🎬 Voxcentra Single Lead Email")
    print("=" * 40)
    print(f"  👤 Name: {client_name}")
    print(f"  📧 Email: {client_email}")
    print(f"  🎯 Interest: {service_interest}")
    print()
    
    # Detect if it's an Outlook/Hotmail user
    is_outlook_user = any(domain in client_email.lower() for domain in ['hotmail', 'outlook', 'live'])
    
    # Debug: Print which template is being used
    if is_outlook_user:
        print(f"  📧 Template: Outlook-compatible (detected domains: hotmail/outlook/live)")
    else:
        print(f"  📧 Template: Apple-compatible (standard template)")
    
    success = send_lead_email(
        client_name=client_name,
        client_email=client_email,
        service_interest=service_interest,
        outlook_compatible=is_outlook_user,  # Use Outlook template for Outlook/Hotmail users
        apple_compatible=not is_outlook_user  # Use Apple template for others
    )
    
    if success:
        print("✅ Email sent successfully!")
    else:
        print("❌ Failed to send email")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--multiple":
        send_example_emails()
    else:
        send_single_lead_email()