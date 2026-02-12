# Weather API Learning Project

A simple Python application to learn how to work with APIs and practice Git/GitHub workflow.

## What This Does

This program fetches real-time weather data for any city using the OpenMeteo API. It demonstrates:
- Making HTTP GET requests
- Working with JSON data
- Error handling with timeouts
- Using free public APIs

## How to Run

1. **Install Python** (3.8 or higher)
2. **Install dependencies:**
```bash
   pip install requests
```
3. **Run the program:**
```bash
   python weather_app.py
```
4. **Enter a city name** when prompted

## Example Output
```
Enter a city name: Nairobi

Fetching weather for Nairobi...

Location: Nairobi, Kenya
Temperature: 22.5°C
Wind Speed: 12.0 km/h
Weather Code: 0
```

## What I Learned

- How to make API requests with Python's `requests` library
- Parsing JSON responses
- Handling API timeouts and errors
- Basic Git commands (init, add, commit, push)
- Creating and managing GitHub repositories

## Technologies Used

- Python 3
- Requests library
- OpenMeteo API (free weather data)
- OpenMeteo Geocoding API

## Future Improvements

- [ ] Add more weather details (humidity, pressure, etc.)
- [ ] Display weather icons/emojis based on conditions
- [ ] Save favorite cities
- [ ] Create a simple GUI

## Author

Wycliff Mutua - Learning APIs and Git!