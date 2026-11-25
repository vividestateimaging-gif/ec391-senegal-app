"""Test: can this session reach the World Bank API? Prints status only. Writes nothing."""
import requests
r = requests.get('https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.CD?format=json&date=2023:2025', timeout=30)
print(r.status_code, r.text[:600])
