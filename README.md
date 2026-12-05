# Weather API Integration and Visualization

Fetches forecast data from the OpenWeatherMap API and plots temperature and humidity trends.

## Features

- Asks for a city name (default: Hyderabad)
- Calls the OpenWeatherMap 5-day / 3-hour forecast endpoint
- Extracts date and time, temperature (°C) and humidity (%)
- Draws one line chart for temperature and one for humidity
- Saves the charts as `temperature.png` and `humidity.png`
- Shows a clear message for network errors or rejected requests

## Technologies

Python 3, Requests, Matplotlib, Seaborn

## Setup

Get your own API key from [openweathermap.org](https://openweathermap.org/api) and set it as an environment variable:

```bash
export OPENWEATHER_API_KEY="your_key"        # macOS / Linux
$env:OPENWEATHER_API_KEY="your_key"          # Windows PowerShell
```

## How to run

```bash
git clone https://github.com/jukantiabhilash10/API-INTEGRATION-AND-DATA-VISUALIZATION.git
cd API-INTEGRATION-AND-DATA-VISUALIZATION
pip install -r requirements.txt
python weather_visualization.py
```

Enter a city when asked, or press Enter to use Hyderabad.

## Output

![Output 1](https://github.com/user-attachments/assets/7aeb3dc1-d689-4417-a22c-01b984a3da53)

![Output 2](https://github.com/user-attachments/assets/3055fd2a-3527-4ee6-9bed-8f470d784285)
