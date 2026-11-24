import requests

def get_currency(valyuta = "USD"):
    url = f'https://v6.exchangerate-api.com/v6/7b209106341e1d1de2fb5363/latest/{valyuta}'
    r = requests.get(url).json()

    return r["conversion_rates"]
 
def change_currency_forma(valyutalar):
    currency = {
        "UZ":"UZS",
        "US": "USD",
        "RU": "RUB"
    }
    country = {
        "UZ":"Uzbekistan",
        "US": "United States",
        "RU": "Russia",
    }
    for valyuta , curr in valyutalar.items():
        for i,v in currency.items():

            if valyuta == v:
                print(curr*100)
                print(country[i])
                


# pastidagi narsani keragi yoq u shunchaki shu fayilda terminalni ishga tushirgan da chiqsin deyabdi holos


# if __name__ == "__main__":
#     data = get_currency(valyuta="USD")
#     change_currency_forma(data)
    
 

