import os.path
from dados import DataFrame
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google_auth_httplib2 import AuthorizedHttp
from httplib2 import Http
import httplib2
import time
import sys
import os

current_dir = os.path.dirname(__file__)
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + './../..')

class GoogleSheetsAPI:
    def __init__(self):
        SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

        creds = None

        if os.path.exists("token.json"):
            creds = Credentials.from_authorized_user_file("token.json", SCOPES)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)

            with open('token.json', "w") as token:
                token.write(creds.to_json())

        http_com_timeout = httplib2.Http(timeout=300)
        authorized_http = AuthorizedHttp(creds, http=http_com_timeout)
        self.service = build("sheets", "v4", http=authorized_http).spreadsheets().values()

    def clear(self, id, intervalo):
        chamando = self.service.clear(spreadsheetId=id, range=intervalo)
        resposta = chamando.execute()
        return resposta

    def update(self, ID, intervalo, valores):
        VL = {"values": valores}
        chamando = self.service.update(spreadsheetId=ID, range=intervalo, valueInputOption="RAW", body=VL)
        resposta = chamando.execute()
        return resposta

    def get(self, ID, intervalo):
        chamando = self.service.get(spreadsheetId=ID, range=intervalo).execute()
        valores = chamando['values']
        return valores


def main():
    sheet = GoogleSheetsAPI()
    DF = DataFrame()

    ID = "SUA_ID_DE_PLANILHA_AQUI"

    print("Atualizando base_prestacao...")
    sheet.clear(ID, "base_prestacao!A3:AV")
    sheet.update(ID, "base_prestacao!A3:AV", DF.base_prestacao())
    print("base_prestacao atualizada!\n")


if __name__ == "__main__":
    main()