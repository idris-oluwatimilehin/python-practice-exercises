# Exercise: Write To A File (Practice Python)
#
# Take the New York Times headlines from exercise 17 (same scraping code)
# and save them to a text file, nyt_headlines.txt, instead of printing them.


import warnings
import requests
from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning


warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)


try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

URL = "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml"


def get_article_titles(url):
    response = requests.get(url, timeout=20)
    response.raise_for_status()          # stop with an error if the page didn't load

    soup = BeautifulSoup(response.text, "html.parser")

    titles = []
    for item in soup.find_all("item"):   # each <item> is one article
        title = item.find("title")
        if title:
            titles.append(title.get_text(strip=True))
    return titles


titles = get_article_titles(URL)
with open("nyt_headlines.txt",  "w", encoding="utf-8") as file:
    for number, title in enumerate(titles, start=1):
        file.write(f"{number}. {title}\n")
