import requests

url= "https://api.weatherapi.com/v1/current.json?key=e942dbeb75424295b4e94030242510&q=tiruppur"
res=requests.get(url)


data=res.json()
print(f"temperature: {data['current']['temp_c']}°C")