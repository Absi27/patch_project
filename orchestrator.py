import os
import requests

# Schritt 1: API abfragen
url = "https://services.nvd.nist.gov/rest/json/cves/2.0?cvssV3Severity=CRITICAL"
vulns = requests.get(url).json().get("vulnerabilities", [])

if vulns:
    print(f"{len(vulns)} kritische Schwachstellen gefunden.")
    # Schritt 2: Ansible-Playbook starten
    os.system("ansible-playbook -i inventory.ini patch_os.yml")
else:
    print("Keine kritischen Schwachstellen gefunden.")
