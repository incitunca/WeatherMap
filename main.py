import requests

def get_weather(city):
    # 1) Şehir adını koordinata çevir
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {
        "name": city,
        "count": 1,
        "language": "tr",
        "format": "json"
    }

    geo_response = requests.get(geo_url, params=geo_params)
    geo_data = geo_response.json()

    if "results" not in geo_data or not geo_data["results"]:
        print("Şehir bulunamadı.")
        return

    place = geo_data["results"][0]
    latitude = place["latitude"]
    longitude = place["longitude"]
    city_name = place["name"]
    country = place.get("country", "")

    # 2) Hava durumunu al
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
        "timezone": "auto"
    }

    weather_response = requests.get(weather_url, params=weather_params)
    weather_data = weather_response.json()

    current = weather_data.get("current")
    if not current:
        print("Hava durumu verisi alınamadı.")
        return

    # Hava kodunu basit açıklamaya çevir
    weather_codes = {
        0: "Açık",
        1: "Çoğunlukla açık",
        2: "Parçalı bulutlu",
        3: "Kapalı",
        45: "Sisli",
        48: "Kırağılı sis",
        51: "Hafif çiseleme",
        53: "Orta çiseleme",
        55: "Yoğun çiseleme",
        61: "Hafif yağmur",
        63: "Orta yağmur",
        65: "Şiddetli yağmur",
        71: "Hafif kar",
        73: "Orta kar",
        75: "Yoğun kar",
        80: "Hafif sağanak",
        81: "Orta sağanak",
        82: "Şiddetli sağanak",
        95: "Gök gürültülü fırtına"
    }

    description = weather_codes.get(current["weather_code"], "Bilinmiyor")

    print(f"\nKonum: {city_name}, {country}")
    print(f"Saat: {current['time']}")
    print(f"Sıcaklık: {current['temperature_2m']} °C")
    print(f"Nem: %{current['relative_humidity_2m']}")
    print(f"Rüzgar: {current['wind_speed_10m']} km/sa")
    print(f"Durum: {description}")


city = input("Enter city name: ")
print("\nSearching weather...\n")
get_weather(city)
print("\nHave a nice day :)")