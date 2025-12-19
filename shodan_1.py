import shodan
import os

API_KEY = os.getenv("SHODAN_API_KEY")
api = shodan.Shodan(API_KEY)

try:
    info = api.host("8.8.8.8")  # Google DNS
    print("IP:", info["ip_str"])
    print("Org:", info.get("org"))
    print("Ports:", info.get("ports"))

except shodan.APIError as e:
    print("Error:", e)
