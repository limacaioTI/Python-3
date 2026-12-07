import requests

API_KEY = "be0656f098150fb5e593a1faa29f875d"

city = input("Enter a city: ")

link = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

response = requests.get(link)

response_dict = response.json()

#print(response_dict)

description = response_dict['weather'][0]['description']
temperature = response_dict['main']['temp'] -275.15

print(f"Weather description in {city}: {description}")
print(f"Temperature in {city}: {temperature:.1f}")