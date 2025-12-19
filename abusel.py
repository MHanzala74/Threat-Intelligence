import requests

API_KEY = "ABUSEIPDB_API_KEY"
IP_ADDRESS = "8.8.8.8"  

url = "https://api.abuseipdb.com/api/v2/check"

headers = {
    "Key": API_KEY,
    "Accept": "application/json"
}

params = {
    "ipAddress": IP_ADDRESS,
    "maxAgeInDays": 90
}

response = requests.get(url, headers=headers, params=params)

data = response.json()

print("IP Address:", data["data"]["ipAddress"])
print("Is Public:", data["data"]["isPublic"])
print("Abuse Confidence Score:", data["data"]["abuseConfidenceScore"])
print("Total Reports:", data["data"]["totalReports"])
print("Country:", data["data"]["countryName"])
