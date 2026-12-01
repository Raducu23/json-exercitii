import requests

europe = requests.get("https://countries.dev/region/Europe").json()
america = requests.get("https://countries.dev/region/Americas").json()

countries = []

for country in europe:
    countries.append(country["name"])

for country in america:
    if country["subregion"] == "South America":
        countries.append(country["name"])

countries.sort()

for country in countries:
    print(country)

print("Total countries:", len(countries))