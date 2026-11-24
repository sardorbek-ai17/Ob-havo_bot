import requests


# Api 1b58c261c31049c780d13744261001
# url = "http://api.weatherapi.com/v1/current.json?key=1b58c261c31049c780d13744261001&q="


def get_wather(city = "Tashkent"):
    url = f"http://api.weatherapi.com/v1/current.json?key=1b58c261c31049c780d13744261001&q={city}"

    r = requests.get(url).json()
    # print(r)
    matn = f""
    matn = f"🇺🇿 Davlat:  {r['location']['country']}\n"
    matn += f"~  ~  ~  ~  ~  ~  ~  ~  ~  ~  ~\n" 
    matn += f"🗺️ Viloyat:  {r['location']['region']}\n\n"
    matn += f"🌌 Shahar:  {r['location']['name']}\n\n"
    matn += f"🌡 Harorat:  {r['current']['temp_c']}°C\n\n"
    matn += f"🌬 Shamol tezligi:  {r['current']['wind_kph']} km/soat\n\n"
    matn += f"🌤 Ob havo holati:  {r['current']['condition']['text']}"
    return matn



# if __name__ == "__main__":
#     get_wather("Andijan")

# valyuta uchun kodlar sayiti ExchangeRate-API
