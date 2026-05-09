import requests
import logging

log = logging.getLogger(__name__)

# Turkcell Open Gateway sandbox endpoint
# production'da degisecek
BASE_URL = "https://opengateway.turkcell.com.tr/qod/v0"
AUTH_URL = "https://opengateway.turkcell.com.tr/oauth/token"

class QoDManager:
    def __init__(self, client_id, client_secret):
        self.client_id = client_id
        self.client_secret = client_secret
        self.token = None
        self.session_id = None

    def _auth(self):
        r = requests.post(AUTH_URL, data={
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }, timeout=5)
        r.raise_for_status()
        self.token = r.json()["access_token"]

    def boost(self, device_id):
        # arac gelince cagir - bant genisligini arttir
        if not self.token:
            self._auth()

        r = requests.post(f"{BASE_URL}/sessions", json={
            "device": {"networkAccessIdentifier": device_id},
            "qosProfile": "HIGH_THROUGHPUT_L",
            "duration": 300
        }, headers={"Authorization": f"Bearer {self.token}"}, timeout=5)
        r.raise_for_status()

        self.session_id = r.json().get("sessionId")
        log.info(f"QoD acildi: {self.session_id}")

    def release(self):
        # arac gidince cagir - kaynagi bos birakma
        if not self.session_id:
            return
        requests.delete(
            f"{BASE_URL}/sessions/{self.session_id}",
            headers={"Authorization": f"Bearer {self.token}"},
            timeout=5
        )
        log.info(f"QoD kapatildi: {self.session_id}")
        self.session_id = None
