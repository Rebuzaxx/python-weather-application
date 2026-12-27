
import requests

# Get city name
while True:
    city = input("\nEnter city name: ").strip()
    if city == "":
        print("City cannot be blank")
        continue

    # Geocoding API
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    try:
        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )
        geo_response.raise_for_status()
        geo_data = geo_response.json()

    except requests.exceptions.RequestException:
        print("Unable to connect to the location service!")
        exit()

    # Extract coordinates
    if "results" not in geo_data or not geo_data["results"]:
        print("City not found!")

    else:
        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        country = location["country"]

        print("City:", location["name"])
        print("Country:", country)
        print("Latitude:", latitude)
        print("Longitude:", longitude)

        # Weather API
        url = "https://api.open-meteo.com/v1/forecast"

        try:
            response = requests.get(
                url,
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
                    "timezone": "auto"
                },
                timeout=10
            )

            response.raise_for_status()
            data = response.json()

            # Extract weather details
            temperature = data["current"]["temperature_2m"]
            humidity = data["current"]["relative_humidity_2m"]
            wind_speed = data["current"]["wind_speed_10m"]
            weather_code = data["current"]["weather_code"]

            # Weather condition
            if weather_code == 0:
                condition = "Clear sky"
            elif weather_code == 1:
                condition = "Mainly clear"
            elif weather_code == 2:
                condition = "Partly cloudy"
            elif weather_code == 3:
                condition = "Overcast"
            elif weather_code in [45, 48]:
                condition = "Foggy"
            elif weather_code in [51, 53, 55, 61, 63, 65, 80, 81, 82]:
                condition = "Rainy"
            elif weather_code in [71, 73, 75, 77, 85, 86]:
                condition = "Snowy"
            elif weather_code in [95, 96, 99]:
                condition = "Thunderstorm"
            else:
                condition = "Unknown condition"

            # Display weather
            print("\n================================")
            print("       WEATHER APPLICATION")
            print("================================")

            print(f"\nCity: {location['name']}")
            print("--------------------------------")
            print(f"Temperature    : {temperature:.1f} °C")
            print(f"Humidity       : {humidity:.0f} %")
            print(f"Wind Speed     : {wind_speed:.1f} km/h")
            print(f"Condition      : {condition}")
            print("================================")

        except requests.exceptions.RequestException:
            print("Unable to connect to the weather service!")
            exit()

    while True:
        choice = input("\nCheck another city? (yes/no): ").lower().strip()

        if choice == "yes":
            break
        elif choice == "no":
            print("Thank you for using Weather Application!")
            exit()
        else:
            print("Invalid choice! Please enter yes or no.")