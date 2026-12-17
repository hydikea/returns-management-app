"""Runs inside each pod using Python's standard library."""
from urllib.request import urlopen
import sys

def get(path):
    with urlopen("http://127.0.0.1:8080" + path, timeout=4) as response:
        return response.read().decode()

if get("/health") != '{"status":"ok"}':
    raise RuntimeError("Health check failed")
print("Health OK")
for key, expected in [("1001","Eligible"),("1002","Eligible"),("1003","Return window closed"),("9999","Order not found.")]:
    if expected not in get("/?order="+key):
        print("Business check failed for",key,"expected",expected)
        sys.exit(42)
print("All four business checks passed")
