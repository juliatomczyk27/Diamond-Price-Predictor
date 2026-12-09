import requests

def convert_currency(price_usd, currency):
    if currency == "USD":
        return price_usd
    url = f"https://api.frankfurter.dev/v1/latest?base=USD&symbols={currency}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    rate = data["rates"][currency]

    return price_usd * rate
