import requests

API_KEY = "YOUR_API_KEY_HERE"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=imperial"
    
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        print("City not found. Try again.")
        return

    name = data["name"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    print(f"\nWeather in {name}:")
    print(f"Temperature: {temp}°F")
    print(f"Feels like: {feels_like}°F")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {weather}")

def main():
    while True:
        city = input("\nEnter a city (or type 'quit'): ")
        
        if city.lower() == "quit":
            print("Goodbye!")
            break
        
        get_weather(city)

if __name__ == "__main__":
    main()
