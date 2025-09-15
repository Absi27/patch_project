import requests

url = "https://services.nvd.nist.gov/rest/json/cves/2.0?cvssV3Severity=CRITICAL"
response = requests.get(url)
data = response.json()

print("Gefundene kritische Schwachstellen:")
for item in data.get("vulnerabilities", []):
    print("-", item["cve"]["id"])
