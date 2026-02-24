import requests
from bs4 import BeautifulSoup

def search_web(query):
    try:
        url = f"https://duckduckgo.com/html/?q={query}"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        result = soup.find("a", class_="result__snippet")

        if result:
            return result.text

        return None

    except:
        return None