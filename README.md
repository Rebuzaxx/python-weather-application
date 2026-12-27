# Weather Application

A Python-based Weather Application that fetches real-time weather information for different cities using the Open-Meteo API.

## Features

- Search weather by city name.
- Automatically detect city coordinates using the Geocoding API.
- Display city and country information.
- Show current temperature, humidity, and wind speed.
- Identify weather conditions such as clear sky, cloudy, rainy, snowy, and thunderstorms.
- Search multiple cities without restarting the application.
- Validate empty city names and user input.
- Handle API connection errors.

## Technologies Used

- Python
- Requests Library
- Open-Meteo Geocoding API
- Open-Meteo Weather Forecast API

## Requirements

- Python 3 installed.
- Internet connection.
- Requests library.

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/Rebuzaxx/python-weather-application.git
   ```

2. Navigate to the project directory:

   ```bash
   cd python-weather-application
   ```

3. Install the required library:

   ```bash
   python -m pip install requests
   ```

## How to Run

Run the following command:

```bash
python main.py
```

Enter a city name to retrieve its current weather information.

You can also choose to search for another city without restarting the application.

## API Used

This project uses the free Open-Meteo API:

- Geocoding API: https://geocoding-api.open-meteo.com/
- Weather Forecast API: https://open-meteo.com/

No API key is required.

## Example Output

```text
================================
       WEATHER APPLICATION
================================

City: Mumbai
--------------------------------
Temperature    : 25.8 °C
Humidity       : 43 %
Wind Speed     : 20.1 km/h
Condition      : Clear sky
================================
```

## Project Structure

```text
10 - Weather Application/
│
├── main.py
└── README.md
```

## Future Improvements

- Display weather forecasts for upcoming days.
- Add a graphical user interface.
- Save search history.
- Support more detailed weather conditions.

## Author

Rebuzaxx

GitHub: https://github.com/Rebuzaxx