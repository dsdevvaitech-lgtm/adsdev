# Google Sheets API Setup

## 1. Create a Google Cloud project
1. Go to https://console.cloud.google.com/
2. Create a new project or select an existing one.
3. Enable these APIs:
   - Google Sheets API
   - Google Drive API

## 2. Create a service account
1. In Google Cloud, go to IAM & Admin > Service Accounts.
2. Create a service account.
3. Open the service account and go to Keys.
4. Create a JSON key and download it.

## 3. Share your Google Drive file with the service account
1. Open the Google Sheet or Drive folder you want to use.
2. Click Share.
3. Add the service account email address (the one ending in @your-project.iam.gserviceaccount.com).
4. Give it Viewer or Editor access.

## 4. Use the credentials in this project
Place the downloaded JSON file somewhere safe, then set:

PowerShell:
```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your-service-account.json"
```

Or pass the file path directly in Python:
```python
from google_sheets_connector import read_first_rows

rows = read_first_rows(spreadsheet_name="My Sheet", credentials_path=r"C:\path\to\your-service-account.json")
print(rows)
```

## 5. Common issue
If you get an error like "The caller does not have permission", the sheet was not shared with the service account email.
