import requests
url="https://country.io/names.json"
response=requests.get(url)
countries=response.json()
for code, name in countries.items():
 print(code,"-",name)