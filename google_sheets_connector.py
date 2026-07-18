import os
from typing import Optional

import gspread

try:
    from google.oauth2.service_account import Credentials as GoogleCredentials
except ImportError:  # pragma: no cover - depends on environment
    GoogleCredentials = None

try:
    from oauth2client.service_account import ServiceAccountCredentials
except ImportError:  # pragma: no cover - depends on environment
    ServiceAccountCredentials = None

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def _build_credentials(credentials_path: Optional[str] = None, credentials_info: Optional[dict] = None):
    if credentials_info:
        if GoogleCredentials is not None:
            return GoogleCredentials.from_service_account_info(credentials_info, scopes=SCOPES)
        raise ImportError("google-auth is not installed")

    credentials_path = credentials_path or os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not credentials_path:
        raise FileNotFoundError(
            "Provide a service-account JSON path or set GOOGLE_APPLICATION_CREDENTIALS."
        )

    if GoogleCredentials is not None:
        return GoogleCredentials.from_service_account_file(credentials_path, scopes=SCOPES)

    if ServiceAccountCredentials is not None:
        return ServiceAccountCredentials.from_json_keyfile_name(credentials_path, SCOPES)

    raise ImportError("Neither google-auth nor oauth2client is available")


def get_client(credentials_path: Optional[str] = None, credentials_info: Optional[dict] = None):
    """Create a gspread client using a service account JSON file or in-memory credentials payload."""
    credentials = _build_credentials(credentials_path=credentials_path, credentials_info=credentials_info)
    return gspread.authorize(credentials)


def open_sheet(
    spreadsheet_name: Optional[str] = None,
    spreadsheet_url: Optional[str] = None,
    credentials_path: Optional[str] = None,
    credentials_info: Optional[dict] = None,
):
    """Open a Google Sheet by name or URL using the configured service account."""
    client = get_client(credentials_path, credentials_info)

    if spreadsheet_url:
        return client.open_by_url(spreadsheet_url)
    if spreadsheet_name:
        try:
            return client.open(spreadsheet_name)
        except Exception:
            # If the spreadsheet does not exist, create it in the service account's Drive
            try:
                spreadsheet = client.create(spreadsheet_name)
                return spreadsheet
            except Exception as exc:
                raise

    raise ValueError("Provide spreadsheet_name or spreadsheet_url")


def connect_directly_to_sheet(
    json_key_filepath: str,
    spreadsheet_name: str,
    worksheet_name: str,
    credentials_info: Optional[dict] = None,
):
    """Connect directly to a sheet using a local JSON key file or in-memory credentials payload."""
    client = get_client(credentials_path=json_key_filepath, credentials_info=credentials_info)
    spreadsheet = client.open(spreadsheet_name)
    return spreadsheet.worksheet(worksheet_name)


def read_first_rows(
    spreadsheet_name: Optional[str] = None,
    spreadsheet_url: Optional[str] = None,
    credentials_path: Optional[str] = None,
    credentials_info: Optional[dict] = None,
    worksheet_index: int = 0,
    limit: int = 5,
):
    """Read the first few rows from the first worksheet of a Google Sheet."""
    sheet = open_sheet(
        spreadsheet_name=spreadsheet_name,
        spreadsheet_url=spreadsheet_url,
        credentials_path=credentials_path,
        credentials_info=credentials_info,
    )
    worksheet = sheet.get_worksheet(worksheet_index)
    return worksheet.get_all_values()[:limit]


def append_row(
    values,
    spreadsheet_name: Optional[str] = None,
    spreadsheet_url: Optional[str] = None,
    credentials_path: Optional[str] = None,
    credentials_info: Optional[dict] = None,
    worksheet_index: int = 0,
):
    """Append a single row to the specified worksheet."""
    sheet = open_sheet(
        spreadsheet_name=spreadsheet_name,
        spreadsheet_url=spreadsheet_url,
        credentials_path=credentials_path,
        credentials_info=credentials_info,
    )
    worksheet = sheet.get_worksheet(worksheet_index)
    worksheet.append_row(values)
    return {"status": "appended", "row": values}
