# Email Setup

## Gmail SMTP setup
1. Open your Google account security settings.
2. Enable 2-Step Verification.
3. Create an App Password for mail.
4. Use these environment variables:

PowerShell:
```powershell
$env:SMTP_FROM_EMAIL="mutambahmike@gmail.com"
$env:SMTP_USERNAME="mutambahmike@gmail.com"
$env:SMTP_PASSWORD="your-app-password"
$env:SMTP_SERVER="smtp.gmail.com"
$env:SMTP_PORT="587"
```

## Quick test before sending a real email
```python
from email_connector import test_smtp_connection

print(test_smtp_connection())
```

## Example
```python
from email_connector import send_email

send_email(
    to_email="someone@example.com",
    subject="Test email",
    body="Hello from your ERP app",
    from_email="mutambahmike@gmail.com"
)
```

## Note
If Gmail blocks sign-in, the app password or 2-Step Verification is usually the issue.
