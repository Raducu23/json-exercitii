import requests
base_url="https://country.io/name.json"
europe=requests.get("https://restcountries.com/v3.1/region/europe").json()
america=requests.get("https://restcountries.com/v3.1/region/americas").json()
countries=[]
for country in europe:
    countries.append(country["name"] ["common"])
for country in america:
    if country["subregion"]=="south america":
        countries.append(country["name"] ["common"])
countries.sort()
for country in countries:
    print(country)
    print("total countries:", len(countries)) 
