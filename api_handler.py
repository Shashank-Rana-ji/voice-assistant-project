import requests

def get_weather(city="Patna"):
    api_key = "70bfc4080d10e1af5a9a7e73cd2041b1"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    data = requests.get(url).json()

    if "main" in data:
        temp = data["main"]["temp"]
        return f"Temperature is {temp} degree Celsius"
    else:
        return "Weather data nahi mila"


def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    data = requests.get(url).json()
    return data["setup"] + " ... " + data["punchline"]
