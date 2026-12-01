import requests
base_url="htpps://country.io/names.json"
europe=requests.get("https://restcountries.com/v3.1/region/europe").json()
america=requests.get("https://restcountries.com/v3.1/region/americas").json()
countries=[]
for country in europe:
    countries.append(country["names"] ["common"])
for country in america:
    if country["subregion"]=="south america":
        countries.append(country["names"] ["common"])
countries.sort()
for contry in countries:
    print(country)
    print("total countries:", len(countries)) 
