# Exercise: Decode A Web Page (Practice Python)
#
# Use requests and BeautifulSoup to download the New York Times
# homepage feed and print the titles of the articles.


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
for number, title in enumerate(titles, start=1):
    print(f"{number}. {title}")
