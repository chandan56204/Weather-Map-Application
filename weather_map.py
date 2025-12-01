import requests

# ------------------------------------------
# 1. Get Weather Function
# ------------------------------------------
def get_weather(city, api_key):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)

        # If city not found or request fails
        if response.status_code != 200:
            print("❌ City not found or API error!")
            return None

        data = response.json()

        # Extract important fields
        weather_info = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"].title()
        }

        return weather_info

    except Exception as e:
        print("❌ Error fetching weather:", e)
        return None


# ------------------------------------------
# 2. View Weather Function
# ------------------------------------------
def view_weather(weather_data):
    if not weather_data:
        return

    print("\n----- Weather Details -----")
    print(f"City: {weather_data['city']}")
    print(f"Temperature: {weather_data['temperature']}°C")
    print(f"Humidity: {weather_data['humidity']}%")
    print(f"Description: {weather_data['description']}")
    print("----------------------------\n")


# ------------------------------------------
# 3. Menu Function
# ------------------------------------------
def menu():
    api_key = "6e0ac4770a4b0e232d82bdf75ad1aa6b"  #  real OpenWeatherMap API Key

    while True:
        print("===== Weather Map Application =====")
        print("1. Get Weather by City")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            city = input("Enter city name: ").strip()
            weather_data = get_weather(city, api_key)

            if weather_data:
                view_weather(weather_data)

        elif choice == "2":
            print("Exiting application...")
            break

        else:
            print("❌ Invalid choice. Please try again.\n")


# Start the Program
menu()
