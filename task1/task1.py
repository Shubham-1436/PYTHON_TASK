import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


API_KEY = "eb1db9c48ce58e496c0048970a0b684e"  
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
CITIES = ["New York", "London", "Tokyo", "Delhi", "Paris", "Sydney", "Moscow"]


def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    if response.status_code != 200:
        print(f"Error fetching data for {city}: {data.get('message')}")
        return None
    
    return {
        "City": city,
        "Temperature (°C)": data["main"]["temp"],
        "Humidity (%)": data["main"]["humidity"],
        "Wind Speed (m/s)": data["wind"]["speed"],
        "Weather": data["weather"][0]["main"]
    }


weather_list = []
for city in CITIES:
    weather = get_weather(city)
    if weather:
        weather_list.append(weather)

df = pd.DataFrame(weather_list)
print(df)


sns.set(style="whitegrid")
plt.figure(figsize=(15, 10))
plt.suptitle("🌤️ Global Weather Dashboard", fontsize=20)

plt.subplot(2, 2, 1)
sns.barplot(x="City", y="Temperature (°C)", data=df, palette="coolwarm")
plt.title("Temperature by City")
plt.xticks(rotation=45)

plt.subplot(2, 2, 2)
sns.barplot(x="City", y="Humidity (%)", data=df, palette="Blues")
plt.title("Humidity by City")
plt.xticks(rotation=45)


plt.subplot(2, 2, 3)
sns.barplot(x="City", y="Wind Speed (m/s)", data=df, palette="Greens")
plt.title("Wind Speed by City")
plt.xticks(rotation=45)


plt.subplot(2, 2, 4)
sns.countplot(x="Weather", data=df, palette="Set2")
plt.title("Weather Type Frequency")

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()
