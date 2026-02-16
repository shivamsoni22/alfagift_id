import json

import requests

headers = {
    'accept': 'application/json',
    'accept-language': 'id',
    'devicemodel': 'chrome',
    'devicetype': 'Web',
    'fingerprint': 'f8OfI8vqZxNOTAb9CMQ+mw7TQZUwOmbFmbjZh/cjwnEcM/Hyhn9x7nBDRiPvHM8I',
    'latitude': '0',
    'longitude': '0',
    'origin': 'https://alfagift.id',
    'priority': 'u=1, i',
    'referer': 'https://alfagift.id/',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'trxid': '6075699016',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
}

params = {
    'sortDirection': 'asc',
    'start': '0',
    'limit': '60',
}

response = requests.get(
    'https://webcommerce-gw.alfagift.id/v2/products/category/5b85712ca3834cdebbbc4363',
    params=params,
    headers=headers,
)
data = response.json()
filename = 'output_response.json'
with open(filename, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4)
emp_dict = {}

for i in data.get('products', []):



print(response.status_code)
print(response.text)