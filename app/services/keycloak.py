import requests
from typing import Optional

class KeycloakClient:
    def __init__(
        self,
        server_url: str,
        realm_name: str,
        client_id: str,
        client_secret: Optional[str] = None,
    ):
        self.server_url = server_url.rstrip("/")
        self.realm_name = realm_name
        self.client_id = client_id
        self.client_secret = client_secret
        self.token_url = f"{self.server_url}/realms/{self.realm_name}/protocol/openid-connect/token"
        self.userinfo_url = f"{self.server_url}/realms/{self.realm_name}/protocol/openid-connect/userinfo"

    def get_token(self, username: str, password: str) -> dict:
        """
        Get access token using Resource Owner Password Credentials (ROPC) grant
        """
        payload = {
            "client_id": self.client_id,
            "username": username,
            "password": password,
            "grant_type": "password",
        }
        if self.client_secret:
            payload["client_secret"] = self.client_secret

        response = requests.post(self.token_url, data=payload)
        response.raise_for_status()
        return response.json()

    def refresh_token(self, refresh_token: str) -> dict:
        """
        Refresh access token
        """
        payload = {
            "client_id": self.client_id,
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        }
        if self.client_secret:
            payload["client_secret"] = self.client_secret

        response = requests.post(self.token_url, data=payload)
        response.raise_for_status()
        return response.json()

    def get_userinfo(self, access_token: str) -> dict:
        """
        Fetch user info using access token
        """
        headers = {"Authorization": f"Bearer {access_token}"}
        response = requests.get(self.userinfo_url, headers=headers)
        response.raise_for_status()
        return response.json()