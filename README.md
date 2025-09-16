# VoxCentra Email Sender - Configuration Guide

## Overview
This guide will help you set up Gmail API access and configure the Python email sender to send HTML emails from voxcentra@gmail.com.

## Usage
```powershell
python send_lead_emails.py --multiple
```

## Prerequisites
- Gmail account (voxcentra@gmail.com)
- Python 3.6 or higher
- Internet connection

## Step 1: Enable 2-Factor Authentication on Gmail

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Sign in with voxcentra@gmail.com
3. Under "Signing in to Google", click "2-Step Verification"
4. Follow the setup process to enable 2FA (required for App Passwords)

## Step 2: Generate Gmail App Password

### Why App Passwords?
- Regular Gmail passwords don't work with SMTP for security reasons
- App Passwords are 16-character passwords specifically for apps
- More secure than using your regular password

### Steps:
1. Go to [Google Account Settings](https://myaccount.google.com/)
2. Click "Security" in the left sidebar
3. Under "Signing in to Google", click "App passwords"
4. You may need to sign in again
5. Click "Select app" and choose "Mail"
6. Click "Select device" and choose "Other (custom name)"
7. Type "VoxCentra Email Sender" as the custom name
8. Click "Generate"
9. **Copy the 16-character password immediately** (you won't see it again)

### Example App Password Format:
```
abcd efgh ijkl mnop
```

## Step 3: Configure Environment Variables

### Option 1: Using .env File (Recommended)

1. Copy the example file:
   ```powershell
   copy .env.example .env
   ```

2. Edit the `.env` file with your settings:
   ```
   GMAIL_APP_PASSWORD="your-16-character-app-password"
   SENDER_EMAIL="voxcentra@gmail.com"
   DEFAULT_RECIPIENTS="charlesbueso@gmail.com"
   EMAIL_SUBJECT="VoxCentra Test Email - HTML Template"
   HTML_TEMPLATE_PATH="email.html"
   ```

### Option 2: System Environment Variables

#### Windows PowerShell:
```powershell
$env:GMAIL_APP_PASSWORD="your-16-character-app-password-here"
```

#### For permanent setup:
1. Press Win + R, type `sysdm.cpl`
2. Go to "Advanced" tab → "Environment Variables"
3. Under "User variables", click "New"
4. Variable name: `GMAIL_APP_PASSWORD`
5. Variable value: Your 16-character app password
6. Click OK and restart PowerShell

### Verify the configuration:
```powershell
# If using .env file
Get-Content .env

# If using environment variables
echo $env:GMAIL_APP_PASSWORD
```

## Step 4: Install Required Python Packages

Install the required dependencies:

```powershell
pip install -r requirements.txt
```

This will install:
- `python-dotenv` - For loading .env file variables

## Step 5: Gmail SMTP Settings (Already Configured)

The script uses these Gmail SMTP settings:
- **SMTP Server**: smtp.gmail.com
- **Port**: 587 (TLS)
- **Authentication**: Required
- **Security**: STARTTLS

## Step 6: Test the Email Sender

### Basic test:
```powershell
python html_to_email.py
```

### Custom usage in your Python code:
```python
from html_to_email import GmailSender

# Initialize sender
sender = GmailSender("voxcentra@gmail.com", "your-app-password")

# Send HTML email
success = sender.send_template_email(
    to_emails=["recipient@example.com"],
    subject="Test Email",
    html_template_path="email.html"
)
```

## Security Best Practices

### ✅ DO:
- Use App Passwords instead of regular passwords
- Store App Password in .env file (add .env to .gitignore)
- Keep App Passwords secret and don't commit .env files
- Use the .env.example file as a template
- Regenerate App Passwords if compromised
- Use 2-Factor Authentication

### ❌ DON'T:
- Hardcode passwords in source code
- Commit .env files to version control
- Share App Passwords or .env files
- Use regular Gmail password for SMTP

## Troubleshooting

### Common Issues:

#### 1. "SMTP Authentication failed"
- **Cause**: Wrong App Password or 2FA not enabled
- **Solution**: 
  - Verify 2FA is enabled
  - Generate new App Password
  - Check environment variable is set correctly

#### 2. "Username and Password not accepted"
- **Cause**: Using regular password instead of App Password
- **Solution**: Generate and use App Password

#### 3. "SMTP server connection failed"
- **Cause**: Network issues or wrong server settings
- **Solution**: 
  - Check internet connection
  - Verify SMTP settings (smtp.gmail.com:587)

#### 4. "Recipients refused"
- **Cause**: Invalid email addresses
- **Solution**: Verify recipient email addresses are correct

#### 5. "Environment variable not found"
- **Cause**: GMAIL_APP_PASSWORD not set in .env file or environment
- **Solution**: 
  - Check .env file exists and contains GMAIL_APP_PASSWORD
  - Install python-dotenv: `pip install python-dotenv`
  - Verify .env file format (no spaces around =)

### Test Your Setup:

```powershell
# Test .env file exists
ls .env

# Test Python imports
python -c "import smtplib; print('SMTP module available')"
python -c "from dotenv import load_dotenv; print('dotenv module available')"

# Test file existence
ls email.html

# Run the email sender
python html_to_email.py
```

## Files Structure
```
voxcentra-email-sender/
├── html_to_email.py      # Main Python script
├── email.html            # HTML email template
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (keep private!)
├── .env.example          # Environment variables template
└── README.md            # This configuration guide
```

## Support

If you encounter issues:
1. Check the error messages in the console
2. Verify all steps in this guide
3. Ensure your Gmail account has 2FA enabled
4. Try generating a new App Password

## Example Usage Commands

```powershell
# Install dependencies
pip install -r requirements.txt

# Create .env file from template
copy .env.example .env
# Edit .env file with your App Password

# Send test email
python html_to_email.py

# Check if files exist
Get-Content .env
Get-Content email.html | Select-Object -First 5
```

## Next Steps

Once configured:
1. Customize the HTML template in `email.html`
2. Modify recipient list in `html_to_email.py`
3. Add your own email subject and content
4. Consider adding more features like email scheduling or templates