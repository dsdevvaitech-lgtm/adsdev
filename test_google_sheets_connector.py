from google_sheets_connector import append_row, connect_directly_to_sheet


def test_append_row_sends_values_to_worksheet(monkeypatch):
    recorded = {}

    class DummyWorksheet:
        def append_row(self, values):
            recorded["values"] = values

    class DummySheet:
        def get_worksheet(self, worksheet_index):
            return DummyWorksheet()

    monkeypatch.setattr("google_sheets_connector.open_sheet", lambda **kwargs: DummySheet())

    append_row(spreadsheet_url="https://example.com/sheet", values=["Ada", "March", 1500], worksheet_index=0)

    assert recorded["values"] == ["Ada", "March", 1500]


def test_append_row_accepts_credentials_info(monkeypatch):
    recorded = {}

    class DummyWorksheet:
        def append_row(self, values):
            recorded["values"] = values

    class DummySheet:
        def get_worksheet(self, worksheet_index):
            return DummyWorksheet()

    monkeypatch.setattr("google_sheets_connector.open_sheet", lambda **kwargs: DummySheet())

    append_row(
        spreadsheet_url="https://example.com/sheet",
        values=["Ada", "March", 1500],
        worksheet_index=0,
        credentials_info={"type": "service_account"},
    )

    assert recorded["values"] == ["Ada", "March", 1500]


def test_connect_directly_to_sheet_returns_target_worksheet(monkeypatch):
    class DummyWorksheet:
        pass

    class DummySpreadsheet:
        def worksheet(self, worksheet_name):
            return DummyWorksheet()

    class DummyClient:
        def open(self, spreadsheet_name):
            return DummySpreadsheet()

    monkeypatch.setattr("google_sheets_connector.gspread.authorize", lambda creds: DummyClient())
    monkeypatch.setattr("google_sheets_connector._build_credentials", lambda **kwargs: object())

    worksheet = connect_directly_to_sheet("credentials.json", "Morning Star", "members")

    assert isinstance(worksheet, DummyWorksheet)
