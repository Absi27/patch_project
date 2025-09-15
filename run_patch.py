import os

result = os.system("ansible-playbook -i inventory.ini patch_os.yml >> patch_audit.log 2>&1")
print("Audit-Trail gespeichert in patch_audit.log")
