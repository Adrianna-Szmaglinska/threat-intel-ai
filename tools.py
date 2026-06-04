import requests
import os

from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()

VT_API_KEY = os.getenv("VT_API_KEY")
ABUSE_API_KEY = os.getenv("ABUSEIPDB_API_KEY")


@tool
def virustotal_lookup(ip: str) -> str:
    """
    Lookup IOC in VirusTotal
    """

    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"

    headers = {
        "x-apikey": VT_API_KEY
    }

    response = requests.get(
        url,
        headers=headers
    )

    return response.json()


@tool
def abuseipdb_lookup(ip: str) -> str:
    """
    Lookup IOC in AbuseIPDB
    """

    url = "https://api.abuseipdb.com/api/v2/check"

    headers = {
        "Key": ABUSE_API_KEY,
        "Accept": "application/json"
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    return response.json()