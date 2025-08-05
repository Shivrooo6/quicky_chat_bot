from googlesearch import search
import requests
from bs4 import BeautifulSoup

def search_google(query):
    try:
        for url in search(query, num=1, stop=1):
            print("Top result:", url)
            # Fetch the page content
            response = requests.get(url, timeout=5)
            soup = BeautifulSoup(response.content, "html.parser")
            paragraphs = soup.find_all("p")
            if paragraphs:
                summary = paragraphs[0].get_text()
                print("Summary:", summary)
                return summary
        return "I couldn't find a result."
    except Exception as e:
        print("Search error:", e)
        return "There was a problem while searching."
