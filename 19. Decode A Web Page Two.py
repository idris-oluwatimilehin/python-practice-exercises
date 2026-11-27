# Using the requests and BeautifulSoup Python libraries, print to the screen
# the full text of the article on this website:
# https://www.vanityfair.com/style/society/2014/06/monica-lewinsky-humiliation-culture
#
# How the right tags were found: the paragraphs of the article are all <p> tags
# inside <div class="body__inner-container">. (Right-click a paragraph in your
# browser -> "Inspect" to see this yourself.)

import requests
from bs4 import BeautifulSoup

# Same fix as exercise 17: makes HTTPS work on this computer.
try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

URL = "https://www.vanityfair.com/style/society/2014/06/monica-lewinsky-humiliation-culture"


def get_article_text(url):
    # 1. Load the HTML of the page into Python
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
    response.raise_for_status()

    # 2. Let BeautifulSoup make the HTML searchable
    soup = BeautifulSoup(response.text, "html.parser")

    # 3. Pull out the title and every paragraph of the article body
    title = soup.find("h1").get_text(strip=True)

    paragraphs = []
    for p in soup.select("div.body__inner-container p"):
        text = p.get_text().strip()   # .strip() trims only the start and end
        if text:                      # skip empty paragraphs
            paragraphs.append(text)

    return title, paragraphs


# 4. Print the extracted text to the screen
title, paragraphs = get_article_text(URL)
print(title)
print("=" * len(title))
print()
for paragraph in paragraphs:
    print(paragraph)
    print()                           # blank line between paragraphs
