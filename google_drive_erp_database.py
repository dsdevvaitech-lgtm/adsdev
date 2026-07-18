import os

import pandas as pd
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class GoogleDriveERPDatabase:
    def __init__(self, spreadsheet_id: str):
        """
        Initializes the connection using the GOOGLE_APPLICATION_CREDENTIALS
        environment variable automatically.
        """
        if "GOOGLE_APPLICATION_CREDENTIALS" not in os.environ:
            raise EnvironmentError(
                "Critical Error: GOOGLE_APPLICATION_CREDENTIALS environment variable is not set. "
                "Please point it to your service account JSON file."
            )

        # Authenticate implicitly using the environment variable
        self.credentials, self.project = google.auth.default(
            scopes=[
                "https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive.readonly",
            ]
        )
        self.spreadsheet_id = spreadsheet_id
        self.sheets_service = build("sheets", "v4", credentials=self.credentials)

    def fetch_table_as_dataframe(self, sheet_range: str) -> pd.DataFrame:
        """
        Retrieves data tables individually from the Google Drive spreadsheet.
        Example sheet_range: 'members!A1:E' or 'contributions!A1:E'
        """
        try:
            sheet = self.sheets_service.spreadsheets()
            result = sheet.values().get(
                spreadsheetId=self.spreadsheet_id,
                range=sheet_range,
            ).execute()

            values = result.get("values", [])

            if not values:
                return pd.DataFrame()

            # Convert the raw Google Sheet rows into a structured Pandas DataFrame
            headers = values[0]
            rows = values[1:]
            return pd.DataFrame(rows, columns=headers)

        except HttpError as err:
            print(f"Google API Error: {err}")
            return pd.DataFrame()

    def append_individual_record(self, sheet_range: str, row_data: list):
        """
        Appends an individual transaction or member row into the Google Sheet.
        """
        try:
            sheet = self.sheets_service.spreadsheets()
            body = {"values": [row_data]}

            sheet.values().append(
                spreadsheetId=self.spreadsheet_id,
                range=sheet_range,
                valueInputOption="USER_ENTERED",
                insertDataOption="INSERT_ROWS",
                body=body,
            ).execute()
            return True
        except HttpError as err:
            print(f"Failed to write record to Google Drive: {err}")
            return False
