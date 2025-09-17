#API klici(spletni klici)
import requests
#import pprint
#pip install requests
"""
baseURL = "https://api.chucknorris.io/jokes/random"""
baseURL = "https://api.nationalize.io/?name="
"""for i in range(10:)"""

ime = input("Vnesi ime: ")
klic = requests.get(baseURL + ime)
print(klic.url)
print(klic.text)
js = klic.json()

print(f"{js.get("count")=}")
print(f"{js.get("name")=}")

države = js.get("contry")
for d in države:
    print(d.get("country_id"))
    print(d.get("probability"))


"""
js = klic.json()
#print(type(js), js)
#pprint.pprint(js)
vic = js.get("value)")
print(vic)"""