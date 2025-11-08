import requests


class BaseHttpClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def getCall(self, url: str):
        response = requests.get(f"{self.base_url}/{url}")
        return response.json()
