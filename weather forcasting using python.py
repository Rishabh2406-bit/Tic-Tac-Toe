import requests

api_key='e7214e0ca29e9f31f2b4d6408fa00b25'
city_name=input("Enter a city name:")

url =f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric'

response=requests.get(url)
if response.status_code == 200:
    data=response.json()
    print(data)
    print("Weather is:",data['weather'][0]['description'])
    print("Temperature is:",data['main']['temp'])
    print("Humidity is:",data['main']['humidity'])