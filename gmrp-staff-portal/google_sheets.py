import gspread
from google.oauth2.service_account import Credentials
import os, json

SPREADSHEET_ID = "1UJIPrRn8tkN7QjltC0EsUjDQVgKBHwrdctQawOYQtMM"

WORKSHEETS = {
    "overall": "Overall",
    "vertex": "Vertex",
    "pulse": "Pulse",
    "horizon": "Horizon",
    "noirbyte": "Noirbyte"
}

def get_company_data(company):
    scopes = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

    creds_dict = json.loads(os.environ["GOOGLE_CREDS_JSON"])
    creds = Credentials.from_service_account_info(creds_dict, scopes=scopes)
    client = gspread.authorize(creds)

    sheet = client.open_by_key(SPREADSHEET_ID)
    worksheet = sheet.worksheet(WORKSHEETS[company])

    return worksheet.get_all_records()
