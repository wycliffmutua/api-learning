# Weather App - My first Python API project
# Fetches current weather using OpenMeteo API
import requests

city = input("Enter a city name: ")

# First, get coordinates for the city
geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

print(f"\nFetching weather for {city}...\n")

try:
    # Get city coordinates
    geo_response = requests.get(geocode_url, timeout=5)
    
    if geo_response.status_code == 200:
        geo_data = geo_response.json()
        
        if 'results' in geo_data and len(geo_data['results']) > 0:
            lat = geo_data['results'][0]['latitude']
            lon = geo_data['results'][0]['longitude']
            city_name = geo_data['results'][0]['name']
            country = geo_data['results'][0]['country']
            
            # Now get weather for those coordinates
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            weather_response = requests.get(weather_url, timeout=5)
            
            if weather_response.status_code == 200:
                weather_data = weather_response.json()
                current = weather_data['current_weather']
                
                print(f"Location: {city_name}, {country}")
                print(f"Temperature: {current['temperature']}°C")
                print(f"Wind Speed: {current['windspeed']} km/h")
                print(f"Weather Code: {current['weathercode']}")
            else:
                print("Couldn't fetch weather data!")
        else:
            print(f"City '{city}' not found!")
    else:
        print("Error with geocoding service!")
        
except requests.Timeout:
    print("Request timed out!")
except requests.RequestException as e:
    print(f"Error: {e}")