import datetime
import os

import matplotlib.pyplot as plt
import requests
import seaborn as sns

BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"
DEFAULT_CITY = "Hyderabad"


def fetch_forecast(city, api_key):
    """Return the 5-day forecast entries for a city."""
    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()
    except (requests.RequestException, ValueError) as error:
        # Print only the error type: the full message can contain the API key
        raise SystemExit(f"Could not reach the weather service ({type(error).__name__}).")
    if response.status_code != 200:
        raise SystemExit(f"Failed to fetch data: {data.get('message', 'Unknown error')}")
    return data["list"]


def plot_trend(dates, values, label, color, city, filename):
    """Draw one line chart, save it as an image and show it."""
    plt.figure(figsize=(10, 6))
    plt.plot(dates, values, label=label, color=color, marker="o")
    plt.title(f"{label} Trend for {city}")
    plt.xlabel("Date & Time")
    plt.ylabel(label)
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Saved {filename}")
    plt.show()


def main():
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        raise SystemExit("Set the OPENWEATHER_API_KEY environment variable first.")

    city = input(f"Enter city name [{DEFAULT_CITY}]: ").strip() or DEFAULT_CITY
    entries = fetch_forecast(city, api_key)

    dates = [datetime.datetime.fromtimestamp(e["dt"]) for e in entries]
    temperatures = [e["main"]["temp"] for e in entries]
    humidity = [e["main"]["humidity"] for e in entries]

    sns.set_theme(style="whitegrid")
    plot_trend(dates, temperatures, "Temperature (°C)", "orange", city, "temperature.png")
    plot_trend(dates, humidity, "Humidity (%)", "blue", city, "humidity.png")


if __name__ == "__main__":
    main()
