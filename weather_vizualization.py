import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 🔑 Enter your OpenWeatherMap API Key
API_KEY = "314975ab9c21519b0115455a399794a4"

# 🌆 Cities list
cities = ["Delhi", "Mumbai", "Chennai", "Bangalore", "Hyderabad"]

# 📊 Lists to store data
temperatures = []
humidities = []

# 📡 Fetch data from API
for city in cities:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        
        temperatures.append(data['main']['temp'])
        humidities.append(data['main']['humidity'])
    else:
        print(f"Error fetching data for {city}")

# 🧾 Create DataFrame
df = pd.DataFrame({
    "City": cities,
    "Temperature (°C)": temperatures,
    "Humidity (%)": humidities
})

print(df)

# 🎨 Visualization Dashboard

plt.figure(figsize=(12,5))

# 🌡 Temperature Bar Chart
plt.subplot(1,2,1)
sns.barplot(x="City", y="Temperature (°C)", data=df)
plt.title("Temperature Comparison")

# 💧 Humidity Line Chart
plt.subplot(1,2,2)
sns.lineplot(x="City", y="Humidity (%)", data=df, marker='o')
plt.title("Humidity Comparison")

plt.tight_layout()
plt.show()